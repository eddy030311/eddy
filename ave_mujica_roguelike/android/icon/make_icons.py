"""Make the app icons from the painted art (art_source.png).

  icon512.png      a full-bleed square (no transparent corners), for older Android launchers and the Windows exe
  adaptive_bg.png  the Android 8+ adaptive icon, 108 dp at 432 px: the scene, filling the whole layer
  adaptive_fg.png  its foreground layer: a few gold glints (it floats over the scene when the launcher moves it)

With an adaptive icon the launcher shapes the picture itself (circle, squircle, teardrop...), so no launcher has to put
it on a white plate any more. Only the middle 72 dp of the 108 dp layer is shown, and only a 66 dp circle is safe from
every mask: the masked eye sits in that circle, the rose and the castle in the corners of the 72 dp view, and the rest
of the old gilded frame falls in the hidden margin under a dark vignette.
"""
import math, os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageChops
HERE = os.path.dirname(os.path.abspath(__file__))
art = Image.open(os.path.join(HERE, 'art_source.png')).convert('RGBA')
PLUM = (20, 7, 13)
base = Image.new('RGBA', art.size, PLUM + (255,)); base.alpha_composite(art)   # the old frame's transparent corners become night
R = (100, 96, 420, 416)                                                         # the view: eye, rose, castle; no frame ornaments
EYE = (240, 208)                                                                # where the masked eye is, in the art

def grade(im):
    """a little more contrast and colour; blacks stay black"""
    im = ImageEnhance.Contrast(im).enhance(1.12); return ImageEnhance.Color(im).enhance(1.08)

def finish(im, view, vig_from, vig_to, eye):
    """vignette towards the edge of the visible view, a soft violet light on the eye, a little bloom"""
    w, h = im.size; cx, cy = w / 2, h / 2
    vig = Image.new('L', (w, h), 0); px = vig.load()
    for y in range(h):
        for x in range(w):
            d = math.hypot(x - cx, y - cy) / (view / 2)
            px[x, y] = int(255 * min(1, max(0, (d - vig_from) / (vig_to - vig_from))) ** 1.6)
    im = Image.composite(Image.new('RGB', (w, h), (10, 3, 7)), im, vig.point(lambda v: int(v * .85)))
    glow = Image.new('RGB', (w, h), (0, 0, 0)); g = ImageDraw.Draw(glow); r = view * .11
    g.ellipse((eye[0] - r, eye[1] - r, eye[0] + r, eye[1] + r), fill=(34, 14, 52))
    im = ImageChops.add(im, glow.filter(ImageFilter.GaussianBlur(view * .07)))
    bloom = im.point(lambda v: max(0, v - 225) * 2).filter(ImageFilter.GaussianBlur(view * .01))
    return ImageChops.add(im, bloom.point(lambda v: v // 5))

def glints(size, view, pts):
    """four-pointed gold stars, placed in units of the visible view"""
    layer = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(layer); o = (size - view) / 2
    for fx, fy, s in pts:
        x, y, r = o + fx * view, o + fy * view, s * view
        for k, (rr, a) in enumerate([(r * 1.0, 255), (r * .45, 255)]):
            col = (255, 226, 150, a) if k == 0 else (255, 250, 235, a)
            d.polygon([(x, y - rr), (x + rr * .18, y - rr * .18), (x + rr, y), (x + rr * .18, y + rr * .18), (x, y + rr),
                       (x - rr * .18, y + rr * .18), (x - rr, y), (x - rr * .18, y - rr * .18)], fill=col)
    halo = layer.filter(ImageFilter.GaussianBlur(view * .012)); out = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    out.alpha_composite(halo); out.alpha_composite(halo); out.alpha_composite(layer); return out
GLINTS = [(.86, .17, .05), (.73, .08, .028), (.12, .80, .032), (.93, .55, .022)]

# the square icon: exactly the view, full bleed
sq = base.crop(R).resize((512, 512), Image.LANCZOS).convert('RGB')
sq = finish(grade(sq), 512, .72, 1.5, ((EYE[0] - R[0]) * 512 / (R[2] - R[0]), (EYE[1] - R[1]) * 512 / (R[3] - R[1])))
sq = sq.convert('RGBA'); sq.alpha_composite(glints(512, 512, GLINTS)); sq.convert('RGB').save(os.path.join(HERE, 'icon512.png'))

# the adaptive layers: 432 px = 108 dp; the view (72 dp) is the middle 288 px
L, V = 432, 288; k = V / (R[2] - R[0]); span = L / k; cx, cy = (R[0] + R[2]) / 2, (R[1] + R[3]) / 2
pad = Image.new('RGBA', (1024, 1024), PLUM + (255,)); pad.alpha_composite(base, (256, 256))   # room beyond the painting's edge
box = tuple(int(round(v)) for v in (cx - span / 2 + 256, cy - span / 2 + 256, cx + span / 2 + 256, cy + span / 2 + 256))
bg = pad.crop(box).resize((L, L), Image.LANCZOS).convert('RGB')
eye = ((EYE[0] + 256 - box[0]) * L / (box[2] - box[0]), (EYE[1] + 256 - box[1]) * L / (box[3] - box[1]))
bg = finish(grade(bg), V, .72, 1.42, eye); bg.save(os.path.join(HERE, 'adaptive_bg.png'))
glints(L, V, GLINTS).save(os.path.join(HERE, 'adaptive_fg.png'))
print('icons written')
