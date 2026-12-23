#!/usr/bin/env python3.11
"""Fetch the archive's own page images (NOT the PDF) and cut reading tiles from them.

Why this exists (Vol IX pilot, 2026-12-22): the archive.org PDFs are MRC-compressed. Their text is a
bitonal JBIG2 mask that drops hairlines, so in a PDF render a sound `u` can read as `n` and an `e` as `c`.
The page JPEG (made from the JP2) keeps the strokes. Read the plate from here, never from extract-pages.py.

Usage:
  python3.11 tools/fetch-leaves.py vol9 30-34              fetch pages to raw/vision/vol9/p-NNN.png (greyscale)
  python3.11 tools/fetch-leaves.py vol9 32 --tiles         also cut reading tiles, 2 columns x 2 bands at 1:1
  python3.11 tools/fetch-leaves.py vol9 32 --box x0,y0,x1,y1 [--scale 3]     one crop
Tiles and crops go to /tmp/leaves/. The viewer downsamples past 1568 px, so no output side exceeds it:
a request that would is REFUSED rather than quietly shrunk.
"""
import argparse, os, subprocess, sys, time
from PIL import Image

# leaf number in the archive's page/n<leaf>.jpg = printed page + LEAF_OFFSET (PDF page = leaf + 1)
ITEMS = {"vol9": ("doctorisseraphic09bona", 27), "vol2": ("doctorisseraphic02bona", 21), "vol3": ("doctorisseraphic03bona", 21),
         "vol4": ("doctorisseraphic04bona", 19), "vol5": ("doctorisseraphic05bona", 75), "vol6": ("doctorisseraphic06bona", 41),
         "vol7": ("doctorisseraphic07bona", 25), "vol8": ("doctorisseraphic08bona", 131),      # Vol VIII: 129 up to p. 68
         "vol1": ("doctorisseraphic11bona", 101)}          # Vol I from p. 417 on is its second part: see leaf()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT, CAP = "/tmp/leaves", 1568


def pages(spec):
    for part in spec.split(","):
        a, _, b = part.partition("-")
        yield from range(int(a), int(b or a) + 1)


def leaf(vol, p):
    # Vols I-VI: a folder of their own, because raw/vision/volN holds old renders of the PDF under the same names
    path = os.path.join(ROOT, "raw", "vision", vol if vol == "vol9" else vol + "-leaf", f"p-{p:03d}.png")
    if not os.path.exists(path):
        item, off = ITEMS[vol] if (vol, p > 416) != ("vol1", True) else ("doctorisseraphic12bona", -411)
        off -= 2 * ((vol == "vol8") and p <= 68)
        url = f"https://archive.org/download/{item}/page/n{p + off}.jpg"
        os.makedirs(os.path.dirname(path), exist_ok=True)
        part = f"{path}.{os.getpid()}.part"
        for go in range(40):                     # the archive often cuts a transfer short, and only some of its
            r = subprocess.run(["curl", "-sfL", "-C", "-", "--max-time", "120", "-o", part, url]).returncode
            if r == 0:                           # servers can resume: where one cannot, start the page again
                break
            if r != 18 and os.path.exists(part):
                os.remove(part)
            time.sleep(min(2 + go, 10))
        else:
            sys.exit(f"p. {p}: could not fetch {url}")
        im = Image.open(part).convert("L"); im.load(); os.remove(part)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        im.save(path)
        print(f"fetched {url} {im.size} -> {path}")
    return Image.open(path)


def save(im, box, scale, name):
    w, h = round((box[2] - box[0]) * scale), round((box[3] - box[1]) * scale)
    if max(w, h) > CAP:
        sys.exit(f"refused: {name} would be {w}x{h}; the viewer shrinks anything over {CAP} px")
    os.makedirs(OUT, exist_ok=True)
    path = f"{OUT}/{name}.png"
    im.crop(box).resize((w, h), Image.LANCZOS).save(path)
    print(path, (w, h))


ap = argparse.ArgumentParser()
ap.add_argument("volume", choices=sorted(ITEMS))
ap.add_argument("pages")
ap.add_argument("--tiles", action="store_true")
ap.add_argument("--box")
ap.add_argument("--scale", type=float, default=3)
a = ap.parse_args()
for p in pages(a.pages):
    im = leaf(a.volume, p)
    W, H = im.size
    if a.box:
        b = tuple(int(v) for v in a.box.split(","))
        save(im, b, a.scale, f"{a.volume}-p{p:03d}-" + "_".join(map(str, b)))
    if a.tiles:
        mid, lap, half = W // 2, 90, H // 2
        for c, (x0, x1) in {"L": (0, mid + lap), "R": (mid - lap, W)}.items():
            for i, (y0, y1) in enumerate(((0, half + 60), (half - 60, H - 40))):
                save(im, (x0, y0, x1, y1), min(1, CAP / (y1 - y0)), f"{a.volume}-p{p:03d}-{c}{i}")
