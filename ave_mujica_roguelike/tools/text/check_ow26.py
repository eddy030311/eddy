"""Self-check for docs/2.6/text/*.json against docs/2.6/text/STYLE.md (sections 5 and 6).

  python -I -X utf8 tools/text/check_ow26.py              # every known file that exists
  python -I -X utf8 tools/text/check_ow26.py events.json  # one file
Prints PROBLEM lines and a summary; exit 1 on any problem. Reference check (requires/next) is across events.json + other files' event ids.
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE)); TXT = os.path.join(GAME, 'docs', '2.6', 'text')
REGIONS = ['camp_hearth', 'town_square', 'wild_roadway', 'shrine_stone', 'th1_candle', 'th2_aviary', 'th3_tide', 'th4_rose', 'th5_masque']
TYPES = {'dialog', 'investigate', 'document', 'pickup', 'door', 'whisper', 'hide', 'chop', 'sit', 'choice'}
PHASES = ['dusk', 'night', 'deep', 'dawn']
NAMES = ['Doloris', 'Mortis', 'Timoris', 'Amoris', 'Oblivionis']
REAL = ['三角初华', '若叶睦', '八幡海铃', '祐天寺若麦', '丰川祥子', '初华', '海铃', '若麦', '祥子']
BAD_CH = set('()（）[]【】<>＜＞《》!！~～')
HAN = re.compile(r'[\u4e00-\u9fff]')
problems = []

def P(f, where, msg): problems.append(f'{f} {where}: {msg}')

def scrub(s):  # remove allowed english
    for n in NAMES + ['Ave Mujica']: s = s.replace(n, '')
    return s

def check_str(f, where, s, maxhan=None, quotes=True, multi=False):
    if not isinstance(s, str) or not s.strip(): return P(f, where, 'empty / not a string')
    for c in s:
        if c in BAD_CH: P(f, where, f'forbidden char {c!r}'); break
    if re.search(r'[A-Za-z]', scrub(s)): P(f, where, 'english letters')
    for n in REAL:
        if n in s: P(f, where, f'real name {n}')
    if '...' in s or '。。' in s or re.search(r'(?<!…)…(?!…)', s): P(f, where, 'bad ellipsis')
    if s.count('……') > 1: P(f, where, 'more than one ellipsis')
    if any(q in s for q in '『』"“”\'‘’'): P(f, where, 'bad quote chars')
    if s.count('「') != s.count('」'): P(f, where, 'unbalanced 「」')
    if maxhan is not None and not multi:
        for part in re.split(r'[。？]', s):
            n = len(HAN.findall(part))
            if n > maxhan: P(f, where, f'sentence {n} han > {maxhan}: {part[:20]}…')

def check_pages(f, where, pages, maxpages=6, whisper=False):
    if not isinstance(pages, list) or not pages: return P(f, where, 'text must be a non-empty list of pages')
    if len(pages) > maxpages: P(f, where, f'{len(pages)} pages > {maxpages}')
    for i, pg in enumerate(pages):
        if not isinstance(pg, list) or not 1 <= len(pg) <= 3: P(f, f'{where}[{i}]', 'page must be a list of 1-3 sentences'); continue
        for j, s in enumerate(pg): check_str(f, f'{where}[{i}][{j}]', s, 24)
    if whisper and (len(pages) != 1 or len(pages[0]) != 1): P(f, where, 'whisper must be one page one sentence')

def check_events(f, d, ids_out, refs_out, gives_out):
    if d.get('version') != '2.6': P(f, 'version', 'must be "2.6"')
    seen = set()
    for r in d.get('regions', []):
        if r.get('id') not in REGIONS: P(f, 'regions', f'bad region {r.get("id")}')
    for e in d.get('events', []):
        i = e.get('id', '?'); w = f'event {i}'
        for k in ('id', 'region', 'type', 'where', 'who', 'phase', 'text', 'requires', 'next', 'gives'):
            if k not in e: P(f, w, f'missing {k}')
        if not re.fullmatch(r'[a-z0-9_]+', str(i)): P(f, w, 'bad id chars')
        if i in seen: P(f, w, 'duplicate id')
        seen.add(i); ids_out.add(i)
        if e.get('region') not in REGIONS: P(f, w, f'bad region {e.get("region")}')
        if e.get('type') not in TYPES: P(f, w, f'bad type {e.get("type")}')
        if not isinstance(e.get('where'), str) or len(e.get('where', '')) > 20: P(f, w, 'where > 20')
        ph = e.get('phase')
        if not isinstance(ph, list) or not ph or not set(ph) <= set(PHASES): P(f, w, 'bad phase')
        check_pages(f, w + '.text', e.get('text'), whisper=e.get('type') == 'whisper')
        if e.get('type') == 'choice':
            op = e.get('options')
            if not isinstance(op, list) or len(op) < 2: P(f, w, 'choice needs >=2 options')
            else:
                for k, o in enumerate(op):
                    if len(o.get('label', '')) > 8 or not o.get('label'): P(f, w, f'option {k} label')
                    check_pages(f, f'{w}.options[{k}]', o.get('text'), maxpages=3)
                    if o.get('next'): refs_out.append((f, w, o['next'], 'id'))
                    if o.get('gives'): gives_out.add(o['gives'])
        elif 'options' in e: P(f, w, 'options only for choice')
        for k in ('requires', 'next'):
            if e.get(k): refs_out.append((f, w, e[k], 'id' if k == 'next' else 'idorgive'))
        g = e.get('gives')
        if g is not None:
            gives_out.add(g)
            if not (4 <= len(g) <= 6): P(f, w, f'gives {g!r} length {len(g)} not 4-6')

def check_other(f, d):
    # generic walk: text pages / single-sentence lists / free bodies
    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items():
                p = f'{path}.{k}'
                if k in ('text', 'accept', 'done', 'rescue_text') and isinstance(v, list) and v and isinstance(v[0], list): check_pages(f, p, v)
                elif k in ('whispers', 'caught', 'safe', 'chase_fail', 'appear', 'near', 'leave'):
                    if isinstance(v, dict):
                        for ph, lst in v.items():
                            for j, s in enumerate(lst): check_str(f, f'{p}.{ph}[{j}]', s, 24)
                    elif isinstance(v, list):
                        for j, s in enumerate(v): check_str(f, f'{p}[{j}]', s, 24)
                    else: walk(v, p)
                elif k in ('rescue', 'scare') and isinstance(v, dict):
                    for who, pages in v.items(): check_pages(f, f'{p}.{who}', pages)
                elif k == 'body':
                    check_str(f, p, v, None)
                    for part in re.split(r'[。？\n]', v):
                        n = len(HAN.findall(part))
                        if n > 24: P(f, p, f'sentence {n} han > 24: {part[:16]}')
                elif k == 'goal': check_str(f, p, v, 24)
                elif k == 'reward_note': check_str(f, p, v, 24)
                elif k == 'title' and isinstance(v, str):
                    if len(v) > 8: P(f, p, 'title > 8')
                elif k == 'ui' and isinstance(v, dict):
                    for a, b in v.items(): check_str(f, f'{p}.{a}', b, 24)
                else: walk(v, p)
        elif isinstance(o, list):
            for j, v in enumerate(o): walk(v, f'{path}[{j}]')
    walk(d, '')

def count_checks(f, d):
    def n(x): return len(x) if hasattr(x, '__len__') else 0
    if f == 'notes.json':
        sets = {}
        for x in d.get('notes', []):
            sets.setdefault(x.get('set'), []).append(x)
            b = x.get('body', ''); h = len(HAN.findall(b))
            if not 60 <= h <= 180: P(f, x.get('id'), f'body {h} han not 60-180')
            if x.get('kind') not in ('diary', 'score', 'poster', 'letter', 'archive'): P(f, x.get('id'), 'bad kind')
            if not x.get('region') in REGIONS: P(f, x.get('id'), 'bad region')
        for s, want in (('th1', 6), ('th2', 6), ('th3', 6), ('th4', 6), ('th5', 6), ('ow', 10)):
            if len(sets.get(s, [])) != want: P(f, 'notes', f'set {s}: {len(sets.get(s, []))} != {want}')
        ids = [x.get('id') for x in d.get('notes', [])]
        if len(ids) != len(set(ids)): P(f, 'notes', 'duplicate ids')
        ep = {x.get('set'): x for x in d.get('set_epilogue', [])}
        for s in ('th1', 'th2', 'th3', 'th4', 'th5', 'ow'):
            if s not in ep: P(f, 'set_epilogue', f'missing {s}')
            else:
                h = len(HAN.findall(ep[s].get('body', '')))
                if not 80 <= h <= 200: P(f, 'set_epilogue ' + s, f'body {h} han not 80-200')
    if f == 'mainline.json':
        if [q.get('id') for q in d.get('quest_pages', [])] != ['q%d' % i for i in range(1, 8)]: P(f, 'quest_pages', 'need q1..q7')
        for q in d.get('quest_pages', []):
            if not 4 <= len(q.get('title', '')) <= 6: P(f, q.get('id'), 'title 4-6')
        if [(c.get('from'), c.get('to')) for c in d.get('phase_cut', [])] != [('dusk', 'night'), ('night', 'deep'), ('deep', 'dawn')]: P(f, 'phase_cut', 'need 3 cuts')
        if [c.get('missing') for c in d.get('finale_warn', [])] != [1, 2, 3, 4]: P(f, 'finale_warn', 'need missing 1..4')
        if [c.get('set') for c in d.get('theatre_enter', [])] != ['th1', 'th2', 'th3', 'th4', 'th5']: P(f, 'theatre_enter', 'need th1..th5')
    if f == 'companions.json':
        from itertools import combinations
        pairs = {tuple(sorted(c)) for c in combinations(NAMES, 2)}
        for key, per in (('walk', 2), ('camp', 1)):
            got = {}
            for x in d.get(key, []):
                pr = tuple(sorted(x.get('pair', [])))
                if pr not in pairs: P(f, key, f'bad pair {x.get("pair")}')
                got[pr] = got.get(pr, 0) + 1
            for pr in pairs:
                if got.get(pr, 0) != per: P(f, key, f'pair {pr} has {got.get(pr, 0)} != {per}')
        for x in d.get('camp', []):
            if x.get('unlock') not in (0, 1, 2, 3, 4): P(f, x.get('id'), 'unlock 0-4')
            sn = sum(len(pg) for pg in x.get('text', []))
            if not 6 <= sn <= 10: P(f, x.get('id'), f'camp {sn} sentences not 6-10')
        for x in d.get('walk', []):
            sn = sum(len(pg) for pg in x.get('text', []))
            if not 2 <= sn <= 4: P(f, x.get('id'), f'walk {sn} sentences not 2-4')
        cnt = {}
        for x in d.get('react', []): cnt[x.get('who')] = cnt.get(x.get('who'), 0) + 1
        for w in NAMES:
            if cnt.get(w, 0) < 15: P(f, 'react', f'{w} has {cnt.get(w, 0)} < 15')
            if w not in d.get('rescue', {}): P(f, 'rescue', f'missing {w}')
            if len(d.get('scare', {}).get(w, [])) < 3: P(f, 'scare', f'{w} needs >=3 pages')
        ids = [x.get('id') for k in ('react', 'walk', 'camp') for x in d.get(k, [])]
        if len(ids) != len(set(ids)): P(f, 'ids', 'duplicate ids')
    if f == 'misc.json':
        if len(d.get('sidequests', [])) != 5: P(f, 'sidequests', 'need 5')
        for q in d.get('sidequests', []):
            if not 4 <= len(q.get('title', '')) <= 6: P(f, q.get('id'), 'title 4-6')
            for s in q.get('steps', []):
                g = s.get('gives')
                if g is not None and not 4 <= len(g) <= 6: P(f, s.get('id'), 'gives 4-6')
        for ph in PHASES:
            if len(d.get('whispers', {}).get(ph, [])) < 15: P(f, 'whispers', f'{ph} < 15')
        for k in ('usher', 'doll', 'tide', 'echo'):
            for kk in ('appear', 'near', 'leave'):
                if len(d.get('threat', {}).get(k, {}).get(kk, [])) < 3: P(f, 'threat', f'{k}.{kk} < 3')
        for k, m in (('caught', 8), ('safe', 4), ('chase_fail', 4)):
            if len(d.get(k, [])) < m: P(f, k, f'< {m}')
        if len(d.get('ui', {})) < 20: P(f, 'ui', '< 20 keys')

def main():
    only = [a for a in sys.argv[1:] if not a.startswith('-')]
    files = only or sorted(x for x in os.listdir(TXT) if x.endswith('.json') and not x.startswith('_'))
    ids, refs, gives = set(), [], set(); nev = 0; docs = {}
    for f in files:
        try: docs[f] = json.load(open(os.path.join(TXT, f), encoding='utf8'))
        except Exception as ex: P(f, 'json', f'cannot parse: {ex}'); continue
        if f == 'events.json': check_events(f, docs[f], ids, refs, gives); nev = len(docs[f].get('events', []))
        else: check_other(f, docs[f])
        count_checks(f, docs[f])
    for f, w, r, kind in refs:
        if r.startswith('flag:'): continue
        if r not in ids and not (kind == 'idorgive' and r in gives): P(f, w, f'dangling reference {r}')
    for p in problems: print('PROBLEM', p)
    print(f'ow26 text check: {"OK" if not problems else str(len(problems)) + " problems"} ({len(files)} files, {nev} events)')
    sys.exit(1 if problems else 0)
main()
