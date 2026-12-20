#!/usr/bin/env python3
"""2.6 OWEX26: validate docs/2.6/text/*.json (G lane) and embed them into index.html as OW26TXT.

Usage (from ave_mujica_roguelike/):  python3 tools/ow26/embed.py [--check]

Sources, in order of preference:
  docs/2.6/text/events.json      events (flat list, {"events":[...]} or {"regions":[{"id":..,"events":[...]}]})
  docs/2.6/text/notes.json       40 journal notes + per-set backstage texts
  docs/2.6/text/companions.json  companion lines (kept as-is)
  docs/2.6/text/misc.json        side quests, whisper pools, threat lines, UI words (kept as-is)
Missing events fall back to docs/2.4/overworld/events.json; missing notes fall back to the
document-type events (marked ph=1, placeholder).

The data is written between the marker comments /*<OW26TXT>*/ and /*</OW26TXT>*/ in index.html.
Event fields are normalised to short keys: id r(region) t(type) l(lines) req nx gv ph(phases) who w(where).
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TXT = os.path.join(ROOT, 'docs', '2.6', 'text')
OLD = os.path.join(ROOT, 'docs', '2.4', 'overworld', 'events.json')
HTML = os.path.join(ROOT, 'index.html')
REGIONS = ['camp_hearth', 'town_square', 'wild_roadway', 'shrine_stone', 'th1_candle', 'th2_aviary', 'th3_tide', 'th4_rose', 'th5_masque']
PHASES = ['dusk', 'night', 'deep', 'dawn']
SETOF = {'th1_candle': 'th1', 'th2_aviary': 'th2', 'th3_tide': 'th3', 'th4_rose': 'th4', 'th5_masque': 'th5'}
errs, warns = [], []


def load(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def as_list(v):
    if v is None or v == '':
        return []
    return v if isinstance(v, list) else [v]


def flat(v):
    """G text is pages of lines ([[l, l], [l]]), a list of lines or one string with newlines: always a flat list of lines."""
    if v is None:
        return []
    if isinstance(v, str):
        return [s for s in re.split(r'\n+', v) if s.strip()]
    out = []
    for x in v:
        out += flat(x) if isinstance(x, (list, str)) and not (isinstance(x, str) and '\n' not in x) else [str(x)]
    return out


def lines_of(e):
    return flat(e.get('text', e.get('lines')))


CODES = ['doloris', 'mortis', 'timoris', 'amoris', 'oblivionis']
REG_KW = [('wild_roadway', '官道|断桥|马车|路牌|驿|荒野|长椅|电话亭|留声机'), ('town_square', '广场|喷泉|钟楼|城镇|镇|邮筒|乐手|街'), ('camp_hearth', '营火|营地|帐篷|柴'),
          ('shrine_stone', '石圈|神社|石碑|墓|祭坛|泉'), ('th1_candle', '烛|蜡'), ('th2_aviary', '黑羽|鸟笼|羽|鸦'), ('th3_tide', '潮|水底|贝|船'), ('th4_rose', '荆棘|温室|玫瑰|花园|花'), ('th5_masque', '假面|舞台|镜')]
CNUM = {'一': 1, '二': 2, '三': 3, '四': 4, '五': 5, '六': 6, '七': 7, '八': 8, '九': 9}


def cn_int(t):
    m = re.search(r'([一二三四五六七八九十]+)片花瓣', t or '')
    if not m:
        m2 = re.search(r'(\d+)\s*片?花瓣', t or '')
        return int(m2.group(1)) if m2 else None
    w, n = m.group(1), 0
    if '十' in w:
        a, b = w.split('十')
        n = (CNUM.get(a, 1) if a else 1) * 10 + (CNUM.get(b, 0) if b else 0)
    else:
        n = CNUM.get(w, 0)
    return n


def guess_region(text, dflt):
    for r, kw in REG_KW:
        if re.search(kw, text):
            return r
    return dflt


def who_line(l):
    m = re.match(r'^(Doloris|Mortis|Timoris|Amoris|Oblivionis)[：:]\s*(.*)$', l)
    return {'who': m.group(1).lower(), 'text': m.group(2)} if m else {'text': l}


def flat_events(d):
    if isinstance(d, list):
        return d
    if 'events' in d:
        return d['events']
    out = []
    for r in d.get('regions', []):
        for e in r.get('events', []):
            e = dict(e)
            e.setdefault('region', r.get('id'))
            out.append(e)
    return out


def norm_event(e):
    q = {'id': e['id'], 'r': e.get('region') or '', 't': e.get('type') or 'investigate', 'l': lines_of(e)}
    for k, s in (('requires', 'req'), ('next', 'nx'), ('gives', 'gv')):
        v = e.get(k)
        if v:
            q[s] = v
    ph = [p for p in as_list(e.get('phase')) if p]
    # 'flag:phase_dawn' in requires = only in that phase
    fl = [r for r in as_list(q.get('req')) if isinstance(r, str) and r.startswith('flag:phase_')]
    if fl:
        ph = [r[len('flag:phase_'):] for r in fl]
        rest = [r for r in as_list(q['req']) if r not in fl]
        if rest:
            q['req'] = rest if len(rest) > 1 else rest[0]
        else:
            del q['req']
    if ph:
        q['ph'] = ph
    opts = e.get('options') or e.get('choices')
    if opts:
        q['ch'] = [o if isinstance(o, str) else {k2: v2 for k2, v2 in (('t', o.get('label') or o.get('t') or ''), ('l', flat(o.get('text'))), ('gv', o.get('gives')), ('nx', o.get('next'))) if v2} for o in opts]
    for k, s in (('who', 'who'), ('where', 'w'), ('once', 'once'), ('petals', 'pt'), ('img', 'img')):
        if e.get(k) not in (None, ''):
            q[s] = e[k]
    if not q['r']:
        # region from id prefix (camp_, town_, road_, shrine_, th1_ ...)
        pre = q['id'].split('_')[0]
        q['r'] = {'camp': 'camp_hearth', 'town': 'town_square', 'road': 'wild_roadway', 'shrine': 'shrine_stone', 'th1': 'th1_candle', 'th2': 'th2_aviary', 'th3': 'th3_tide', 'th4': 'th4_rose', 'th5': 'th5_masque'}.get(pre, '')
    return q


def comp_norm(c, ids):
    """companions.json (G-015) -> the shape X-018 reads: remarks{code:[{event|region,phase,text}]}, scared{code:[{text}]}, rescue{code:{text}}, walk/camp [{pair,lines:[{who,text}]}]."""
    if 'remarks' in c or not any(k in c for k in ('react', 'scare', 'walk', 'camp', 'rescue')):
        return c
    lc = lambda w: (w or '').lower()
    rem = {}
    for r in c.get('react') or []:
        t = r.get('trigger') or ''
        q = {'id': r.get('id'), 'text': flat(r.get('text'))}
        if t in REGIONS:
            q['region'] = t
        elif t:
            q['event'] = t
            if t not in ids:
                warns.append('companion react %s: unknown trigger %s' % (r.get('id'), t))
        if r.get('phase'):
            q['phase'] = r['phase']
        rem.setdefault(lc(r.get('who')), []).append(q)
    out = {'remarks': rem,
           'scared': {lc(k): [{'text': flat(x)} for x in v] for k, v in (c.get('scare') or {}).items()},
           'rescue': {lc(k): {'text': flat(v)} for k, v in (c.get('rescue') or {}).items()},
           'walk': [{'id': w.get('id'), 'pair': [lc(p) for p in w.get('pair') or []], 'lines': [who_line(l) for l in flat(w.get('text'))]} for w in c.get('walk') or []],
           'camp': [{'id': w.get('id'), 'pair': [lc(p) for p in w.get('pair') or []], 'unlock': w.get('unlock') or 0, 'title': w.get('title', ''), 'lines': [who_line(l) for l in flat(w.get('text'))]} for w in c.get('camp') or []]}
    return out


UIMAP = {'verb_investigate': ['verb.investigate'], 'verb_pickup': ['verb.pickup'], 'verb_talk': ['verb.dialog', 'verb.talk'], 'verb_open': ['verb.door'], 'verb_chop': ['verb.chop'],
         'verb_hide': ['verb.hide'], 'verb_sit': ['verb.sit'], 'verb_choose': ['verb.choice'], 'verb_read': ['verb.document', 'verb.read'], 'verb_enter': ['verb.enter'], 'verb_leave': ['verb.leave'],
         'verb_light_on': ['lampOn'], 'verb_light_off': ['lampOff'],
         'verb_exit_hide': ['verb.unhide'], 'notes_title': ['notes.title'], 'notes_empty': ['notes.empty'], 'notes_set_done': ['setDone'], 'tip_safe': ['safeSet'],
         'tip_lamp_off': ['darkOn'], 'tip_lamp_on': ['darkOff'], 'tip_sq_done': ['sideDone'], 'tip_close': ['close'], 'tip_page_next': ['next'],
         'tip_phase_dusk': ['phase.dusk'], 'tip_phase_night': ['phase.night'], 'tip_phase_deep': ['phase.deep'], 'tip_phase_dawn': ['phase.dawn']}


def misc_norm(ms, mn, side):
    """misc.json (G-016) + mainline.json (G-013) -> misc as X lane reads it (ow26M paths); G's own keys are kept alongside."""
    out = dict(ms)
    ui = dict(ms.get('ui') or {})
    for k, paths in UIMAP.items():
        if k in ui:
            for pth in paths:
                cur = ui
                ks = pth.split('.')
                for kk in ks[:-1]:
                    cur = cur.setdefault(kk, {}) if isinstance(cur.get(kk, {}), dict) else cur
                cur[ks[-1]] = ui[k]
    out['ui'] = ui
    th = dict(ms.get('threat') or {})
    for k, v in (('caught', 'caught'), ('chaseFail', 'chase_fail'), ('safe', 'safe')):
        if ms.get(v):
            th[k] = ms[v]
    if ms.get('chase_start'):
        th['chaseStart'] = ms['chase_start']
    elif ui.get('tip_chase_start'):
        th.setdefault('chaseStart', [ui['tip_chase_start']])
    if ms.get('chase_win'):
        th['chaseWin'] = ms['chase_win']
    out['threat'] = th
    if side:
        out['side'] = side
    if mn:
        out['mainline'] = [{'id': q.get('id'), 't': q.get('title', ''), 'obj': q.get('goal', ''), 'intro': flat(q.get('accept')), 'outro': flat(q.get('done'))} for q in mn.get('quest_pages') or []]
        out['phase'] = {c['to']: flat(c.get('text')) for c in mn.get('phase_cut') or [] if c.get('to')}
        out['thEnter'] = {c['set']: flat(c.get('text')) for c in mn.get('theatre_enter') or [] if c.get('set')}
        out['finale'] = {str(c.get('missing')): flat(c.get('text')) for c in mn.get('finale_warn') or []}
    return out


def main():
    check = '--check' in sys.argv
    src = []
    p = os.path.join(TXT, 'events.json')
    if os.path.exists(p):
        ev_raw = flat_events(load(p)); src.append('2.6/events')
    else:
        ev_raw = flat_events(load(OLD)); src.append('2.4/events')
    have = {e['id'] for e in ev_raw}
    for fn in sorted(os.listdir(TXT)):
        if fn.startswith('_part_') and fn.endswith('.json'):
            for e in flat_events(load(os.path.join(TXT, fn))):
                if e.get('id') and e['id'] not in have:
                    ev_raw.append(e); have.add(e['id']); src.append(fn)
    ms = load(os.path.join(TXT, 'misc.json')) if os.path.exists(os.path.join(TXT, 'misc.json')) else {}
    # side quests (misc.sidequests): accept + steps become a chain of placed events sqN_0 -> sqN_a -> ...
    side = []
    for sq in ms.get('sidequests') or []:
        acc_l = flat(sq.get('accept')); reg0 = guess_region(''.join(acc_l[:1]), 'town_square'); chain = []
        steps = [{'id': sq['id'] + '_0', 'region': reg0, 'type': 'dialog', 'who': '', 'text': acc_l}] + list(sq.get('steps') or [])
        for i, st in enumerate(steps):
            L = flat(st.get('text'))
            if i == len(steps) - 1:
                L += flat(sq.get('done'))
            e = {'id': st['id'], 'region': st.get('region') or guess_region(''.join(L[:2]), reg0), 'type': st.get('type') or 'investigate', 'text': L, 'gives': st.get('gives'),
                 'requires': chain[-1] if chain else None, 'next': steps[i + 1]['id'] if i + 1 < len(steps) else None}
            if 'who' in st:
                e['who'] = st['who']
            if st['id'] not in have:
                ev_raw.append(e); have.add(st['id'])
            chain.append(st['id'])
        side.append({'id': sq['id'], 't': sq.get('title') or sq['id'], 'steps': chain, 'rew': {'pet': cn_int(sq.get('reward_note')) or 40}, 'rn': sq.get('reward_note', '')})
    ev = [norm_event(e) for e in ev_raw]
    ids = {}
    for e in ev:
        if e['id'] in ids:
            errs.append('duplicate id ' + e['id'])
        ids[e['id']] = e
        if e['r'] not in REGIONS:
            warns.append('unknown region %s (%s)' % (e['r'], e['id']))
        for p_ in e.get('ph', []):
            if p_ not in PHASES:
                warns.append('unknown phase %s (%s)' % (p_, e['id']))
        if not e['l']:
            warns.append('no text: ' + e['id'])
    for e in ev:
        for k in ('req', 'nx'):
            for r in as_list(e.get(k)):
                if r not in ids:
                    warns.append('%s of %s -> missing %s (dropped)' % (k, e['id'], r))
                    v = [x for x in as_list(e[k]) if x in ids]
                    if v:
                        e[k] = v if isinstance(e[k], list) else v[0]
                    else:
                        del e[k]

    notes, sets = [], {}
    p = os.path.join(TXT, 'notes.json')
    if os.path.exists(p):
        d = load(p); src.append('2.6/notes')
        for n in (d.get('notes') if isinstance(d, dict) else d) or []:
            notes.append({'id': n['id'], 'set': {'ow': 'world', None: 'world', '': 'world'}.get(n.get('set'), n.get('set')), 'title': n.get('title', ''), 'kind': n.get('kind', ''), 'body': n.get('body', ''), 'r': n.get('region', ''), **({'img': n['img']} if n.get('img') else {})})
        for s in (d.get('sets') or d.get('backstage') or d.get('set_epilogue') or []) if isinstance(d, dict) else []:
            sets[{'ow': 'world'}.get(s.get('set') or s.get('id'), s.get('set') or s.get('id'))] = {'title': s.get('title', ''), 'body': s.get('body', '')}
    else:
        for e in ev:
            if e['t'] == 'document':
                notes.append({'id': e['id'], 'set': SETOF.get(e['r'], 'world'), 'title': (e.get('gv') or e.get('w') or e['id'])[:8], 'kind': 'document', 'body': '\n'.join(e['l']), 'r': e['r'], 'ph': 1})
        src.append('notes=placeholder')
    nid = set()
    for n in notes:
        if n['id'] in nid:
            errs.append('duplicate note id ' + n['id'])
        nid.add(n['id'])

    # side-quest reward notes: 「赠手札<title>与…」 -> the note whose title is in it
    for sq in side:
        m = re.search(r'手札(.+?)(?:与|，|,|$)', sq.pop('rn'))
        if m:
            n = next((n for n in notes if n['title'] and (n['title'] in m.group(1) or m.group(1) in n['title'])), None)
            if n:
                sq['rew']['note'] = n['id']
    out = {'v': 1, 'src': src, 'events': ev, 'notes': notes, 'sets': sets}
    p = os.path.join(TXT, 'companions.json')
    out['companions'] = comp_norm(load(p), ids) if os.path.exists(p) else {}
    if os.path.exists(p):
        src.append('2.6/companions')
    mn = load(os.path.join(TXT, 'mainline.json')) if os.path.exists(os.path.join(TXT, 'mainline.json')) else {}
    if mn:
        src.append('2.6/mainline')
    if ms:
        src.append('2.6/misc')
    out['misc'] = misc_norm(ms, mn, side)

    for w in warns[:40]:
        print('warn:', w)
    if errs:
        for e in errs:
            print('ERROR:', e)
        sys.exit(1)
    js = json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    html = open(HTML, encoding='utf-8', newline='').read()
    m = re.search(r'/\*<OW26TXT>\*/.*?/\*</OW26TXT>\*/', html, re.S)
    if not m:
        print('ERROR: markers /*<OW26TXT>*/ ... /*</OW26TXT>*/ not found in index.html'); sys.exit(1)
    new = '/*<OW26TXT>*/' + js + '/*</OW26TXT>*/'
    print('OW26TXT: %d events, %d notes, %d KB, src=%s' % (len(ev), len(notes), len(js.encode()) // 1024, ','.join(src)))
    if check:
        print('unchanged' if m.group(0) == new else 'index.html is out of date'); return
    html = html[:m.start()] + new + html[m.end():]
    with open(HTML, 'w', encoding='utf-8', newline='') as f:
        f.write(html)


if __name__ == '__main__':
    main()
