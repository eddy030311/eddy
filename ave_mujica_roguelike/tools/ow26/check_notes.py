"""独立检查 P-002 的运行时资源。"""
from pathlib import Path
from PIL import Image

ASSETS = Path(__file__).resolve().parents[2] / "assets" / "ow26"
NAMES = "program poster testimony doll letters clock chair lantern".split()
LIMIT = 1_200_000


def main():
    total = passed = 0
    for name in NAMES:
        for ext in ("png", "webp"):
            path = ASSETS / f"note_{name}.{ext}"
            try:
                size = path.stat().st_size
                total += size
                with Image.open(path) as im:
                    im.load()
                    if im.format != ext.upper() or im.size != (320, 180) or im.n_frames != 1:
                        raise ValueError(f"{im.format} {im.size} frames={im.n_frames}")
                    if ext == "png" and im.mode not in ("RGB", "RGBA"):
                        raise ValueError(f"mode={im.mode}")
                    if im.convert("RGBA").getchannel("A").getextrema() != (255, 255):
                        raise ValueError("transparent pixels")
            except (OSError, ValueError, SyntaxError) as exc:
                print(f"FAIL {path.name} {exc}")
                continue
            passed += 1
            print(f"PASS {path.name} 320x180 opaque {size} B")
    print(f"{'PASS' if total <= LIMIT else 'FAIL'} total {total} / {LIMIT} B")
    print(f"{'PASS' if passed == 16 else 'FAIL'} files {passed}/16")
    return int(passed != 16 or total > LIMIT)


if __name__ == "__main__":
    raise SystemExit(main())
