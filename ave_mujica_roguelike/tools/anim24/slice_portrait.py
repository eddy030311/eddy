"""Pack a GPT portrait set into one transparent atlas for the in-engine puppet (PT24).

  tools/anim24/src/<id>_base.png, <id>_blink.png, <id>_talk.png     as generated (green background)
  assets/pt24/<id>.webp     [ base | blink patch | talk patch ] side by side, transparent background
  assets/pt24/meta.json     per id: size, patch rectangles, eye / mouth / head anchors (atlas units)

The patches are the bounding boxes where the variant differs from the base (plus a small margin), so the engine draws
the base and pastes a patch over it to blink or talk. Everything is scaled to H px tall.
Usage: python tools/anim24/slice_portrait.py [id ...] [--h 768]
"""
import os, sys, json
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'src'); OUT = os.path.join(GAME, 'assets', 'pt24')


def key(img):
    a = np.asarray(img.convert('RGB')).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    al = np.clip((150 - (g - np.maximum(r, b))) / 100, 0, 1)
    a[..., 1] = np.minimum(g, np.maximum(r, b))
    return Image.fromarray(np.dstack([np.clip(a, 0, 255), al * 255]).astype(np.uint8), 'RGBA')


def diff_box(base, var, pad=6):
    if var.size != base.size:
        return None
    d = np.abs(np.asarray(var.convert('RGB')).astype(int) - np.asarray(base.convert('RGB')).astype(int)).sum(2) > 40
    if d.sum() < 20:
        return None
    ys, xs = np.nonzero(d)
    W, H = base.size
    return [max(0, xs.min() - pad), max(0, ys.min() - pad), min(W, xs.max() + 1 + pad), min(H, ys.max() + 1 + pad)]


def run(pid, H=768, meta=None):
    base0 = Image.open(os.path.join(SRC, pid + '_base.png'))
    W0, H0 = base0.size; k = H / H0; W = round(W0 * k)
    sc = lambda bx: [round(v * k) for v in bx]
    base = key(base0)
    alpha = np.asarray(base)[..., 3] > 40
    ys, xs = np.nonzero(alpha)
    tiles, m = [base.resize((W, H), Image.LANCZOS)], {'w': W, 'h': H, 'body': sc([xs.min(), ys.min(), xs.max() + 1, ys.max() + 1])}
    x = W
    for v in ('blink', 'talk'):
        p = os.path.join(SRC, f'{pid}_{v}.png')
        if not os.path.exists(p):
            continue
        box = diff_box(base0, Image.open(p))
        if not box:
            print(f'  {pid}_{v}: no difference found, skipped'); continue
        patch = key(Image.open(p)).crop(box)
        pw, ph = max(1, round(patch.width * k)), max(1, round(patch.height * k))
        tiles.append(patch.resize((pw, ph), Image.LANCZOS))
        m[v] = {'src': [x, 0, pw, ph], 'dst': sc(box)[:2]}
        x += pw
    if 'blink' in m:  # the head pivots around a point a little below the eyes
        bx, by = m['blink']['dst']; bw, bh = m['blink']['src'][2:]
        m['head'] = [bx + bw // 2, by + bh * 2]
        m['eyes'] = [bx, by, bw, bh]
    if 'talk' in m:
        m['mouth'] = m['talk']['dst'] + m['talk']['src'][2:]
    atlas = Image.new('RGBA', (x, H), (0, 0, 0, 0))
    ax = 0
    for t in tiles:
        atlas.alpha_composite(t, (ax, 0)); ax += t.width
    os.makedirs(OUT, exist_ok=True)
    atlas.save(os.path.join(OUT, pid + '.webp'), quality=90, method=6)
    meta[pid] = m
    print(f'{pid}: {x}x{H}', {kk: m[kk] for kk in m if kk in ('blink', 'talk')})


if __name__ == '__main__':
    a = sys.argv[1:]; H = int(a[a.index('--h') + 1]) if '--h' in a else 768
    ids = [s for s in a if not s.startswith('--') and not s.isdigit()] or sorted(
        {f[:-9] for f in os.listdir(SRC) if f.endswith('_base.png')})
    mp = os.path.join(OUT, 'meta.json')
    meta = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else {}
    for pid in ids:
        run(pid, H, meta)
    json.dump(meta, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
