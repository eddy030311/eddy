"""Cut a GPT-generated icon sheet (pure green background, a grid of cells) into a game atlas.

  tools/art24/src/<name>.png   the sheet as generated
  assets/<name>.png            one row of equal square cells, transparent background, each icon centred and scaled alike

The green is keyed out (edge pixels are cleaned of the green spill), each cell's icon is cropped to the bounding box of
its opaque pixels (stray specks ignored), and all icons of a sheet are scaled by the same factor so the biggest
fits CELL px with a small margin. A single replacement cell can be supplied as src/<name>_<n>.png (1-based).
Usage: python tools/art24/slice_grid.py [name ...] [--preview]
"""
import os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'src'); OUT = os.path.join(GAME, 'assets')
# name: (cols, rows, output cell size in px)
SHEETS = {'pact24': (4, 2, 96), 'seal24': (2, 1, 96), 'bond24': (5, 2, 96)}


def key(img):
    a = np.asarray(img.convert('RGB')).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = g - np.maximum(r, b)                     # ~255 on the background, low on the art
    al = np.clip((150 - m) / 100, 0, 1)
    rgb = a.copy()
    spill = np.clip(g - np.maximum(r, b), 0, None) * (1 - al)
    rgb[..., 1] -= spill                         # pull the green out of half-keyed edges
    out = np.dstack([np.clip(rgb, 0, 255), al * 255]).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def crop_icon(cell):
    """bounding box of the opaque pixels, ignoring stray specks: a row / column counts only if enough of it is opaque"""
    a = np.asarray(cell)[..., 3] > 40
    if a.sum() < 30:
        return None
    rmin = max(2, a.shape[1] * .01)
    rows = np.nonzero(a.sum(1) >= rmin)[0]; cols = np.nonzero(a.sum(0) >= max(2, a.shape[0] * .01))[0]
    if not len(rows) or not len(cols):
        return None
    return cell.crop((cols.min(), rows.min(), cols.max() + 1, rows.max() + 1))


def run(name, preview=False):
    cols, rows, C = SHEETS[name]
    sheet = key(Image.open(os.path.join(SRC, name + '.png')))
    W, H = sheet.size
    cw, ch = W / cols, H / rows
    icons = []
    for i in range(cols * rows):
        alt = os.path.join(SRC, f'{name}_{i + 1}.png')
        if os.path.exists(alt):
            cell = key(Image.open(alt))
        else:
            c, r = i % cols, i // cols
            cell = sheet.crop((round(c * cw), round(r * ch), round((c + 1) * cw), round((r + 1) * ch)))
        icons.append(crop_icon(cell))
    big = max(max(ic.size) for ic in icons if ic)
    k = (C * .88) / big
    atlas = Image.new('RGBA', (C * len(icons), C), (0, 0, 0, 0))
    for i, ic in enumerate(icons):
        if not ic:
            print(f'  {name}: cell {i + 1} is empty'); continue
        ic = ic.resize((max(1, round(ic.width * k)), max(1, round(ic.height * k))), Image.LANCZOS)
        atlas.alpha_composite(ic, (i * C + (C - ic.width) // 2, (C - ic.height) // 2))
    atlas.save(os.path.join(OUT, name + '.png'), optimize=True)
    print(f'{name}: {len(icons)} cells -> assets/{name}.png ({atlas.width}x{atlas.height})')
    if preview:
        bg = Image.new('RGBA', atlas.size, (28, 16, 22, 255)); bg.alpha_composite(atlas)
        bg.resize((atlas.width * 2, atlas.height * 2), Image.NEAREST).save(os.path.join(HERE, name + '_preview.png'))


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    for n in (args or [n for n in SHEETS if os.path.exists(os.path.join(SRC, n + '.png'))]):
        run(n, '--preview' in sys.argv)
