"""Slice the two generated sprite sheets of a character into the game atlas assets/<id>.png.

  tools/art24/sprites_src/<id>_A.png   6x4 cells: idle / run / dash / hurt
  tools/art24/sprites_src/<id>_B.png   6x4 cells: melee / ranged / skill / death
  assets/<id>.png                      8 rows (ANIMS order) x up to 6 cells of 108x72, transparent

Background (magenta, or green) is keyed out. Every frame is cropped to its opaque pixels, scaled by ONE factor per
character (from the idle frames, so the idle body is TARGET_H px tall) and placed with its feet on BASE_Y and its legs
centred on CX - the same metrics the 2.3 sprites use, so no code has to change.
Usage: python tools/art24/slice_sprite.py <id> [--preview] [--keep-old]
"""
import os, sys, json
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
from sprite24 import COUNTS

FW, FH, TARGET_H, BASE_Y, CX = 108, 72, 63, 69, 53
ANIMS = ['idle', 'run', 'dash', 'hurt', 'melee', 'ranged', 'skill', 'death']


def key(img):
    a = np.asarray(img.convert('RGB')).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mag = np.minimum(r, b) - g            # high on magenta
    grn = g - np.maximum(r, b)            # high on green
    bgs = np.maximum(mag, grn)
    al = np.clip((140 - bgs) / 90, 0, 1)
    # despill whichever key colour this sheet uses
    if (mag > 150).mean() > (grn > 150).mean():
        a[..., 0] = np.minimum(r, np.maximum(g, b * .9) + 30); a[..., 2] = np.minimum(b, np.maximum(g, r * .9) + 30)
    else:
        a[..., 1] = np.minimum(g, np.maximum(r, b))
    return np.dstack([np.clip(a, 0, 255), al * 255]).astype(np.uint8)


def cells(path, cols=6, rows=4):
    A = key(Image.open(path)); H, W = A.shape[:2]; cw, ch = W / cols, H / rows
    return [[A[round(r * ch):round((r + 1) * ch), round(c * cw):round((c + 1) * cw)] for c in range(cols)] for r in range(rows)]


def crop(c):
    m = c[..., 3] > 100
    if m.sum() < 30: return None
    rows = np.nonzero(m.sum(1) >= 2)[0]; cols = np.nonzero(m.sum(0) >= 2)[0]
    return c[rows.min():rows.max() + 1, cols.min():cols.max() + 1]


def legs_x(c):
    m = c[..., 3] > 100; h = m.shape[0]; low = m[int(h * .7):]
    xs = np.nonzero(low)[1]
    return xs.mean() if len(xs) else m.shape[1] / 2


def run(cid, preview=False):
    src = os.path.join(HERE, 'sprites_src')
    grid = cells(os.path.join(src, cid + '_A.png')) + cells(os.path.join(src, cid + '_B.png'))
    n = COUNTS[cid]
    frames = {a: [crop(grid[i][k]) for k in range(n[a])] for i, a in enumerate(ANIMS)}
    idle_h = np.median([f.shape[0] for f in frames['idle'] if f is not None])
    k = TARGET_H / idle_h
    atlas = Image.new('RGBA', (FW * 6, FH * 8), (0, 0, 0, 0)); miss = []
    for r, a in enumerate(ANIMS):
        for i, f in enumerate(frames[a]):
            if f is None: miss.append(f'{a}{i}'); continue
            im = Image.fromarray(f)
            w, h = max(1, round(im.width * k)), max(1, round(im.height * k))
            im = im.resize((w, h), Image.LANCZOS)
            px = np.asarray(im).copy(); px[..., 3] = np.where(px[..., 3] > 110, 255, 0)  # hard pixel edges
            im = Image.fromarray(px)
            x = round(CX - legs_x(f) * k); y = BASE_Y - h
            tile = Image.new('RGBA', (FW, FH), (0, 0, 0, 0))
            tile.paste(im, (x, y), im)
            atlas.alpha_composite(tile, (i * FW, r * FH))
    out = os.path.join(GAME, 'assets', cid + '.png')
    atlas.save(out, optimize=True)
    print(f'{cid}: scale {k:.3f}, missing {miss or 0} -> assets/{cid}.png')
    if preview:
        bg = Image.new('RGBA', atlas.size, (30, 20, 26, 255)); bg.alpha_composite(atlas)
        bg.resize((atlas.width * 2, atlas.height * 2), Image.NEAREST).save(os.path.join(HERE, cid + '_sprite_preview.png'))


if __name__ == '__main__':
    for c in [a for a in sys.argv[1:] if not a.startswith('--')]:
        run(c, '--preview' in sys.argv)
