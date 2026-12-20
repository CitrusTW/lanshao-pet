"""Build a self-contained animation preview from the numbered commissions."""
import base64
import io
import json
from pathlib import Path
import subprocess
import tempfile

from PIL import Image
from motion import frames, paired_poses, iris_frames

source = Path(__file__).resolve().parent
artwork = source.parent.parent
output = source.parent / 'preview'
output.mkdir(exist_ok=True)
names = ['待机', '等待', '出错', '工作中', '审阅', '向右跑', '向左跑', '招呼原画', '挥手', '写轮眼']


def read(n, ext):
    files = [f for f in artwork.glob(f'{n}*') if not f.name[len(str(n)):][:1].isdigit() and f.suffix.lower() == ext]
    if not files:
        return None
    if len(files) > 1:
        raise ValueError(f'请只保留一张 {n} 号 {ext} 成图，避免选错版本')
    with tempfile.TemporaryDirectory() as temp:
        source = files[0]
        print('读取', source.name)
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
    if not (png or psd):
        raise FileNotFoundError(f'缺少 {n} 号终稿')
    animations.append(list(frames(n, png or psd, psd)))
paired_poses(animations)
# Keep the commissioned canvas scale consistent, including room for the bubbles.
scale = 376/1181
images, slides, delays = [], [], []
clips = {1: 'idle.gif', 2: 'loading.gif', 3: 'error.gif', 5: 'review.gif', 6: 'right.gif', 7: 'left.gif', 9: 'wave.gif'}
for n, sequence in enumerate(animations, 1):
    encoded = []
    for frame, delay in render(sequence) if sequence else []:
        data = io.BytesIO()
        frame.save(data, format='PNG')
        encoded.append(['data:image/png;base64,' + base64.b64encode(data.getvalue()).decode(), delay])
        slide = Image.new('RGB', frame.size, '#f7f9ff')
        slide.paste(frame, mask=frame.getchannel('A'))
        slides.append(slide)
        delays.append(delay)
    if encoded and n in clips:
        clip = slides[-len(encoded):]
        clip[0].save(output / clips[n], save_all=True, append_images=clip[1:],
                     duration=delays[-len(encoded):], loop=0)
    images.append(encoded or None)

# Keep the photo stationary at the same size and position as the old final frame.
photo_path, = artwork.glob('10.*.[jJ][pP][gG]')
photo = Image.open(photo_path).convert('RGBA')
row = Image.new('RGBA', (1536, 208))
encoded = []
eye_slides = []
for i, image in enumerate(iris_frames(photo)):
    frame = Image.new('RGBA', (384, 416))
    image.thumbnail((368, 392), Image.Resampling.LANCZOS)
    frame.alpha_composite(image, ((384-image.width)//2, (416-image.height)//2))
    data = io.BytesIO()
    frame.save(data, format='PNG')
    encoded.append(['data:image/png;base64,' + base64.b64encode(data.getvalue()).decode(), 70])
    slide = Image.new('RGB', frame.size, '#f7f9ff')
    slide.paste(frame, mask=frame.getchannel('A'))
    if not eye_slides:
        palette = slide.quantize(colors=256)
    eye_slides.append(slide.quantize(palette=palette, dither=Image.Dither.NONE))
    # Five samples span one 120-degree repeat of the three-armed motif.
    if i in (0, 2, 4, 6, 8):
        image.thumbnail((348, 380), Image.Resampling.LANCZOS)
        cell = Image.new('RGBA', frame.size)
        cell.alpha_composite(image, ((384-image.width)//2, 392-image.height))
        row.alpha_composite(cell.resize((192, 208), Image.Resampling.LANCZOS), (192*(i//2), 0))
images.append(encoded)
eye_slides[0].save(output / 'jumping.gif', save_all=True, append_images=eye_slides[1:], duration=70, loop=0)
slides.extend(eye_slides)
delays.extend([70]*len(eye_slides))
row.save(output / 'jumping-row.png')

html = (source / 'template.html').read_text(encoding='utf8')
html = html.replace('/*POSES*/', json.dumps(list(zip(names, images)), ensure_ascii=False))
(output / 'index.html').write_text(html, encoding='utf8')
slides[0].save(output / 'poses.gif', save_all=True, append_images=slides[1:], duration=delays, loop=0)
print('各动作帧数', list(map(len, animations)))
