"""2.4 character sprite redo: prompts that follow the official designs.

Looks come from docs/2.4/char_design_ref.md (researched by Gemini) and were checked by Claude against the official
character art in tools/anim24/ref/ (anime.bang-dream.com, kept locally, not committed). The actions are the ones the
game already animates (actions_dolls.json / actions_trio.json, from the 2.x prompt sheets). Frame counts per row follow
ART.meta in index.html so the atlas can replace assets/<id>.png without code changes.

  python tools/art24/sprite24.py list
  python tools/art24/sprite24.py show <id> <A|B>
  python tools/art24/sprite24.py dump <file.json>
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE))
G = GAME.replace('\\', '/'); REF = G + '/tools/anim24/ref/'

COUNTS = {  # = ART.meta
    'doloris': dict(idle=4, run=6, dash=3, hurt=2, melee=5, ranged=4, skill=6, death=6),
    'mortis': dict(idle=4, run=6, dash=3, hurt=2, melee=6, ranged=4, skill=6, death=6),
    'timoris': dict(idle=4, run=6, dash=3, hurt=2, melee=6, ranged=4, skill=6, death=6),
    'amoris': dict(idle=4, run=6, dash=3, hurt=2, melee=6, ranged=6, skill=6, death=6),
    'oblivionis': dict(idle=4, run=6, dash=3, hurt=2, melee=6, ranged=6, skill=6, death=6),
    'uika': dict(idle=4, run=6, dash=3, hurt=2, melee=6, ranged=6, skill=6, death=6),
    'mutsumi': dict(idle=6, run=6, dash=3, hurt=2, melee=6, ranged=6, skill=6, death=6),
    'sakiko': dict(idle=4, run=6, dash=3, hurt=2, melee=6, ranged=6, skill=6, death=6),
}
LOOK = {
    'doloris': ("Doloris (Uika Misumi in her Ave Mujica stage costume): shoulder-length, slightly shaggy PALE PLATINUM-BLONDE hair "
                "with light layered bangs (no pink anywhere in the hair), lavender eyes, an asymmetrical black lace masquerade mask "
                "covering only the upper-left part of her face, both eyes visible. Off-white frilly ruffled collar, black long-sleeved "
                "gothic dress with deep red lining, brown lace-up leather corset with small belts, a vertical row of gold buttons and a "
                "gold gem brooch, knee-length black shorts with a sheer off-white underskirt trailing behind, grey knee socks with black "
                "garter bands, black pumps. Instrument: a solid black 7-string offset double-cutaway electric guitar."),
    'mortis': ("Mortis (Mutsumi Wakaba in her Ave Mujica stage costume): straight ASHY LIGHT-GREEN (mint-silver) hair falling past her "
               "shoulders with blunt straight bangs, sleepy gold eyes, a red beret tilted on her head, a black lace masquerade mask "
               "covering almost her whole face (right eye, nose and mouth) leaving ONLY her left eye visible. Sheer black shawl with red "
               "lapels over an off-white shirt with sheer sleeves, black ruff and off-white jabot with a muted green gem, an open black "
               "overskirt with silver studs, red shorts with gold buttons, dark grey tights tied with black ribbons at the ankles, red "
               "shoes. Instrument: a sparkly pink 7-string electric guitar with a white pickguard and maple neck."),
    'timoris': ("Timoris (Umiri Yahata in her Ave Mujica stage costume): shoulder-length straight BLACK hair whose ends flick outward, "
                "straight bangs swept slightly left (NOT purple, NOT long, NOT wavy), turquoise eyes, a black lace mask covering ONLY her "
                "nose and mouth. Red shawl capelet with gold lining, black tailored vest over an off-white long-sleeved shirt, a dark cyan "
                "gem on the lapel, tight black gloves, fitted off-white and black patterned shorts with rows of black buttons, tall black "
                "high-heeled boots up to the thighs. Instrument: a translucent pale lilac 5-string electric bass."),
    'amoris': ("Amoris (Nyamu Yutenji in her Ave Mujica stage costume): short messy MUTED-PURPLE bob, pink eyes, a black lace "
               "masquerade mask over the upper half of her face with both eyes visible. Black striped high-collared vest over a sheer "
               "black shirt, a low-cut red one-piece with red shorts, white pearl necklaces and a pink gem brooch, a black corset with two "
               "long black tailcoat flaps hanging to her calves, garter straps, sheer black stockings with red seams, red pump heels. "
               "Weapon: a pair of wooden drumsticks."),
    'oblivionis': ("Oblivionis (Sakiko Togawa in her Ave Mujica stage costume): long LIGHT PASTEL-BLUE hair to mid-back, partly tied in "
                   "twin tails with black ribbons, ringlet sidelocks, straight bangs (NOT purple), gold eyes, an asymmetrical black lace "
                   "masquerade mask covering only the upper-right part of her face. Red blouse with puffed sleeves, black jabot with a "
                   "vivid azure gem, black and brown corset, layered black skirt over an off-white underskirt, black gloves, sheer black "
                   "tights, black lace-up ankle boots. She is the keyboardist and fights with conductor-like gestures."),
    'uika': ("Uika Misumi in casual clothes: shoulder-length PALE PLATINUM-BLONDE hair (no pink), lavender eyes, a plain black baseball "
             "cap, a white short-sleeve T-shirt, a long beige high-waisted skirt, white socks, black-and-white sneakers, no mask. "
             "Instrument: an acoustic guitar."),
    'mutsumi': ("Mutsumi Wakaba in casual clothes: straight ASHY LIGHT-GREEN hair past her shoulders with blunt bangs and a small white "
                "barrette, sleepy gold eyes, a navy blue plaid long-sleeved dress with an off-white ruffled collar and a teal bow, white "
                "ankle socks, dark brown Mary Jane shoes, no mask, no beret. Instrument: a cream-white electric guitar."),
    'sakiko': ("Sakiko Togawa in casual clothes: long LIGHT PASTEL-BLUE hair partly tied in twin tails with black ribbons, gold eyes, an "
               "off-white blouse with a black ribbon tie at the collar, a grey plaid skirt, white socks, black Mary Jane shoes, no mask. "
               "She carries a black sheet-music folder."),
}
OFFICIAL = {'doloris': 'img_uika_2', 'mortis': 'img_mutsumi_2', 'timoris': 'img_umiri_2', 'amoris': 'img_nyamu_2',
            'oblivionis': 'img_sakiko_2', 'uika': 'img_uika_1', 'mutsumi': 'img_mutsumi_1', 'sakiko': 'img_sakiko_1'}
DOLL_ID = {'doloris': 'C1', 'mortis': 'C2', 'timoris': 'C3', 'amoris': 'C4', 'oblivionis': 'C5'}
TRIO = {'uika': '三角初华', 'mutsumi': '若叶睦', 'sakiko': '丰川祥子'}

STYLE = ("Pixel art game asset in crisp 16-bit SNES/GBA style: hard pixel edges, no anti-aliasing, no blur, limited palette, clean "
         "1-pixel dark outline, soft cel shading with 2 to 3 tones per material. Background: flat solid pure magenta #FF00FF everywhere "
         "outside the character, no floor, no cast shadow, no gradient. No text, no letters, no numbers, no watermark.")
SHEET = ("Strict sprite sheet: an exact grid of 6 columns by 4 rows of equal cells. Side view; the character faces RIGHT in every "
         "frame. Chibi proportions, about 2.5 heads tall, the character fills about 75% of the cell height, centered horizontally, "
         "feet on the same baseline near the bottom of every cell. The same character, outfit, colors, scale and lighting in every "
         "frame. Nothing crosses a cell edge. No grid lines, no labels, no effects, no projectiles, no motion lines: only the body and "
         "what she holds. Each row is one animation read left to right; unused cells stay empty magenta.")
GENERIC = {'dash': 'a fast low forward dash, body leaning hard forward, hair, ribbons and skirt streaming backward',
           'hurt': 'flinches backward from a hit with eyes shut and hair flung forward, then catches her balance',
           'death': 'as if the strings of a marionette were cut, she staggers, drops to her knees, slumps forward and lies still on her side'}
FIDELITY = ("Match the official character art given as reference exactly: hair color and length, eye color, mask shape and position, "
            "every piece of clothing and its colors, and the instrument. Do not invent accessories, do not change colors.")


def actions(cid):
    if cid in DOLL_ID:
        c = next(x for x in json.load(open(os.path.join(HERE, 'actions_dolls.json'), encoding='utf-8')) if x['id'] == DOLL_ID[cid])
        strip = lambda s: s.split(':', 1)[1].strip() if ' frames:' in s else s
        return {'idle': c['idle'], 'run': 'a full running cycle, ' + c['run'], 'melee': strip(c['melee']),
                'ranged': strip(c['ranged']), 'skill': strip(c['skill'])}
    t = json.load(open(os.path.join(HERE, 'actions_trio.json'), encoding='utf-8'))[TRIO[cid]]
    return {k: t[k] for k in ('idle', 'run', 'melee', 'ranged', 'skill')}


def prompt(cid, ab):
    n, act = COUNTS[cid], actions(cid)
    act = {**GENERIC, **act}
    rows = ['idle', 'run', 'dash', 'hurt'] if ab == 'A' else ['melee', 'ranged', 'skill', 'death']
    body = '\n'.join(f"Row {i + 1} — {r.upper()}, {n[r]} frames: {act[r]}." for i, r in enumerate(rows))
    text = f"{STYLE}\n\nSprite sheet of {LOOK[cid]}\n\n{FIDELITY}\n\n{SHEET}\n\n{body}"
    refs = [REF + OFFICIAL[cid] + '.png', G + '/assets/' + cid + '.png']
    return {'job': f'{cid}_{ab}', 'out': G + f'/tools/art24/sprites_src/{cid}_{ab}.png', 'refs': refs, 'prompt': text}


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    allj = [prompt(c, ab) for c in LOOK for ab in 'AB']
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'list'
    if cmd == 'list':
        print('\n'.join(j['job'] for j in allj))
    elif cmd == 'show':
        print(json.dumps(prompt(sys.argv[2], sys.argv[3]), ensure_ascii=False, indent=1))
    elif cmd == 'dump':
        json.dump(allj, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
