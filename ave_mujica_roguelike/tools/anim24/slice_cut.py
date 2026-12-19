"""Cut a GPT keyframe sheet (equal panels in a grid, thin black gutters) into frames, and build a preview.

  tools/anim24/src/<name>.png        the sheet as generated (cols x rows panels, read left->right, top->bottom)
  assets/cut24/<name>.webp           frames stacked in one horizontal strip (what the game loads)
  tools/anim24/<name>_preview.gif    the shot played back with cross-faded in-betweens (for review, not committed)

Panels are found by equal division and then trimmed: the gutter is detected as the run of near-black rows / columns
at each panel edge that is darker than the panel interior, and every panel of a sheet is trimmed by the same amount so
the locked camera stays locked. Frames are aligned by phase correlation on their (static) background so a panel drawn
a few pixels off does not jitter.
Usage: python tools/anim24/slice_cut.py <name> <cols> <rows> [--h 360] [--fps 8] [--tween 2] [--lockx]
--lockx re-centres the subject horizontally on the last frame's position (for shots where she must not drift).
"""
import os, sys
import numpy as np
from PIL import Image

LOCKX = '--lockx' in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(HERE, 'src'); OUT = os.path.join(GAME, 'assets', 'cut24')


def gutter(a, axis):
    """how many px of near-black gutter sit at the start and end of a panel along axis (0 = rows, 1 = cols)"""
    lum = a.mean(axis=(1 - axis, 2)) if a.ndim == 3 else a.mean(axis=1 - axis)
    inner = np.median(lum[len(lum) // 4: 3 * len(lum) // 4])
    thr = min(12, inner * .5)
    s = 0
    while s < len(lum) // 10 and lum[s] <= thr: s += 1
    e = 0
    while e < len(lum) // 10 and lum[-1 - e] <= thr: e += 1
    return s, e


def shift(ref, img):
    """integer translation that best aligns img to ref (phase correlation on luminance)"""
    A = np.fft.fft2(ref - ref.mean()); B = np.fft.fft2(img - img.mean())
    R = A * np.conj(B); R /= np.abs(R) + 1e-9
    r = np.abs(np.fft.ifft2(R)); y, x = np.unravel_index(r.argmax(), r.shape)
    h, w = ref.shape
    return (y if y < h // 2 else y - h), (x if x < w // 2 else x - w)


def run(name, cols, rows, H=360, fps=8, tween=2):
    sheet = Image.open(os.path.join(SRC, name + '.png')).convert('RGB')
    W0, H0 = sheet.size; pw, ph = W0 / cols, H0 / rows
    panels = [np.asarray(sheet.crop((round(c * pw), round(r * ph), round((c + 1) * pw), round((r + 1) * ph)))).astype(float)
              for r in range(rows) for c in range(cols)]
    h = min(p.shape[0] for p in panels); w = min(p.shape[1] for p in panels)
    panels = [p[:h, :w] for p in panels]
    t = max(gutter(p, 0)[0] for p in panels); b = max(gutter(p, 0)[1] for p in panels)
    l = max(gutter(p, 1)[0] for p in panels); rr = max(gutter(p, 1)[1] for p in panels)
    m = 2  # a little extra so no gutter line survives resampling
    panels = [p[t + m:h - b - m, l + m:w - rr - m] for p in panels]
    # align every frame to the first on the lower third (the floor never moves in a locked shot)
    lum = [p.mean(2) for p in panels]; fl = slice(int(lum[0].shape[0] * .66), None)
    out = []; cx0 = None
    for p, L in zip(panels[::-1] if LOCKX else panels, lum[::-1] if LOCKX else lum):
        dy, dx = shift(lum[0][fl], L[fl]) if p is not panels[0] else (0, 0)
        dy, dx = int(np.clip(dy, -6, 6)), int(np.clip(dx, -6, 6))
        if LOCKX:  # the subject must stay put in a locked shot: re-centre it on its saturated (costume) pixels
            sat = p.max(2) - p.min(2); mask = sat > 60
            if mask.sum() > 200: dx = int(round(cx0 - np.nonzero(mask)[1].mean())) if cx0 is not None else 0
            if cx0 is None and mask.sum() > 200: cx0 = np.nonzero(mask)[1].mean()
        out.append(np.roll(p, (dy, dx), axis=(0, 1)))
    if LOCKX: out = out[::-1]
    fh, fw = out[0].shape[:2]; k = H / fh; FW = round(fw * k)
    frames = [Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).resize((FW, H), Image.LANCZOS) for f in out]
    os.makedirs(OUT, exist_ok=True)
    strip = Image.new('RGB', (FW * len(frames), H))
    for i, f in enumerate(frames): strip.paste(f, (i * FW, 0))
    strip.save(os.path.join(OUT, name + '.webp'), quality=88, method=6)
    seq = []
    for i, f in enumerate(frames):
        seq.append(f)
        if i + 1 < len(frames):
            for j in range(1, tween + 1): seq.append(Image.blend(f, frames[i + 1], j / (tween + 1)))
    seq += [frames[-1]] * fps
    seq[0].save(os.path.join(HERE, name + '_preview.gif'), save_all=True, append_images=seq[1:],
                duration=round(1000 / (fps * (tween + 1) / 2)), loop=0)
    print(f'{name}: {len(frames)} frames {FW}x{H}, trimmed t{t} b{b} l{l} r{rr} -> assets/cut24/{name}.webp')


if __name__ == '__main__':
    a = sys.argv[1:]; opt = {k: float(a[a.index('--' + k) + 1]) for k in ('h', 'fps', 'tween') if '--' + k in a}
    run(a[0], int(a[1]), int(a[2]), int(opt.get('h', 360)), int(opt.get('fps', 8)), int(opt.get('tween', 2)))
