"""Build the public edition's offline game bundle into <out>/assets/www (+ launcher icons in <out>/res).

The public edition is the current game with everything that could lead back to the development repository taken out:
  - no online update: the update module is replaced by an empty one (no hosts, no checks, no prompts), the bundle carries
    no update manifest, and the shells offer no update bridge;
  - no changelog: the list is empty and its entry in the settings is gone; the settings show "v1.0.0";
  - no comments: every comment in the scripts, styles and markup is stripped (they talk about versions and releases);
  - a final scan refuses to finish if any file still mentions the repository, its hosts or the developer.
Usage: python3 make_bundle.py <out dir>   (needs node and the terser package, see build_public.sh)
"""
import os, re, subprocess, sys, json, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE)); OUT = sys.argv[1]
TERSER = os.environ.get('TERSER_DIR', '')
VERSION = {'v': 1, 'name': '1.0.0'}

subprocess.run([sys.executable, os.path.join(GAME, 'android', 'prepare.py'), OUT], check=True, stdout=subprocess.DEVNULL)
www = os.path.join(OUT, 'assets', 'www')
os.remove(os.path.join(www, 'manifest.json'))   # the update manifest (it also carries the release notes)
p = os.path.join(www, 'index.html'); s = open(p, encoding='utf-8').read()

def cut(s, start, end, repl, inclusive_end=True):
    i = s.index(start); j = s.index(end, i) + (len(end) if inclusive_end else 0)
    return s[:i] + repl + s[j:]

# the version stamp the shells' updater used
s, n = re.subn(r'window\.GAME_VER=\{[^}]*\};', 'window.GAME_VER=' + json.dumps(VERSION, ensure_ascii=False) + ';', s); assert n == 1
# the whole online update module
s = cut(s, '/* =================================================================== online update',
        "setTimeout(()=>updCheck(false),1500)})}\n",
        "const UPD={m:null,busy:0,status:'',last:0};const updOn=()=>false;function updCheck(){}const updNeed=()=>false;"
        "const updCanAsk=()=>false;function updMaybeAsk(){}function updBadge(){}function updAsk(){}\n")
# the changelog, its settings entry and the title-menu update button
s = cut(s, '/* 更新日志 · newest first', 'function showSettings(', 'const CHANGELOG=[];function showLog(){}\n', False)
s = cut(s, '<div class="setg"><div class="setl">更新日志</div>', '</small></div>', '')
s = cut(s, '${updOn()?`<div class="setg"><div class="setl">版本</div>', "'有新版本时会在标题画面提示'}</small></div>`:''}",
        '<div class="setg"><div class="setl">版本</div><div class="segs"><button class="seg on" disabled>v1.0.0</button></div></div>')
for a, b in [("$('logBtn').onclick=()=>{S.p('tick');showLog()};", ''),
             ("$('updT').onclick=()=>{auInit();S.p('tick');if(UPD.m)updAsk();else updCheck(true)};", ''),
             ('<button class="tm tm-upd" id="updT" hidden><b>更新</b><small></small></button>', '')]:
    assert s.count(a) == 1, a[:50]; s = s.replace(a, b)

# strip comments: scripts through terser (no compression, no renaming), styles and markup by pattern
def terse(js):
    r = subprocess.run(['node', '-e', """
const {minify}=require(process.argv[1]+'/node_modules/terser');let src='';process.stdin.on('data',d=>src+=d).on('end',async()=>{
  const r=await minify(src,{compress:false,mangle:false,format:{comments:false,beautify:false,ascii_only:false}});process.stdout.write(r.code)})""", TERSER],
        input=js, capture_output=True, text=True, encoding='utf-8')
    if r.returncode: sys.exit('terser failed: ' + r.stderr[:2000])
    return r.stdout
parts = re.split(r'(<script(?![^>]*\bsrc=)[^>]*>)(.*?)(</script>)', s, flags=re.S)
out = []
for k in range(0, len(parts), 4):
    out.append(parts[k])
    if k + 1 < len(parts): out += [parts[k + 1], terse(parts[k + 2]), parts[k + 3]]
s = ''.join(out)
s = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + re.sub(r'/\*.*?\*/', '', m.group(2), flags=re.S) + m.group(3), s, flags=re.S)
s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
open(p, 'w', encoding='utf-8').write(s)

# nothing may point back to the repository, its hosts or the developer
BAD_TEXT = ['github', 'jsdelivr', 'eddy030311', 'eddy/', 'githubusercontent', 'yu6967776', 'gmail', 'claude', 'anthropic',
            'release.sh', 'tools/release', 'release branch', 'release 分支', 'update/manifest', 'amnative', '更新日志']
BAD_BIN = [b'github', b'jsdelivr', b'eddy030311', b'yu6967776']
TEXT = ('.html', '.js', '.css', '.json', '.txt', '.svg', '.md')
hits = []
for root, _, names in os.walk(OUT):
    for nme in names:
        f = os.path.join(root, nme); data = open(f, 'rb').read(); low = data.lower()
        if nme.lower().endswith(TEXT):
            t = low.decode('utf-8', 'ignore'); hits += [(f, w) for w in BAD_TEXT if w in t]
        else:
            hits += [(f, w.decode()) for w in BAD_BIN if w in low]
if hits:
    sys.exit('public bundle still mentions: ' + '; '.join(f'{os.path.relpath(f, OUT)} → {w}' for f, w in hits[:20]))
urls = sorted(set(re.findall(r'https?://[A-Za-z0-9.\-]+', s)))
print('public bundle ready ·', len(s) // 1024, 'KB · outside addresses in the page:', ', '.join(urls) or 'none')
