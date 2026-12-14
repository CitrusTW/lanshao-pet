"""Use the artist's paired sketches only until both finished poses are available."""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps

BOXES = {6: (2400, 1080, 3690, 2080), 7: (110, 2280, 1375, 3290),
         8: (1368, 2310, 2190, 3290), 9: (2650, 2300, 3570, 3310)}


def cutout(sheet, n):
    art = sheet.crop(BOXES[n]).convert('RGBA')
    # Flood only exterior paper. Preserve the white eyes and cream belly.
    paper = ImageChops.darker(art.getchannel('R'), art.getchannel('G'))
    paper = ImageChops.darker(paper, art.getchannel("B"))
    mask = paper.point(lambda v: 255 if v > 242 else 0)
    ImageDraw.floodfill(mask, (0, 0), 128)
    alpha = mask.point(lambda v: 0 if v == 128 else 255)
    art.putalpha(alpha.filter(ImageFilter.GaussianBlur(0.75)))
    return art.crop(art.getbbox())


def pair(first, finished):
    numbers = (first, first+1)
    if all(finished[n-1] for n in numbers):
        art = [finished[n-1][0][0] for n in numbers]
    else:
        with Image.open(Path(__file__).resolve().parent.parent / '整体草稿.jpeg') as sheet:
            if sheet.size != (3720, 3508):
                raise ValueError('请核对整体草稿的裁切位置')
            art = [cutout(sheet, n) for n in numbers]
    ratio = min(1100/max(p.width for p in art), 1020/max(p.height for p in art))
    result = []
    for pose in art:
        pose = pose.resize(tuple(round(v*ratio) for v in pose.size), Image.Resampling.LANCZOS)
        frame = Image.new('RGBA', (1181, 1181))
        frame.alpha_composite(pose, ((1181-pose.width)//2, 1100-pose.height))
        result.append(frame)
    return result


def flutter(pose, tick):
    # These masks pass through empty space on the two registered sketch poses.
    result = pose.copy()
    offsets = [-28, -10, 16, 30, 10, -18, -30, -12]
    for region, dy in [([(0, 0), (400, 0), (400, 490), (0, 490)], offsets[tick]),
                       ([(850, 500), (1181, 500), (1181, 950), (780, 950),
                         (780, 760), (845, 672)], -offsets[tick])]:
        mask = Image.new('L', pose.size)
        ImageDraw.Draw(mask).polygon(region, fill=255)
        bird = Image.new('RGBA', pose.size)
        bird.paste(pose, mask=mask)
        result.paste((0, 0, 0, 0), mask=mask)
        result.alpha_composite(bird, (0, dy))
    return result


def add_sketches(animations):
    run = pair(6, animations)
    wave = pair(8, animations)
    draft = not (animations[5] and animations[6])
    animations[5] = [(flutter(p, j) if draft else p, 120) for j,p in enumerate([run[0], run[0], run[1], run[1]]*2)]
    animations[6] = [(ImageOps.mirror(p), delay) for p, delay in animations[5]]
    animations[8] = [(p, 180) for p in wave for _ in range(2)]
