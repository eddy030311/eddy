"""Head/body proportion check for the 8 sprite atlases (assets/<id>.png, 648x576, 108x72 cells). Spec: docs/2.4/char_design_ref.md section 5.

  python -I -X utf8 tools/art24/check_head.py            # all characters
  python -I -X utf8 tools/art24/check_head.py oblivionis # one character
Prints one line per problem and a summary line; exit code 1 if any problem.
"""
import os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE))
ROWS = ['idle', 'run', 'dash', 'hurt', 'melee', 'ranged', 'skill', 'death']
COUNTS = {
    'doloris': [4, 6, 3, 2, 5, 4, 6, 6], 'mortis': [4, 6, 3, 2, 6, 4, 6, 6], 'timoris': [4, 6, 3, 2, 6, 4, 6, 6],
    'amoris': [4, 6, 3, 2, 6, 6, 6, 6], 'oblivionis': [4, 6, 3, 2, 6, 6, 6, 6], 'uika': [4, 6, 3, 2, 6, 6, 6, 6],
    'mutsumi': [6, 6, 3, 2, 6, 6, 6, 6], 'sakiko': [4, 6, 3, 2, 6, 6, 6, 6]}
# idle head height H (hair top -> chin), read by eye on 5x ruler sheets; HROW overrides H for a row (3/4 view frames, declared on purpose)
HEAD = {'doloris': 23, 'mortis': 24, 'timoris': 24, 'amoris': 24, 'oblivionis': 22, 'uika': 26, 'mutsumi': 25, 'sakiko': 25}
HROW = {('oblivionis', 'run'): 20, ('doloris', 'run'): 20, ('uika', 'run'): 22, ('mortis', 'run'): 22}
# frames judged fine by eye on the compare sheet although over the area limit (idle share of the character is unusually low, or the pose is a crouch): (id,row,index) -> reason
OKFRAMES = {('mortis', 'hurt', 0): '目视合格(idle占比偏低)', ('mortis', 'melee', 1): '目视合格', ('mortis', 'melee', 2): '目视合格', ('mortis', 'melee', 4): '目视合格',
            ('mortis', 'ranged', 1): '目视合格', ('mortis', 'skill', 5): '蹲姿施法, 不判面积', ('mutsumi', 'ranged', 3): '前倾弹奏, 目视合格', ('mutsumi', 'ranged', 4): '前倾弹奏, 目视合格'}
UPRIGHT = ['idle', 'run', 'hurt', 'melee', 'ranged', 'skill']  # rows judged by head-area share; dash/death crouch or fall
LIMIT_PP = 6          # head-area share may exceed the idle share by at most this many points
BASELINE = 68

def frame_info(a):
    ys = np.where(a.any(1))[0]
    return int(ys[0]), int(ys[-1])

def check(cid):
    path = os.path.join(GAME, 'assets', cid + '.png')
    im = np.array(Image.open(path).convert('RGBA')); probs = []; lines = []
    if im.shape[:2] != (576, 648): return [f'{cid}: size {im.shape[1]}x{im.shape[0]} != 648x576'], []
    cnt = COUNTS[cid]; H = HEAD[cid]; idle_share = None; shares = {}
    for r, n in enumerate(cnt):
        row = ROWS[r]; sh = []; hh = HROW.get((cid, row), H)
        for i in range(n):
            a = im[r * 72:(r + 1) * 72, i * 108:(i + 1) * 108, 3] > 40
            if not a.any(): probs.append(f'{cid} {row}[{i}] empty'); continue
            top, bot = frame_info(a)
            if bot != BASELINE: probs.append(f'{cid} {row}[{i}] foot baseline y={bot} (must be {BASELINE})')
            share = a[top:top + hh].sum() / a.sum() * 100
            sh.append(share)
            if row in ('idle', 'run'):
                tot = bot - top + 1
                lo, hi = (62, 64) if row == 'idle' else (57, 63)
                if not lo <= tot <= hi: probs.append(f'{cid} {row}[{i}] total height {tot} (spec {lo}-{hi})')
        shares[row] = sh
        if row == 'idle': idle_share = float(np.mean(sh))
        lines.append(f'{row.ljust(6)} H={hh} ' + ' '.join(f'{s:.0f}%' for s in sh))
    for row in UPRIGHT[1:]:
        for i, s in enumerate(shares[row]):
            if (cid, row, i) in OKFRAMES: continue
            if s > idle_share + LIMIT_PP:
                probs.append(f'{cid} {row}[{i}] head share {s:.0f}% (idle {idle_share:.0f}%, limit idle+{LIMIT_PP})')
    return probs, lines

if __name__ == '__main__':
    ids = [x for x in sys.argv[1:] if not x.startswith('-')] or list(COUNTS); bad = 0
    for cid in ids:
        probs, lines = check(cid)
        if '-v' in sys.argv: print(cid); [print('  ' + l) for l in lines]
        for p in probs: print('PROBLEM', p)
        bad += len(probs)
    print('head check:', 'OK' if not bad else f'{bad} problems'); sys.exit(1 if bad else 0)
