import argparse, json, os, re, subprocess, sys

import cv2
import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FF = imageio_ffmpeg.get_ffmpeg_exe()


def run(args):
    return subprocess.run([FF, "-hide_banner", *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)


def probe(path):
    err = run(["-i", path]).stderr
    v = re.search(r"Video: (\w+).*?, (\d{2,5})x(\d{2,5}).*?([\d.]+) fps", err)
    d = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    if not v or not d:
        sys.exit("no video stream:\n" + err)
    w, h = int(v[2]), int(v[3])
    if re.search(r"rotation of -?90", err):
        w, h = h, w
    return {"codec": v[1], "w": w, "h": h, "fps": float(v[4]),
            "duration": int(d[1]) * 3600 + int(d[2]) * 60 + float(d[3]),
            "audio": "Audio:" in err}


def frames(path, w, h, extra=()):
    p = subprocess.Popen([FF, "-v", "error", "-i", path, *extra, "-vf", f"scale={w}:{h}",
                          "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE, stdin=subprocess.DEVNULL)
    n = w * h * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(h, w, 3)
    p.wait()


def sheet(items, path, cols):
    if not items:
        return
    h, w = items[0][1].shape[:2]
    rows = (len(items) + cols - 1) // cols
    out = Image.new("RGB", (cols * w + (cols - 1) * 4, rows * h + (rows - 1) * 4), (255, 0, 255))
    font = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", max(12, w // 16))
    for i, (label, arr) in enumerate(items):
        im = Image.fromarray(arr)
        d = ImageDraw.Draw(im)
        box = d.textbbox((4, 2), label, font=font)
        d.rectangle((0, 0, box[2] + 4, box[3] + 3), fill=(0, 0, 0))
        d.text((4, 2), label, font=font, fill=(255, 255, 0))
        out.paste(im, ((i % cols) * (w + 4), (i // cols) * (h + 4)))
    out.save(path, quality=92)


def sheets(items, prefix, cols, per):
    for k in range(0, len(items), per):
        sheet(items[k:k + per], f"{prefix}_{k // per:03d}.jpg", cols)


def size_for(info, long_side):
    s = long_side / max(info["w"], info["h"])
    return max(2, int(info["w"] * s) // 2 * 2), max(2, int(info["h"] * s) // 2 * 2)


def find_cuts(diff, hist, fps):
    cuts, last = [], 0
    for i in range(1, len(diff)):
        lo, hi = max(1, i - 8), min(len(diff), i + 9)
        around = np.concatenate([diff[lo:max(lo, i - 1)], diff[i + 2:hi]])
        base = float(np.median(around)) if len(around) else 0.0
        spike = diff[i] > 18 and diff[i] > 2.6 * base + 6 and diff[i] == diff[max(1, i - 2):i + 3].max()
        if spike and hist[i] > 0.12 and i - last > fps * 0.2:
            cuts.append(i)
            last = i
    return cuts


def find_soft(diff, hist, cuts, fps):
    hot = (diff > max(6.0, float(np.median(diff)) * 2.2)) & (hist > 0.04)
    out, i = [], 0
    while i < len(hot):
        if hot[i]:
            j = i
            while j + 1 < len(hot) and hot[j + 1]:
                j += 1
            if j - i + 1 >= fps * 0.15 and not any(i - 3 <= c <= j + 3 for c in cuts):
                out.append((i, j))
            i = j + 1
        else:
            i += 1
    return out


def camera(grays, a, b):
    acc, good = np.eye(3), 0
    for i in range(a + 1, b):
        p0 = cv2.goodFeaturesToTrack(grays[i - 1], 300, 0.01, 8)
        if p0 is None or len(p0) < 12:
            continue
        p1, st, _ = cv2.calcOpticalFlowPyrLK(grays[i - 1], grays[i], p0, None)
        ok = st.ravel() == 1
        if ok.sum() < 12:
            continue
        m, inl = cv2.estimateAffinePartial2D(p0[ok], p1[ok], method=cv2.RANSAC)
        if m is None or inl.mean() < 0.5:
            continue
        step = np.hypot(m[0, 0], m[1, 0])
        if abs(step - 1) > 0.08 or abs(np.arctan2(m[1, 0], m[0, 0])) > 0.09:
            continue
        acc = np.vstack([m, [0, 0, 1]]) @ acc
        good += 1
    h, w = grays[0].shape
    c = acc @ np.array([w / 2, h / 2, 1.0])
    reliable = round(good / max(1, b - a - 1), 2)
    return {"tracked": reliable, "zoom_pct": round((float(np.hypot(acc[0, 0], acc[1, 0])) - 1) * 100, 1),
            "shift_x_pct": round((float(c[0]) - w / 2) / w * 100, 1),
            "shift_y_pct": round((float(c[1]) - h / 2) / h * 100, 1),
            "rot_deg": round(float(np.degrees(np.arctan2(acc[1, 0], acc[0, 0]))), 1)}


def palette(imgs, k=6):
    px = np.concatenate([cv2.resize(i, (64, 64)).reshape(-1, 3) for i in imgs]).astype(np.float32)
    _, lab, cen = cv2.kmeans(px, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1.0),
                             3, cv2.KMEANS_PP_CENTERS)
    share = np.bincount(lab.ravel(), minlength=k) / len(lab)
    return [("#%02x%02x%02x" % tuple(int(v) for v in cen[i]), round(float(share[i]), 2))
            for i in np.argsort(-share)]


def audio_report(path, out):
    wav = os.path.join(out, "audio.wav")
    run(["-y", "-i", path, "-vn", "-ac", "1", "-ar", "22050", wav])
    log = run(["-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    tail = log[log.rfind("Summary:"):]
    lufs = re.search(r"I:\s+(-?[\d.]+) LUFS", tail)
    peak = re.search(r"Peak:\s+(-?[\d.]+) dBFS", tail)
    rep = {"lufs": float(lufs[1]) if lufs else None, "true_peak": float(peak[1]) if peak else None}
    try:
        import librosa
        y, sr = librosa.load(wav, sr=None)
        env = librosa.onset.onset_strength(y=y, sr=sr)
        tempo, beats = librosa.beat.beat_track(onset_envelope=env, sr=sr)
        hits = librosa.onset.onset_detect(onset_envelope=env, sr=sr, units="time")
        rep["bpm"] = round(float(np.atleast_1d(tempo)[0]), 1)
        rep["beats"] = [round(float(t), 2) for t in librosa.frames_to_time(beats, sr=sr)]
        rep["onsets"] = [round(float(t), 2) for t in hits]
        S = librosa.power_to_db(librosa.feature.melspectrogram(y=y, sr=sr, n_mels=128), ref=np.max)
        img = np.uint8(np.clip((S[::-1] + 80) / 80 * 255, 0, 255))
        img = cv2.resize(img, (max(800, min(3200, int(len(y) / sr * 80))), 384))
        cv2.imwrite(os.path.join(out, "spectrogram.png"), cv2.applyColorMap(img, cv2.COLORMAP_MAGMA))
    except Exception as e:
        rep["librosa_error"] = str(e)
    return rep


def transcribe(out, lang):
    import glob, site
    for d in glob.glob(os.path.join(site.getsitepackages()[-1], "nvidia", "*", "bin")):
        os.add_dll_directory(d)
        os.environ["PATH"] = d + ";" + os.environ["PATH"]
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3", device="cuda", compute_type="float16")
    segs, info = m.transcribe(os.path.join(out, "audio.wav"), language=lang, word_timestamps=True, beam_size=5)
    words = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)}
             for s in segs for w in s.words]
    return {"language": info.language, "words": words}


def cmd_analyze(a):
    info = probe(a.video)
    out = a.out
    os.makedirs(out, exist_ok=True)
    fps = info["fps"]
    sw, sh = size_for(info, 320)
    grays, diff, hist, prev, prev_h = [], [], [], None, None
    for f in frames(a.video, sw, sh):
        g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)
        h = cv2.calcHist([f], [0, 1, 2], None, [8, 8, 8], [0, 256] * 3)
        h = h / h.sum()
        diff.append(0.0 if prev is None else float(cv2.absdiff(g, prev).mean()))
        hist.append(0.0 if prev_h is None else float(np.abs(h - prev_h).sum() / 2))
        grays.append(g)
        prev, prev_h = g, h
    n = len(grays)
    diff, hist = np.array(diff), np.array(hist)
    luma = np.array([g.mean() for g in grays])
    cuts = find_cuts(diff, hist, fps)
    soft = find_soft(diff, hist, cuts, fps)
    bounds = [0, *cuts, n]

    step = max(1, round(fps / a.step_fps))
    dense = set()
    for c in cuts:
        dense.update(range(max(0, c - 6), min(n, c + 7)))
    for s, e in soft:
        dense.update(range(max(0, s - 2), min(n, e + 3)))
    flashes = [i for i in range(1, n - 1) if abs(luma[i] - luma[i - 1]) > 35 and i not in cuts]
    for i in flashes:
        dense.update(range(max(0, i - 3), min(n, i + 4)))
    mids = {}
    for k in range(len(bounds) - 1):
        s, e = bounds[k], bounds[k + 1]
        mids[k] = [int(x) for x in np.linspace(s, e - 1, 6)]

    tw, th = size_for(info, a.tile)
    bw, bh = size_for(info, a.shot_tile)
    scale_big = {i for v in mids.values() for i in v}
    pass_items, dense_items, big = [], [], {}
    for i, f in enumerate(frames(a.video, bw, bh)):
        label = f"{i / fps:.2f}s #{i}"
        if i % step == 0 or i in dense:
            small = cv2.resize(f, (tw, th), interpolation=cv2.INTER_AREA)
            if i % step == 0:
                pass_items.append((label, small))
            if i in dense:
                dense_items.append((label, small))
        if i in scale_big:
            big[i] = (label, f.copy())

    cols = 6 if info["h"] > info["w"] else 4
    for d in ("pass", "dense", "shots"):
        os.makedirs(os.path.join(out, d), exist_ok=True)
        for old in os.listdir(os.path.join(out, d)):
            os.remove(os.path.join(out, d, old))
    sheets(pass_items, os.path.join(out, "pass", "pass"), cols, cols * 3)
    sheets(dense_items, os.path.join(out, "dense", "dense"), cols, cols * 3)

    shots = []
    for k in range(len(bounds) - 1):
        s, e = bounds[k], bounds[k + 1]
        items = [big[i] for i in mids[k] if i in big]
        sheet(items, os.path.join(out, "shots", f"shot_{k:03d}.jpg"), 3)
        shots.append({"n": k, "start": round(s / fps, 2), "end": round(e / fps, 2), "frames": e - s,
                      "motion": round(float(diff[s + 1:e].mean()) if e - s > 1 else 0.0, 2),
                      "camera": camera(grays, s, e), "palette": palette([x[1] for x in items]) if items else []})

    rep = {"source": os.path.abspath(a.video), **info, "frames": n,
           "cuts": [round(c / fps, 3) for c in cuts],
           "soft_transitions": [[round(s / fps, 2), round(e / fps, 2)] for s, e in soft],
           "luma_jumps": [round(i / fps, 2) for i in flashes],
           "shots": shots}
    if info["audio"]:
        rep["audio"] = audio_report(a.video, out)
        cs = np.array(rep["cuts"])
        bt = np.array(rep["audio"].get("onsets", []))
        if len(cs) and len(bt):
            rep["audio"]["cuts_on_onset_pct"] = round(
                float(np.mean([np.abs(bt - c).min() <= 0.08 for c in cs])) * 100)
        if a.asr:
            rep["speech"] = transcribe(out, a.lang)
    with open(os.path.join(out, "report.json"), "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1)
    count = lambda d: len(os.listdir(os.path.join(out, d)))
    print(f"{info['w']}x{info['h']} {fps} fps {info['duration']} s, {n} frames")
    print(f"shots {len(shots)}, cuts {len(cuts)}, soft transitions {len(soft)}, luma jumps {len(flashes)}")
    print(f"sheets: pass {count('pass')}, dense {count('dense')}, shots {count('shots')} -> {out}")


def cmd_frame(a):
    info = probe(a.video)
    vf = []
    if a.crop:
        x, y, w, h = a.crop
        vf = ["-vf", f"crop={w}:{h}:{x}:{y},scale=iw*{a.zoom}:ih*{a.zoom}:flags=lanczos"]
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    r = run(["-y", "-ss", str(max(0, a.t - 0.5 / info["fps"])), "-i", a.video, *vf, "-frames:v", "1", a.out])
    print(a.out if r.returncode == 0 else r.stderr[-800:])


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    x = sub.add_parser("analyze")
    x.add_argument("video")
    x.add_argument("out")
    x.add_argument("--step-fps", type=float, default=8)
    x.add_argument("--tile", type=int, default=480)
    x.add_argument("--shot-tile", type=int, default=800)
    x.add_argument("--asr", action="store_true")
    x.add_argument("--lang")
    x.set_defaults(fn=cmd_analyze)
    y = sub.add_parser("frame")
    y.add_argument("video")
    y.add_argument("t", type=float)
    y.add_argument("out")
    y.add_argument("--crop", type=int, nargs=4, metavar=("X", "Y", "W", "H"))
    y.add_argument("--zoom", type=int, default=3)
    y.set_defaults(fn=cmd_frame)
    a = p.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
