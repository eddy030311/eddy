"""Cut the generated Mask King (new Mujica) sprite sheets into game atlases.

  tools/mk/src/*.png   the sheets as generated (magenta background, a rough grid of cells)
  assets/mk/*.png      one atlas per sheet: equal cells, transparent background, every frame anchored on the same point
  assets/mk/meta.json  per atlas: cell size, anchor (x, baseline y) inside the cell, columns, rows, frames per row

Each figure is found as the non-magenta pixels around the centre of its cell (pieces that stray into a neighbour's cell,
like a scepter tip, still go with the cell their main body is in). Frames are scaled so the character has the same size
in every sheet of a phase, and anchored on the bottom of the robe (x = the middle of its lowest band), so it does not
jitter when an arm or a weapon swings out.
Usage: python3 tools/mk/slice_mk.py [--preview out.png]
"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'src'); OUT = os.path.join(GAME, 'assets', 'mk'); os.makedirs(OUT, exist_ok=True)

# name: (cols, rows, frames per row, target height of the reference figure in atlas px (= 2x game px), anchor mode)
# the reference figure is the first frame of the sheet; the atlas is drawn at half size in the game
SHEETS = {
  'p1_idle': (4, 4, [4, 4, 4, 4], 224, 'foot'), 'p1_atk': (4, 4, [4, 4, 4, 4], 224, 'foot'), 'p1_skill': (4, 3, [4, 4, 4], 224, 'foot'),
  't1': (4, 2, [4, 4], 224, 'foot'),
  'p2_idle': (4, 4, [4, 4, 4, 4], 236, 'foot'), 'p2_atk': (4, 4, [4, 4, 4, 4], 236, 'foot'), 'p2_skill': (4, 5, [4, 4, 4, 4, 4], 236, 'foot'),
  't2': (4, 2, [4, 4], 236, 'foot'),
  'p3_idle': (4, 4, [4, 4, 4, 4], 272, 'foot'), 'p3_atk': (4, 3, [4, 4, 4], 272, 'foot'), 'p3_skill': (4, 4, [4, 4, 4, 4], 272, 'foot'),
  'death': (4, 2, [4, 4], 272, 'foot'),
  'hand': (4, 4, [4, 4, 4, 4], 150, 'mass'), 'props': (4, 3, [4, 4, 4], 64, 'center'),
}
# t1 / t2 / death: the reference is the first frame, which is still the previous phase; scale it like that phase
REFH = {'t1': 224, 't2': 236, 'death': 272}

def key(a):
    """alpha from how magenta a pixel is; colours of half-magenta edge pixels are cleaned of the magenta"""
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = np.minimum(r, b) - g - np.abs(r - b) * .5          # ~250 on the background, < 60 on the character (crimson, bone, gold)
    al = np.clip((170 - m) / 110, 0, 1)
    bg = np.array([251, 2, 252], float)
    rgb = a[..., :3].astype(float); k = np.maximum(al, 1e-3)[..., None]
    rgb = np.clip((rgb - (1 - al[..., None]) * bg) / k, 0, 255)
    return np.dstack([rgb, al * 255]).astype(np.uint8)

def cut(name):
    cols, rows, per, H, mode = SHEETS[name]
    im = np.asarray(Image.open(os.path.join(SRC, name + '.png')).convert('RGB')).astype(int)
    h, w = im.shape[:2]; rgba = key(im); solid = rgba[..., 3] > 110
    lab, n = ndimage.label(ndimage.binary_closing(solid, iterations=2))
    cw, ch = w / cols, h / rows
    sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1)); cents = ndimage.center_of_mass(np.ones_like(lab), lab, range(1, n + 1))
    owner = {}
    for i, (s, (cy, cx)) in enumerate(zip(sizes, cents), 1):
        if s < 25: continue                                  # specks
        c, r = min(cols - 1, int(cx // cw)), min(rows - 1, int(cy // ch)); owner[i] = (r, c)
    frames = {}
    for r in range(rows):
        for c in range(per[r]):
            ids = [i for i, rc in owner.items() if rc == (r, c)]
            if not ids: continue
            m = np.isin(lab, ids)
            ys, xs = np.nonzero(m); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
            a = rgba[y0:y1, x0:x1].copy(); a[..., 3] = np.where(m[y0:y1, x0:x1], a[..., 3], 0)
            frames[(r, c)] = a
    return frames

def anchor(a, mode):
    al = a[..., 3] > 110; ys, xs = np.nonzero(al); hgt = a.shape[0]
    if mode == 'center': return a.shape[1] / 2, a.shape[0] / 2
    if mode == 'mass': return xs.mean(), ys.mean()
    base = ys.max()
    band = al[max(0, base - int(hgt * .18)):base + 1]          # the lowest 18% of the figure: the hem of the robe / curtain
    bx = np.nonzero(band.any(0))[0]
    return (bx.min() + bx.max()) / 2, base + 1

def build(name):
    cols, rows, per, H, mode = SHEETS[name]; fr = cut(name)
    ref = fr[(0, 0)]; refh = (ref[..., 3] > 110).any(1).sum()
    k = (REFH.get(name, H)) / refh
    sc = {}
    for rc, a in fr.items():
        im = Image.fromarray(a, 'RGBA'); w2, h2 = max(1, round(a.shape[1] * k)), max(1, round(a.shape[0] * k))
        # premultiplied resize so the edges stay clean
        p = np.asarray(im).astype(float); p[..., :3] *= p[..., 3:4] / 255
        pr = np.stack([np.asarray(Image.fromarray(p[..., i].astype(np.float32), 'F').resize((w2, h2), Image.LANCZOS)) for i in range(4)], -1)
        al = np.clip(pr[..., 3], 0, 255); rgb = np.where(al[..., None] > 1, pr[..., :3] * 255 / np.maximum(al[..., None], 1), 0)
        al = np.where(al < 28, 0, al)
        sc[rc] = np.dstack([np.clip(rgb, 0, 255), al]).astype(np.uint8)
    # common cell: big enough for every frame around its anchor
    L = R = T = B = 0; anc = {}
    for rc, a in sc.items():
        ax, ay = anchor(a, mode); anc[rc] = (ax, ay)
        L = max(L, ax); R = max(R, a.shape[1] - ax); T = max(T, ay); B = max(B, a.shape[0] - ay)
    CW, CH = int(np.ceil(L + R)) + 4, int(np.ceil(T + B)) + 4; AX, AY = int(np.ceil(L)) + 2, int(np.ceil(T)) + 2
    atlas = Image.new('RGBA', (CW * cols, CH * rows), (0, 0, 0, 0))
    for (r, c), a in sc.items():
        ax, ay = anc[(r, c)]; atlas.alpha_composite(Image.fromarray(a, 'RGBA'), (c * CW + int(round(AX - ax)), r * CH + int(round(AY - ay))))
    # 256 colours per atlas: a quarter of the size, no visible difference on this kind of pixel art
    atlas.quantize(256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(os.path.join(OUT, name + '.png'), optimize=True)
    return {'w': CW, 'h': CH, 'ax': AX, 'ay': AY, 'cols': cols, 'rows': rows, 'n': [sum(1 for c in range(per[r]) if (r, c) in sc) for r in range(rows)]}

meta = {}
for nm in SHEETS:
    meta[nm] = build(nm); print(nm, meta[nm])
json.dump(meta, open(os.path.join(OUT, 'meta.json'), 'w'), separators=(',', ':'))
if '--preview' in sys.argv:
    out = sys.argv[sys.argv.index('--preview') + 1]; ims = [Image.open(os.path.join(OUT, n + '.png')) for n in SHEETS]
    W = max(i.width for i in ims); Ht = sum(i.height + 8 for i in ims); pv = Image.new('RGBA', (W, Ht), (40, 36, 44, 255)); y = 0
    for i in ims: pv.alpha_composite(i, (0, y)); y += i.height + 8
    pv.save(out); print('preview', out, pv.size)
