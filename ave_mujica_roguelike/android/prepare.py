"""Assemble the offline web bundle and launcher icons for the APK into <build>/assets and <build>/res."""
import os, re, shutil, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(HERE); B = sys.argv[1]
www = os.path.join(B, 'assets', 'www'); os.makedirs(www, exist_ok=True)
html = open(os.path.join(GAME, 'index.html'), encoding='utf-8').read()
html = re.sub(r'<link rel="preconnect"[^>]*>\n?', '', html)
html = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>', '<link rel="stylesheet" href="fonts/fonts.css">', html)
assert 'googleapis' not in html
# version stamp for the online updater (update/version.json is bumped by tools/release/release.py)
import json, hashlib
ver = json.load(open(os.path.join(GAME, 'update', 'version.json'), encoding='utf-8'))
stamp = json.dumps({'v': ver['v'], 'name': ver['name']}, ensure_ascii=False)
html = html.replace('<script>', '<script>window.GAME_VER=' + stamp + ';</script>\n<script>', 1)
open(os.path.join(www, 'index.html'), 'w', encoding='utf-8').write('<!doctype html>\n<html lang="zh-CN"><meta charset="utf-8">\n' + html)
shutil.copytree(os.path.join(GAME, 'assets'), os.path.join(www, 'assets'), dirs_exist_ok=True)
shutil.copytree(os.path.join(HERE, 'fonts'), os.path.join(www, 'fonts'), dirs_exist_ok=True)
shutil.copytree(os.path.join(GAME, 'vendor'), os.path.join(www, 'vendor'), dirs_exist_ok=True)
# manifest of every file in the bundle (path -> sha256, size): the shells diff against it when updating
files = {}
for root, _, names in os.walk(www):
    for n in sorted(names):
        full = os.path.join(root, n); rel = os.path.relpath(full, www).replace(os.sep, '/')
        if rel == 'manifest.json': continue
        data = open(full, 'rb').read(); files[rel] = {'sha256': hashlib.sha256(data).hexdigest(), 'size': len(data)}
json.dump({**ver, 'files': files}, open(os.path.join(www, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
# launcher icon (android/icon/make_icons.py): a full-bleed square for older launchers, and an adaptive icon (Android 8+)
# so the launcher shapes the picture itself instead of putting it on a white plate
icon = Image.open(os.path.join(HERE, 'icon', 'icon512.png')).convert('RGBA')
abg = Image.open(os.path.join(HERE, 'icon', 'adaptive_bg.png')).convert('RGBA')
afg = Image.open(os.path.join(HERE, 'icon', 'adaptive_fg.png')).convert('RGBA')
for d, px in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    o = os.path.join(B, 'res', 'mipmap-' + d); os.makedirs(o, exist_ok=True); lp = px * 108 // 48
    icon.resize((px, px), Image.LANCZOS).save(os.path.join(o, 'ic_launcher.png'))
    abg.resize((lp, lp), Image.LANCZOS).save(os.path.join(o, 'ic_launcher_bg.png'))
    afg.resize((lp, lp), Image.LANCZOS).save(os.path.join(o, 'ic_launcher_fg.png'))
o = os.path.join(B, 'res', 'mipmap-anydpi-v26'); os.makedirs(o, exist_ok=True)
open(os.path.join(o, 'ic_launcher.xml'), 'w', encoding='utf-8').write('<?xml version="1.0" encoding="utf-8"?>\n'
    '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
    '    <background android:drawable="@mipmap/ic_launcher_bg" />\n    <foreground android:drawable="@mipmap/ic_launcher_fg" />\n</adaptive-icon>\n')
print('bundle ready')
