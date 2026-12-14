"""Build a self-contained animation preview from the numbered commissions."""
import base64
import io
import json
import math
from pathlib import Path
import subprocess
import tempfile

from PIL import Image
from motion import frames
from draft import add_sketches

repo = Path(__file__).resolve().parent
names = ['待机', '等待', '出错', '工作中', '审阅', '向右跑', '向左跑', '招呼原画', '挥手', '漩涡转场']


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
for a, b in [(6,7), (8,9)]:
    if not (animations[a-1] and animations[b-1]):
        names[b-1] += '·草稿'
        if a == 6:
            names[a-1] += '·草稿'
add_sketches(animations)
if not any(animations):
    raise SystemExit('未找到编号成图')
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
        clip[0].save(repo / clips[n], save_all=True, append_images=clip[1:],
                     duration=delays[-len(encoded):], loop=0)
    images.append(encoded or None)

# The jumping slot is a transition, not a vertical movement.
photo_path, = repo.parent.glob('10.*.[jJ][pP][gG]')
photo = Image.open(photo_path).convert('RGBA')
photo.thumbnail((368, 392), Image.Resampling.LANCZOS)
target = Image.new('RGBA', (384, 416))
target.alpha_composite(photo, ((384-photo.width)//2, (416-photo.height)//2))
data = io.BytesIO()
target.save(data, format='PNG')
images.append([['data:image/png;base64,' + base64.b64encode(data.getvalue()).decode(), 1500]])

# A rigid spiral keeps the face intact. Share the trajectory with the offline viewer.
spiral = []
for k in range(-12, 13):
    u = 1 - abs(k)/12
    angle = 360*u**1.55 * (1 if k < 0 else -1)
    radius = 27*math.sin(math.pi*u)
    spiral.append([round(radius*math.cos(math.radians(angle))),
                   round(radius*math.sin(math.radians(angle))),
                   round(angle, 2), round(1-u, 4)])

def spiral_frame(source, j):
    dx, dy, angle, factor = spiral[j]
    frame = Image.new('RGBA', target.size)
    if factor:
        scaled = source.resize(tuple(round(d*factor) for d in source.size), Image.Resampling.LANCZOS)
        sprite = scaled.rotate(-angle, Image.Resampling.BICUBIC, expand=True)
        frame.alpha_composite(sprite, (192+dx-sprite.width//2, 208+dy-sprite.height//2))
    return frame


def transition(scene):
    for j in range(1, len(spiral)):
        frame = spiral_frame(scene if j < 12 else target, j)
        slide = Image.new('RGB', frame.size, '#f7f9ff')
        slide.paste(frame, mask=frame.getchannel('A'))
        yield slide, 30 if j < 24 else 1500


demo, durations = [], []
for idx in (3, 4):
    if not animations[idx]:
        continue
    for scene, delay in render(animations[idx]):
        slide = Image.new('RGB', target.size, '#f7f9ff')
        slide.paste(scene, mask=scene.getchannel('A'))
        demo.append(slide)
        durations.append(delay)
    for slide, delay in transition(scene):
        demo.append(slide)
        durations.append(delay)
if demo:
    demo[0].save(repo / 'jumping.gif', save_all=True, append_images=demo[1:], duration=durations, loop=0)
last = next(seq for seq in reversed(animations) if seq)
for slide, delay in transition(list(render(last))[-1][0]):
    slides.append(slide)
    delays.append(delay)

# A fixed atlas row cannot access the previous state. Use idle for its entrance.
idle = next(render(animations[0]))[0]
row = Image.new('RGBA', (1536, 208))
# Keep the full photo inside the cell and align its lower edge with idle.
atlas_photo = Image.new('RGBA', target.size)
photo.thumbnail((348, 380), Image.Resampling.LANCZOS)
atlas_photo.alpha_composite(photo, ((384-photo.width)//2, 392-photo.height))
for col, j in enumerate((2, 6, 17, 20, 24)):
    cell = spiral_frame(idle if j < 12 else atlas_photo, j).resize((192, 208), Image.Resampling.LANCZOS)
    assert cell.getbbox()
    row.alpha_composite(cell, (192*col, 0))
row.save(repo / 'jumping-row.png')

html = (repo / 'template.html').read_text(encoding='utf8')
html = html.replace('/*SPIRAL*/', json.dumps(spiral))
html = html.replace('/*POSES*/', json.dumps(list(zip(names, images)), ensure_ascii=False))
(repo / 'index.html').write_text(html, encoding='utf8')
slides[0].save(repo / 'poses.gif', save_all=True, append_images=slides[1:], duration=delays, loop=0)
print('各动作帧数', list(map(len, animations)))
