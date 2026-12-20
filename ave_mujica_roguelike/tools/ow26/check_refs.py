"""P-003 本机原图和文档压缩图验收。"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
NAMES = ("landmark_candles", "landmark_birdcage", "landmark_buoys",
         "landmark_thorns", "landmark_mask", "house_a", "house_b", "house_c")


def main():
    errors = []
    total = 0
    for folder, ext in (("tools/ow26/src/ref", "png"), ("docs/2.6/art/ref", "webp")):
        count = 0
        for name in NAMES:
            path = ROOT / folder / f"{name}.{ext}"
            try:
                if ext == "webp":
                    total += path.stat().st_size
                with Image.open(path) as im:
                    im.load()
                    if im.format != ext.upper() or im.size != (512, 512) or im.n_frames != 1:
                        raise ValueError(f"{im.format}, {im.size}, frames={im.n_frames}")
                    if im.convert("RGBA").getchannel("A").getextrema() != (255, 255):
                        raise ValueError("unexpected transparency")
                count += 1
            except (OSError, ValueError, SyntaxError) as exc:
                errors.append(f"{path.relative_to(ROOT)}: {exc}")
        print(f"{ext.upper()} {count}/8 (512x512, single frame, opaque)")
    print(f"WebP {total} / 1000000 bytes")
    if total > 1_000_000:
        errors.append("WebP size exceeds 1 MB")
    for error in errors:
        print("FAIL", error)
    print("FAIL" if errors else "PASS")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
