"""按下列顺序传入八张生图原稿，或不带参数从本机 PNG 重建 WebP 和对照图。"""
import os
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

SRC = Path(__file__).resolve().parent
ROOT = SRC.parents[2]
ART = ROOT / "docs/2.6/art"
ITEMS = [
    ("landmark_candles", "融化烛阵"),
    ("landmark_birdcage", "破损鸟笼"),
    ("landmark_buoys", "红白浮标"),
    ("landmark_thorns", "荆棘花环与玻璃温室"),
    ("landmark_mask", "裂纹巨型瓷面具"),
    ("house_a", "剧团旧宅"),
    ("house_b", "钟表匠之家"),
    ("house_c", "废弃花店"),
]


def build(inputs):
    if inputs and len(inputs) != len(ITEMS):
        raise SystemExit("请按 ITEMS 顺序传入八张原稿，或不带参数重建。")
    for folder in (SRC / "ref", ART / "ref"):
        folder.mkdir(parents=True, exist_ok=True)
    sheet = Image.new("RGB", (1360, 672), "#100c18")
    draw = ImageDraw.Draw(sheet)
    font = os.environ.get("REF_FONT", "msyhbd.ttc")

    def label(x, y, s, size=17, color="#efd7cb"):
        draw.text((x, y), s, font=ImageFont.truetype(font, size), fill=color, anchor="mm")

    label(180, 32, "深夜回廊　 /　 前庭与宅邸", 23)
    label(1000, 32, "P-003　 ·　 2.6", 16, "#c59a88")
    draw.line((20, 58, 1340, 58), "#664453")
    draw.line((1094, 78, 1094, 648), "#493145")
    for i, (name, title) in enumerate(ITEMS):
        png = SRC / "ref" / (name + ".png")
        webp = ART / "ref" / (name + ".webp")
        if inputs:
            with Image.open(inputs[i]) as raw:
                if raw.width != raw.height:
                    raise ValueError(f"请先核对非方形原稿 {name}")
                raw.convert("RGB").resize((512, 512), Image.Resampling.LANCZOS).save(png)
        with Image.open(png) as im:
            im.save(webp, quality=75, method=6)
        x, y = 20 + i % 4 * 267, 102 + i // 4 * 298
        label(x + 128, y - 22, title)
        with Image.open(webp) as im:
            sheet.paste(im.resize((256, 256), Image.Resampling.LANCZOS), (x, y))
            sheet.paste(im.resize((48, 48), Image.Resampling.LANCZOS),
                        (1113 + i % 4 * 54, 456 + i // 4 * 58))
    label(1220, 136, "角色尺度参照")
    with Image.open(ROOT / "assets/uika.png") as atlas:
        frame = atlas.crop((0, 0, 108, 72)).convert("RGBA")
        frame = frame.resize((216, 144), Image.Resampling.NEAREST)
        sheet.paste(frame, (1112, 161), frame)
    label(1220, 332, "初华　·　第 0 格", 15)
    label(1220, 360, "108 × 72 px　 /　 2×", 14, "#b49ab8")
    label(1220, 425, "48 px 缩绘预览", 16)
    sheet.save(ART / "P-003_sheet.png", optimize=True)


if __name__ == "__main__":
    build(sys.argv[1:])
