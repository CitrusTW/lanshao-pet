"""Build an offline pose viewer from numbered commissions in the parent folder."""
import base64
import io
import json
from pathlib import Path
import subprocess
import tempfile

from PIL import Image

repo = Path(__file__).resolve().parent
names = ['待机', '等待', '出错', '工作中', '审阅', '跑步 A', '跑步 B', '打招呼 A', '打招呼 B']
poses = []
for number, name in enumerate(names, 1):
    files = list(repo.parent.glob(f'{number}.*'))
    for ext in ['.png', '.psd']:
        matches = [f for f in files if f.suffix.lower() == ext]
        if matches:
            break
    if not matches:
        poses.append(None)
        continue
    if len(matches) > 1:
        raise ValueError(f'请只保留一张 {number} 号 {ext} 成图，避免选错版本')
    with tempfile.TemporaryDirectory() as temp:
        source = matches[0]
        if ext == '.psd':
            # macOS handles the white matte of the PSD composite.
            dest = Path(temp) / 'pose.png'
            subprocess.run(['sips', '-s', 'format', 'png', source, '--out', dest], check=True)
            source = dest
        with Image.open(source) as original:
            art = original.convert('RGBA')
        if not art.getbbox() or art.getchannel('A').getextrema()[0] != 0:
            raise ValueError(f'{number} 号需要透明背景且有内容')
        poses.append(art.crop(art.getbbox()))

available = [p for p in poses if p]
if not available:
    raise SystemExit('未找到编号成图')
scale = min(176 / max(p.width for p in available), 184 / max(p.height for p in available))
images, slides = [], []
for pose in poses:
    if not pose:
        images.append(None)
        continue
    frame = Image.new('RGBA', (384, 416))
    sprite = pose.resize(tuple(round(x * scale * 2) for x in pose.size), Image.Resampling.LANCZOS)
    frame.alpha_composite(sprite, ((384 - sprite.width) // 2, 392 - sprite.height))
    x, y, right, bottom = frame.getbbox()
    assert 0 < x < right < 384 and 0 < y < bottom < 416
    data = io.BytesIO()
    frame.save(data, format='PNG')
    images.append('data:image/png;base64,' + base64.b64encode(data.getvalue()).decode())
    slide = Image.new('RGB', frame.size, '#f7f9ff')
    slide.paste(frame, mask=frame.getchannel('A'))
    slides.append(slide)

html = (repo / 'template.html').read_text(encoding='utf8')
html = html.replace('/*POSES*/', json.dumps(list(zip(names, images)), ensure_ascii=False))
(repo / 'index.html').write_text(html, encoding='utf8')
slides[0].save(repo / 'poses.gif', save_all=True, append_images=slides[1:], duration=1200, loop=0)
print(f'已载入 {len(slides)}/9 张，缺少', [n for n, p in enumerate(poses, 1) if not p])
