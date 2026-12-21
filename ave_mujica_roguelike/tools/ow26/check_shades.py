"""P-001 图集验收。用 python -I tools/ow26/check_shades.py 运行。"""
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2] / "assets" / "ow26"
MOVES = {"idle": [0, 1], "patrol": [2, 5], "alert": [6, 7], "approach": [8, 11]}
STATES = {"back": [0, 0], "profile": [1, 1], "cracked_front": [2, 2]}


def check(key, filename):
    doll = key == "doll"
    w, h, cols, rows = (32, 48, 3, 1) if doll else (40, 64, 12, 3)
    actions = STATES if doll else MOVES
    data = json.loads((ROOT / "shade_frames.json").read_text(encoding="utf-8"))
    spec = data["sheets"][key]
    expected = dict(file=filename, frame_width=w, frame_height=h, columns=cols,
                    rows=rows, actions=actions, row_order=["states"] if doll
                    else ["down", "right", "up"])
    if not doll:
        expected["left"] = {"row": 1, "mirror_x": True}
    if data["index_base"] != 0 or data["ranges"] != "inclusive":
        raise ValueError("invalid index convention")
    for field, value in expected.items():
        if spec[field] != value:
            raise ValueError(f"metadata: {field}")
    with Image.open(ROOT / filename) as im:
        if (im.format, im.mode, im.size) != ("PNG", "RGBA", (w*cols, h*rows)):
            raise ValueError("expected RGBA PNG with exact grid size")
        im.load()
    bottoms = []
    for row in range(rows):
        previous = None
        for col in range(cols):
            tile = im.crop((col*w, row*h, (col+1)*w, (row+1)*h))
            tag = f"row={row} col={col}"
            alpha = tile.getchannel("A")
            hist = alpha.histogram()
            if sum(hist[1:32]) > w*h*.02 or sum(hist[200:]) < w*h*.08:
                raise ValueError(tag + " alpha coverage")
            left, top, right, bottom = alpha.getbbox()
            if min(left, top, w-right) < 1 or abs(left+right-w) > 8:
                raise ValueError(tag + " margin or centering")
            foot = alpha.point(lambda a: 255 if a >= 200 else 0).getbbox()[3]-1
            if not h-3 <= foot < h or bottom-1 != foot or foot != spec["baseline_y"]:
                raise ValueError(tag + " baseline")
            bottoms.append(foot)
            # 用硬边、有限色板和暗紫色占比检测模糊、杂色或偏色。
            rgba = getattr(tile, 'get_flattened_data', tile.getdata)()
            pixels = [(r,g,b) for r,g,b,a in rgba if a]
            if any((g > 140 and g > max(r,b)*1.4) or
                   (min(r,b) > 155 and g < min(r,b)*.4) for r,g,b in pixels):
                raise ValueError(tag + " chroma key residue")
            if len(set(pixels)) > 48 or sum(hist[32:200]) > w*h*.02:
                raise ValueError(tag + " palette or soft edges")
            if sum(g < r <= b and b < 120 for r,g,b in pixels) < len(pixels)*.25:
                raise ValueError(tag + " dark violet palette")
            # 透明区的隐藏 RGB 不算可见差异。
            visible = Image.alpha_composite(Image.new("RGBA", (w,h)), tile).tobytes()
            if visible == previous and (doll or any(lo < col <= hi for lo,hi in actions.values())):
                raise ValueError(tag + " duplicate frame")
            previous = visible
    if max(bottoms)-min(bottoms) > 1:
        raise ValueError("inconsistent baseline")
    return f"{cols*w}x{rows*h} RGBA, {cols*rows} frames, y={bottoms[0]}"


if __name__ == "__main__":
    failed = False
    for key in ("usher", "wax", "wing", "tide", "doll"):
        filename = f"shade_{key}.png"
        try:
            print(filename, "PASS", check(key, filename))
        except (OSError, ValueError, TypeError, KeyError) as exc:
            print(filename, "FAIL", exc)
            failed = True
    raise SystemExit(int(failed))

