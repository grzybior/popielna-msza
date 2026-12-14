# Grafiki do Popielnej Mszy (Nano Banana)

## Jak pracować
1. **Każda grafika to osobna rozmowa lub osobny obraz.** Zawsze wklej najpierw BLOK STYLU, a pod nim prompt.
2. Nazwij plik dokładnie tak jak w nagłówku, format PNG, największa dostępna rozdzielczość.
3. Dla animacji tej samej postaci dołączaj pierwszy udany obraz jako wzór: "use the attached image as the exact character reference".
4. Tło: przezroczyste, a jeśli się nie da, to jednolite #FF00FF (magenta). Żadnych cieni na tle, napisów ani ramek.
5. **Zacznij od paczki testowej:** `bron_widly`, `kultysta_chod`, `tex_drewno`, `tytul`. Wyślij mi je, sprawdzę w grze, dopiero potem rób resztę.

## Gdzie wrzucić
GitHub → repozytorium popielna-msza → folder `art` → Add file → Upload files → Commit. Potem napisz mi "wrzucone". Można też załączyć ZIP w czacie.

## BLOK STYLU (wklejaj przed każdym promptem)
```
Game art asset for an original 1990s retro first-person shooter. Occult horror, year 1928, a night train and a cursed town. Hand-painted pre-rendered sprite look, chunky readable shapes, strong rim light from the upper left, muted browns, dried-blood reds, soot black, brass accents. Crisp edges, no blur, no text, no watermark, no border. Original designs only, not from any existing game or film. Background: fully transparent, or else one flat solid #FF00FF with no shadows or gradients.
```

## Broń (widok z oczu gracza)
Siatka 4 kolumny × 1 rząd, równe pola, 16:9.

**bron_widly.png**
```
Sprite sheet, 4 equal columns, 1 row. First-person view of a rusty three-pronged pitchfork held by two weathered hands, entering from the bottom right, tines pointing forward into the screen. Columns: 1 idle, 2 pulled back to strike, 3 fully thrust forward, 4 raised overhand ready to throw. Identical hands, tool and lighting in every column.
```
**bron_rewolwer.png**: `... a heavy 1920s revolver in one right hand ... Columns: 1 idle, 2 firing with muzzle flash, 3 recoil upward, 4 fanning the hammer with the other hand.`

**bron_bagnet.png**: `... a Great War trench knife bayonet in a gloved right hand ... Columns: 1 idle, 2 wind-up, 3 stab, 4 slash.`

**bron_obrzyn.png**: `... a sawed-off double-barrel shotgun held with both hands ... Columns: 1 idle, 2 one barrel firing, 3 both barrels firing, 4 broken open for reloading.`

**bron_sierp.png**: `... a black iron sickle in a thin witch's hand with long nails ... Columns: 1 idle, 2 wind-up, 3 mid swing, 4 end of swing.`

**bron_krzyz.png**: `... a heavy wrought-iron cross used as a club, held by a priest's hand with a torn black sleeve ... Columns: 1 idle, 2 raised, 3 smashing down, 4 recovering.`

**bron_samopal.png**: `... a homemade blunderbuss built from pipe and wood, muzzle stuffed with nails, held with both hands ... Columns: 1 idle, 2 firing, 3 heavy recoil, 4 ramming nails in.`

**dlon_magia.png** (3 kolumny): `First-person view of an empty left hand casting a spell, entering from the bottom left. 3 columns: 1 fingers curled, 2 fingers spread with pale green glow, 3 burst of needles of light.`

## Wrogowie
Dla każdego wroga 4 pliki. Zamień OPIS:
- `kultysta`: `gaunt cultist in a dark red hooded robe, holding an old bolt-action pistol`
- `pasazer`: `possessed 1920s train passenger, torn suit, bowler hat, grey skin, swinging a leather suitcase`
- `konduktor`: `tall possessed train conductor, long navy coat, brass buttons, ticket punch, lantern`

**NAZWA_chod.png** (4 kolumny × 5 rzędów, 4:5)
```
Sprite sheet, 4 columns by 5 rows, equal cells, full body centered, feet on the same baseline in every cell. Character: OPIS. Columns are 4 frames of a walk cycle. Rows are the viewing direction: row 1 facing the viewer, row 2 turned 45 degrees to screen left, row 3 side profile facing screen left, row 4 back view turned 45 degrees to screen left, row 5 seen from behind. Same proportions and costume in all cells.
```
**NAZWA_atak.png** (4 × 1): `... same character facing the viewer. Columns: 1 aiming, 2 attacking with flash, 3 hit and flinching, 4 staggering.`

**NAZWA_smierc.png** (6 × 1): `... same character facing the viewer, death animation: 1 struck, 2 knees buckling, 3 falling, 4 hitting the floor, 5 lying, 6 lying still in a pool of blood.`

**NAZWA_strzepy.png** (5 × 1): `... same character blown apart, retro gore: 1 torso bursting, 2 limbs flying, 3 pieces falling, 4 pieces landing, 5 pile of remains.`

## Tekstury (1:1, kafelkowane)
Dodaj: `Seamless tileable texture, flat straight-on view, even lighting, fills the whole square, no perspective.`
| Plik | Opis |
| --- | --- |
| tex_drewno.png | varnished dark wood wall panelling of a 1920s train carriage, brass trim |
| tex_okno.png | the same panelling with one tall carriage window showing a foggy night (not tileable vertically) |
| tex_drzwi.png | a single riveted carriage door with a brass handle at mid height, portrait 2:3, not tileable |
| tex_siedzenie.png | worn oxblood leather upholstery with buttons |
| tex_podloga.png | stained wooden floorboards seen from above |
| tex_sufit.png | dirty cream painted metal ceiling with rivets |
| tex_cegla.png | sooty red brick wall of a railway station |
| tex_bruk.png | wet cobblestone platform seen from above |

## Ekrany i przedmioty
- **tytul.png** (16:10): `Title screen painting: a black steam train stopped at a nameless station at night, a torch procession walking toward a huge gothic cathedral, red moon. Leave the upper third calm and dark for the logo.`
- **intro1.png**: `inside an empty 1920s train carriage at night, a single swinging lamp`
- **intro2.png**: `view through a train window: passengers walking in a torch procession into the fog`
- **intro3.png**: `railway tracks sealed with chains and wax seals, the cathedral beyond`
- **postacie.png** (4 kolumny, pełne postacie przodem): `1 Great War veteran in a torn trench coat, 2 young witch with dark hair and a bone charm, 3 heretic priest with a scarred face and burnt cassock, 4 wild hermit with a long beard, patched furs and a dead crow on his shoulder.`
- **przedmioty.png** (5 kolumn): `1 first aid tin with a red cross, 2 box of revolver cartridges, 3 ornate iron key, 4 glowing pale green needle projectile, 5 small ball of holy fire.`
