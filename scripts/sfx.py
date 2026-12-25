import argparse
import csv
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import imageio_ffmpeg
import numpy as np

FF = imageio_ffmpeg.get_ffmpeg_exe()
LIB = Path.home() / "Videos" / "sfx-library"
INDEX = LIB / "index.tsv"
RATE = 22050
AUDIO = {".wav", ".mp3", ".m4a", ".mp4", ".aac", ".flac", ".ogg"}
FIELDS = ["pack", "category", "name", "dur", "start", "hit", "end", "peak_db", "rms_db", "bright_hz", "shape", "hits", "path"]


def decode(path):
    raw = subprocess.run([FF, "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32)


def db(x):
    return round(float(20 * np.log10(max(x, 1e-6))), 1)


def measure(item):
    pack, root, path = item
    x = decode(path)
    row = dict.fromkeys(FIELDS, "")
    row.update(pack=pack, category=path.parent.relative_to(root).as_posix(), name=path.stem, path=path.relative_to(LIB).as_posix())
    hop = RATE // 100
    if len(x) < hop * 2:
        row.update(dur=0, shape="broken")
        return row
    n = len(x) // hop
    env = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    top = env.max()
    loud = np.flatnonzero(env > max(top * 0.03, 0.001))
    if not len(loud):
        row.update(dur=round(len(x) / RATE, 2), shape="silent")
        return row
    a, b = loud[0], loud[-1] + 1
    peak = int(env.argmax())
    pos = (peak - a) / max(b - a, 1)
    over = env > top * 0.35
    rises = np.flatnonzero(over[1:] & ~over[:-1]) + 1
    hits, last = int(over[0]), 0 if over[0] else -99
    for r in rises:
        if r - last > 8:
            hits += 1
        last = r
    spec = np.abs(np.fft.rfft(x[a * hop:b * hop][:RATE * 10]))
    freq = np.fft.rfftfreq(len(x[a * hop:b * hop][:RATE * 10]), 1 / RATE)
    length = (b - a) / 100
    if hits >= 4:
        shape = "rhythm"
    elif pos > 0.6 and length > 0.4:
        shape = "riser"
    elif pos < 0.2 and length <= 0.35:
        shape = "click"
    elif pos < 0.25:
        shape = "impact"
    else:
        shape = "swell"
    row.update(dur=round(len(x) / RATE, 2), start=a / 100, hit=peak / 100, end=b / 100, peak_db=db(np.abs(x).max()),
               rms_db=db(float(np.sqrt((x[a * hop:b * hop] ** 2).mean()))),
               bright_hz=int((spec * freq).sum() / max(spec.sum(), 1e-9)), shape=shape, hits=hits)
    return row


def build():
    items = []
    for root in sorted(p for p in LIB.iterdir() if p.is_dir()):
        inner = [c for c in root.iterdir()]
        base = inner[0] if len(inner) == 1 and inner[0].is_dir() else root
        items += [(root.name, base, f) for f in sorted(base.rglob("*")) if f.suffix.lower() in AUDIO]
    with ThreadPoolExecutor(8) as pool:
        rows = list(pool.map(measure, items))
    with open(INDEX, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, FIELDS, delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    print(len(rows), "files ->", INDEX)


def load():
    with open(INDEX, encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def find(args):
    words = [w.lower() for w in args.words]
    out = []
    for r in load():
        text = f'{r["category"]} {r["name"]}'.lower()
        if not all(w in text for w in words):
            continue
        if args.pack and r["pack"] != args.pack:
            continue
        if args.shape and r["shape"] != args.shape:
            continue
        if args.max and float(r["dur"] or 0) > args.max:
            continue
        out.append(r)
    out.sort(key=lambda r: (r["pack"] != "rensei", r["category"], r["name"]))
    for r in out[:args.n]:
        print(f'{r["pack"]:6} {r["shape"]:6} {r["dur"]:>6}s hit {r["hit"]:>5} {r["bright_hz"]:>5}Hz  {LIB.as_posix()}/{r["path"]}')
    print(len(out), "match")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("index")
    f = sub.add_parser("find")
    f.add_argument("words", nargs="*")
    f.add_argument("--shape", choices=["click", "impact", "swell", "riser", "rhythm"])
    f.add_argument("--pack", choices=["rensei", "pack"])
    f.add_argument("--max", type=float)
    f.add_argument("-n", type=int, default=20)
    args = p.parse_args()
    build() if args.cmd == "index" else find(args)


if __name__ == "__main__":
    main()
