"""Turn docs/2.4/storyboard_24.json into image prompts, one per (shot, variant).

  python tools/anim24/prompts.py list                 every job id: <shot>[@<variant>]
  python tools/anim24/prompts.py show <job>           the full prompt for one job
  python tools/anim24/prompts.py dump <file.json>     all jobs -> [{job, out, refs, prompt}]

Character looks below were checked by Claude against the in-game sprites and the 2.4 portraits; they override the
storyboard's "chars" text, which is used only for the bosses and props. Every prompt names its reference images so
whichever model draws it keeps the costumes right.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE))
A = GAME.replace('\\', '/') + '/assets/'; SRC = HERE.replace('\\', '/') + '/src/'

LOOK = {
    'doloris': 'Doloris: long straight blonde hair fading to pink at the tips, violet eyes, black gothic dress with lace collar and corset lacing, deep crimson half-cape, black electric guitar; on stage she wears a small black eye mask',
    'mortis': 'Mortis: very long straight silver-grey hair, amber eyes, crimson beret, dark wine-red frilled gothic dress, hot-pink electric guitar; on stage a black mask over her mouth',
    'timoris': 'Timoris: long wavy dark purple hair, teal eyes, black crop top and shorts with a crimson capelet and garters, lilac bass guitar; on stage a black mask over her mouth',
    'amoris': 'Amoris: short tousled pink-lavender hair, magenta eyes, gold eye mask, black corset vest over a pink blouse, red skirt, drumsticks',
    'oblivionis': 'Oblivionis: long lavender-blue hair in twin tails with black bows, gold eyes, gold eye mask, crimson capelet, layered purple gothic dress, keyboardist with elegant gloved hands',
    'uika': 'Uika (casual): shoulder-length blonde hair with pink tips, violet eyes, black baseball cap, white T-shirt, long beige skirt, acoustic guitar',
    'mutsumi': 'Mutsumi (casual): long straight silver-grey hair, amber eyes, navy plaid dress, cream electric guitar',
    'sakiko': 'Sakiko (casual): long lavender-blue hair with two small black bows, gold eyes, pale blouse and beige skirt, holding a notebook',
    'mujica': 'Mujica: towering faceless puppet queen, blank white porcelain mask, crown made of small theatrical masks, white spotted ermine stole, layered crimson and black robes, chains, long bony clawed hand, golden scepter with a crimson gem',
}
REF = {k: [SRC + k + '_base.png', A + k + '.png'] for k in LOOK if k != 'mujica'}
REF['mujica'] = [A + 'mk/p1_idle.png']
DOLLS = ['doloris', 'mortis', 'timoris', 'amoris', 'oblivionis']
VARIANTS = {'me': DOLLS + ['uika', 'mutsumi', 'sakiko'], 'cap': DOLLS, 'face': ['f1', 'f2', 'f3', 'f4']}
BOSS_SETS = {'rescue_0': ['count', 'queen', 'doll', 'throne'], 'bossp2_0': ['count', 'queen', 'doll', 'throne'],
             'bossp2_1': ['count', 'queen', 'doll', 'throne'], 'miniend_0': ['w1m_1', 'w1m_2', 'w1m_3', 'w1m_4', 'w1m_5'],
             'bossphase_0': ['blank', 'audience', 'refl'], 'bossphase_1': ['blank', 'audience', 'refl']}
FACES = {'f1': 'Grief (sorrow)', 'f2': 'Death', 'f3': 'Fear', 'f4': 'Love', 'f5': 'Oblivion'}
STYLE = ('High-detail pixel-art illustration for a game cutscene, crisp clean dark outlines, dark gothic theatre, rich '
         'crimson, black, ivory and gold palette, dramatic stage lighting, consistent with the reference images.')


def jobs(sb):
    for s in sb['shots']:
        v = s.get('variant')
        keys = BOSS_SETS.get(s['id'], []) if v == 'boss' else VARIANTS.get(v, [None])
        for k in keys:
            yield s, k


def prompt(sb, s, k):
    cols, rows = (2, 2) if s['grid'] == '2x2' else (3, 2)
    n = cols * rows
    who, refs = [], list(REF['mujica']) if 'mujica' in (s['scene'] + json.dumps(s['frames'])).lower() else []
    if s.get('variant') in ('me', 'cap') and k:
        who.append(f"The doll in this shot is {LOOK[k]}.")
        refs = REF[k] + refs
    elif s.get('variant') == 'boss' and k:
        who.append(f"The boss in this shot is {k}: {sb['chars'].get(k, k)}.")
    elif s.get('variant') == 'face' and k:
        who.append(f"Mujica is wearing the mask of {FACES[k]} at the start of the shot. {LOOK['mujica']}.")
    if 'mujica' in s['scene'].lower() and not s.get('variant') == 'face':
        who.append(LOOK['mujica'] + '.')
    frames = '\n'.join(f"Frame {i + 1}: {f['d']}" for i, f in enumerate(s['frames']))
    text = (f"Animation keyframe sheet for a game cutscene: {n} sequential frames of ONE continuous shot, in a strict grid of "
            f"{cols} columns and {rows} rows, read left to right then top to bottom. Every panel is exactly the same size with a "
            f"16:9 aspect ratio, separated by thin straight pure black gutters of equal width. {STYLE}\n"
            f"Scene: {s['scene']}\n{' '.join(who)}\n{frames}\n"
            "Keep the camera framing, background and lighting identical across panels unless the scene says the camera moves; "
            "the main subject stays at the same horizontal position unless the frame says she moves. Same character proportions "
            "and costume in every frame. No text, no speech bubbles, no frame numbers, no watermark.")
    job = s['id'] + (f'@{k}' if k else '')
    return {'job': job, 'out': SRC + job.replace('@', '__') + '.png', 'grid': [cols, rows], 'refs': refs, 'prompt': text}


if __name__ == '__main__':
    sb = json.load(open(os.path.join(GAME, 'docs', '2.4', 'storyboard_24.json'), encoding='utf-8'))
    sys.stdout.reconfigure(encoding='utf-8')
    allj = [prompt(sb, s, k) for s, k in jobs(sb)]
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
    if cmd == 'list':
        print('\n'.join(j['job'] for j in allj)); print(len(allj), 'jobs')
    elif cmd == 'show':
        j = next(j for j in allj if j['job'] == sys.argv[2]); print(json.dumps(j, ensure_ascii=False, indent=1))
    elif cmd == 'dump':
        json.dump(allj, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(allj), 'jobs')
