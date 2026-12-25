import math, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from recipes import W, H, FPS, clamp, out_cubic, out_back, word_layer, glow, write_video

CREAM, INK = (238, 232, 214), (16, 92, 92)


def lift(c, font):
    l, t, r, b = font.getbbox(c)
    _, ht, _, hb = font.getbbox('H')
    return (t + b - ht - hb) / 2


def spin_spit(t, word, font, a=CREAM, b=INK, start=0.7, turn=0.28, land=0.5):
    flip = int(max(0.0, t - start) / 0.62) % 2
    bg, fg = (b, a) if flip else (a, b)
    f = Image.new('RGBA', (W, H), bg + (255,))
    d = ImageDraw.Draw(f)
    widths = [font.getlength(c) for c in word]
    x0, base = (W - sum(widths)) / 2, H / 2
    px, py = x0 - 40, base + font.size * 0.28
    drop = out_back(t / 0.45, 2.0)
    d.ellipse((px - 20, py * drop - 20, px + 20, py * drop + 20), fill=fg)
    end = start + turn * len(word)
    settle = clamp((t - end) / 0.35)
    angle = (t - start) / turn * 360 if start < t < end else 0
    if t > 0.35:
        length = 150 * out_cubic((t - 0.35) / 0.3) * (1 - settle)
        for ghost, alpha in (((24, 60), (12, 120), (0, 255)) if length >= 1 else ()):
            if ghost and not start < t < end:
                continue
            bar = Image.new('RGBA', (420, 420))
            ImageDraw.Draw(bar).rounded_rectangle((192, 210 - 36 - length, 228, 210 - 36), 8, fill=fg + (alpha,))
            f.alpha_composite(bar.rotate(-(angle - ghost), center=(210, 210), resample=Image.BICUBIC), (int(px - 210), int(py - 210)))
    x = x0
    for i, (c, w) in enumerate(zip(word, widths)):
        born = start + turn * i
        p = clamp((t - born) / land)
        if p > 0:
            e = out_cubic(p)
            layer = word_layer(c, font, fg)
            tx, ty = x + w / 2, base + lift(c, font)
            cx, cy = px + (tx - px) * e, py + (ty - py) * e - math.sin(math.pi * e) * 330
            scale = 0.3 + 0.7 * e
            layer = layer.resize((max(1, int(layer.width * scale)), max(1, int(layer.height * scale))), Image.BICUBIC)
            layer = layer.rotate((1 - e) * 270, expand=True, resample=Image.BICUBIC)
            hop = -26 * math.sin(math.pi * clamp(settle * 1.8 - i * 0.12))
            f.alpha_composite(layer, (int(cx - layer.width / 2), int(cy - layer.height / 2 + hop)))
        x += w
    return f


def fisheye(img, strength, radius_ratio=0.49):
    src = np.asarray(img.convert('RGB'))
    h, w = src.shape[:2]
    cx, cy, rad = w / 2, h / 2, min(w, h) * radius_ratio
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = (xx - cx) / rad, (yy - cy) / rad
    r = np.sqrt(dx * dx + dy * dy)
    k = 1 + strength * (r * r - 1)
    out = cv2.remap(src, (cx + dx * k * rad).astype(np.float32), (cy + dy * k * rad).astype(np.float32),
                    cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    shade = np.clip(1 - 0.55 * np.clip((r - 0.55) / 0.45, 0, 1), 0, 1)
    mask = np.clip((1 - r) * rad / 2, 0, 1) * clamp(strength * 2.5) + (1 - clamp(strength * 2.5))
    rim = np.exp(-(((r - 0.985) * rad / 7) ** 2)) * np.clip(-dy, 0, 1) * 200 * clamp(strength * 2.5)
    out = out * (shade * mask)[..., None] + 18 * (1 - mask)[..., None] + rim[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert('RGBA')


def arc_text(frame, text, font, center, radius, progress, color=(255, 255, 255)):
    cx, cy = center
    total = font.getlength(text) / radius
    a = -total / 2
    for i, c in enumerate(text):
        step = font.getlength(c) / radius
        if i < progress * len(text) and c != ' ':
            mid = a + step / 2
            rc = radius - lift(c, font)
            layer = word_layer(c, font, color).rotate(-math.degrees(mid), expand=True, resample=Image.BICUBIC)
            pos = (int(cx + math.sin(mid) * rc - layer.width / 2), int(cy - math.cos(mid) * rc - layer.height / 2))
            frame.alpha_composite(glow(layer, color, 14, 1.1), pos)
            frame.alpha_composite(layer, pos)
        a += step
    return frame


def demo(out, black, photo):
    big = ImageFont.truetype(black, 170)
    small = ImageFont.truetype(black, 70)
    src = Image.open(photo).convert('RGB')
    s = max(W / src.width, H / src.height)
    src = src.resize((int(src.width * s) + 1, int(src.height * s) + 1), Image.LANCZOS)
    src = src.crop(((src.width - W) // 2, (src.height - H) // 2, (src.width - W) // 2 + W, (src.height - H) // 2 + H))

    def draw(t):
        if t < 3.2:
            return spin_spit(t, 'İDEYA', big)
        u = t - 3.2
        f = fisheye(src, 0.6 * out_cubic(u / 0.9))
        arc_text(f, 'dünyanı əy, mərkəzi saxla', small, (W / 2, H / 2), min(W, H) * 0.49 + 70, clamp((u - 0.5) / 0.8))
        return f

    write_video(out, 5.6, draw)


if __name__ == '__main__':
    demo(*sys.argv[1:4])
