"""P-032. Run with Python 3.10+, NumPy and Pillow. No asset writes."""
import argparse
import colorsys
import sys
from math import ceil
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from qa import ACTIONS, ASSETS, HEIGHT, NAMES, WIDTH, blocks, crop, pixels


def sheet(path):
    with Image.open(path) as im:
        if (im.format, im.mode, im.size) != ("PNG", "RGBA", (6 * WIDTH, 8 * HEIGHT)):
            raise ValueError(f"{path} must be a 648x576 RGBA PNG")
        return im.copy()


def iou(a, b):
    return np.count_nonzero(a & b) / max(1, np.count_nonzero(a | b))


def samples(name, tile):
    """Classify the two images independently. Positions are relative to each pose."""
    y, x = np.where(tile[:, :, 3] == 255)
    rgb = tile[y, x, :3].astype(float)
    r, g, b = rgb.T
    pos = (y - y.min()) / (y.max() - y.min() + 1)
    luma = rgb @ [.2126, .7152, .0722]
    # The warm light of blond hair has more yellow than the peach skin.
    skin = (r > 150) & (r > g + 5) & (g >= b - 3) & (g - b < .85 * (r - g))
    if name == "doloris":
        hair = (luma >= 148) & (r > b + 9) & (g > b) & ~skin
    elif name == "mortis":
        hair = (luma >= 125) & (np.ptp(rgb, axis=1) < 46) & ~skin
    elif name == "timoris":
        hair = (luma >= 35) & (luma <= 115) & (np.ptp(rgb, axis=1) < 45)
    else:  # lavender and light blue, including the shadows
        hair = (luma >= 90) & (b > g + 5) & ~skin
    hair &= pos < .46
    # Exclude bright instruments, skin, boots and highlights from dark fabric.
    cloth = (pos >= .46) & (pos < .87) & (luma >= 12) & (luma <= 100)
    cloth &= np.ptp(rgb, axis=1) < (92 if name == "mortis" else 64)
    return [rgb[mask] for mask in (hair, skin, cloth)]


def color(rgb):
    # Chroma-weighted circular mean: gray pixels have no defined hue.
    angles = np.array([colorsys.rgb_to_hsv(*p)[0] for p in rgb]) * (2 * np.pi)
    vector = np.sum(np.ptp(rgb, axis=1) * np.exp(1j * angles))
    if abs(vector) < 1e-8:
        raise ValueError("no measurable hue")
    return np.angle(vector, deg=True) % 360, rgb.mean(axis=0) @ [.2126, .7152, .0722] / 2.55


def check(name, orig, new, verbose=False):
    errors, bad_iou, rows, stats = [], [], [], []
    blanks = 0
    for row, action in enumerate(ACTIONS):
        groups = [[], []]
        frames = []
        for col in range(6):
            label = f"{action}.{col + 1}"
            a, b = (crop(s, row, col) for s in (orig, new))
            if not a.getbbox():
                blanks += 1
                if b.getbbox():
                    errors.append(label + " expected blank")
                continue
            old, cur = np.asarray(a), np.asarray(b)
            m, n = old[:, :, 3] > 20, cur[:, :, 3] > 20
            ys = np.where(m)[0]
            # Pin both masks to the reference, never translate/align a new head.
            end = ys.min() + ceil(.4 * (ys.max() - ys.min() + 1))
            whole, head = iou(m, n), iou(m[:end], n[:end])
            if whole < .93 or head < .92:
                bad_iou.append(label)
            before, after = pixels(a), pixels(b)
            if not after:
                errors.append(label + " missing")
                continue
            kept = len(set(after.values())) / len(set(before.values()))
            block = blocks(after)
            if kept < .8 or block >= .05:
                errors.append(label + " detail")
            if a.getbbox()[1::2] != b.getbbox()[1::2]:
                errors.append(label + " vertical bounds")
            if np.any((old != cur)[:end].any(axis=2) & (m | n)[:end]):
                errors.append(label + " changed upper 40%")
            changed = np.count_nonzero((old != cur).any(axis=2) & m & n)
            if changed:
                errors.append(f"{label} recolored {changed} shared pixels")
            for group, tile in zip(groups, (old, cur)):
                group.append(samples(name, tile))
            frames.append((whole, head, kept, block, (n & ~m).sum(), (m & ~n).sum(), changed))
            if verbose:
                print(f"{label:10} IoU {whole:.5f} {head:.5f} RGB {kept:.2%} blocks {block:.3%}")
        if not frames:
            errors.append(action + " empty")
            continue
        stats.extend(frames)
        parts = []
        for i, region in enumerate(("hair", "skin", "cloth")):
            pair = [np.concatenate([f[i] for f in group]) for group in groups]
            if any(len(data) == 0 for data in pair):
                errors.append(action + " missing " + region)
                parts.append("no samples")
                continue
            (h0, y0), (h1, y1) = map(color, pair)
            dh, dy = abs((h1 - h0 + 180) % 360 - 180), abs(y1 - y0)
            if dh > 8 or dy > 6:
                errors.append(action + " " + region + " color")
            parts.append(f"{h0:.2f}/{y0:.2f} → {h1:.2f}/{y1:.2f} ({dh:.2f}/{dy:.2f})")
        rows.append(f"| {action} | {len(frames)} | " + " | ".join(parts) + " |")
    print(f"\n### {name.title()}\n")
    print("| 动作 | 帧 | 头发 | 皮肤 | 服装主色 |\n|---|---:|---|---|---|")
    print("\n".join(rows))
    if stats:
        whole, head, kept, block, added, removed, changed = np.array(stats).T
        print(f"\n{len(stats)} 帧，{blanks} 空格。最低 IoU 为全帧 {whole.min():.5f}、"
              f"头部 {head.min():.5f}。最低色数保留率 {kept.min():.2%}，"
              f"同色块峰值 {block.max():.3%}。新增 {added.sum():.0f}、"
              f"移除 {removed.sum():.0f}、共同区域改色 {changed.sum():.0f} 像素。")
    print("\nIoU 未通过帧（%d）  %s" % (len(bad_iou), "、".join(bad_iou) or "无"))
    if errors:
        print("\nFAIL", ", ".join(errors))
    return not errors and not bad_iou


def preview(pairs, path):
    """QA contact sheet only. Paste the entire 108x72 cell at exactly 2x."""
    def font(file, size):
        try:
            return ImageFont.truetype(file, size)
        except OSError:
            return ImageFont.load_default()

    title = font("georgia.ttf", 24)
    small = font("segoeuib.ttf", 15)
    out = Image.new("RGB", (1232, 1056), "#211e2a")
    draw = ImageDraw.Draw(out)
    draw.text((27, 35), "P-032", font=small, fill="#e2c09a", anchor="lm")
    for i, name in enumerate(NAMES):
        draw.text((254 + 216*i, 34), name.title(), font=title, fill="#f7ebdd", anchor="mm")
    for j, (row, col) in enumerate(((0, 0), (1, 2), (4, 2))):
        y = 72 + j * 328
        draw.text((27, y + 144), f"{ACTIONS[row].upper()}  {col+1:02}", font=small,
                  fill="#e2c09a", anchor="lm")
        for v, label in enumerate(("ORIGINAL", "P-032")):
            top = y + 144*v
            draw.text((27, top + 72), label, font=small, fill="#e2dfeb", anchor="lm")
            for i, pair in enumerate(pairs):
                left = 146 + 216*i
                draw.rectangle((left, top, left+215, top+143), ("#585566", "#524f60")[i % 2])
                tile = crop(pair[v], row, col).resize((216, 144), Image.Resampling.NEAREST)
                out.paste(tile, (left, top), tile)
        draw.line((146, y + 143, 1225, y + 143), fill="#726c7e")
    out.save(path)


def main():
    # On Windows a redirected report can otherwise use a legacy code page.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assets", type=Path, default=ASSETS, help="candidate *_hq.png folder")
    parser.add_argument("--preview", type=Path, help="optional 2x PNG contact sheet")
    parser.add_argument("--verbose", action="store_true", help="show per-frame metrics")
    args = parser.parse_args()
    pairs = [(sheet(ASSETS / f"{n}.png"), sheet(args.assets / f"{n}_hq.png")) for n in NAMES]
    passed = sum(check(n, *pair, args.verbose) for n, pair in zip(NAMES, pairs))
    print(f"\nP-032  {passed}/{len(NAMES)}  " + ("PASS" if passed == len(NAMES) else "FAIL"))
    if args.preview:
        preview(pairs, args.preview)
    return int(passed != len(NAMES))


if __name__ == "__main__":
    raise SystemExit(main())
