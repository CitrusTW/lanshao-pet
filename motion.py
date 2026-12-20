"""Reassemble the artist's existing layers on their 1181 px source canvas."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps


def handwritten_loading(box, size):
    # The final PSD uses block lettering. Only the sketch contains the handwritten ink.
    with Image.open(Path(__file__).resolve().parent.parent / '整体草稿.jpeg') as sketch:
        if sketch.size != (3720, 3508):
            raise ValueError('整体草稿尺寸已变，请复核手写 LOADING 的位置')
        ink = sketch.crop(box).convert('RGBA')
    # Remove the white paper and JPEG fringe, retaining the original blue strokes.
    alpha = ink.getchannel('R').point(lambda r: max(0, min(255, (244-r)*255//223)))
    ink.putalpha(alpha)
    return ink.resize(size, Image.Resampling.LANCZOS)


def component(art, box, point):
    """Pick a connected cutout, including its antialiased fringe."""
    piece = art.crop(box)
    mask = piece.getchannel('A').point(lambda a: 255 if a > 8 else 0)
    assert mask.getpixel(point) == 255
    ImageDraw.floodfill(mask, point, 128)
    mask = mask.point(lambda p: 255 if p == 128 else 0).filter(ImageFilter.MaxFilter(5))
    piece.paste((0, 0, 0, 0), mask=mask.point(lambda p: 255-p))
    return piece


def frames(n, art, psd):
    if n not in (1, 2, 3, 4, 5, 8):
        yield art, 1600
        return
    if art.size != (1181, 1181) or (psd and psd.size != art.size):
        raise ValueError(f'{n} 号画布已变化，请重新核对图层坐标')
    base = art.copy()
    if n == 3:
        base = psd.copy()
        base.paste((0, 0, 0, 0), (110, 165, 430, 408))
        marks = [(0, 620, 165, 695), (0, 695, 82, 820)]
        for region in marks:
            base.paste((0, 0, 0, 0), region)
    # Only move birds separated from the character by transparent space.
    birds = {
        1: ((820, 720, 1181, 1000), (130, 150), [0, -3, -8, -10, -6, -2]),
        3: ((50, 685, 390, 1010), (130, 150), [0, -20, -42, -50, -31, -8, 0, 0]),
        5: ((870, 850, 1110, 1030), (120, 110), [0, -5, -18, -26, -14, 0]),
        8: ((160, 750, 490, 1080), (140, 160), [0, -28, -12, 0]),
    }
    if n in birds:
        box, seed, offsets = birds[n]
        bird = component(base, box, seed)
        base.paste((0, 0, 0, 0), box, bird.getchannel('A').point(lambda a: 255 if a else 0))
    if n == 1:
        cloud = component(psd, (340, 110, 740, 335), (190, 110))
        # Cover only the unrevealed ink with the bubble's own flat fill.
        empty = cloud.copy()
        fill = cloud.getpixel((135, 110))
        for left, right in [(145, 238), (245, 335)]:
            area = (left, 57, right, 166)
            ink = cloud.crop(area).getchannel('B').point(lambda b: 255 if b >= 175 else 0)
            empty.paste(fill, area, ink)
    if n == 2:
        lettering = handwritten_loading((1928, 95, 2385, 211), (535, 136))
        with Image.open(Path(__file__).with_name("waiting.png")) as sheet:
            dots = sheet.crop((70, 960, 1180, 1080)).resize((400, 43), Image.Resampling.LANCZOS)
    if n == 5:
        with Image.open(Path(__file__).with_name("waiting.png")) as sheet:
            bubble = sheet.crop((130, 225, 1120, 860))
    if n == 3:
        bangs = []
        for x, y, dot in [(180, 290, (245, 370)), (275, 240, (310, 330)), (385, 250, (375, 330))]:
            layer = Image.new('RGBA', (320, 243))
            for px, py in [(x, y), dot]:
                layer.alpha_composite(component(psd, (110, 165, 430, 408), (px-110, py-165)))
            bangs.append(layer)
    times = {1: [260, 260, 360, 360, 500, 300], 2: [220]*6,
             3: [380, 110, 110, 130, 180, 220, 240, 610],
             4: [180]*6, 5: [300, 140, 120, 140, 140, 420], 8: [230, 140, 150, 350]}
    for i, delay in enumerate(times[n]):
        frame = base.copy()
        if n in birds:
            frame.alpha_composite(bird, (box[0], box[1]+offsets[i]))
        if n == 1:
            frame.alpha_composite(psd.crop((180, 392, 270, 454)), (180, 392))
            if i:
                frame.alpha_composite(psd.crop((284, 280, 404, 375)), (284, 280))
                frame.alpha_composite(psd.crop((686, 302, 770, 370)), (686, 302))
                z = empty.copy()
                end = [0, 0, 0, 240, 400, 400][i]
                if end:
                    z.paste(cloud.crop((0, 0, end, 225)), (0, 0))
                frame.alpha_composite(z, (340, 110-[0, 0, 5, 11, 16, 20][i]))
        elif n == 2:
            frame.alpha_composite(lettering, (617, 190))
            end = [57, 128, 200, 269, 341, 400][i]
            frame.alpha_composite(dots.crop((0, 0, end, 43)), (737, 345))
            frame.alpha_composite(psd.crop((885, 635, 1070, 885)), (885, 635-[0, 11, 23, 28, 20, 7][i]))
        elif n == 3:
            for region in marks:
                frame.alpha_composite(psd.crop(region), (0, region[1]+offsets[i]))
            for bang in bangs[:[0, 1, 2, 3, 3, 3, 3, 0][i]]:
                frame.alpha_composite(bang, (110, 165))
        elif n == 4:
            start = [510, 440, 365, 275, 365, 440][i]
            frame.alpha_composite(psd.crop((175, start, 300, 515)), (175, start))
        elif n == 5:
            if i >= 2:
                width = [225, 296, 282, 282][i-2]
                size = (width, round(width*bubble.height/bubble.width))
                frame.alpha_composite(bubble.resize(size, Image.Resampling.LANCZOS),
                                      (928-width//2, 420-size[1]))
        yield frame, delay


def paired_poses(animations):
    # Keep the face aligned across both poses and move the two birds independently.
    run = []
    offsets = [-28, -10, 16, 30, 10, -18, -30, -12]
    for n, dx, dy in [(6, 26, 11), (7, -26, -11)]:
        pose = animations[n-1][0][0]
        if pose.size != (1181, 1181):
            raise ValueError(f'请重新核对 {n} 号终稿的小鸟位置')
        body = pose.copy()
        yellow = pose.crop((0, 0, 405, 360))
        body.paste((0, 0, 0, 0), (0, 0, 405, 360))
        mask = Image.new('L', pose.size)
        ImageDraw.Draw(mask).polygon([(870, 430), (1180, 430), (1180, 800),
                                     (790, 800), (790, 650), (870, 580)], fill=255)
        blue = Image.new('RGBA', pose.size)
        blue.paste(pose, mask=mask)
        body.paste((0, 0, 0, 0), mask=mask)
        for _ in range(4):
            frame = Image.new('RGBA', pose.size)
            frame.alpha_composite(body, (dx, dy))
            lift = offsets[len(run)]
            frame.alpha_composite(yellow, (0, lift))
            frame.alpha_composite(blue, (0, -lift))
            assert frame.getchannel('A').histogram() == pose.getchannel('A').histogram()
            run.append((frame, 120))
    animations[5] = run
    animations[6] = [(ImageOps.mirror(p), delay) for p, delay in run]
    animations[8] = [(animations[n-1][0][0], 180) for n in (8, 8, 9, 9)]


def iris_frames(photo):
    """Rotate the supplied red texture behind the stationary eyelid and fringe."""
    if photo.size != (652, 397):
        raise ValueError('10 号图尺寸已改变，请重新定位虹膜')
    box = (203, 116, 259, 172)
    iris = photo.crop(box)
    mask = Image.new('L', iris.size)
    for y in range(56):
        for x in range(56):
            r, g, b = iris.getpixel((x, y))[:3]
            radius = ((x-27.5)**2 + (y-27.5)**2)**0.5
            opacity = min((27.5-radius)/1.5, (r-max(g,b)-14)/28)
            mask.putpixel((x,y), round(255*max(0,min(1,opacity))))
    # The small part under the hair is hidden. Use the adjacent arm of
    # the same threefold pattern there, so the hair never rotates with it.
    texture = Image.composite(iris, iris.rotate(120, Image.Resampling.BICUBIC), mask)
    # A fixed halo preserves the contrast of the rotating iris.
    halo = Image.new('L', (180, 180))
    ImageDraw.Draw(halo).ellipse((60, 60, 119, 119), fill=255)
    inner = halo.filter(ImageFilter.GaussianBlur(7))
    outer = halo.filter(ImageFilter.GaussianBlur(23))
    light = Image.blend(inner, outer, 0.62).point(lambda v: min(255, round(v*1.55)))
    light.paste(0, mask=halo.filter(ImageFilter.GaussianBlur(2)))
    for angle in range(0, 360, 12):
        image = photo.copy()
        if angle:
            image.paste(texture.rotate(-angle, Image.Resampling.BICUBIC), box, mask)
        image.paste((255, 12, 9, 255), (141, 54, 321, 234), light)
        yield image
