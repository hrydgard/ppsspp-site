#!/usr/bin/env python3
"""Render the front page hero background (static/img/front/gameroll.jpg).

A random selection of the gallery screenshots (data/gallery.json) is laid out
in a regular grid on a plane, which is then warped into perspective with a
homography fitted to the original 2025 image, faded into the page background
at the edges and written as a 900x720 JPEG.

The warp is rendered at SS times the output size with bicubic sampling from a
plane canvas whose cells are about the on-screen size at that resolution, then
reduced with a Lanczos filter, so nothing is point-sampled.

Usage: util/gameroll.py [--seed N] [--out PATH] [--src DIR]
Sources: ~/ppsspp-screens/1080 (the ~1080p originals) when present, otherwise
static/img/gallery/full/*.webp.
"""
import argparse
import json
import os
import random

import numpy as np
from PIL import Image, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_W, OUT_H = 900, 720
SS = 4                      # supersampling factor for the warp
CELL_W, CELL_H = 960, 540   # plane pixels per grid cell (one screenshot)
BG = (27, 56, 88)           # page background, #1b3858

# Grid (column, row) -> output pixel. Fitted to corners of the shots in the
# original image; a cell is one 16:9 screenshot.
H = np.array([
    [1.58172366e+02, -1.04868640e+02, 5.09200605e+02],
    [4.10912016e+01, 7.84654749e+01, 8.22178767e+01],
    [-1.52505042e-02, -6.58934418e-02, 1.00000000e+00],
])

COLS = range(0, 7)          # the left edge of the roll is column 0
ROW_MIN, ROW_MAX = -2.0, 7.5


def project(c, r):
    v = H @ [c, r, 1.0]
    return v[0] / v[2], v[1] / v[2]


def load_shot(name, src_dir):
    stem = os.path.splitext(name)[0]
    path = os.path.join(src_dir, name) if src_dir else None
    if not path or not os.path.exists(path):
        path = os.path.join(ROOT, 'static/img/gallery/full', stem + '.webp')
    im = Image.open(path).convert('RGB')
    # Center-crop to 16:9 (some sources are 1920x1088 or 1366x768).
    w, h = im.size
    if w * 9 > h * 16:
        nw = h * 16 // 9
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    elif w * 9 < h * 16:
        nh = w * 9 // 16
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((CELL_W, CELL_H), Image.LANCZOS)


def layout(rng):
    """Shots as (col, top_row, dx) in grid units, in back-to-front order."""
    shots = []
    # A regular grid: every column starts on the same row, no gaps or overlap.
    for c in COLS:
        for r in range(int(ROW_MIN), int(ROW_MAX) + 1):
            shots.append((c, float(r), 0.0))
    # Shots lower and further right are on top, like in the original.
    shots.sort(key=lambda s: (s[1] + 0.35 * s[0]))
    return shots


def visibility(c, r):
    """Rough on-screen visible area of a cell, used to give the clearest
    spots to unique screenshots."""
    xs, ys = zip(*(project(c + a, r + b) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))))
    x0, x1 = max(min(xs), 0), min(max(xs), OUT_W)
    y0, y1 = max(min(ys), 0), min(max(ys), OUT_H)
    if x1 <= x0 or y1 <= y0:
        return 0.0
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    return (x1 - x0) * (y1 - y0) * float(fade_alpha(np.array([cx]), np.array([cy]))[0])


def smoothstep(e0, e1, x):
    t = np.clip((x - e0) / (e1 - e0), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def fade_alpha(x, y):
    """How much of the roll shows through the background, per output pixel.
    Matched by eye to the original: strong fade at the top (far end), lighter
    ones at the bottom, the right edge and the lower left."""
    a = 0.12 + 0.88 * smoothstep(0, 270, y)
    a *= 1.0 - 0.35 * smoothstep(580, 760, y)
    a *= 1.0 - 0.45 * smoothstep(760, 940, x + 0.3 * (OUT_H - y))
    # Lower left: fade along the roll's left edge direction.
    a *= 0.25 + 0.75 * smoothstep(-40, 260, x + 0.55 * (OUT_H - y) - 0.2 * OUT_H)
    return a


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', type=int, default=None)
    ap.add_argument('--out', default=os.path.join(ROOT, 'static/img/front/gameroll.jpg'))
    ap.add_argument('--src', default=os.path.expanduser('~/ppsspp-screens/1080'))
    args = ap.parse_args()
    seed = args.seed if args.seed is not None else random.randrange(1 << 30)
    print('seed', seed)
    rng = random.Random(seed)

    with open(os.path.join(ROOT, 'data/gallery.json')) as f:
        names = [g['file'] for g in json.load(f)]

    shots = layout(rng)
    vis = [visibility(c + dx, r) for c, r, dx in shots]
    # Assign unique screenshots to the most visible cells; repeat only if
    # there are more visible cells than screenshots.
    order = sorted((i for i in range(len(shots)) if vis[i] > 0), key=lambda i: -vis[i])
    pool = names[:]
    rng.shuffle(pool)
    assign = {}
    for k, i in enumerate(order):
        assign[i] = pool[k % len(pool)]
    print(f'{len(order)} visible cells, {len(set(assign.values()))} distinct screenshots')

    # Plane canvas covering all columns and rows.
    c0, r0 = min(COLS) - 0.5, ROW_MIN - 1.0
    cw = int((max(COLS) + 1.5 - c0) * CELL_W)
    ch = int((ROW_MAX + 2.0 - r0) * CELL_H)
    canvas = Image.new('RGBA', (cw, ch), BG + (0,))

    # Soft drop shadow sprite, a bit larger than a shot.
    pad = 80
    sh = Image.new('L', (CELL_W + 2 * pad, CELL_H + 2 * pad), 0)
    sh.paste(150, (pad, pad, pad + CELL_W, pad + CELL_H))
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    shadow = Image.new('RGBA', sh.size, (0, 0, 0, 0))
    shadow.putalpha(sh)

    cache = {}
    for i, (c, r, dx) in enumerate(shots):
        if i not in assign:
            continue
        name = assign[i]
        if name not in cache:
            cache[name] = load_shot(name, args.src).convert('RGBA')
        px = round((c + dx - c0) * CELL_W)
        py = round((r - r0) * CELL_H)
        canvas.alpha_composite(shadow, (px - pad - 10, py - pad - 14))
        canvas.alpha_composite(cache[name], (px, py))

    # Warp: PIL wants the map from output (supersampled) pixel to input pixel.
    # output = S * H * plane_grid, plane_grid = T^-1 * canvas_px
    S = np.diag([SS, SS, 1.0])
    T = np.array([[CELL_W, 0, -c0 * CELL_W], [0, CELL_H, -r0 * CELL_H], [0, 0, 1.0]])
    M = np.linalg.inv(S @ H @ np.linalg.inv(T))   # output px -> canvas px
    M /= M[2, 2]
    # Premultiply so the bicubic filter doesn't bleed the transparent color.
    arr = np.asarray(canvas).astype(np.float32) / 255
    arr[..., :3] *= arr[..., 3:4]
    planes = [Image.fromarray(arr[..., k]) for k in range(4)]
    del arr, canvas
    big = (OUT_W * SS, OUT_H * SS)
    warped = [p.transform(big, Image.PERSPECTIVE, tuple(M.flatten()[:8]), Image.BICUBIC)
              for p in planes]
    small = np.stack([np.asarray(w.resize((OUT_W, OUT_H), Image.LANCZOS)) for w in warped], -1)
    small = np.clip(small, 0, 1)

    yy, xx = np.mgrid[0:OUT_H, 0:OUT_W] + 0.5
    fa = fade_alpha(xx, yy)[..., None]
    bg = np.array(BG, np.float32) / 255
    rgb_pm, a = small[..., :3], small[..., 3:4]
    img = bg * (1 - a) + rgb_pm                    # composite over background
    img = bg * (1 - fa) + img * fa                 # fade into background
    out = Image.fromarray(np.clip(img * 255 + 0.5, 0, 255).astype(np.uint8))
    out.save(args.out, quality=80, optimize=True, progressive=True)
    print('wrote', args.out, os.path.getsize(args.out), 'bytes')


if __name__ == '__main__':
    main()
