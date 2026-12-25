import math, random, subprocess, sys
import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
YELLOW, PURPLE = (255, 214, 10), (217, 70, 239)


def clamp(x):
    return max(0.0, min(1.0, x))


def out_cubic(x):
    return 1 - (1 - clamp(x)) ** 3


def out_back(x, s=1.4):
    x = clamp(x) - 1
    return 1 + x * x * ((s + 1) * x + s)


def word_layer(text, font, color):
    l, t, r, b = font.getbbox(text)
    im = Image.new('RGBA', (r - l + 80, b - t + 80))
    ImageDraw.Draw(im).text((40 - l, 40 - t), text, font=font, fill=color + (255,))
    return im


def glow(layer, color, radius=16, gain=1.6):
    out = Image.new('RGBA', layer.size, color + (0,))
    out.putalpha(layer.getchannel('A').filter(ImageFilter.GaussianBlur(radius)).point(lambda v: min(255, int(v * gain))))
    return out


def glow_words(frame, t, words, starts, font, y, colors=(YELLOW, PURPLE), white=(255, 255, 255), drop=34, settle=0.14):
    space = font.size * 0.24
    widths = [font.getlength(w) for w in words]
    x = (W - sum(widths) - space * (len(words) - 1)) / 2
    for i, (word, start, width) in enumerate(zip(words, starts, widths)):
        p = (t - start) / settle
        if p > 0:
            hot = p < 1.3
            layer = word_layer(word, font, colors[i % len(colors)] if hot else white)
            dy = (1 - out_cubic(p)) * drop * (1 if i % 2 else -1)
            pos = (int(x - 40), int(y + dy - 40))
            if hot:
                frame.alpha_composite(glow(layer, colors[i % len(colors)]), pos)
            else:
                shadow = Image.new('RGBA', layer.size, (0, 0, 0, 0))
                shadow.putalpha(layer.getchannel('A').filter(ImageFilter.GaussianBlur(8)))
                frame.alpha_composite(shadow, (pos[0], pos[1] + 3))
            frame.alpha_composite(layer, pos)
        x += width + space


def glyph_3d(ch, font, face, side, depth=16):
    l, t, r, b = font.getbbox(ch)
    im = Image.new('RGBA', (r - l + depth + 40, b - t + depth + 40))
    d = ImageDraw.Draw(im)
    for k in range(depth, 0, -1):
        d.text((20 - l + k, 20 - t + k), ch, font=font, fill=side + (255,))
    d.text((20 - l, 20 - t), ch, font=font, fill=face + (255,), stroke_width=2, stroke_fill=(255, 190, 180, 255))
    return im, l, t


def assemble_letters(frame, t, text, font, y, start=0.0, dur=0.6, stagger=0.025,
                     face=(214, 32, 32), side=(92, 8, 12), seed=7):
    rnd = random.Random(seed)
    x = (W - font.getlength(text)) / 2
    for i, ch in enumerate(text):
        adv = font.getlength(ch)
        ox, oy, rz, ry = rnd.uniform(-260, 260), rnd.uniform(-220, 220), rnd.uniform(-80, 80), rnd.uniform(1.6, 3.6)
        p = (t - start - i * stagger) / dur
        if ch != ' ' and p > 0:
            e = out_back(p)
            im, l, top = glyph_3d(ch, font, face, side)
            squash = max(0.08, abs(math.cos(ry * (1 - out_cubic(p)))))
            scale = 0.45 + 0.55 * e
            im = im.resize((max(1, int(im.width * scale * squash)), max(1, int(im.height * scale))), Image.BICUBIC)
            im = im.rotate(rz * (1 - e), expand=True, resample=Image.BICUBIC)
            if p < 0.35:
                im.putalpha(im.getchannel('A').point(lambda v: int(v * p / 0.35)))
            cx = x + l + (font.getbbox(ch)[2] - l) / 2 + ox * (1 - e)
            cy = y + top + (font.getbbox(ch)[3] - top) / 2 + oy * (1 - e)
            frame.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
        x += adv


def eyelid(frame, p, soft=38):
    p = clamp(p)
    if p == 0:
        return frame
    small = Image.new('L', (W // 4, H // 4), 255)
    d = ImageDraw.Draw(small)
    w, h = small.size
    half = (1 - p) * h * 0.85
    if half > 0:
        d.ellipse((-w * 0.45, h / 2 - half, w * 1.45, h / 2 + half), fill=0)
    mask = small.filter(ImageFilter.GaussianBlur(soft / 4)).resize((W, H), Image.BILINEAR)
    if p >= 1:
        mask = Image.new('L', (W, H), 255)
    frame.paste((0, 0, 0, 255), (0, 0), mask)
    return frame


def write_video(path, seconds, draw):
    cmd = [imageio_ffmpeg.get_ffmpeg_exe(), '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(int(seconds * FPS)):
        proc.stdin.write(draw(n / FPS).convert('RGB').tobytes())
    proc.stdin.close()
    if proc.wait():
        raise RuntimeError('ffmpeg failed')


def demo(out, sans, black):
    caption, big = ImageFont.truetype(sans, 76), ImageFont.truetype(black, 104)
    try:
        caption.set_variation_by_name('Bold')
    except OSError:
        pass

    def backdrop(center, edge):
        g = Image.radial_gradient('L').resize((W * 2, H * 2)).crop((W // 2, H // 2, W // 2 + W, H // 2 + H))
        return Image.composite(Image.new('RGBA', (W, H), edge), Image.new('RGBA', (W, H), center), g)

    warm, cool = backdrop((150, 62, 20, 255), (20, 8, 8, 255)), backdrop((24, 70, 86, 255), (6, 10, 16, 255))

    def draw(t):
        if t < 2.3:
            f = warm.copy()
            glow_words(f, t, ['hər', 'kadr', 'bir', 'fikir'], [0.15, 0.45, 0.75, 1.05], caption, 900)
            eyelid(f, out_cubic((t - 1.85) / 0.45))
        else:
            f = cool.copy()
            assemble_letters(f, t, 'mərhələ 1:', big, 780, start=2.45)
            assemble_letters(f, t, 'səs dizaynı', big, 920, start=2.75, seed=11)
            eyelid(f, 1 - out_cubic((t - 2.3) / 0.35))
        return f

    write_video(out, 4.4, draw)


if __name__ == '__main__':
    demo(*sys.argv[1:4])
