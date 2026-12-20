"""从 P-002 原画裁出八张手札，并按游戏原始尺寸排版后放大。"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SRC = Path(__file__).resolve().parent
ROOT = SRC.parents[2]
OUT = ROOT / "assets" / "ow26"
# 裁掉分隔线。人偶下方避开跨格的钟饰，左右同步收窄。
TILES = [
    ("program", "空白节目单", (4, 3, 586, 330)),
    ("poster", "褪色海报", (595, 3, 1177, 330)),
    ("testimony", "石圈证词", (4, 335, 586, 662)),
    ("doll", "裂面人偶", (613, 335, 1141, 632)),
    ("letters", "四封退信", (4, 667, 586, 994)),
    ("clock", "落地停钟", (595, 667, 1177, 994)),
    ("chair", "终幕空椅", (4, 1000, 586, 1327)),
    ("lantern", "营地重亮的灯笼", (595, 1000, 1177, 1327)),
]
NEAREST = Image.Resampling.NEAREST


def build():
    atlas = Image.open(SRC / "P-002.png").convert("RGB")
    if atlas.size != (1182, 1330):
        raise ValueError("原画尺寸不符，请复核裁切位置")
    sheet = Image.new("RGB", (1360, 548), "#110d1b")
    draw = ImageDraw.Draw(sheet)
    font = os.environ.get("NOTE_FONT", "msyhbd.ttc")
    label = ImageFont.truetype(font, 15)
    title = ImageFont.truetype(font, 23)
    for file, w, h, x in [("uika.png", 108, 72, 16), ("ow26/shade_usher.png", 40, 64, 130)]:
        with Image.open(ROOT / "assets" / file) as sprite:
            frame = sprite.crop((0, 0, w, h)).convert("RGBA")
            sheet.paste(frame, (x, 82 - h), frame)
    draw.text((200, 17), "深夜回廊  /  手札插画", "#f0dcea", title)
    draw.text((201, 53), "比例参照    Uika  108×72    ·    引座影  40×64", "#baa4cf", label)
    draw.text((1344, 47), "P-002     /     320 × 180", "#dcc197", label, anchor="rm")
    draw.line((16, 89, 1343, 89), "#503950")
    for i, (name, caption, box) in enumerate(TILES):
        tile = atlas.crop(box).resize((320, 180), NEAREST)
        tile = tile.quantize(128, dither=Image.Dither.NONE).convert("RGB")
        tile.save(OUT / f"note_{name}.png", optimize=True)
        tile.save(OUT / f"note_{name}.webp", quality=80, method=6)
        x, y = 16 + 336 * (i % 4), 128 + 224 * (i // 4)
        draw.text((x, y - 26), f"{i+1:02}", "#d7ae83", label)
        draw.text((x + 32, y - 27), caption, "#e5d9f4", label)
        sheet.paste(tile, (x, y))
    sheet.resize((2720, 1096), NEAREST).save(ROOT / "docs/2.6/art/P-002_sheet.png", optimize=True)


if __name__ == "__main__":
    build()
