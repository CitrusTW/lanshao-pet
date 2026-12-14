"""Build a self-contained animation preview from the numbered commissions."""
import base64
import io
import json
from pathlib import Path
import subprocess
import tempfile

from PIL import Image
from motion import frames

repo = Path(__file__).resolve().parent
names = ['待机', '等待', '出错', '工作中', '审阅', '跑步 A', '跑步 B', '打招呼 A', '打招呼 B', '跳跃']


def read(n, ext):
    files = [f for f in repo.parent.glob(f'{n}.*') if f.suffix.lower() == ext]
    if not files:
        return None
    if len(files) > 1:
        raise ValueError(f'请只保留一张 {n} 号 {ext} 成图，避免选错版本')
    with tempfile.TemporaryDirectory() as temp:
        source = files[0]
        if ext == '.psd':
            dest = Path(temp) / 'pose.png'
            subprocess.run(['sips', '-s', 'format', 'png', source, '--out', dest], check=True)
            source = dest
        with Image.open(source) as original:
            art = original.convert('RGBA')
        if not art.getbbox() or art.getchannel('A').getextrema()[0] != 0:
            raise ValueError(f'{n} 号需要透明背景且有内容')
        return art


def render(sequence):
    # All frames of a pose use one crop so the character stays still.
    bounds = [im.getbbox() for im, _ in sequence]
    left, top, right, bottom = [op(values) for op, values in zip([min,min,max,max], zip(*bounds))]
    size = round((right-left)*scale), round((bottom-top)*scale)
    for im, delay in sequence:
        frame = Image.new('RGBA', (384, 416))
        sprite = im.crop((left, top, right, bottom)).resize(size, Image.Resampling.LANCZOS)
        frame.alpha_composite(sprite, ((384-size[0])//2, 392-size[1]))
        x, y, r, b = frame.getbbox()
        assert 0 < x < r < 384 and 0 < y < b < 416
        yield frame, delay


animations = []
for n in range(1, 10):
    png = read(n, '.png')
    psd = read(n, '.psd') if n <= 4 or not png else None
    if n <= 4 and png and not psd:
        raise ValueError(f'{n} 号需要含装饰图层的 PSD')
    animations.append(list(frames(n, png or psd, psd)) if png or psd else [])
# Resize once, then move the unchanged picture in whole pixels.
photo = Image.open(repo.parent / '10.成功.JPG').convert('RGBA')
photo.thumbnail((352, 232), Image.Resampling.LANCZOS)
jump = []
for height, delay in zip((0, 96, 128, 96, 0), (140, 100, 140, 100, 320)):
    canvas = Image.new('RGBA', (384, 416))
    canvas.alpha_composite(photo, ((384-photo.width)//2, 392-photo.height-height))
    jump.append((canvas, delay))
assert jump[0][0].tobytes() == jump[-1][0].tobytes()
animations.append(jump)
# Keep the commissioned canvas scale consistent, including room for the bubbles.
scale = 352/1181
images, slides, delays = [], [], []
clips = {1: 'idle.gif', 2: 'loading.gif', 3: 'error.gif', 5: 'review.gif', 10: 'jumping.gif'}
for n, sequence in enumerate(animations, 1):
    encoded = []
    clip_frames = jump if n == 10 else render(sequence) if sequence else []
    for frame, delay in clip_frames:
        data = io.BytesIO()
        frame.save(data, format='PNG')
        encoded.append(['data:image/png;base64,' + base64.b64encode(data.getvalue()).decode(), delay])
        slide = Image.new('RGB', frame.size, '#f7f9ff')
        slide.paste(frame, mask=frame.getchannel('A'))
        slides.append(slide)
        delays.append(delay)
    if encoded and n in clips:
        clip = slides[-len(encoded):]
        clip[0].save(repo / clips[n], save_all=True, append_images=clip[1:],
                     duration=delays[-len(encoded):], loop=0)
    images.append(encoded or None)

html = (repo / 'template.html').read_text(encoding='utf8')
html = html.replace('/*POSES*/', json.dumps(list(zip(names, images)), ensure_ascii=False))
(repo / 'index.html').write_text(html, encoding='utf8')
slides[0].save(repo / 'poses.gif', save_all=True, append_images=slides[1:], duration=delays, loop=0)
print('各动作帧数', list(map(len, animations)))
