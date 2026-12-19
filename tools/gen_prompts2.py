"""Generuje prompty grafik rozdzialu II i dopisuje je na koncu art/PROMPTY.md (idempotentnie)."""
import re
P = 'art/PROMPTY.md'
s = open(P, encoding='utf-8').read()
MARK = '\n<!-- ROZDZIAL2 -->\n'
if MARK in s: s = s[:s.index(MARK)]
last = max(int(x) for x in re.findall(r'^## (\d+)\. ', s, re.M))
STYLE = ('Game art asset for an original 1990s retro first-person shooter. Occult horror, year 1928, a night train and a cursed town. Hand-painted pre-rendered sprite look, chunky readable shapes, strong rim light from the upper left, muted browns, dried-blood reds, soot black, brass accents. Crisp edges, no blur, no text, no numbers, no watermark, no border, no grid lines. Original designs only, not from any existing game or film. ')
TAIL = ' Export as a PNG file with a real transparent background (alpha channel), never JPEG. If you cannot make the background transparent, use one flat solid #FF00FF magenta background instead. No shadows, floor or gradients. Keep every figure fully inside its own cell with empty space around it.'
REF = ' If a reference image of this character is attached, keep exactly the same face, costume, proportions and colours. Full body, centred, feet on the same baseline in every cell.'
WALK = (' The 4 columns are a walk cycle and the leg positions must be clearly different in every column: column 1 left foot far forward and right foot far back, a wide stride; column 2 feet passing each other, right knee bent and lifted; column 3 right foot far forward and left foot far back, a wide stride; column 4 feet passing each other, left knee bent and lifted. The 5 rows are viewing directions: row 1 facing the viewer; row 2 turned 45 degrees towards the left side of the image; row 3 side profile facing the left side of the image; row 4 seen from behind, turned 45 degrees towards the left side of the image; row 5 seen directly from behind.')
DEATH = ' Facing the viewer, death animation. Columns from left to right: 1 struck, 2 starting to collapse, 3 falling, 4 hitting the floor, 5 lying, 6 lying still in a pool of blood.'
GIBS = ' The character is blown apart, stylised retro video game gore. Columns from left to right: 1 body bursting, 2 limbs flying, 3 pieces falling, 4 pieces landing, 5 small pile of remains on the floor.'
E = [
 ('placzka', 'the Wailer, an ordinary-sized enemy: a gaunt woman in a torn grey-white funeral dress and a tattered veil, long black hair, hollow black eyes, mouth stretched impossibly wide, thin arms hanging down, a ghostly pale blue skin', 'Columns from left to right: 1 inhaling with her head tilted back, 2 screaming with her mouth wide open and shock lines around her, 3 hit and flinching, 4 staggering.'),
 ('mimik', 'the Mimic, a small enemy: a heavy old wooden travelling chest with iron bands and a brass lock that has come alive, short stubby wooden legs, a lid that opens like a mouth full of jagged teeth, a long wet tongue and two glowing yellow eyes inside; in the walking frames it is shown closed and hopping on its little legs', 'Columns from left to right: 1 lid opening, 2 jumping forward with the lid wide open and teeth bared, 3 hit and flinching, 4 staggering.'),
 ('cien', 'the Shade, an ordinary-sized enemy: a tall faceless silhouette made of dark smoke in the shape of a man in a long coat and hat, two glowing yellow eyes, wispy edges dissolving into smoke, semi-transparent look', 'Columns from left to right: 1 dissolving into smoke, 2 appearing and reaching out with long clawed hands, 3 hit and flinching, 4 staggering.'),
 ('chirurg', 'the Surgeon, a tall enemy: a lean pale man in a blood-stained white surgeon coat and rubber apron, a leather cap and a cloth mask, thick round glasses, long thin fingers, a bandolier of scalpels across his chest and a bloodied bone saw in one hand and a chain with a large steel hook in the other', 'Columns from left to right: 1 raising the saw, 2 throwing a scalpel, 3 hit and flinching, 4 staggering.'),
 ('dzwonnik', 'the Bellringer, a boss enemy: an enormous hunched man in a rotten brown monk robe with a rope belt, a huge cracked bronze church bell fused to his back, thick arms wrapped in chains, bare scarred head, one eye sewn shut, carrying a heavy iron clapper like a mace, much broader and taller than an ordinary man', 'Columns from left to right: 1 swinging the clapper overhead, 2 slamming the clapper into the ground, 3 hit and flinching, 4 staggering.'),
 ('doktor', 'Doctor Lazarus, a boss enemy: a tall gaunt man in a blood-soaked white surgeon coat over a dark suit, a rubber apron covered with stitched-on patches of different skin, a surgeon head mirror, round bloodied glasses, long thin fingers with surgical thread hanging from them, a large steel hook on a chain in his right hand and a bandolier of scalpels across his chest, much broader and taller than an ordinary man', 'Columns from left to right: 1 raising the hook, 2 throwing scalpels with his arm extended, 3 hit and flinching, 4 staggering.'),
 ('burmistrz', 'the Mayor, a boss enemy: a portly man in a black frock coat with a gold mayoral chain, a tall top hat, a grey waxy face with a grin that is too wide, white gloves and a double-barrel shotgun with brass engraving, imposing and much broader than an ordinary man', 'Columns from left to right: 1 aiming the shotgun, 2 firing with a muzzle flash, 3 hit and flinching, 4 staggering.'),
]
n = last; out = [MARK, '\n# Rozdział II: Miasto Popiołów\n']
def blk(name, cols, rows, ratio, body, extra):
    global n
    n += 1
    out.append(f'\n## {n}. {name}.png\n\n```text\n{STYLE}Sprite sheet: exactly {cols} equal columns and {rows} equal row{"s" if rows>1 else ""}, aspect ratio {ratio}. Character: {body}.{REF}{extra}{TAIL}\n```\n')
for nm, body, atk in E:
    blk(nm+'_chod', 4, 5, '4:5', body, WALK)
    blk(nm+'_atak', 4, 1, '16:9', body, ' Facing the viewer. '+atk)
    blk(nm+'_smierc', 6, 1, '21:9', body, DEATH)
    blk(nm+'_strzepy', 5, 1, '21:9', body, GIBS)
for nm, body in (('burmistrz', E[6][1]), ('dzwonnik', E[4][1]), ('doktor', E[5][1])):
    blk(nm+'_gwizdek', 3, 1, '16:9', body, ' Facing the viewer. Columns from left to right: 1 raising an arm to the sky and calling out, 2 arms wide open summoning, 3 lowering the arms.')
n += 1
out.append(f'\n## {n}. intro9.jpg\n\n```text\nFull-screen 16:9 illustration for a retro horror video game story screen, painterly dark fantasy, strong atmosphere, limited palette, no text, no letters. It may be a JPEG. Scene: the facade of an old 1920s hospital at night, every window glowing sickly green, a white cross sign flickering above the door, an ambulance with open doors in front, a line of pale patients in gowns waiting silently in the courtyard, drifting ash, long shadows.\n```\n')
n += 1
out.append(f'\n## {n}. intro8.jpg\n\n```text\nFull-screen 16:9 illustration for a retro horror video game story screen, painterly dark fantasy, strong atmosphere, limited palette, no text, no letters. It may be a JPEG. Scene: the gate and main square of an abandoned European town in 1928 at night, gas street lamps lit by themselves, crooked brick houses, silent pale figures standing motionless in dark windows, a clock tower with a stopped clock in the distance, drifting ash falling like snow, a single long street leading toward a town hall with a lit balcony.\n```\n')
open(P, 'w', encoding='utf-8').write(s.rstrip('\n') + '\n' + ''.join(out))
print('dodano do', n)
