#!/usr/bin/env bash
# Build the public edition (v1.0.0) for Android and Windows into dist/public/.
# Same game as the current build, but offline: no online update, no changelog, nothing that leads to the repository.
#   tools/public/build_public.sh
# Needs what android/build.sh and tools/desktop/build.sh need, plus node (terser is fetched into a temp folder).
set -euo pipefail
cd "$(dirname "$0")"; PUB=$(pwd); GAME=$(cd ../.. && pwd); OUT="$GAME/dist/public"; V=1.0.0
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; mkdir -p "$OUT"
(cd "$T" && npm init -y >/dev/null 2>&1 && npm i --silent --no-audit --no-fund terser@5.36.0 >/dev/null)
TERSER_DIR="$T" python3 "$PUB/make_bundle.py" "$T/b"

# ---- Android: the offline shell, its own package name, no internet permission
JAR=/usr/lib/android-sdk/platforms/android-23/android.jar; B="$T/b"; mkdir -p "$B/classes"
javac -nowarn -source 8 -target 8 -bootclasspath "$JAR" -d "$B/classes" "$PUB/android/MainActivity.java" 2>&1 | grep -v "warning" || true
dalvik-exchange --dex --output="$B/classes.dex" "$B/classes"
aapt package -f -M "$PUB/android/AndroidManifest.xml" -S "$B/res" -A "$B/assets" -I "$JAR" -F "$B/app.unsigned.apk"
(cd "$B" && aapt add app.unsigned.apk classes.dex >/dev/null)
zipalign -f 4 "$B/app.unsigned.apk" "$B/app.aligned.apk"
KS="${KEYSTORE:-$HOME/.ave_mujica_release.keystore}"
if [ ! -f "$KS" ]; then keytool -genkeypair -keystore "$KS" -alias masque -keyalg RSA -keysize 2048 -validity 10000 \
  -storepass "${KS_PASS:-masquecorridor}" -keypass "${KS_PASS:-masquecorridor}" -dname "CN=Masque Corridor" >/dev/null; fi
APK="$OUT/AveMujica_v$V.apk"
apksigner sign --v4-signing-enabled false --ks "$KS" --ks-pass "pass:${KS_PASS:-masquecorridor}" --key-pass "pass:${KS_PASS:-masquecorridor}" --out "$APK" "$B/app.aligned.apk"
apksigner verify "$APK"

# ---- Windows: Electron with the offline shell (no updater)
EV=33.2.1; CACHE="$GAME/tools/desktop/.cache"; Z="$CACHE/electron-v$EV-win32-x64.zip"; mkdir -p "$CACHE"
if [ ! -f "$Z" ]; then
  curl -sSL -o "$Z" "https://github.com/electron/electron/releases/download/v$EV/electron-v$EV-win32-x64.zip"
  curl -sSL -o "$CACHE/SHASUMS256.txt" "https://github.com/electron/electron/releases/download/v$EV/SHASUMS256.txt"
  (cd "$CACHE" && grep " \*\?electron-v$EV-win32-x64.zip" SHASUMS256.txt | sha256sum -c -)
fi
W="$T/w/AveMujica"; mkdir -p "$W"; unzip -q "$Z" -d "$W"; rm -f "$W/resources/default_app.asar"; mv "$W/electron.exe" "$W/AveMujica.exe"
APP="$W/resources/app"; mkdir -p "$APP"; cp "$PUB/desktop/main.js" "$PUB/desktop/preload.js" "$PUB/desktop/package.json" "$APP/"
cp -r "$B/assets/www" "$APP/game"
python3 - "$GAME" "$T" <<'P'
import sys; from PIL import Image
g, t = sys.argv[1], sys.argv[2]; im = Image.open(g + '/android/icon/icon512.png').convert('RGBA')
im.resize((256, 256), Image.LANCZOS).save(t + '/w/AveMujica/resources/app/icon.png')
im.save(t + '/icon.ico', sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
P
(cd "$GAME/tools/desktop" && { [ -d node_modules/resedit ] || npm install --silent --no-audit --no-fund resedit@2.0.3 >/dev/null; } && node seticon.js "$W/AveMujica.exe" "$T/icon.ico")
WZ="$OUT/AveMujica_v${V}_Windows-x64.zip"; rm -f "$WZ"; (cd "$T/w" && zip -qr -9 "$WZ" AveMujica)

# ---- last look inside both packages: nothing may point back to the repository or its hosts
python3 - "$APK" "$WZ" <<'P'
import sys, zipfile
bad = [b'github', b'jsdelivr', b'eddy030311', b'yu6967776', b'githubusercontent', b'amnative']
for pkg in sys.argv[1:]:
    z = zipfile.ZipFile(pkg); hits = []
    for n in z.namelist():
        if '/resources/app/' not in n and not n.startswith('assets/') and not n.endswith('.dex'): continue
        d = z.read(n).lower(); hits += [(n, w.decode()) for w in bad if w in d]
    if hits: sys.exit(f'{pkg}: still mentions ' + '; '.join(f'{n} → {w}' for n, w in hits[:10]))
    print('clean:', pkg.rsplit('/', 1)[-1])
P
ls -la "$OUT"
