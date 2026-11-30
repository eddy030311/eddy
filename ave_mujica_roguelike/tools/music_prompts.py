"""Write music_prompts.html: music-generator prompts for every theatre (exploration, battle, boss).
Usage: python3 tools/music_prompts.py   (writes ../music_prompts.html next to art_prompts.html)
"""
import html, os
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), 'music_prompts.html')

LOOP = 'Instrumental only, no vocals, no lyrics, no spoken words. Seamless loop: the last bar leads straight back into the first, same tempo and key, no fade-out, no ending cadence.'
LOOP_BOSS = 'Instrumental only, no vocals, no lyrics, no spoken words (wordless choir pads are fine). Open with a 4-bar intro, then a full loop section that returns to its first bar seamlessly, no fade-out.'
KIND = {'bg': ('背景', '探索 / 走廊', LOOP), 'bt': ('战斗', '普通战斗', LOOP), 'bs': ('Boss', 'Boss 战', LOOP_BOSS)}

# name, French subtitle, inspired-by song, element, boss, one-line mood (Chinese), then the three prompts (style, scene, details)
T = [
 ('烛火之厅', 'La Salle des Chandelles', '—', '火', '烛台伯爵', '为了证明自己还没熄灭而点着的蜡烛：温暖，但是在燃烧自己。', [
  ('bg', '72 BPM · D 和声小调 · 3/4', 'Gothic baroque chamber music, candlelit and melancholic.',
   'A vast hall of thousands of candles in a silent mansion at night. Solo harpsichord playing a slow sarabande-like melody in D harmonic minor, a warm cello drone underneath, a soft string quartet answering phrases, a distant music box, very quiet crackle of burning wicks as texture. Intimate, sorrowful, a little warm, never scary. 72 BPM, 3/4, sparse arrangement with room to breathe, light hall reverb.'),
  ('bt', '152 BPM · D 和声小调 · 3/4→4/4', 'Baroque symphonic metal, fiery and urgent.',
   'Fast harpsichord arpeggios doubled by distorted rhythm guitars, galloping double-kick drums, pipe organ stabs, string section playing rapid spiccato sixteenths, timpani hits on the downbeats. Melody in D harmonic minor with a Phrygian-dominant flavour, a short heroic lead-guitar line answering the harpsichord. 152 BPM, energetic but tight and clean so sound effects stay audible.'),
  ('bs', '168 BPM · D 和声小调 · 3/4 圆舞曲', 'Grand gothic waltz meets symphonic metal: a dance with a burning count.',
   'Boss: the Count of Candelabras, an aristocrat made of candlesticks. A dramatic 3/4 waltz at 168 BPM: full orchestra, cathedral pipe organ, harpsichord, distorted guitars and double-kick drums, wordless choir "ah" pads on the climaxes. The waltz melody is elegant first, then the orchestra and band crash in harder and faster each phrase. Big brass swells, cymbal rolls, a soaring violin solo in the middle. D harmonic minor, theatrical, flamboyant, dangerous.')]),
 ('鸦羽回廊', 'Le Corridor des Plumes', '—', '风', '鸦羽之后', '羽毛落地没有声音，风却一直叫着同一个名字。', [
  ('bg', '76 BPM · E 小调 · 4/4', 'Airy dark ambient with chamber instruments, windswept and lonely.',
   'A long gallery where black feathers drift in the wind through broken windows. Breathy alto flute melody in E minor, soft wind gusts as texture, distant tubular bells, a glass harmonica shimmer, low string pad, occasional single harp notes like falling feathers. Lonely, searching, as if the wind keeps calling one name. 76 BPM, very spacious, long reverb.'),
  ('bt', '160 BPM · E 小调 · 6/8', 'Dark folk metal tarantella, whirling and relentless.',
   'A fast 6/8 tarantella feel: driving frame drums and double-kick, staccato strings, a swirling flute and violin unison melody, distorted guitars chugging on the off-beats, accordion-like harmonium stabs, wind-whoosh risers between sections. E minor, 160 BPM (dotted-quarter pulse), like a storm of crows circling. Tight mix, punchy, not muddy.'),
  ('bs', '172 BPM · E 小调 · 6/8', 'Epic symphonic metal with a dark folk heart: the Queen of Crows.',
   'Boss: the Queen of Crows, a towering figure in a cloak of black feathers. 6/8 at 172 BPM: thunderous toms and double-kick, full string section, French horns, pipe organ, shrieking high violins imitating crow calls, wordless female choir pads. A regal, menacing main theme stated by horns, then shredded by twin lead guitars. Wind and wing-flap swells at section changes. E minor, majestic, cold, merciless.')]),
 ('泪之水底', 'Le Fond des Larmes', '—', '水', '泣泪人偶', '哭到最后眼泪成了海；在海底待久了，连害怕都变得软绵绵的。', [
  ('bg', '66 BPM · B♭ 小调 · 4/4', 'Underwater dream ambient, soft and drowned.',
   'A drowned theatre at the bottom of a sea of tears. Muffled, low-passed felt piano melody in B-flat minor, celesta and glass harmonica twinkles, slow reversed piano swells, deep sub-bass hum, gentle bubbling texture, a lullaby-like contour. Sad but soft and comforting, everything slightly blurred as if heard through water. 66 BPM, very slow evolving pads.'),
  ('bt', '144 BPM · B♭ 小调 · 4/4', 'Music-box trip-hop with orchestral strings, eerie and pulsing.',
   'Heavy, swung trip-hop breakbeat with a big sub-bass, a broken music box carrying the main melody, pizzicato strings, detuned toy piano, watery filtered synth arpeggios, cinematic string stabs on the build. B-flat minor, 144 BPM (half-time feel), hypnotic and creepy, like crying porcelain dolls dancing underwater.'),
  ('bs', '160 BPM · B♭ 小调 · 4/4', 'Cinematic orchestral trip-hop to symphonic metal: the Weeping Doll.',
   'Boss: the Weeping Doll, a giant porcelain doll whose tears flood the room. Starts with a lonely music-box lullaby, then explodes into heavy breakbeats, distorted bass, full orchestra and wordless choir. Waves of strings rise and crash like tides, a celesta keeps repeating the lullaby on top while the band gets heavier. Cracking-glass hits as accents. B-flat minor, 160 BPM, tragic, overwhelming, beautiful.')]),
 ('荆棘庭园', 'Le Jardin des Épines', '—', '地', '荆棘王座', '玫瑰把爱写在刺上：每个伤口都是一封没寄出去的信。', [
  ('bg', '80 BPM · A 小调 · 4/4', 'Romantic dark chamber music in an overgrown garden.',
   'A walled rose garden overgrown with thorns under moonlight. Nylon-string classical guitar and solo cello in a slow duet in A minor, soft bandoneon chords in the background, light harp, night insects and leaves as faint texture. Bittersweet, romantic, like a letter that was never sent. 80 BPM, warm and intimate.'),
  ('bt', '150 BPM · A 小调 · 4/4', 'Dark tango metal, sharp and passionate.',
   'Aggressive tango rhythm with marcato strings and bandoneon stabs, distorted guitars locking with the tango accents, punchy drums with double-kick fills, a violin lead with fast ornaments, piano clusters in the low register. A minor, 150 BPM, dramatic stops and starts, like a fencing duel among thorns.'),
  ('bs', '164 BPM · A 小调 · 4/4', 'Symphonic tango metal: the Throne of Thorns.',
   'Boss: the Throne of Thorns, a living throne of briars and roses. A slow, heavy tango opening with solo bandoneon and cello, then full symphonic metal: brass, strings, pipe organ, crushing guitars, double-kick, wordless choir. The tango theme returns larger and darker each time, strings slide like vines tightening. A minor, 164 BPM, passionate, painful, regal.')]),
 ('赤吻之间', 'La Chambre du Baiser', 'KiLLKiSS（灵感来源）', '吻', '致命之吻的夫人（Madame Baiser Mortel）', '每一个吻都留着口红印，也留着毒；嘴上说爱你，手已经摸到你背后的刀。', [
  ('bg', '84 BPM · C 小调 · 4/4', 'Seductive gothic lounge, velvet and poisonous.',
   'A red boudoir full of roses, mirrors and lipstick marks. Slow sultry groove: brushed drums, upright bass, a harpsichord and a muted trumpet sharing a sly melody in C minor, low string pads, a soft electric piano. Elegant and seductive with something poisonous underneath. 84 BPM, smoky, intimate mix.'),
  ('bt', '158 BPM · C 小调 · 4/4', 'Gothic electro-rock with a dark cabaret edge.',
   'Driving four-on-the-floor kick with distorted synth bass, sharp rock guitars, harpsichord riffs, staccato strings, handclaps on the backbeat, a sneering lead synth melody. C minor, 158 BPM, flirtatious and deadly, like a dance where every partner gets stabbed. Punchy, modern, clean low end.'),
  ('bs', '172 BPM · C 小调 · 4/4', 'Dark cabaret symphonic metal: Madame Deadly Kiss.',
   'Boss: Madame Deadly Kiss, a masked lady with poisoned roses. Opens with a slinky cabaret piano and brushed snare, then slams into symphonic metal: brass hits, strings, distorted guitars, double-kick, harpsichord runs, wordless choir. The main theme is a playful, mocking melody that keeps getting more violent. C minor, 172 BPM, glamorous, cruel, theatrical.')]),
 ('十二重牢狱', 'La Prison aux Douze Serrures', 'Imprisoned XII（灵感来源）', '锁', '第十二道锁的典狱长', '十二道锁，十二个名字：每锁上一道就忘掉一个人。', [
  ('bg', '70 BPM · F♯ 小调 · 4/4', 'Dark industrial ambient, cold stone and iron.',
   'An underground prison of twelve locked cells. Slow ticking clock pulse, distant chains and iron doors as rhythmic texture, a low cello and contrabass drone in F-sharp minor, a lonely piano motif of twelve notes, cold metallic resonances, dripping water. Oppressive, patient, haunted by forgotten names. 70 BPM.'),
  ('bt', '162 BPM · F♯ 小调 · 4/4', 'Industrial metal with orchestral hits.',
   'Mechanical, machine-like drums with double-kick, heavy down-tuned guitar riffs in F-sharp minor, clanking metal percussion like chains and anvils, distorted bass, staccato low strings, harsh synth stabs, brass accents. 162 BPM, rigid and relentless, like marching guards. Tight, punchy mix.'),
  ('bs', '176 BPM · F♯ 小调 · 4/4', 'Industrial symphonic metal: the Warden of Twelve Locks.',
   'Boss: the Warden of the Twelve Locks, a giant jailer covered in keys and chains. A huge bell tolls twelve times in the intro, then industrial drums, crushing guitars, full brass and strings, pipe organ and wordless male choir. A heavy, inevitable main riff; every section ends with chain-rattle and lock-click hits. F-sharp minor, 176 BPM, imposing, mechanical, hopeless.')]),
 ('镜像回廊', 'Le Corridor des Miroirs', 'Alter Ego（灵感来源）', '影', '另一个自我', '镜子里那个人比你还像你，直到有一天，她不打算把人生还给你。', [
  ('bg', '78 BPM · G 小调 · 4/4', 'Mirrored minimalism, uncanny and quiet.',
   'A hall of mirrors where reflections move by themselves. Two pianos playing the same G minor melody in canon, one slightly behind the other and panned left and right, reversed piano tails, glassy synth pads, a soft heartbeat-like pulse, high violin harmonics. Uncanny, introspective, quietly unsettling. 78 BPM.'),
  ('bt', '156 BPM · G 小调 · 7/8 与 4/4', 'Progressive metal with mirrored riffs.',
   'Odd-meter progressive metal (7/8 alternating with 4/4): two guitars playing call-and-response riffs that mirror each other left and right, tight double-kick, syncopated bass, glitchy reversed stabs, string ostinato, a cold synth lead. G minor, 156 BPM, tense and disorienting but groovy.'),
  ('bs', '170 BPM · G 小调 · 4/4', 'Dueling twin-lead symphonic metal: your Alter Ego.',
   'Boss: your Alter Ego, a perfect reflection that wants to replace you. Two lead guitars (left and right) play the same theme, one inverted and a beat behind, battling for the melody over orchestra, pipe organ, choir pads and fast double-kick. Sections where everything plays in reverse for a bar. G minor, 170 BPM, intense, identity-crisis drama, a final unison where both voices become one.')]),
 ('双子的舞厅', 'La Salle de Bal des Jumelles', 'Georgette Me, Georgette You（灵感来源）', '双', '乔婕特与乔婕特', '两个一模一样的女孩手牵手跳舞；只要不松开手，就不用回答谁是谁。', [
  ('bg', '88 BPM · D 小调 · 3/4', 'Elegant chamber waltz for two violins, dreamy and slightly off.',
   'An empty ballroom at dawn with two identical dancers. Two violins playing a gentle waltz in parallel thirds in D minor, light harpsichord and harp accompaniment, soft pizzicato bass, a faint old-record crackle. Sweet, nostalgic, but the two lines sometimes drift a little out of sync, which feels uncanny. 88 BPM, 3/4.'),
  ('bt', '168 BPM · D 小调 · 3/4', 'Fast waltz metal, spinning and frantic.',
   'A furious 3/4 waltz: oom-pah-pah pattern played by double-kick and distorted guitars, two violins racing in harmony on the melody, harpsichord flourishes, accordion stabs, timpani. D minor, 168 BPM, a dizzy dance that will not stop. Bright, tight, energetic.'),
  ('bs', '176 BPM · D 小调 · 3/4→4/4', 'Twin-violin symphonic metal minuet: Georgette and Georgette.',
   'Boss: Georgette & Georgette, twin dancers who attack in perfect sync. Opens as a courtly minuet for two violins and harpsichord, then turns into symphonic metal: the twin violins become twin lead guitars, full orchestra, double-kick, wordless choir. The two melodic lines keep swapping roles and overlapping. Switches between 3/4 and 4/4. D minor, 176 BPM, graceful, dizzying, ferocious.')]),
 ('千面画廊', 'La Galerie aux Mille Visages', '顔（灵感来源）', '颜', '剥面者', '画廊里挂满了脸，只有你的那一格还空着。', [
  ('bg', '68 BPM · C♯ 小调 · 4/4', 'Eerie museum ambient, still and watchful.',
   'A gallery whose walls are covered in painted faces that watch you. Prepared piano notes, very quiet bowed vibraphone and glass, low clarinet melody in C-sharp minor, soft wordless choir breaths (no words), creaking floorboards and distant footsteps as texture, long silences. Unnerving, cold, as if the portraits are holding their breath. 68 BPM.'),
  ('bt', '150 BPM · C♯ 小调 · 4/4', 'Dark breakbeat with horror strings.',
   'Choppy breakbeat drums with stutter edits, distorted bass, aleatoric horror string clusters, prepared piano stabs, a glitchy lead synth, sudden silences and hits. C-sharp minor, 150 BPM, paranoid and jittery, like faces flickering in every frame.'),
  ('bs', '166 BPM · C♯ 小调 · 4/4', 'Horror orchestral metal: the Face Peeler.',
   'Boss: the Face Peeler, a thin collector who wants your face for the empty frame. Horror strings and a ticking metronome in the intro, then crushing guitars, pounding drums, brass clusters, pipe organ and wordless choir screams of "ah". Stutter-edited breaks, sudden key shifts a semitone up for the final loop section. C-sharp minor, 166 BPM, frightening, obsessive, grand.')]),
 ('天球的乐章', 'La Musique des Sphères', '天球のMúsica（灵感来源）', '星', '天球仪的指挥', '天球缓缓转动，每颗星都是一个音符：把星星排成乐谱，就能听见天空在唱歌。', [
  ('bg', '82 BPM · E♭ 大调/C 小调 · 4/4', 'Celestial ambient with harp and celesta, wonder and melancholy.',
   'An observatory with a giant brass orrery turning among the stars. Harp and celesta arpeggios, a soft analog synth pad, a gentle ticking of clockwork gears, a slow French horn melody moving between E-flat major and C minor, shimmering high strings. Awe-filled, peaceful, a little lonely. 82 BPM.'),
  ('bt', '148 BPM · C 小调 · 4/4', 'Orchestral synthwave, bright and driving.',
   'Retro analog synth arpeggios and gated drums fused with an orchestra: driving bass synth, staccato strings, soaring brass, celesta sparkles, rock guitars on the chorus. C minor with major lifts, 148 BPM, like racing between planets. Energetic, heroic, clean mix.'),
  ('bs', '164 BPM · C 小调 · 4/4', 'Cosmic symphonic synthwave metal: the Conductor of the Spheres.',
   'Boss: the Conductor of the Spheres, who conducts the planets with a baton of light. Opens with a clockwork orrery motif on celesta and harp, then a massive build into synthwave, symphonic metal and full choir pads. Arpeggiators and orchestra play the same rising theme; a key change up a whole step for the final section. C minor, 164 BPM, majestic, cosmic, triumphant and sad at once.')]),
 ('黑色诞辰宴', 'Le Banquet de l’Anniversaire Noir', '黒のバースデイ（灵感来源）', '烛', '黑色生日的主宾', '蛋糕是黑的，蜡烛也是黑的；蜡烛一吹灭，你就出生了，顺便也被埋了。', [
  ('bg', '86 BPM · A 小调 · 3/4', 'Twisted birthday party, toy instruments gone wrong.',
   'A dark banquet table with a black cake and black candles. A detuned toy piano and music box playing a happy-birthday-like but original melody in A minor, slightly too slow and warped, a wobbly carousel organ, soft party-horn textures, low cello pad. Childlike, creepy, sad. 86 BPM, 3/4. Do not quote the real "Happy Birthday" tune.'),
  ('bt', '172 BPM · A 小调 · 4/4 摇摆', 'Macabre swing big band with metal drums.',
   'Hot swing big band (brass section, clarinet, walking upright bass) clashing with distorted guitars and double-kick on the hits, a carnival organ, toy piano accents, party-popper hits. A minor, 172 BPM swing feel, manic and grinning, like a party that has gone very wrong.'),
  ('bs', '180 BPM · A 小调 · 4/4 摇摆', 'Dark carnival big band metal: the Guest of Honour.',
   'Boss: the Guest of Honour at the Black Birthday, a masked figure in a party crown. A warped music box starts the intro, then a roaring swing big band crashes in with symphonic metal: brass shout choruses, distorted guitars, double-kick, carnival organ and wordless choir. Sudden stop-time breaks with a single candle-blow sound. A minor, 180 BPM, gleeful, grotesque, celebratory.')]),
 ('以太深渊', 'L’Abîme de l’Éther', 'Ether Eater（灵感来源）', '虚', '吞噬以太者', '光、声音、想念一个人的心情都要穿过以太；深渊里有张嘴在一口一口把它吃掉。', [
  ('bg', '60 BPM · F 小调 · 自由节奏', 'Deep space drone ambient, vast and empty.',
   'A bottomless abyss where light and sound are slowly eaten. Huge low drones, sub-bass swells, distant reverb-drenched piano notes in F minor, granular shimmer, soft breathing noise, occasional deep metallic groans. No clear beat; a very slow pulse around 60 BPM. Vast, hollow, hypnotic, a feeling of falling.'),
  ('bt', '170 BPM · F 小调 · 4/4', 'Dark drum and bass with cinematic drones.',
   'Fast dark drum and bass breaks with a growling reese bass, deep drones and sub drops, cold synth stabs, distorted guitar swells, granular glitches, choir pad underneath. F minor, 170 BPM, tense and devouring. Clean, powerful low end.'),
  ('bs', '150 BPM · F 小调 · 4/4（半速感）', 'Doom-drone symphonic metal: the Ether Eater.',
   'Boss: the Ether Eater, an enormous mouth in the void that swallows light. Crushing slow half-time doom riffs, colossal sub-bass, drones, pipe organ, low brass and wordless male choir; sections where the sound is sucked away into silence and then slams back in. Strings scream in the high register over the heavy riff. F minor, 150 BPM with a half-time feel, enormous, suffocating, apocalyptic.')]),
 ('崩塌的神殿', 'Le Temple Effondré', '神さま、バカ（灵感来源）', '神', '愚神（Le Dieu Idiot）', '神殿供着一位什么都不懂的神；祈祷声越大，他脸上的裂缝就越多。', [
  ('bg', '72 BPM · D 多利亚调式 · 4/4', 'Ruined cathedral ambient with organ and chant-like choir.',
   'A crumbling temple to a foolish god. Soft pipe organ chords, wordless chant-like male choir pads (no lyrics), a solo oboe melody in D Dorian, distant bells, dust falling and cracking stone as texture. Sacred, hollow, slightly ironic, faith that has worn thin. 72 BPM, long cathedral reverb.'),
  ('bt', '160 BPM · D 小调 · 4/4', 'Liturgical symphonic metal, aggressive and sacred.',
   'Pipe organ riffs doubled by distorted guitars, blast-beat sections alternating with heavy grooves, Gregorian-style wordless choir stabs, tubular bells, brass, staccato strings. D minor, 160 BPM, zealous and violent, like a crowd praying louder and louder.'),
  ('bs', '174 BPM · D 小调 · 4/4', 'Off-kilter cathedral metal: the Idiot God.',
   'Boss: the Idiot God, a giant cracked idol worshipped by everyone. Majestic organ and choir intro that suddenly goes out of tune and lurches, then huge symphonic metal: organ, choir pads, brass, distorted guitars, double-kick. The holy main theme keeps being interrupted by clumsy, mocking off-beat stabs and detuned bells, as if the god is laughing. D minor, 174 BPM, grand, absurd, terrifying.')]),
 ('假面舞台', 'La Scène des Masques', '终幕', '终幕', 'Mujica（假面之主）', '幕布的褶皱里，藏着所有没说出口的话。', [
  ('bg', '74 BPM · D 和声小调 · 4/4', 'Grand empty opera house before the finale.',
   'A vast red-and-gold opera stage with the curtain closed, waiting for the last act. Solo piano and string orchestra playing a slow, noble theme in D harmonic minor, a distant pipe organ chord, soft timpani rolls, the murmur of an invisible audience as faint texture, a harpsichord echo of the theme. Solemn, anticipatory, beautiful. 74 BPM.'),
  ('bt', '164 BPM · D 和声小调 · 4/4', 'Gothic symphonic metal, the final act.',
   'Full gothic symphonic metal: galloping double-kick, crushing guitars, pipe organ, harpsichord runs, full string and brass sections, wordless choir. A proud, dramatic main theme in D harmonic minor with neo-classical guitar lines. 164 BPM, climactic, the music of the last performance.'),
  ('bs', '180 BPM · D 和声小调 · 4/4，带一段 3/4', 'Epic final-boss gothic symphonic metal: Mujica, the Lord of Masks.',
   'Final boss: Mujica, the Lord of Masks, ruler of the masquerade. Opens with a solo music box playing the main theme, a single pipe organ chord, then a colossal build: full orchestra, cathedral organ, massive wordless choir, distorted guitars, blast beats and double-kick. Contains a short dramatic 3/4 waltz section in the middle like a masked ball, then returns to 4/4 for the climax. D harmonic minor, 180 BPM, operatic, overwhelming, tragic and triumphant, the end of the show.')]),
]

STYLE = """<style>
:root{--bg:#0e0a0d;--panel:#170f14;--sunk:#0a0709;--line:#33242d;--fg:#ece2d2;--mut:#a3979f;--gold:#c9a45c;--rose:#d0405a;--ok:#7ad0a0;
  --f-black:"UnifrakturMaguntia","Noto Serif SC",serif;--f-head:"Noto Serif SC","Songti SC",serif;--f-body:system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;--f-mono:"JetBrains Mono",ui-monospace,Menlo,monospace;color-scheme:dark}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.7 var(--f-body)}
.wrap{max-width:46rem;margin:0 auto;padding-block:28px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
header .eb{font-family:var(--f-black);color:var(--gold);font-size:20px}
h1{font-family:var(--f-head);font-weight:900;font-size:30px;letter-spacing:.12em;margin:2px 0 8px;text-wrap:balance}
h2{font-family:var(--f-head);font-weight:900;font-size:21px;letter-spacing:.1em;margin:44px 0 4px;text-wrap:balance}
h2 small{display:block;font:500 13px var(--f-body);letter-spacing:0;color:var(--mut);margin-top:4px}
p{margin:0 0 10px;max-width:65ch}.lead{color:#cfc4cd}.mood{color:#cfc4cd;font-size:13.5px;border-left:2px solid var(--rose);padding-left:10px;margin-top:6px}
.box{border:1px solid var(--line);background:var(--panel);padding:14px 16px;margin-top:16px}.box h3{margin:0 0 6px;font:900 15px var(--f-head);letter-spacing:.08em;color:var(--gold)}.box ul{margin:0;padding-left:1.2em}
.toc{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}.toc a{color:var(--fg);text-decoration:none;border:1px solid var(--line);padding:4px 10px;font-size:13px}.toc a:hover{border-color:var(--gold)}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.chip{font:12px var(--f-mono);border:1px solid var(--line);padding:2px 7px;color:#d8ccd5;background:var(--sunk)}
.ticket{display:grid;grid-template-columns:64px 1fr;border:1px solid var(--line);margin-top:14px;background:var(--panel)}
.stub{border-right:1px dashed var(--line);display:flex;flex-direction:column;align-items:center;padding:12px 4px;gap:4px;background:var(--sunk)}
.stub b{font:600 14px var(--f-mono);color:var(--gold)}.stub span{font-size:10px;color:var(--mut);writing-mode:vertical-rl;letter-spacing:.2em}
.tbody{min-width:0;padding:12px 14px}.tbody h4{margin:0;font:900 16px var(--f-head);letter-spacing:.04em}
pre{margin:8px 0 0;background:var(--sunk);border:1px solid var(--line);padding:12px;font:12.5px/1.6 var(--f-mono);color:#e6dbe3;white-space:pre-wrap;word-break:break-word;max-height:18em;overflow:auto}
.cp{margin-top:6px;display:flex;gap:8px;align-items:center}
button{font:600 13px var(--f-body);color:var(--fg);background:#3e0a16;border:1px solid var(--gold);padding:7px 14px;cursor:pointer}button:hover{background:#5a1222}
button:focus-visible,a:focus-visible{outline:2px solid var(--gold);outline-offset:2px}.done{font-size:12px;color:var(--ok)}
footer{margin-top:48px;color:var(--mut);font-size:13px;border-top:1px solid var(--line);padding-top:14px}
@media (max-width:480px){.ticket{grid-template-columns:44px 1fr}.stub b{font-size:12px}h1{font-size:25px}}
</style>"""
e = html.escape
parts = ['<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>假面回廊 剧场配乐提示词</title>',
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=UnifrakturMaguntia&family=Noto+Serif+SC:wght@500;900&family=JetBrains+Mono:wght@400;600&display=swap">', STYLE,
         '</head><body><div class="wrap"><header><div class="eb">Musique des Théâtres</div><h1>剧场配乐提示词</h1>',
         f'<p class="lead">游戏里的 {len(T)} 座剧场，每座三首：背景（探索）、普通战斗、Boss 战，共 {len(T)*3} 段提示词。提示词是英文的（音乐生成工具对英文风格描述理解得最好），每段都写明了纯音乐、无缝循环、速度和调性。</p>',
         '<div class="box"><h3>使用方法</h3><ul><li>把整段英文复制到生成工具的「风格 / Style」或「描述 / Prompt」栏；打开「纯音乐 / Instrumental」开关。</li>'
         '<li>风格栏有字数限制时，先放第一句（风格那句），剩下的放描述栏。</li><li>建议长度：背景 2–3 分钟，战斗约 2 分钟，Boss 2.5–3.5 分钟。</li>'
         '<li>导出为 MP3，按「剧场_背景 / 剧场_战斗 / 剧场_boss」命名发给我，我会量出 BPM 和循环点再接进游戏。</li></ul></div>',
         '<div class="box"><h3>注意</h3><ul><li>提示词里没有写任何乐队或歌手的名字，也没有引用真实歌曲的旋律；后九座剧场名字后面写的歌名只是给你看的灵感来源，不要放进提示词。</li>'
         '<li>如果生成出人声，在风格栏末尾加上 <code>no vocals, no singing</code> 再试。</li></ul></div>',
         '<nav class="toc">' + ''.join(f'<a href="#t{i}">{e(t[0])}</a>' for i, t in enumerate(T)) + '</nav></header>']
for i, (name, fr, song, el, boss, mood, tracks) in enumerate(T):
    parts.append(f'<section id="t{i}"><h2>{e(name)}<small>{e(fr)} · 元素「{e(el)}」 · Boss：{e(boss)}{" · 灵感：" + e(song) if song not in ("—", "终幕") else ""}</small></h2><p class="mood">{e(mood)}</p>')
    for k, spec, style, body in tracks:
        lab, use, tail = KIND[k]; pid = f'p{i}{k}'
        text = f'{style}\n\n{body}\n\n{tail}'
        parts.append(f'<div class="ticket"><div class="stub"><b>{i+1:02d}</b><span>{lab}</span></div><div class="tbody"><h4>{e(name)} · {lab}</h4>'
                     f'<div class="chips"><span class="chip">{use}</span><span class="chip">{e(spec)}</span></div><pre id="{pid}">{e(text)}</pre>'
                     f'<div class="cp"><button data-copy="{pid}">复制提示词</button><span class="done" hidden>已复制</span></div></div></div>')
    parts.append('</section>')
parts.append('<footer>由 tools/music_prompts.py 生成。改提示词请改那个文件再重新生成。</footer></div>')
parts.append("""<script>
document.addEventListener('click',e=>{const b=e.target.closest('button[data-copy]');if(!b)return;const pre=document.getElementById(b.dataset.copy),ok=b.nextElementSibling;
  const sel=()=>{const r=document.createRange();r.selectNodeContents(pre);const s=getSelection();s.removeAllRanges();s.addRange(r);ok.textContent='已选中，请长按复制';ok.hidden=false};
  const done=()=>{ok.textContent='已复制';ok.hidden=false;setTimeout(()=>ok.hidden=true,1600)};
  try{navigator.clipboard.writeText(pre.textContent).then(done,sel)}catch(_){sel()}});
</script></body></html>""")
open(OUT, 'w', encoding='utf-8').write(''.join(parts)); print('wrote', OUT, len(T) * 3, 'prompts')
