"""Copy the C-line 2.6 blocks (CSS + JS) out of index.html for tools/ow26/preview.html.
Run from ave_mujica_roguelike/:  python tools/ow26/extract.py   -> tools/ow26/_gen/ow26.css, ow26.js"""
import io, os, re
here = os.path.dirname(os.path.abspath(__file__))
src = io.open(os.path.join(here, '..', '..', 'index.html'), encoding='utf8').read()
def block(a, b):
    i = src.index(a); j = src.index(b, i) + len(b); return src[i:j]
os.makedirs(os.path.join(here, '_gen'), exist_ok=True)
css = block('/* ==== 2.6 OWEX26 art/ui/audio css ==== */', '/* ==== /2.6 OWEX26 art/ui/audio css ==== */')
js = block('/* ==== 2.6 OWEX26 art/ui/audio ==== */', '/* ==== /2.6 OWEX26 art/ui/audio ==== */')
# the audio engine the C-006 tracks build on (A, tone, noise, I, renderNow...) -- copied verbatim so the preview can play them
eng = []
for a, b in [('const A={ctx:null};', 'const PROG='), ('function renderTrack(', 'function stopMus(')]:
    eng.append(src[src.index(a):src.index(b)])
io.open(os.path.join(here, '_gen', 'ow26.css'), 'w', encoding='utf8').write(css)
io.open(os.path.join(here, '_gen', 'ow26.js'), 'w', encoding='utf8').write(js)
io.open(os.path.join(here, '_gen', 'engine.js'), 'w', encoding='utf8').write('\n'.join(eng))
print('ok', len(css), len(js))

# C-007 preview data: docs/2.6/text/notes.json when G-014 has landed, else documents from the 2.4 events.json as stand-ins
import json
nj = os.path.join(here, '..', '..', 'docs', '2.6', 'text', 'notes.json')
if os.path.exists(nj):
    data = json.load(io.open(nj, encoding='utf8'))
else:
    ev = json.load(io.open(os.path.join(here, '..', '..', 'docs', '2.4', 'overworld', 'events.json'), encoding='utf8'))
    setof = {'th1_candle': 'th1', 'th2_aviary': 'th2', 'th3_tide': 'th3', 'th4_rose': 'th4', 'th5_masque': 'th5'}
    kinds = ['diary', 'letter', 'poster', 'score', 'archive']
    notes = []
    for r in ev['regions']:
        for i, e in enumerate(e for e in r['events'] if e.get('type') in ('document', 'investigate', 'pickup')):
            st = setof.get(r['id'], 'world')
            if sum(1 for n in notes if n['set'] == st) >= (10 if st == 'world' else 6): continue
            notes.append({'id': e['id'], 'set': st, 'title': (e.get('gives') or e.get('note') or e['id'])[:8], 'kind': kinds[len(notes) % 5],
                          'body': '\n'.join(e.get('lines', [])), 'region': r['name']})
    data = {'notes': notes, 'bts': {s: {'title': '幕后 · ' + s, 'body': '（G-014 交稿后换成真正的幕后短文。）\n这一组手札全部收齐时，这里会出现一段幕后故事。'} for s in ['world', 'th1', 'th2', 'th3', 'th4', 'th5']}}
io.open(os.path.join(here, '_gen', 'notes.js'), 'w', encoding='utf8').write('const OW26NOTES_FAKE=' + json.dumps(data, ensure_ascii=False) + ';')
