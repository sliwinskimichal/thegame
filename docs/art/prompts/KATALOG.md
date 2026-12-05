# Katalog promptów graficznych Underhearth

> Autor: concept-artist · 2026-12-05 · akceptuje: game-director · zlecenie właściciela: „lista promptów na absolutnie wszystko, co wymaga
> wygenerowania obrazu, pogrupowana wg tego, co kiedy jest potrzebne”. Generuje właściciel (Gemini); zespół tnie, sprawdza spójność i animuje.
> Podstawa: decyzja 2026-12-05 (krasnoludy = ilustrowana wycinanka modułowa), `docs/variants/04-dwarf.md` §9, `docs/team/dwarf-team/ART-MANIFEST.md`,
> dane `src/content/`, biblia `docs/narrative/`, `docs/art/ART-BIBLE.md`, `docs/art/concepts/dwarf.md`. Szablon pierwotny: `karta-czesci-gornik.md`.

## 1. Jak z tego korzystać (Gemini)
1. Idź grupami **G1 → G5**, w grupie po priorytecie **P0 → P3**. Kolejność w pliku = kolejność generowania (karty tożsamości przed kartami części).
2. Otwórz plik grupy, skopiuj **cały** blok `text` promptu (blok stylu + temat + reguły + lista części) i dołącz obrazy z linii **Załącz**.
3. Wygeneruj 2–3 wersje, wybierz najlepszą wg checklisty jakości (§6), zapisz lokalnie jako `.reference/owner-art/<grupa>/<id>.jpg`
   (np. `.reference/owner-art/G1/G1-P01.jpg`; katalog jest git-ignored — obrazy trafiają do repo dopiero jako zasoby gry, wg decyzji 2026-12-05).
4. Odhacz pozycję w checkliście (§9) i daj znać producentowi — zespół tnie kartę (`scripts/art-slice.py`) i składa postać na rigu.
5. Liczba „obrazów” w tabelach = obrazy **zaakceptowane**; prób będzie 2–3 razy więcej.

## 2. Zasady wbudowane w każdy prompt (wnioski z dotychczasowych kart)
| Zasada | Dlaczego | Jak w prompcie |
|---|---|---|
| jednolite tło **magenta `#FF00FF`** | beżowy papier zostawiał jasną obwódkę po wycięciu | `Background: solid flat magenta #FF00FF` + zakaz faktury, winiety, cienia |
| tło **zielone `#00FF00`** dla tematów z fioletem, różem lub purpurą | magenta zlewa się z fioletem (ametyst, Raróg, płyny gnomów) | arkusze oznaczone w treści promptu |
| **bez białych „zakładek”** i obwódek naklejki | karty właściciela miały zakładki lalki do wycinania | `NO white borders, NO paper-doll tabs, NO sticker outline` |
| **widok z boku, w prawo** | gra pokazuje postacie z profilu; lewą stronę robi lustro | `SIDE VIEW (profile) facing RIGHT` |
| każda część **kompletna**, także pod brodą, ręką, pasem | prototyp miał łaty z inpaintingu (tułów pod ręką, pas pod dłonią) | `Each part COMPLETE, including areas normally hidden` |
| **ramię i przedramię osobno**, zaokrąglona zakładka w stawie | obrót bez dziury w łokciu i kolanie | `ROUNDED OVERLAP CAP (about 10%)` |
| **płaskie światło, czarny tusz** | światło dodaje gra (L12); wypalone cienie gryzą się z plamą lampy | `Flat, even, neutral lighting`, płomienie bez poświaty |
| **wysoka rozdzielczość, bez napisów** | postać na karcie miała ~325 px, kilof rozmyty po powiększeniu | `at least 2048 px`, `no text, no letters, no numbers` |
| części w **tej samej skali** co wzór | wymienne hełmy, stroje i narzędzia muszą pasować do jednego ciała | `SAME SCALE as each other and as the attached reference` |
| **bez imion w promptach** | generator lubi wypisywać imiona na obrazie | postać opisana stałym opisem (§5), nie imieniem |

## 3. Blok stylu (wspólny, do wklejania)
Ten blok otwiera każdy prompt (jest już w środku każdego bloku w plikach grup). Do własnych promptów kopiuj go w całości:

```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

DWARF PROPORTIONS: about 3.4 heads tall without headgear (about 1.3 m); very broad shoulders; barrel-shaped torso; short sturdy legs (about a quarter of the height); oversized hands (a hand is about a third of the head height) and big heavy boots; large expressive nose; heavy brows.
```

## 4. Szablony
Nawiasy `[...]` wypełnij; reszta bez zmian. Gotowe prompty w plikach grup są z tych szablonów złożone.

### 4.1 Karta tożsamości postaci (zawsze pierwsza)
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

DWARF PROPORTIONS: about 3.4 heads tall without headgear (about 1.3 m); very broad shoulders; barrel-shaped torso; short sturdy legs (about a quarter of the height); oversized hands (a hand is about a third of the head height) and big heavy boots; large expressive nose; heavy brows.

SUBJECT: CHARACTER: [stały opis postaci z §5 — wygląd, twarz, broda/włosy, nakrycie głowy, strój z kolorami HEX, broń/regalia]

SHEET RULES (character identity sheet, the master reference for all later sheets):
- Background: solid flat magenta #FF00FF, perfectly flat; no paper, no white borders, no tabs.
- Show the SAME character four times, side by side with generous space, no overlaps: (1) full body SIDE VIEW facing RIGHT, standing relaxed, arms slightly away from the body; (2) full body FRONT view; (3) full body BACK view; (4) head-and-shoulders bust in 3/4 view turned to the right. Figures 1-3 at exactly the same scale, feet on one invisible ground line.
- Flat, even, neutral lighting: no cast shadows, no rim light, no glow on the background.
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.
```

### 4.2 Karta części postaci (wycinanka; zgodna z rigiem 26 kości)
Karta A = głowa, nakrycie, broda, tułów, biodra, poły przód/tył, ramię, przedramię (+ elementy pleców). Karta B = dłonie (otwarta, chwyt z otworem,
luźna), udo, łydka, but, narzędzia i rekwizyty postaci. Maks. ~16 części na obraz — przy większej liczbie generator zaczyna łączyć części.
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

DWARF PROPORTIONS: about 3.4 heads tall without headgear (about 1.3 m); very broad shoulders; barrel-shaped torso; short sturdy legs (about a quarter of the height); oversized hands (a hand is about a third of the head height) and big heavy boots; large expressive nose; heavy brows.

SUBJECT: CHARACTER (exactly as in the attached identity sheet): [stały opis z §5]

SHEET RULES (2D cut-out animation part sheet, puppet rig parts):
- Background: solid flat magenta #FF00FF filling the whole image, perfectly flat (no paper, no texture, no vignette, no shadow, no glow on it).
- NO white borders, NO paper-doll tabs, NO sticker outline, NO cut lines, NO drop shadows.
- Every part drawn SEPARATELY with generous empty background between parts; parts never touch or overlap.
- SIDE VIEW (profile) facing RIGHT unless a part says otherwise; all parts at the SAME SCALE as each other and as the attached reference.
- Each part COMPLETE, including areas normally hidden behind other parts (under the beard, under the arm, under the belt, behind the shield).
- Joint ends extend past the joint with a ROUNDED OVERLAP CAP (about 10% of the part length) so the part can rotate without gaps; upper arm and forearm are ALWAYS separate parts with a rounded cap at the elbow; thigh and shin separate with a rounded cap at the knee.
- Flat, even, neutral lighting: no cast shadows, no rim light, no coloured light; shading only with black ink lines and slight inner tone.
- Flames and glowing things are drawn as solid shapes without halo or glow (the game adds the glow).
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.

PARTS (each drawn separately):
1. head in profile WITHOUT beard and WITHOUT headgear: [twarz]; whole skull and ear visible, rounded neck cap at the bottom
2. headgear alone, profile, with its inner back edge visible so it fits on part 1: [nakrycie głowy]
3. beard alone with moustache, complete (also the part normally pressed against the chest): [broda]
4. torso WITHOUT head, WITHOUT beard and WITHOUT arms, full chest visible, rounded neck stub and rounded shoulder sockets: [tułów]
5. hips / seat of the trousers just below the belt, rounded top cap
6. front flap of the lower garment alone, hanging straight down: [poła przód]
7. back flap of the lower garment alone, hanging straight down: [poła tył]
8. upper arm (near side) with sleeve, rounded caps at shoulder and elbow: [rękaw górny]
9. forearm (near side) with sleeve and cuff, rounded cap at the elbow, rounded wrist end: [rękaw dolny]
```

### 4.3 Karta stroju roli (modułowa: bez głowy i dłoni)
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

DWARF PROPORTIONS: about 3.4 heads tall without headgear (about 1.3 m); very broad shoulders; barrel-shaped torso; short sturdy legs (about a quarter of the height); oversized hands (a hand is about a third of the head height) and big heavy boots; large expressive nose; heavy brows.

SUBJECT: OUTFIT ONLY (no head, no hands) for [a male dwarf / a female dwarf (no beard)] working as: [rola]. The outfit fits the standard dwarf body of the attached sheets.

SHEET RULES (2D cut-out animation part sheet, puppet rig parts):
- Background: solid flat magenta #FF00FF filling the whole image, perfectly flat (no paper, no texture, no vignette, no shadow, no glow on it).
- NO white borders, NO paper-doll tabs, NO sticker outline, NO cut lines, NO drop shadows.
- Every part drawn SEPARATELY with generous empty background between parts; parts never touch or overlap.
- SIDE VIEW (profile) facing RIGHT unless a part says otherwise; all parts at the SAME SCALE as each other and as the attached reference.
- Each part COMPLETE, including areas normally hidden behind other parts (under the beard, under the arm, under the belt, behind the shield).
- Joint ends extend past the joint with a ROUNDED OVERLAP CAP (about 10% of the part length) so the part can rotate without gaps; upper arm and forearm are ALWAYS separate parts with a rounded cap at the elbow; thigh and shin separate with a rounded cap at the knee.
- Flat, even, neutral lighting: no cast shadows, no rim light, no coloured light; shading only with black ink lines and slight inner tone.
- Flames and glowing things are drawn as solid shapes without halo or glow (the game adds the glow).
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.

PARTS (each drawn separately):
1. torso WITHOUT head and WITHOUT arms, full chest visible, rounded neck stub and rounded shoulder sockets: [tułów]
2. hips / seat of the trousers just below the belt, rounded top cap
3. front flap of the lower garment alone, hanging straight: [poła przód]
4. back flap of the lower garment alone, hanging straight: [poła tył]
5. upper arm (near side), rounded caps at shoulder and elbow: [rękaw górny]
6. forearm (near side) with cuff, rounded cap at the elbow, rounded wrist end (no hand): [rękaw dolny]
7. thigh, rounded caps at hip and knee: [nogawki]
8. shin with boot top, rounded cap at the knee: [nogawki]
9. boot alone, profile facing right: [but]
```

### 4.4 Karta wzorcowa i karta części stworzenia
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

SUBJECT: CREATURE: [stały opis stworzenia: rozmiar względem krasnoluda, budowa, sierść/łuska, kolory HEX, oczy, znaki szczególne]

SHEET RULES (creature reference sheet, the master reference for its part sheet):
- Background: solid flat magenta #FF00FF, perfectly flat; no paper, no tabs, no borders.
- The SAME creature shown in these poses, side by side, all SIDE VIEW facing RIGHT unless stated, same scale, a small standing dwarf silhouette (1.3 m, plain dark ink fill) at the far left for scale, generous space, no overlaps:
1. [poza spoczynkowa]
2. [ruch]
3. [atak]
4. [śmierć]
- Flat, even lighting; no cast shadows, no glow on the background.
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.
```

```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

SUBJECT: CREATURE (exactly as in the attached reference sheet): [stały opis]

SHEET RULES (2D cut-out animation part sheet, puppet rig parts):
- Background: solid flat magenta #FF00FF filling the whole image, perfectly flat (no paper, no texture, no vignette, no shadow, no glow on it).
- NO white borders, NO paper-doll tabs, NO sticker outline, NO cut lines, NO drop shadows.
- Every part drawn SEPARATELY with generous empty background between parts; parts never touch or overlap.
- SIDE VIEW (profile) facing RIGHT unless a part says otherwise; all parts at the SAME SCALE as each other and as the attached reference.
- Each part COMPLETE, including areas normally hidden behind other parts (under the beard, under the arm, under the belt, behind the shield).
- Joint ends extend past the joint with a ROUNDED OVERLAP CAP (about 10% of the part length) so the part can rotate without gaps; upper arm and forearm are ALWAYS separate parts with a rounded cap at the elbow; thigh and shin separate with a rounded cap at the knee.
- Flat, even, neutral lighting: no cast shadows, no rim light, no coloured light; shading only with black ink lines and slight inner tone.
- Flames and glowing things are drawn as solid shapes without halo or glow (the game adds the glow).
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.

PARTS (each drawn separately):
1. head with upper jaw and ears, mouth closed line, rounded neck cap: [głowa]
2. lower jaw alone (so the mouth can open), rounded hinge cap: [żuchwa]
3. front body: neck, chest and shoulders without legs, rounded caps: [przód tułowia]
4. rear body: belly, hips and haunches without legs, rounded cap where it overlaps the front body: [tył tułowia]
5. tail alone, rounded root cap: [ogon]
6. front leg upper part (near side), rounded caps at shoulder and elbow: [przednia noga góra]
7. front leg lower part with paw (near side), rounded cap at the elbow: [przednia noga dół]
8. hind leg thigh (near side), rounded caps at hip and hock: [udo tylne]
9. hind leg lower part with paw (near side), rounded cap at the hock: [tylna noga dół]
```
Dla stworzeń bez czterech nóg (nietoperz, pająk, węgorz, śluzowiec, golem) lista części jest w prompcie danego stworzenia: segmenty ciała, skrzydła, odnóża, szczęki.

### 4.5 Arkusz ikon w siatce (6–12 obiektów na obraz)
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

SHEET RULES (inventory icons):
- Exactly 9 separate objects arranged in a 3 x 3 grid of equal invisible square cells (no frames, no cell borders, no dividing lines); each object centred in its own cell, filling about 75% of the cell, with clear empty margin around it.
- Background: solid flat magenta #FF00FF, perfectly flat.
- Every object in a clear readable view (3/4 view from slightly above; long tools and weapons placed diagonally, handle lower-left, head upper-right); chunky readable silhouette that still reads at 64 px; one dominant colour per object; thick closed ink outline.
- Soft painted shading inside the ink, light from the upper left; no cast shadow and no glow on the background.
- Order of the objects: left to right, top to bottom, exactly as listed.
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.

OBJECTS (in this order):
1. [obiekt 1: nazwa robocza + opis wyglądu]
2. [obiekt 2]
3. [obiekt 3]
4. [obiekt 4]
5. [obiekt 5]
6. [obiekt 6]
7. [obiekt 7]
8. [obiekt 8]
9. [obiekt 9]
```

### 4.6 Portrety do dialogów (4 miny na obraz)
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

DWARF PROPORTIONS: about 3.4 heads tall without headgear (about 1.3 m); very broad shoulders; barrel-shaped torso; short sturdy legs (about a quarter of the height); oversized hands (a hand is about a third of the head height) and big heavy boots; large expressive nose; heavy brows.

SUBJECT: CHARACTER (exactly as in the attached identity sheet): [stały opis]

SHEET RULES (dialogue portraits):
- 4 head-and-shoulders portraits of the SAME character in a 2 x 2 grid, all the same size and framing (from the top of the headgear to mid-chest), 3/4 view turned to the RIGHT, eye level, generous space between them.
- Only the facial expression and a slight head tilt change; clothing, headgear, hair, beard, scars and colours stay IDENTICAL.
- Background: solid flat magenta #FF00FF, perfectly flat; no frames, no borders, no vignette.
- Gentle illustrated light from the upper left, soft warm lamp tone on the face; no rim light, no glow on the background.
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.

EXPRESSIONS (left to right, top to bottom):
1. [mina 1]
2. [mina 2]
3. [mina 3]
4. [mina 4]
```

### 4.7 Budowla / rekwizyt (DO DECYZJI: kod czy obraz)
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

SUBJECT: BUILDING: [nazwa funkcjonalna, wymiar w kaflach, bryła, materiały, detale pracy]

SHEET RULES (building / prop elevation for a 2.5D side-view colony):
- Orthographic FRONT ELEVATION as seen in a cut-away cross-section of a mountain colony (no perspective, no isometric view), standing on one flat invisible ground line; the object fills most of the image width.
- Background: solid flat magenta #FF00FF, perfectly flat (no rock wall behind it, no floor, no paper).
- Moving or animated pieces (fire, smoke puffs, wheels, levers, doors, bellows, steam) drawn AGAIN SEPARATELY on the right side of the sheet so they can be animated; flames as solid shapes without glow.
- Scale hint: a dwarf is 1.3 m tall; 1 tile = 1 m.
- Flat, even lighting, no cast shadows on the background.
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.

SEPARATE ANIMATION PIECES (drawn on the right side):
1. [ogień / dym / koło / drzwi — osobno do animacji]
```

### 4.8 Symbole interfejsu (DO DECYZJI) i ilustracja pełna
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

SHEET RULES (game interface symbols):
- Exactly 6 separate symbols in a 3 x 2 grid of equal invisible square cells, each centred, filling about 70% of the cell.
- Background: solid flat magenta #FF00FF, perfectly flat.
- Each symbol: a simple, bold, instantly readable pictogram drawn in the same hand-inked style (thick closed ink outline, two or three flat muted colours, one warm accent), front view, readable at 32 px; no tiny details.
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.

SYMBOLS (in this order):
1. [symbol 1]
2. [symbol 2]
3. [symbol 3]
4. [symbol 4]
5. [symbol 5]
6. [symbol 6]
```

```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details on man-made things only (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

SUBJECT: [scena: kto, gdzie, co się dzieje, światło, nastrój; przekrój góry, ciepłe lampy na zimnej skale]

SHEET RULES (full illustration):
- A finished illustration, aspect ratio 16:9, painted to the edges (no magenta background here).
- Composition readable as a cross-section side view of the mountain where it fits; warm lamp light against cold dark rock, deep values (slightly darker than a typical storybook), strong silhouettes.
- High resolution (at least 2048 px on the long edge), crisp clean edges. No text, no letters, no numbers, no labels, no arrows, no grid, no guide lines, no frames, no watermark, no signature.
```

## 5. Spójność postaci (ta sama twarz i strój na kolejnych kartach)
1. **Karta tożsamości najpierw.** Dla każdej nazwanej postaci pierwszą kartą jest tożsamość (bok w prawo, przód, tył, popiersie 3/4).
   Właściciel wybiera jedną wersję — to **wzorzec** postaci na całą produkcję.
2. **Wzorzec zawsze w załączniku.** Każda kolejna karta tej postaci (części A i B, twarze, portrety, ilustracje) idzie z dołączonym wzorcem;
   kartę B generuj z dołączonymi wzorcem **i** kartą A (ta sama skala i kolory).
3. **Stały opis słowo w słowo.** Opis postaci (tabela niżej, pełny tekst w promptach) wklejany bez zmian — zmiana jednego przymiotnika potrafi zmienić twarz.
4. **Jedna rozmowa na postać.** Kolejne karty jednej postaci generuj w tej samej rozmowie Gemini. Gdy model zaczyna dryfować
   (inny nos, inny kolor brody, inna liczba guzików) — **nowa rozmowa** z dołączonym wzorcem, a nie poprawki w starej.
5. **Kolory w HEX i liczby w opisie** (trzy warkocze, trzy pierścienie, sześć rozet) — generator trzyma je lepiej niż „ciemnoczerwony”.
6. **Skala przez załącznik.** Stroje, nakrycia głowy i narzędzia generuj z dołączoną kartą głów/ciała (G1-P05, G1-P09), żeby pasowały do jednego rigu.
7. **Kontrola po wygenerowaniu** (zespół, przed cięciem): porównanie z wzorcem — kształt nosa, oczy i blizny, broda (kolor, długość, liczba warkoczy),
   nakrycie głowy, haft, liczba i kolor guzików, proporcje 3,4 głowy. Rozjazd = karta odrzucona, nie łatana.
8. **Modułowość tłumu:** głowy (G1-P05/P07) × brody (G1-P06) × nakrycia (G1-P10) × stroje ról (G1-P12…P29) × akcenty stanu (G1-P11).
   Tłum nie potrzebuje kart tożsamości — wystarczy, że wszystkie moduły mają tę samą skalę i ten sam kąt profilu.

**Stałe opisy postaci (wpisane w prompty):**
| Postać | Gdzie wzorzec | Najważniejsze cechy do kontroli |
|---|---|---|
| gostomir | G1-P01 | ślepe lewe oko z blizną, biała broda w 3 warkoczach × 3 żelazne pierścienie, hełm z koroną i kitą karmazynową, żupan `#5A2E2A`, Młot Pamięci z krążkiem |
| dzierzko | G1-W01 | najszersze barki, przygarbiony, blizna od oparzenia na prawym policzku, szare płótno bez akcentu, tarcza z wypaloną „8” |
| ludmir | G1-W04 | okulary, broda-łopata z mosiężnym koralikiem, płaszcz `#344A40` z kieszonkami na wagi, laska z ołowianą gałką |
| cichoslaw | G1-W07 | łysina z wiankiem siwych włosów, cienka broda za pasem, szara szata z białym kołnierzem, kamerton |
| swietoslawa | G3-S01 | najprostsza postawa, warkocze wokół głowy pod srebrnym diademem, płaszcz `#6A3436` do ziemi, sztylet |
| wolf | G1-S01 | szaro-bura sierść z ciemnym siodłem, kryza na szyi, bursztynowe oczy, blizny na pysku |
| bogna | G1-U01 | kandydatka na Ucznia Lampy: piegi, zadarty nos, rudy warkocz z brązowym pierścieniem, strój hajerki `#7E6446`, kitka ochrowa |
| radosz | G1-U06 | kandydat na Ucznia Lampy: zapadnięte policzki, czarna broda z jednym warkoczykiem, szare płótno zastawnego, łuczywo |
| wszebor | G1-U11 | kandydat na Ucznia Lampy: bardzo młody, duże uszy, meszek brody, szata nowicjusza do kolan z białym sznurkiem |
| warzyk | G1-U16 | okrągły jak beczka, łysy, ogromne siwe wąsy i rozwidlona broda, czerwony nos, fartuch, warząchew, baryłka |
| wilga | G3-T01 | wysoka i smukła (1,55 m), boso, warkocze z korzeniami i bursztynem `#E0A030`, kij z porożem 1,7 m, mech `#4E5636` |
| bolko | G3-T06 | najwęższy (1,2 m), czapka na bakier, jedyny czerwony szal `#B0302A`, torba na dokumenty na ukos |
| mirosz | G3-T11 | najszerszy i najokrąglejszy, łysy, broda w węzeł, ślad po oderwanym naszyciu, atrament `#2A3A6A`, dwa toporki na plecach |
| iskra | G3-T16 | gnomka 0,95 m, gogle z PIĘCIOMA soczewkami, rude włosy związane drutem, patyna `#3E6A62`, fioletowa bańka (tło zielone) |
| drahomira | G3-T21 | sylwetka-kolumna 1,45 m, krótkie siwe włosy, szata do ziemi z pierścieniami fal, pięć kamertonów |
| zarko | G3-T26 | szara skóra `#8A8580`, oczy-żar `#FF7A2A`, nagi tors w bliznach, rozbita obroża, młot z obsydianu — wzorzec Popielnych |
| magda | G3-N01 | mała, zgarbiona, mleczne oczy, warstwy chust, pęk kluczy, laska |
| popielni / Popielica / Popiela | G4-F01, F05, F08 | cechy ludu z karty Żarka; Popielica: łysa, korona z odłamków obsydianu; Popiela: kaptur zwiadowcy, blizny od piły na dłoniach |
| odźwierny | G4-B07 | 3 m, czarny łupek bez spoin, żyły lśnitu `#6FF0FF`, twarz bez rysów, klucz-pierścień |
| raróg | G4-R01 | czarny płomień z purpurowo-karmazynową obwódką, szkielet z czarnego złota z kajdanami, płachty popiołu w górę, ~20× wzrost krasnoluda (tło zielone) |

## 5a. Najkrótsza ścieżka do M4 (kolejność na start)
1. **G1-P01** Gostomir — tożsamość → **G1-P02, P03, P04** (części i twarze) → **G1-R01, R02** (portrety).
2. **G1-P05, P06, P07, P09** (głowy, brody, dłonie) → **G1-P10** (nakrycia) → **G1-P12, P13** (hajer ♂/♀) i **G1-P28** (zastawny ♂).
3. **G1-U01…U14** (trzej kandydaci na Ucznia Lampy: tożsamość, części, portrety 1/2) → **G1-W01…W03** (Dzierżko, świadek zawału) → **G1-S01, S02** (wilk) → **G1-E01, E04, E05** (narzędzia, ładunki, światła).
4. **G1-I01** jako wzorzec ikon → pozostałe arkusze G1-I.
5. Reszta G1 (P1) przed startem M4; G1-D… dopiero po decyzji „kod czy obraz”.

## 6. Checklista jakości obrazu (przed zapisaniem)
- [ ] tło jednolite magenta (lub zielone, gdy prompt tak mówi), bez faktury, winiety i cieni; brak białych zakładek i obwódek
- [ ] liczba części / ikon zgodna z listą; nic się nie styka ani nie nachodzi
- [ ] profil w prawo; ramię i przedramię osobno; zaokrąglone zakładki w stawach; części kompletne w miejscach zasłoniętych
- [ ] kontur zamknięty wokół każdej części; płaskie światło; płomienie bez poświaty
- [ ] zero napisów, cyfr, podpisów i znaków wodnych (wyjątek: wypalona „8” na tarczy Dzierżka)
- [ ] postać zgodna z wzorcem (§5 pkt 7); skala zgodna z załączoną kartą
- [ ] co najmniej 2048 px na dłuższym boku (jeśli Gemini daje mniej — powiększenie bezstratne przed cięciem, zanotować w nazwie pliku `-up2x`)

## 7. Grupy wg harmonogramu
Grupy idą za `docs/team/PRODUCTION.md`: M4 pionowy wycinek → M5 pełna progresja → M6 drużyna i finał → M7 szlif.
Priorytety: **P0** blokuje kamień milowy · **P1** potrzebne w kamieniu milowym · **P2** wzbogaca · **P3** opcjonalne.
Kolumna „obrazy” liczy obrazy zaakceptowane. Wiersze **DO DECYZJI** dotyczą rzeczy, które dziś robi kod (budowle, rekwizyty, UI, tła) —
liczone osobno; generować dopiero po decyzji właściciela (albo jako koncept dla zespołu).

### G1 — Pionowy wycinek M4 / samouczek · M4
Gostomir jako postać gracza, role startowe ♂/♀, świadkowie zawału, wilki, narzędzia startowe, ikony wszystkiego z poziomów 0–1 (Podgórze, Wapienne Progi — produkcja do brązu).

| id | co | format | obrazy | priorytet | plik |
|---|---|---|---|---|---|
| G1-P01 | Gostomir — karta tożsamości (wzorzec dla wszystkich jego kart) | karta tożsamości | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P02 | Gostomir — karta części A (głowa, hełm, broda, tułów, płaszcz, rękaw) | karta części | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P03 | Gostomir — karta części B (dłonie, nogi, Młot Pamięci) | karta części | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P04 | Gostomir — warianty głowy (śpiew, rozkaz, ból, śmierć) | karta części (twarze) | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P05 | Głowy krasnoludów ♂ — 8 twarzy do tłumu | karta części (głowy) | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P06 | Brody ♂ — 8 kształtów | karta części (brody) | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P07 | Głowy krasnoludek ♀ — 8 twarzy do tłumu | karta części (głowy) | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P08 | Warkocze i fryzury ♀ — 8 części | karta części (włosy) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P09 | Dłonie i obuwie wspólne (gołe, w rękawicach, buty) | karta części | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P10 | Nakrycia głowy ról (9 sylwetek) | karta części (nakrycia) | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P11 | Akcenty stanu i światła na głowie | karta części | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P12 | Strój: hajer (górnik) ♂ | karta części (strój) | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P13 | Strój: hajer (górnik) ♀ | karta części (strój) | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P14 | Strój: cieśla / budowniczy ♂ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P15 | Strój: cieśla / budowniczy ♀ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P16 | Strój: kamieniarz ♂ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P17 | Strój: kamieniarz ♀ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P18 | Strój: hutnik / kowal ♂ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P19 | Strój: hutnik / kowal ♀ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P20 | Strój: tragarz ♂ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P21 | Strój: tragarz ♀ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P22 | Strój: kucharz / piwowar / rolnik ♂ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P23 | Strój: kucharz / piwowar / rolnik ♀ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P24 | Strój: wartownik ♂ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P25 | Strój: wartownik ♀ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P26 | Strój: uczony (kronikarz) ♂ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P27 | Strój: uczony (kronikarz) ♀ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P28 | Strój: zastawny (Ósma Szychta) ♂ | karta części (strój) | 1 | P0 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P29 | Strój: zastawny (Ósma Szychta) ♀ | karta części (strój) | 1 | P1 | [`G1-postacie.md`](G1-postacie.md) |
| G1-P30 | Pancerz skórzany (skórznia + kaptur) jako strój | karta części (strój) | 1 | P2 | [`G1-postacie.md`](G1-postacie.md) |
| G1-W01 | Dzierżko Tarczownik — karta tożsamości | karta tożsamości | 1 | P0 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W02 | Dzierżko — karta części A | karta części | 1 | P0 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W03 | Dzierżko — karta części B | karta części | 1 | P0 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W04 | Ludmir Kruszec — karta tożsamości | karta tożsamości | 1 | P1 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W05 | Ludmir — karta części A | karta części | 1 | P1 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W06 | Ludmir — karta części B | karta części | 1 | P1 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W07 | Brat Cichosław (Strażnik) — karta tożsamości | karta tożsamości | 1 | P1 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W08 | Cichosław — karta części (jedna karta) | karta części | 1 | P1 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-U01 | Bogna Hajerówna (kandydatka na Ucznia Lampy) — karta tożsamości | karta tożsamości | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U02 | Bogna Hajerówna (kandydatka na Ucznia Lampy) — karta części A | karta części | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U03 | Bogna Hajerówna (kandydatka na Ucznia Lampy) — karta części B | karta części | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U04 | Bogna Hajerówna (kandydatka na Ucznia Lampy) — portrety 1/2 | portrety (4) | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U05 | Bogna Hajerówna (kandydatka na Ucznia Lampy) — portrety 2/2 | portrety (4) | 1 | P1 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U06 | Radosz z Ósmej (kandydat na Ucznia Lampy) — karta tożsamości | karta tożsamości | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U07 | Radosz z Ósmej (kandydat na Ucznia Lampy) — karta części A | karta części | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U08 | Radosz z Ósmej (kandydat na Ucznia Lampy) — karta części B | karta części | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U09 | Radosz z Ósmej (kandydat na Ucznia Lampy) — portrety 1/2 | portrety (4) | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U10 | Radosz z Ósmej (kandydat na Ucznia Lampy) — portrety 2/2 | portrety (4) | 1 | P1 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U11 | Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — karta tożsamości | karta tożsamości | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U12 | Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — karta części A | karta części | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U13 | Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — karta części B | karta części | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U14 | Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — portrety 1/2 | portrety (4) | 1 | P0 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U15 | Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — portrety 2/2 | portrety (4) | 1 | P1 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U16 | Stary Warzyk (piwowar i kucharz wyprawy) — karta tożsamości | karta tożsamości | 1 | P1 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U17 | Warzyk — karta części (jedna karta) | karta części | 1 | P1 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-U18 | Warzyk — portrety (4) | portrety (4) | 1 | P1 | [`G1-zaloga.md`](G1-zaloga.md) |
| G1-R01 | Gostomir — portrety 1/2 (spokój, ciepło, śmiech, zmęczenie) | portrety (4) | 1 | P0 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R02 | Gostomir — portrety 2/2 (troska, rozkaz, wina, pożegnanie) | portrety (4) | 1 | P0 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R03 | Dzierżko — portrety 1/2 | portrety (4) | 1 | P0 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R04 | Ludmir — portrety 1/2 | portrety (4) | 1 | P1 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R05 | Cichosław — portrety (4) | portrety (4) | 1 | P1 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R07 | Załoga — 4 anonimowe portrety do szczeknięć | portrety (4) | 1 | P2 | [`G1-portrety.md`](G1-portrety.md) |
| G1-E01 | Narzędzia robocze 1 (kilofy, siekiery, młoty, dłuto, szczypce) | karta części (narzędzia) | 1 | P0 | [`G1-ekwipunek.md`](G1-ekwipunek.md) |
| G1-E02 | Narzędzia robocze 2 (kuchnia, pole, nauka, poszukiwanie) | karta części (narzędzia) | 1 | P1 | [`G1-ekwipunek.md`](G1-ekwipunek.md) |
| G1-E03 | Broń i tarcze startowe | karta części (broń) | 1 | P1 | [`G1-ekwipunek.md`](G1-ekwipunek.md) |
| G1-E04 | Plecy i ładunki (tylnik, plecak, nosidło, niesione towary) | karta części (plecy/ładunek) | 1 | P0 | [`G1-ekwipunek.md`](G1-ekwipunek.md) |
| G1-E05 | Światła noszone i stawiane (kaganek, latarnia, pochodnia, łuczywo) | karta części (światła) | 1 | P0 | [`G1-ekwipunek.md`](G1-ekwipunek.md) |
| G1-S01 | Wilk — karta wzorcowa (pozy i skala) | karta tożsamości stworzenia | 1 | P0 | [`G1-stworzenia.md`](G1-stworzenia.md) |
| G1-S02 | Wilk — karta części | karta części stworzenia | 1 | P0 | [`G1-stworzenia.md`](G1-stworzenia.md) |
| G1-S03 | Wilk — warianty sierści watahy | karta części stworzenia | 1 | P2 | [`G1-stworzenia.md`](G1-stworzenia.md) |
| G1-I01 | Surowce wydobywane Podgórza i Progów | arkusz ikon (9) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-I02 | Dropy Podgórza i Progów (las, zwierzyna, jaskinia) | arkusz ikon (12) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-I03 | Materiały 1/3 (drewno, kamień, skóra, pismo) | arkusz ikon (8) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-I04 | Materiały 2/3 (tkanina, kruszce, kuchnia) | arkusz ikon (8) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-I05 | Materiały 3/3 (brąz i budowa) | arkusz ikon (8) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-I06 | Przedmioty: narzędzia i światła | arkusz ikon (12) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-I07 | Przedmioty: broń i ubiór | arkusz ikon (12) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-I08 | Przedmioty: jedzenie, napoje, opatrunki | arkusz ikon (8) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-I09 | Przedmioty fabularne samouczka | arkusz ikon (9) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
| G1-D01 | Ognisko obozowe (Palenisko L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D02 | Skład skrzyń (Magazyn L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D03 | Legowiska (Kwatery L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D04 | Kozioł stolarski (Stolarnia L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D05 | Poletko (Farma L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D06 | Kącik kronikarza (Sala Wiedzy L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D07 | Palenisko kuchenne (Kuchnia L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D08 | Kadź (Browar L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D09 | Piec glinany (Piec L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D10 | Dymarka (Huta L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D11 | Infrastruktura startowa (drabina, pomost, pochodnia, drzwi, stemple) **(DO DECYZJI)** | rekwizyty (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D12 | Wóz wyprawy (przyjazd, beat 1) **(DO DECYZJI)** | rekwizyt (do decyzji) | 1 | P1 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D13 | Rekwizyty izb (gęste wnętrza) **(DO DECYZJI)** | rekwizyty (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D14 | Nisza chóru i grób króla (Sala Pierwszego Progu) **(DO DECYZJI)** | rekwizyt (do decyzji) | 1 | P1 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D15 | HUD: mierniki postaci i grodu **(DO DECYZJI)** | UI (do decyzji) | 1 | P1 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D16 | UI: rozkazy gracza i Pieśni króla **(DO DECYZJI)** | UI (do decyzji) | 1 | P1 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D17 | UI: ramki i panele **(DO DECYZJI)** | UI (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-D18 | Tło powierzchni: równina Nadrzecza i góra Kuźnica **(DO DECYZJI)** | tło (do decyzji) | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |
| G1-K01 | Klucz nastroju: Podgórze i Wapienne Progi (referencja, nie do gry) *(referencja)* | ilustracja-referencja | 1 | P2 | [`G1-decyzja.md`](G1-decyzja.md) |

**Licznik G1:** 79 obrazów do produkcji + 18 do decyzji (kod czy obraz) + 1 referencyjne = **98**.

### G2 — Akty I–II i ich biomy · M5 (część 1)
Reszta Podgórza i Progów (zwierzyna, nietoperze, gobliny, bossowie Aktu I), Granitowe Korzenie i Grzybowe Groty (stworzenia, bossowie Aktu II), frakcje w tłumie (Korzenni, Waga, Chór, gnomy), sprzęt i ikony poziomów 2–3.

| id | co | format | obrazy | priorytet | plik |
|---|---|---|---|---|---|
| G2-F01 | Korzenni ♂ (myśliwy) — karta tożsamości | karta tożsamości | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F02 | Korzenni ♂ — karta części | karta części | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F03 | Korzenni ♀ (zielarka) — karta tożsamości | karta tożsamości | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F04 | Korzenni ♀ — karta części | karta części | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F05 | Korzenni — głowy (6) i druid w tłumie | karta części (głowy + strój) | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F06 | Bractwo Wagi: kupiec ♂ — strój | karta części (strój) | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F07 | Bractwo Wagi: kupcowa ♀ — strój | karta części (strój) | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F08 | Bractwo Wagi: najemnik / windykator ♂ — strój | karta części (strój) | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F09 | Bractwo Wagi: najemniczka ♀ — strój | karta części (strój) | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F10 | Bractwo Wagi: sztygar (nadzorca) — strój | karta części (strój) | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F11 | Nakrycia głowy 2 (Waga, pompiarz, hełmy poziomów 1–2, maska z filtrem) | karta części (nakrycia) | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F12 | Chór Głębi: śpiewak ♂ — strój | karta części (strój) | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F13 | Chór Głębi: śpiewaczka ♀ — strój | karta części (strój) | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F14 | Pompiarz ♂ — strój (Granitowe Korzenie) | karta części (strój) | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F15 | Pompiarka ♀ — strój | karta części (strój) | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F16 | Gnomy: gnom ♂ — karta tożsamości | karta tożsamości | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F17 | Gnomy: gnom ♂ — karta części | karta części | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F18 | Gnomy: gnomka ♀ — karta tożsamości i części | karta części | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F19 | Gnomy: głowy (8) | karta części (głowy) | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F20 | Gnomy: narzędzia i plecaki | karta części (narzędzia) | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F21 | Gobliny: rabuś — karta tożsamości | karta tożsamości | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F22 | Gobliny: rabuś — karta części | karta części | 1 | P1 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-F23 | Gobliny: kopacz — karta części (wariant) | karta części | 1 | P2 | [`G2-frakcje.md`](G2-frakcje.md) |
| G2-N01 | Gniewko Zastaw (nadsztygar Wagi) — karta tożsamości | karta tożsamości | 1 | P1 | [`G2-npc.md`](G2-npc.md) |
| G2-N02 | Gniewko — karta części | karta części | 1 | P1 | [`G2-npc.md`](G2-npc.md) |
| G2-N03 | Gniewko — portrety (4) | portrety (4) | 1 | P1 | [`G2-npc.md`](G2-npc.md) |
| G2-S01 | Dzik — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S02 | Dzik — karta części | karta części stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S03 | Jeleń — karta wzorcowa | karta wzorcowa stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S04 | Jeleń — karta części | karta części stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S05 | Nietoperz jaskiniowy — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S06 | Nietoperz jaskiniowy — karta części | karta części stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S07 | Szczur skalny — karta wzorcowa | karta wzorcowa stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S08 | Szczur skalny — karta części | karta części stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S09 | Pełzacz jaskiniowy — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S10 | Pełzacz jaskiniowy — karta części | karta części stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S11 | Olbrzymi kret — karta wzorcowa | karta wzorcowa stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S12 | Olbrzymi kret — karta części | karta części stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S13 | Ślepiec — karta wzorcowa | karta wzorcowa stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S14 | Ślepiec — karta części | karta części stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S15 | Olbrzymi pająk — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S16 | Olbrzymi pająk — karta części | karta części stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S17 | Grzybnik — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S18 | Grzybnik — karta części | karta części stworzenia | 1 | P1 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S19 | Śluzowiec — karta wzorcowa | karta wzorcowa stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-S20 | Śluzowiec — karta części | karta części stworzenia | 1 | P2 | [`G2-stworzenia.md`](G2-stworzenia.md) |
| G2-B01 | Wilczy Herszt (boss Podgórza) — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-bossowie.md`](G2-bossowie.md) |
| G2-B02 | Wilczy Herszt (boss Podgórza) — karta części | karta części stworzenia | 1 | P1 | [`G2-bossowie.md`](G2-bossowie.md) |
| G2-B03 | Królowa Nietoperzy (boss Progów) — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-bossowie.md`](G2-bossowie.md) |
| G2-B04 | Królowa Nietoperzy (boss Progów) — karta części | karta części stworzenia | 1 | P1 | [`G2-bossowie.md`](G2-bossowie.md) |
| G2-B05 | Matka Pełzaczy (boss Korzeni) — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-bossowie.md`](G2-bossowie.md) |
| G2-B06 | Matka Pełzaczy (boss Korzeni) — karta części | karta części stworzenia | 1 | P1 | [`G2-bossowie.md`](G2-bossowie.md) |
| G2-B07 | Królowa Pajęczyn (boss Grot) — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G2-bossowie.md`](G2-bossowie.md) |
| G2-B08 | Królowa Pajęczyn (boss Grot) — karta części | karta części stworzenia | 1 | P1 | [`G2-bossowie.md`](G2-bossowie.md) |
| G2-E01 | Narzędzia poziomów 2–3 | karta części (narzędzia) | 1 | P1 | [`G2-ekwipunek.md`](G2-ekwipunek.md) |
| G2-E02 | Broń poziomów 2–3 | karta części (broń) | 1 | P1 | [`G2-ekwipunek.md`](G2-ekwipunek.md) |
| G2-E03 | Kamizela chitynowa — strój | karta części (strój) | 1 | P2 | [`G2-ekwipunek.md`](G2-ekwipunek.md) |
| G2-E04 | Kolczuga — strój | karta części (strój) | 1 | P1 | [`G2-ekwipunek.md`](G2-ekwipunek.md) |
| G2-E05 | Dodatki: buty okute, raki, rękawice kowalskie, plecak z ramą, futrzany płaszcz | karta części | 1 | P2 | [`G2-ekwipunek.md`](G2-ekwipunek.md) |
| G2-I01 | Surowce i dropy Korzeni i Grot 1/2 | arkusz ikon (9) | 1 | P1 | [`G2-ikony.md`](G2-ikony.md) |
| G2-I02 | Dropy Grot 2/2 i trofea bossów Aktów I–II | arkusz ikon (10) | 1 | P1 | [`G2-ikony.md`](G2-ikony.md) |
| G2-I03 | Materiały poziomu 2 (1/2) | arkusz ikon (9) | 1 | P1 | [`G2-ikony.md`](G2-ikony.md) |
| G2-I04 | Materiały poziomu 2 (2/2) | arkusz ikon (8) | 1 | P1 | [`G2-ikony.md`](G2-ikony.md) |
| G2-I05 | Materiały poziomu 3 | arkusz ikon (8) | 1 | P1 | [`G2-ikony.md`](G2-ikony.md) |
| G2-I06 | Przedmioty poziomów 2–3: narzędzia i sprzęt | arkusz ikon (9) | 1 | P1 | [`G2-ikony.md`](G2-ikony.md) |
| G2-I07 | Przedmioty poziomów 2–3: broń i pancerz | arkusz ikon (8) | 1 | P1 | [`G2-ikony.md`](G2-ikony.md) |
| G2-I08 | Przedmioty poziomów 2–3: odzież, pierścień, jedzenie, mikstury | arkusz ikon (8) | 1 | P1 | [`G2-ikony.md`](G2-ikony.md) |
| G2-D01 | Ława kamieniarska (masonry L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D02 | Kowadło (forge L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D03 | Warsztat rzemieślnika (workshop L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D04 | Zielarnia (alchemy L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D05 | Ćwiczebnia (barracks L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D06 | Balista (defense_tower L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D07 | Pompa ręczna (pump_station L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D08 | Koło wodne (power_plant L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D09 | Kołowrót linowy (lift L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D10 | Zajezdnia (rail_depot L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D11 | Posłanie zielarza (infirmary L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D12 | Szynk (tavern L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D13 | Szlifiernia (jeweler L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D14 | Kołowrót wiertniczy (drill_rig L1) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D15 | Kamienne Palenisko (hearth L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D16 | Kamienny skład (storehouse L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D17 | Izby (quarters L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D18 | Kuchnia (kitchen L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D19 | Browar (brewery L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D20 | Grzybnia (farm L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D21 | Stolarnia (carpentry L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D22 | Kamieniarnia (masonry L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D23 | Wapiennik (kiln L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D24 | Wielki piec (smelter L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D25 | Kuźnia (forge L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D26 | Pracownia mechanizmów (workshop L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D27 | Laboratorium (alchemy L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D28 | Biblioteka (lore_hall L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D29 | Koszary (barracks L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D30 | Balista powtarzalna (defense_tower L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D31 | Pompa tłokowa (pump_station L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D32 | Maszyna parowa (power_plant L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D33 | Winda zębata (lift L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D34 | Stacja z dźwigiem (rail_depot L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D35 | Lecznica (infirmary L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D36 | Karczma (tavern L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D37 | Pracownia jubilerska (jeweler L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D38 | Wiertło parowe (drill_rig L2) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D39 | Infrastruktura poziomów 1–3 (1/2) **(DO DECYZJI)** | rekwizyty (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-D40 | Infrastruktura poziomów 1–3 (2/2) **(DO DECYZJI)** | rekwizyty (do decyzji) | 1 | P3 | [`G2-decyzja.md`](G2-decyzja.md) |
| G2-K01 | Klucz nastroju: Granitowe Korzenie i Grzybowe Groty (referencja) *(referencja)* | ilustracja-referencja | 1 | P2 | [`G2-decyzja.md`](G2-decyzja.md) |

**Licznik G2:** 67 obrazów do produkcji + 40 do decyzji (kod czy obraz) + 1 referencyjne = **108**.

### G3 — Towarzysze i drużyna · M6
Pozostali towarzysze (pełne karty), drugie zestawy portretów, formy druidzkie Wilgi, postacie drugoplanowe misji lojalnościowych.

| id | co | format | obrazy | priorytet | plik |
|---|---|---|---|---|---|
| G3-S01 | Świętosława Gostomirówna — karta tożsamości | karta tożsamości | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-S02 | Świętosława — karta części A | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-S03 | Świętosława — karta części B | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-S04 | Świętosława — portrety 1/2 | portrety (4) | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T01 | Wilga z Kręgu Korzeni — karta tożsamości | karta tożsamości | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T02 | Wilga z Kręgu Korzeni — karta części A | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T03 | Wilga z Kręgu Korzeni — karta części B | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T04 | Wilga z Kręgu Korzeni — portrety 1/2 | portrety (4) | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T05 | Wilga z Kręgu Korzeni — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T06 | Bolko Ćwik — karta tożsamości | karta tożsamości | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T07 | Bolko Ćwik — karta części A | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T08 | Bolko Ćwik — karta części B | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T09 | Bolko Ćwik — portrety 1/2 | portrety (4) | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T10 | Bolko Ćwik — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T11 | Mirosz zwany Kaligrafem — karta tożsamości | karta tożsamości | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T12 | Mirosz zwany Kaligrafem — karta części A | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T13 | Mirosz zwany Kaligrafem — karta części B | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T14 | Mirosz zwany Kaligrafem — portrety 1/2 | portrety (4) | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T15 | Mirosz zwany Kaligrafem — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T16 | Iskra Zębatka — karta tożsamości | karta tożsamości | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T17 | Iskra Zębatka — karta części A | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T18 | Iskra Zębatka — karta części B | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T19 | Iskra Zębatka — portrety 1/2 | portrety (4) | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T20 | Iskra Zębatka — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T21 | Drahomira z Chóru Głębi — karta tożsamości | karta tożsamości | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T22 | Drahomira z Chóru Głębi — karta części A | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T23 | Drahomira z Chóru Głębi — karta części B | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T24 | Drahomira z Chóru Głębi — portrety 1/2 | portrety (4) | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T25 | Drahomira z Chóru Głębi — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T26 | Żarko z Popielnych — karta tożsamości | karta tożsamości | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T27 | Żarko z Popielnych — karta części A | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T28 | Żarko z Popielnych — karta części B | karta części | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T29 | Żarko z Popielnych — portrety 1/2 | portrety (4) | 1 | P0 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T30 | Żarko z Popielnych — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T31 | Dzierżko Tarczownik — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T32 | Ludmir Kruszec — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-T33 | Świętosława Gostomirówna — portrety 2/2 | portrety (4) | 1 | P1 | [`G3-druzyna.md`](G3-druzyna.md) |
| G3-W01 | Wilga: forma — Niedźwiedź (karta wzorcowa) | karta wzorcowa stworzenia | 1 | P1 | [`G3-formy.md`](G3-formy.md) |
| G3-W02 | Wilga: forma — Niedźwiedź (karta części) | karta części stworzenia | 1 | P1 | [`G3-formy.md`](G3-formy.md) |
| G3-W03 | Wilga: forma — Kret (karta wzorcowa) | karta wzorcowa stworzenia | 1 | P1 | [`G3-formy.md`](G3-formy.md) |
| G3-W04 | Wilga: forma — Kret (karta części) | karta części stworzenia | 1 | P1 | [`G3-formy.md`](G3-formy.md) |
| G3-W05 | Wilga: forma — Nietoperz (karta wzorcowa) | karta wzorcowa stworzenia | 1 | P1 | [`G3-formy.md`](G3-formy.md) |
| G3-W06 | Wilga: forma — Nietoperz (karta części) | karta części stworzenia | 1 | P1 | [`G3-formy.md`](G3-formy.md) |
| G3-W07 | Wilga: forma — Salamandra (karta wzorcowa) | karta wzorcowa stworzenia | 1 | P1 | [`G3-formy.md`](G3-formy.md) |
| G3-W08 | Wilga: forma — Salamandra (karta części) | karta części stworzenia | 1 | P1 | [`G3-formy.md`](G3-formy.md) |
| G3-W09 | Przemiana druidzka — elementy efektu | karta części (efekt) | 1 | P2 | [`G3-formy.md`](G3-formy.md) |
| G3-N01 | Ślepa Magda — karta tożsamości | karta tożsamości | 1 | P1 | [`G3-npc.md`](G3-npc.md) |
| G3-N02 | Ślepa Magda — karta części | karta części | 1 | P1 | [`G3-npc.md`](G3-npc.md) |
| G3-N03 | Ślepa Magda — portrety (4) | portrety (4) | 1 | P1 | [`G3-npc.md`](G3-npc.md) |
| G3-N04 | Stary Bór w formie niedźwiedzia — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G3-npc.md`](G3-npc.md) |
| G3-N05 | Stary Bór — karta części | karta części stworzenia | 1 | P1 | [`G3-npc.md`](G3-npc.md) |
| G3-N06 | Stary Bór jako druid (portret z pamięci, Krążek) | portrety (4) | 1 | P2 | [`G3-npc.md`](G3-npc.md) |

**Licznik G3:** 52 obrazów do produkcji + 0 do decyzji (kod czy obraz) + 0 referencyjne = **52**.

### G4 — Głębokie biomy, bossowie, Raróg · M5 (część 2) + M6
Zatopione i Kryształowe Głębie, Pas Magmy, Prastare Głębiny, Serce Góry: stworzenia, bossowie, Odźwierny, Popielni, Raróg; sprzęt i ikony poziomów 4–8.

| id | co | format | obrazy | priorytet | plik |
|---|---|---|---|---|---|
| G4-F01 | Popielni ♂ (górnik żarytu) — karta tożsamości | karta tożsamości | 1 | P1 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F02 | Popielni ♂ — karta części | karta części | 1 | P1 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F03 | Popielni ♀ — karta tożsamości i części | karta części | 1 | P2 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F04 | Popielni — głowy (6) i kapłan Żaru | karta części (głowy + strój) | 1 | P2 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F05 | Matka Popielica — karta tożsamości | karta tożsamości | 1 | P1 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F06 | Matka Popielica — karta części i portrety | karta części | 1 | P1 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F07 | Matka Popielica — portrety (4) | portrety (4) | 1 | P1 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F08 | Popiela — karta tożsamości | karta tożsamości | 1 | P1 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F09 | Popiela — karta części | karta części | 1 | P1 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F10 | Popiela — portrety (4) | portrety (4) | 1 | P1 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F11 | Poseł księcia Nadrzecza (człowiek) — karta tożsamości | karta tożsamości | 1 | P2 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F12 | Poseł Nadrzecza — karta części i portrety | karta części | 1 | P2 | [`G4-ludy.md`](G4-ludy.md) |
| G4-F13 | Ciszomir — echo głosu w pieczęci (portret widmowy) | portrety (4) | 1 | P2 | [`G4-ludy.md`](G4-ludy.md) |
| G4-S01 | Węgorz głębinowy — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S02 | Węgorz głębinowy — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S03 | Topielec — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S04 | Topielec — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S05 | Krab skalny — karta wzorcowa | karta wzorcowa stworzenia | 1 | P2 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S06 | Krab skalny — karta części | karta części stworzenia | 1 | P2 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S07 | Golem kryształowy — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S08 | Golem kryształowy — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S09 | Mroźna ćma — karta wzorcowa | karta wzorcowa stworzenia | 1 | P2 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S10 | Mroźna ćma — karta części | karta części stworzenia | 1 | P2 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S11 | Troll jaskiniowy — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S12 | Troll jaskiniowy — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S13 | Salamandra — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S14 | Salamandra — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S15 | Ognisty chochlik — karta wzorcowa | karta wzorcowa stworzenia | 1 | P2 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S16 | Ognisty chochlik — karta części | karta części stworzenia | 1 | P2 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S17 | Robak magmowy — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S18 | Robak magmowy — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S19 | Upiór — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S20 | Upiór — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S21 | Prastary konstrukt — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S22 | Prastary konstrukt — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S23 | Cieniostwór — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-S24 | Cieniostwór — karta części | karta części stworzenia | 1 | P1 | [`G4-stworzenia.md`](G4-stworzenia.md) |
| G4-B01 | Lewiatan Jeziora — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-B02 | Lewiatan Jeziora — karta części | karta części stworzenia | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-B03 | Kryształowy Kolos — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-B04 | Kryształowy Kolos — karta części | karta części stworzenia | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-B05 | Pradawny Robak Magmowy — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-B06 | Pradawny Robak Magmowy — karta części | karta części stworzenia | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-B07 | Odźwierny (Strażnik Ruin, ostatni Ociosany) — karta wzorcowa | karta wzorcowa stworzenia | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-B08 | Odźwierny (Strażnik Ruin, ostatni Ociosany) — karta części | karta części stworzenia | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-B09 | Odźwierny — portrety (4) | portrety (4) | 1 | P1 | [`G4-bossowie.md`](G4-bossowie.md) |
| G4-R01 | Raróg — karta wzorcowa (skala vs krasnolud) | karta wzorcowa | 1 | P0 | [`G4-rarog.md`](G4-rarog.md) |
| G4-R02 | Raróg — karta części A (głowa, tułów, kajdany) | karta części | 1 | P0 | [`G4-rarog.md`](G4-rarog.md) |
| G4-R03 | Raróg — karta części B (ramiona, dłonie, płachty popiołu) | karta części | 1 | P0 | [`G4-rarog.md`](G4-rarog.md) |
| G4-R04 | Czarny płomień — elementy efektu | karta części (efekt) | 1 | P1 | [`G4-rarog.md`](G4-rarog.md) |
| G4-R05 | Raróg — trzy fazy walki (ilustracja kluczowa) | ilustracja | 1 | P2 | [`G4-rarog.md`](G4-rarog.md) |
| G4-E01 | Nakrycia głowy 3 (nurek, mróz, żar, adamant, kryształowy filtr) | karta części (nakrycia) | 1 | P1 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-E02 | Zbroja płytowa — strój | karta części (strój) | 1 | P1 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-E03 | Zbroja adamantowa — strój | karta części (strój) | 1 | P2 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-E04 | Strój ze skóry węgorza (nurek) — strój | karta części (strój) | 1 | P1 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-E05 | Ocieplany kubrak i pancerz z rdzeniem mrozu — stroje | karta części (strój) | 1 | P1 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-E06 | Szata z łuski salamandry — strój | karta części (strój) | 1 | P1 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-E07 | Narzędzia i światła poziomów 4–7 | karta części (narzędzia) | 1 | P1 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-E08 | Broń poziomów 4–7 | karta części (broń) | 1 | P1 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-E09 | Plecy i ozdoby: nosidło parowe, płaszcz run, amulety | karta części | 1 | P2 | [`G4-ekwipunek.md`](G4-ekwipunek.md) |
| G4-I01 | Surowce głębin 1/2 (sól, kruszce, klejnoty) | arkusz ikon (9) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I02 | Surowce głębin 2/2 i dropy Zatopionych | arkusz ikon (8) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I03 | Dropy Kryształowych, Magmy i Prastarych | arkusz ikon (9) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I04 | Dropy prastare i trofea bossów głębin | arkusz ikon (8) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I05 | Materiały poziomu 4 | arkusz ikon (8) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I06 | Materiały poziomu 5 | arkusz ikon (9) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I07 | Materiały poziomu 6 i Klucz Serca | arkusz ikon (8) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I08 | Materiały poziomu 7 i Wielki Krążek | arkusz ikon (8) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I09 | Przedmioty poziomu 4 | arkusz ikon (8) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I10 | Przedmioty poziomu 5 | arkusz ikon (12) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I11 | Przedmioty poziomu 6 | arkusz ikon (8) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-I12 | Przedmioty poziomu 7 | arkusz ikon (10) | 1 | P1 | [`G4-ikony.md`](G4-ikony.md) |
| G4-D01 | Wielkie Palenisko (hearth L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D02 | Skarbiec (storehouse L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D03 | Komnaty (quarters L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D04 | Wielka kuchnia (kitchen L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D05 | Browar mistrzowski (brewery L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D06 | Ogród świetlny (farm L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D07 | Tartak parowy (carpentry L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D08 | Szlifiernia mistrzowska (masonry L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D09 | Huta szkła (kiln L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D10 | Kuźnia magmowa (smelter L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D11 | Kuźnia mistrzowska (forge L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D12 | Fabryka parowa (workshop L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D13 | Laboratorium eteryczne (alchemy L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D14 | Archiwum (lore_hall L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D15 | Sala bohaterów (barracks L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D16 | Działo runiczne (defense_tower L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D17 | Pompa parowa (pump_station L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D18 | Turbina magmowa (power_plant L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D19 | Winda parowa (lift L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D20 | Parowa kolejka (rail_depot L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D21 | Sanktuarium (infirmary L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D22 | Biesiadna sala (tavern L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D23 | Runiczny jubiler (jeweler L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D24 | Wiertło magmowe (drill_rig L3) **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D25 | Infrastruktura głębin (poziomy 4–7) **(DO DECYZJI)** | rekwizyty (do decyzji) | 1 | P3 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D26 | Lokacja fabularna: Gardziel — pionowa rozpadlina z czerwonym pulsem **(DO DECYZJI)** | lokacja (do decyzji) | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D27 | Lokacja fabularna: Słupy Akordów **(DO DECYZJI)** | lokacja (do decyzji) | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D28 | Lokacja fabularna: Pierwsza Pieczęć **(DO DECYZJI)** | lokacja (do decyzji) | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D29 | Lokacja fabularna: Zatopione Archiwum **(DO DECYZJI)** | lokacja (do decyzji) | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D30 | Lokacja fabularna: Kopuła Popielnych **(DO DECYZJI)** | lokacja (do decyzji) | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D31 | Lokacja fabularna: Brama Popiołu **(DO DECYZJI)** | lokacja (do decyzji) | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D32 | Lokacja fabularna: Kuźnia Przemiany i popielne posągi **(DO DECYZJI)** | lokacja (do decyzji) | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-D33 | Lokacja fabularna: Brama Serca i Kowadło Serca **(DO DECYZJI)** | lokacja (do decyzji) | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-K34 | Klucz nastroju: Zatopione Głębie (referencja) *(referencja)* | ilustracja-referencja | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-K35 | Klucz nastroju: Kryształowe Głębie (referencja) *(referencja)* | ilustracja-referencja | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-K36 | Klucz nastroju: Pas Magmy (referencja) *(referencja)* | ilustracja-referencja | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-K37 | Klucz nastroju: Prastare Głębiny (referencja) *(referencja)* | ilustracja-referencja | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |
| G4-K38 | Klucz nastroju: Serce Góry (referencja) *(referencja)* | ilustracja-referencja | 1 | P2 | [`G4-decyzja.md`](G4-decyzja.md) |

**Licznik G4:** 72 obrazów do produkcji + 33 do decyzji (kod czy obraz) + 5 referencyjne = **110**.

### G5 — Reszta i dekoracje · M5–M7
Wielkie Dzieła i sale fabularne (do decyzji), pełny interfejs (do decyzji), ilustracje fabularne (wizje Krążków Pamięci, ekrany aktów, zakończenia, epilog), menu, ikona aplikacji i materiały premierowe. (Budowle L2 są w G2, L3 w G4 — przy biomach, w których się odblokowują.)

| id | co | format | obrazy | priorytet | plik |
|---|---|---|---|---|---|
| G5-D01 | Wielkie Dzieło: Posąg Przodka **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D02 | Wielkie Dzieło: Wielka Brama **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D03 | Wielkie Dzieło: Sala Tysiąca Kufli **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D04 | Wielkie Dzieło: Most nad Otchłanią **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D05 | Wielkie Dzieło: Archiwum Wieków **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D06 | Wielkie Dzieło: Kryształowa Kopuła **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D07 | Wielkie Dzieło: Gwiezdna Kuźnia **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D08 | Wielkie Dzieło: Latarnia Głębin **(DO DECYZJI)** | budowla (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D09 | Krążnica (sala Krążków Królewskich) **(DO DECYZJI)** | lokacja / rekwizyt (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D10 | Sala Tronowa **(DO DECYZJI)** | lokacja / rekwizyt (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D11 | Pracownia Wynalazków (gnomy) **(DO DECYZJI)** | lokacja / rekwizyt (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D12 | Ściana Szychty **(DO DECYZJI)** | lokacja / rekwizyt (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D13 | Kapliczka Skarbnika i kaplica solna **(DO DECYZJI)** | lokacja / rekwizyt (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D14 | Osadnik na odpadach huty **(DO DECYZJI)** | lokacja / rekwizyt (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-D15 | Święto Lampy — dekoracje **(DO DECYZJI)** | lokacja / rekwizyt (do decyzji) | 1 | P3 | [`G5-budowle.md`](G5-budowle.md) |
| G5-U01 | UI: Herby frakcji i ludów **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U02 | UI: Mierniki fabularne **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U03 | UI: Zagrożenia biomów 1/2 **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U04 | UI: Zagrożenia biomów 2/2 **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U05 | UI: Kategorie budowli i stany badań **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U06 | UI: Statusy postaci **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U07 | UI: Role finału i zakończenia **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U08 | UI: Herby biomów **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U09 | UI: Znaki mapy mierniczego **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U10 | UI: Bóstwa Panteonu i rodzaje Krążków **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-U11 | UI: Kursory i wskaźniki **(DO DECYZJI)** | UI (do decyzji) | 1 | P3 | [`G5-ui.md`](G5-ui.md) |
| G5-I01 | Ilustracja główna (key art) | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I02 | Tło menu głównego | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I03 | Ekran ładowania: Akt I „Powrót” | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I04 | Ekran ładowania: Akt II „Pieczęć” | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I05 | Ekran ładowania: Akt III „Pamięć” | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I06 | Ekran ładowania: Akt IV „Popiół” | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I07 | Ekran ładowania: Akt V „Serce” | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I08 | Wizja Krążka: Noc Czarnego Płomienia | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I09 | Wizja Krążka: Wielkie Zgaśnięcie | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I10 | Wizja Krążka: Pierwszy Wybór | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I11 | Wizja Krążka: budowa maszyny-góry | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I12 | Wizja Krążka: katastrofa Szkłodołu | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I13 | Wizja Krążka: wygnanie | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I14 | Wizja Krążka: Krążek Gostomira — spowiedź | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I15 | Zakończenie „Kołysanka” | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I16 | Zakończenie „Zgaszenie” | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I17 | Zakończenie „Korona Żaru” | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I18 | Plansza epilogu: los towarzysza (szablon) | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I19 | Ikona aplikacji (Windows, macOS, Android) | ilustracja | 1 | P2 | [`G5-ilustracje.md`](G5-ilustracje.md) |
| G5-I20 | Baner instalatora i strony demo | ilustracja | 1 | P3 | [`G5-ilustracje.md`](G5-ilustracje.md) |

**Licznik G5:** 20 obrazów do produkcji + 26 do decyzji (kod czy obraz) + 0 referencyjne = **46**.

## 8. Liczniki łącznie
| Grupa | Nazwa | Kamień milowy | pozycji | do produkcji | do decyzji | referencje | razem |
|---|---|---|---|---|---|---|---|
| G1 | Pionowy wycinek M4 / samouczek | M4 | 98 | 79 | 18 | 1 | 98 |
| G2 | Akty I–II i ich biomy | M5 (część 1) | 108 | 67 | 40 | 1 | 108 |
| G3 | Towarzysze i drużyna | M6 | 52 | 52 | 0 | 0 | 52 |
| G4 | Głębokie biomy, bossowie, Raróg | M5 (część 2) + M6 | 110 | 72 | 33 | 5 | 110 |
| G5 | Reszta i dekoracje | M5–M7 | 46 | 20 | 26 | 0 | 46 |
| **Σ** | | | 414 | **290** | **117** | **7** | **414** |

Pokrycie danych z `src/content/` (ikony): każdy surowiec, drop, trofeum, materiał i przedmiot ma dokładnie jedno miejsce w arkuszach ikon
(sprawdzane skryptem generatora katalogu przy każdej zmianie); przedmioty noszone mają dodatkowo części do wycinanki.

## 9. Checklista do odhaczania
### G1 — Pionowy wycinek M4 / samouczek
- [ ] **G1-P01** Gostomir — karta tożsamości (wzorzec dla wszystkich jego kart) — 1 obr., P0
- [ ] **G1-P02** Gostomir — karta części A (głowa, hełm, broda, tułów, płaszcz, rękaw) — 1 obr., P0
- [ ] **G1-P03** Gostomir — karta części B (dłonie, nogi, Młot Pamięci) — 1 obr., P0
- [ ] **G1-P04** Gostomir — warianty głowy (śpiew, rozkaz, ból, śmierć) — 1 obr., P0
- [ ] **G1-P05** Głowy krasnoludów ♂ — 8 twarzy do tłumu — 1 obr., P0
- [ ] **G1-P06** Brody ♂ — 8 kształtów — 1 obr., P0
- [ ] **G1-P07** Głowy krasnoludek ♀ — 8 twarzy do tłumu — 1 obr., P0
- [ ] **G1-P08** Warkocze i fryzury ♀ — 8 części — 1 obr., P1
- [ ] **G1-P09** Dłonie i obuwie wspólne (gołe, w rękawicach, buty) — 1 obr., P0
- [ ] **G1-P10** Nakrycia głowy ról (9 sylwetek) — 1 obr., P0
- [ ] **G1-P11** Akcenty stanu i światła na głowie — 1 obr., P1
- [ ] **G1-P12** Strój: hajer (górnik) ♂ — 1 obr., P0
- [ ] **G1-P13** Strój: hajer (górnik) ♀ — 1 obr., P0
- [ ] **G1-P14** Strój: cieśla / budowniczy ♂ — 1 obr., P1
- [ ] **G1-P15** Strój: cieśla / budowniczy ♀ — 1 obr., P1
- [ ] **G1-P16** Strój: kamieniarz ♂ — 1 obr., P1
- [ ] **G1-P17** Strój: kamieniarz ♀ — 1 obr., P1
- [ ] **G1-P18** Strój: hutnik / kowal ♂ — 1 obr., P1
- [ ] **G1-P19** Strój: hutnik / kowal ♀ — 1 obr., P1
- [ ] **G1-P20** Strój: tragarz ♂ — 1 obr., P1
- [ ] **G1-P21** Strój: tragarz ♀ — 1 obr., P1
- [ ] **G1-P22** Strój: kucharz / piwowar / rolnik ♂ — 1 obr., P1
- [ ] **G1-P23** Strój: kucharz / piwowar / rolnik ♀ — 1 obr., P1
- [ ] **G1-P24** Strój: wartownik ♂ — 1 obr., P1
- [ ] **G1-P25** Strój: wartownik ♀ — 1 obr., P1
- [ ] **G1-P26** Strój: uczony (kronikarz) ♂ — 1 obr., P1
- [ ] **G1-P27** Strój: uczony (kronikarz) ♀ — 1 obr., P1
- [ ] **G1-P28** Strój: zastawny (Ósma Szychta) ♂ — 1 obr., P0
- [ ] **G1-P29** Strój: zastawny (Ósma Szychta) ♀ — 1 obr., P1
- [ ] **G1-P30** Pancerz skórzany (skórznia + kaptur) jako strój — 1 obr., P2
- [ ] **G1-W01** Dzierżko Tarczownik — karta tożsamości — 1 obr., P0
- [ ] **G1-W02** Dzierżko — karta części A — 1 obr., P0
- [ ] **G1-W03** Dzierżko — karta części B — 1 obr., P0
- [ ] **G1-W04** Ludmir Kruszec — karta tożsamości — 1 obr., P1
- [ ] **G1-W05** Ludmir — karta części A — 1 obr., P1
- [ ] **G1-W06** Ludmir — karta części B — 1 obr., P1
- [ ] **G1-W07** Brat Cichosław (Strażnik) — karta tożsamości — 1 obr., P1
- [ ] **G1-W08** Cichosław — karta części (jedna karta) — 1 obr., P1
- [ ] **G1-U01** Bogna Hajerówna (kandydatka na Ucznia Lampy) — karta tożsamości — 1 obr., P0
- [ ] **G1-U02** Bogna Hajerówna (kandydatka na Ucznia Lampy) — karta części A — 1 obr., P0
- [ ] **G1-U03** Bogna Hajerówna (kandydatka na Ucznia Lampy) — karta części B — 1 obr., P0
- [ ] **G1-U04** Bogna Hajerówna (kandydatka na Ucznia Lampy) — portrety 1/2 — 1 obr., P0
- [ ] **G1-U05** Bogna Hajerówna (kandydatka na Ucznia Lampy) — portrety 2/2 — 1 obr., P1
- [ ] **G1-U06** Radosz z Ósmej (kandydat na Ucznia Lampy) — karta tożsamości — 1 obr., P0
- [ ] **G1-U07** Radosz z Ósmej (kandydat na Ucznia Lampy) — karta części A — 1 obr., P0
- [ ] **G1-U08** Radosz z Ósmej (kandydat na Ucznia Lampy) — karta części B — 1 obr., P0
- [ ] **G1-U09** Radosz z Ósmej (kandydat na Ucznia Lampy) — portrety 1/2 — 1 obr., P0
- [ ] **G1-U10** Radosz z Ósmej (kandydat na Ucznia Lampy) — portrety 2/2 — 1 obr., P1
- [ ] **G1-U11** Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — karta tożsamości — 1 obr., P0
- [ ] **G1-U12** Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — karta części A — 1 obr., P0
- [ ] **G1-U13** Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — karta części B — 1 obr., P0
- [ ] **G1-U14** Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — portrety 1/2 — 1 obr., P0
- [ ] **G1-U15** Wszebor, nowicjusz Chóru (kandydat na Ucznia Lampy) — portrety 2/2 — 1 obr., P1
- [ ] **G1-U16** Stary Warzyk (piwowar i kucharz wyprawy) — karta tożsamości — 1 obr., P1
- [ ] **G1-U17** Warzyk — karta części (jedna karta) — 1 obr., P1
- [ ] **G1-U18** Warzyk — portrety (4) — 1 obr., P1
- [ ] **G1-R01** Gostomir — portrety 1/2 (spokój, ciepło, śmiech, zmęczenie) — 1 obr., P0
- [ ] **G1-R02** Gostomir — portrety 2/2 (troska, rozkaz, wina, pożegnanie) — 1 obr., P0
- [ ] **G1-R03** Dzierżko — portrety 1/2 — 1 obr., P0
- [ ] **G1-R04** Ludmir — portrety 1/2 — 1 obr., P1
- [ ] **G1-R05** Cichosław — portrety (4) — 1 obr., P1
- [ ] **G1-R07** Załoga — 4 anonimowe portrety do szczeknięć — 1 obr., P2
- [ ] **G1-E01** Narzędzia robocze 1 (kilofy, siekiery, młoty, dłuto, szczypce) — 1 obr., P0
- [ ] **G1-E02** Narzędzia robocze 2 (kuchnia, pole, nauka, poszukiwanie) — 1 obr., P1
- [ ] **G1-E03** Broń i tarcze startowe — 1 obr., P1
- [ ] **G1-E04** Plecy i ładunki (tylnik, plecak, nosidło, niesione towary) — 1 obr., P0
- [ ] **G1-E05** Światła noszone i stawiane (kaganek, latarnia, pochodnia, łuczywo) — 1 obr., P0
- [ ] **G1-S01** Wilk — karta wzorcowa (pozy i skala) — 1 obr., P0
- [ ] **G1-S02** Wilk — karta części — 1 obr., P0
- [ ] **G1-S03** Wilk — warianty sierści watahy — 1 obr., P2
- [ ] **G1-I01** Surowce wydobywane Podgórza i Progów — 1 obr., P0
- [ ] **G1-I02** Dropy Podgórza i Progów (las, zwierzyna, jaskinia) — 1 obr., P0
- [ ] **G1-I03** Materiały 1/3 (drewno, kamień, skóra, pismo) — 1 obr., P0
- [ ] **G1-I04** Materiały 2/3 (tkanina, kruszce, kuchnia) — 1 obr., P0
- [ ] **G1-I05** Materiały 3/3 (brąz i budowa) — 1 obr., P0
- [ ] **G1-I06** Przedmioty: narzędzia i światła — 1 obr., P0
- [ ] **G1-I07** Przedmioty: broń i ubiór — 1 obr., P0
- [ ] **G1-I08** Przedmioty: jedzenie, napoje, opatrunki — 1 obr., P0
- [ ] **G1-I09** Przedmioty fabularne samouczka — 1 obr., P0
- [ ] **G1-D01** Ognisko obozowe (Palenisko L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D02** Skład skrzyń (Magazyn L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D03** Legowiska (Kwatery L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D04** Kozioł stolarski (Stolarnia L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D05** Poletko (Farma L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D06** Kącik kronikarza (Sala Wiedzy L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D07** Palenisko kuchenne (Kuchnia L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D08** Kadź (Browar L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D09** Piec glinany (Piec L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D10** Dymarka (Huta L1) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D11** Infrastruktura startowa (drabina, pomost, pochodnia, drzwi, stemple) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D12** Wóz wyprawy (przyjazd, beat 1) (DO DECYZJI) — 1 obr., P1
- [ ] **G1-D13** Rekwizyty izb (gęste wnętrza) (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D14** Nisza chóru i grób króla (Sala Pierwszego Progu) (DO DECYZJI) — 1 obr., P1
- [ ] **G1-D15** HUD: mierniki postaci i grodu (DO DECYZJI) — 1 obr., P1
- [ ] **G1-D16** UI: rozkazy gracza i Pieśni króla (DO DECYZJI) — 1 obr., P1
- [ ] **G1-D17** UI: ramki i panele (DO DECYZJI) — 1 obr., P2
- [ ] **G1-D18** Tło powierzchni: równina Nadrzecza i góra Kuźnica (DO DECYZJI) — 1 obr., P2
- [ ] **G1-K01** Klucz nastroju: Podgórze i Wapienne Progi (referencja, nie do gry) (referencja) — 1 obr., P2

### G2 — Akty I–II i ich biomy
- [ ] **G2-F01** Korzenni ♂ (myśliwy) — karta tożsamości — 1 obr., P1
- [ ] **G2-F02** Korzenni ♂ — karta części — 1 obr., P1
- [ ] **G2-F03** Korzenni ♀ (zielarka) — karta tożsamości — 1 obr., P1
- [ ] **G2-F04** Korzenni ♀ — karta części — 1 obr., P1
- [ ] **G2-F05** Korzenni — głowy (6) i druid w tłumie — 1 obr., P2
- [ ] **G2-F06** Bractwo Wagi: kupiec ♂ — strój — 1 obr., P1
- [ ] **G2-F07** Bractwo Wagi: kupcowa ♀ — strój — 1 obr., P2
- [ ] **G2-F08** Bractwo Wagi: najemnik / windykator ♂ — strój — 1 obr., P1
- [ ] **G2-F09** Bractwo Wagi: najemniczka ♀ — strój — 1 obr., P2
- [ ] **G2-F10** Bractwo Wagi: sztygar (nadzorca) — strój — 1 obr., P2
- [ ] **G2-F11** Nakrycia głowy 2 (Waga, pompiarz, hełmy poziomów 1–2, maska z filtrem) — 1 obr., P1
- [ ] **G2-F12** Chór Głębi: śpiewak ♂ — strój — 1 obr., P1
- [ ] **G2-F13** Chór Głębi: śpiewaczka ♀ — strój — 1 obr., P2
- [ ] **G2-F14** Pompiarz ♂ — strój (Granitowe Korzenie) — 1 obr., P1
- [ ] **G2-F15** Pompiarka ♀ — strój — 1 obr., P2
- [ ] **G2-F16** Gnomy: gnom ♂ — karta tożsamości — 1 obr., P1
- [ ] **G2-F17** Gnomy: gnom ♂ — karta części — 1 obr., P1
- [ ] **G2-F18** Gnomy: gnomka ♀ — karta tożsamości i części — 1 obr., P2
- [ ] **G2-F19** Gnomy: głowy (8) — 1 obr., P2
- [ ] **G2-F20** Gnomy: narzędzia i plecaki — 1 obr., P2
- [ ] **G2-F21** Gobliny: rabuś — karta tożsamości — 1 obr., P1
- [ ] **G2-F22** Gobliny: rabuś — karta części — 1 obr., P1
- [ ] **G2-F23** Gobliny: kopacz — karta części (wariant) — 1 obr., P2
- [ ] **G2-N01** Gniewko Zastaw (nadsztygar Wagi) — karta tożsamości — 1 obr., P1
- [ ] **G2-N02** Gniewko — karta części — 1 obr., P1
- [ ] **G2-N03** Gniewko — portrety (4) — 1 obr., P1
- [ ] **G2-S01** Dzik — karta wzorcowa — 1 obr., P1
- [ ] **G2-S02** Dzik — karta części — 1 obr., P1
- [ ] **G2-S03** Jeleń — karta wzorcowa — 1 obr., P2
- [ ] **G2-S04** Jeleń — karta części — 1 obr., P2
- [ ] **G2-S05** Nietoperz jaskiniowy — karta wzorcowa — 1 obr., P1
- [ ] **G2-S06** Nietoperz jaskiniowy — karta części — 1 obr., P1
- [ ] **G2-S07** Szczur skalny — karta wzorcowa — 1 obr., P2
- [ ] **G2-S08** Szczur skalny — karta części — 1 obr., P2
- [ ] **G2-S09** Pełzacz jaskiniowy — karta wzorcowa — 1 obr., P1
- [ ] **G2-S10** Pełzacz jaskiniowy — karta części — 1 obr., P1
- [ ] **G2-S11** Olbrzymi kret — karta wzorcowa — 1 obr., P2
- [ ] **G2-S12** Olbrzymi kret — karta części — 1 obr., P2
- [ ] **G2-S13** Ślepiec — karta wzorcowa — 1 obr., P2
- [ ] **G2-S14** Ślepiec — karta części — 1 obr., P2
- [ ] **G2-S15** Olbrzymi pająk — karta wzorcowa — 1 obr., P1
- [ ] **G2-S16** Olbrzymi pająk — karta części — 1 obr., P1
- [ ] **G2-S17** Grzybnik — karta wzorcowa — 1 obr., P1
- [ ] **G2-S18** Grzybnik — karta części — 1 obr., P1
- [ ] **G2-S19** Śluzowiec — karta wzorcowa — 1 obr., P2
- [ ] **G2-S20** Śluzowiec — karta części — 1 obr., P2
- [ ] **G2-B01** Wilczy Herszt (boss Podgórza) — karta wzorcowa — 1 obr., P1
- [ ] **G2-B02** Wilczy Herszt (boss Podgórza) — karta części — 1 obr., P1
- [ ] **G2-B03** Królowa Nietoperzy (boss Progów) — karta wzorcowa — 1 obr., P1
- [ ] **G2-B04** Królowa Nietoperzy (boss Progów) — karta części — 1 obr., P1
- [ ] **G2-B05** Matka Pełzaczy (boss Korzeni) — karta wzorcowa — 1 obr., P1
- [ ] **G2-B06** Matka Pełzaczy (boss Korzeni) — karta części — 1 obr., P1
- [ ] **G2-B07** Królowa Pajęczyn (boss Grot) — karta wzorcowa — 1 obr., P1
- [ ] **G2-B08** Królowa Pajęczyn (boss Grot) — karta części — 1 obr., P1
- [ ] **G2-E01** Narzędzia poziomów 2–3 — 1 obr., P1
- [ ] **G2-E02** Broń poziomów 2–3 — 1 obr., P1
- [ ] **G2-E03** Kamizela chitynowa — strój — 1 obr., P2
- [ ] **G2-E04** Kolczuga — strój — 1 obr., P1
- [ ] **G2-E05** Dodatki: buty okute, raki, rękawice kowalskie, plecak z ramą, futrzany płaszcz — 1 obr., P2
- [ ] **G2-I01** Surowce i dropy Korzeni i Grot 1/2 — 1 obr., P1
- [ ] **G2-I02** Dropy Grot 2/2 i trofea bossów Aktów I–II — 1 obr., P1
- [ ] **G2-I03** Materiały poziomu 2 (1/2) — 1 obr., P1
- [ ] **G2-I04** Materiały poziomu 2 (2/2) — 1 obr., P1
- [ ] **G2-I05** Materiały poziomu 3 — 1 obr., P1
- [ ] **G2-I06** Przedmioty poziomów 2–3: narzędzia i sprzęt — 1 obr., P1
- [ ] **G2-I07** Przedmioty poziomów 2–3: broń i pancerz — 1 obr., P1
- [ ] **G2-I08** Przedmioty poziomów 2–3: odzież, pierścień, jedzenie, mikstury — 1 obr., P1
- [ ] **G2-D01** Ława kamieniarska (masonry L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D02** Kowadło (forge L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D03** Warsztat rzemieślnika (workshop L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D04** Zielarnia (alchemy L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D05** Ćwiczebnia (barracks L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D06** Balista (defense_tower L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D07** Pompa ręczna (pump_station L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D08** Koło wodne (power_plant L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D09** Kołowrót linowy (lift L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D10** Zajezdnia (rail_depot L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D11** Posłanie zielarza (infirmary L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D12** Szynk (tavern L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D13** Szlifiernia (jeweler L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D14** Kołowrót wiertniczy (drill_rig L1) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D15** Kamienne Palenisko (hearth L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D16** Kamienny skład (storehouse L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D17** Izby (quarters L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D18** Kuchnia (kitchen L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D19** Browar (brewery L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D20** Grzybnia (farm L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D21** Stolarnia (carpentry L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D22** Kamieniarnia (masonry L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D23** Wapiennik (kiln L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D24** Wielki piec (smelter L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D25** Kuźnia (forge L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D26** Pracownia mechanizmów (workshop L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D27** Laboratorium (alchemy L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D28** Biblioteka (lore_hall L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D29** Koszary (barracks L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D30** Balista powtarzalna (defense_tower L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D31** Pompa tłokowa (pump_station L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D32** Maszyna parowa (power_plant L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D33** Winda zębata (lift L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D34** Stacja z dźwigiem (rail_depot L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D35** Lecznica (infirmary L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D36** Karczma (tavern L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D37** Pracownia jubilerska (jeweler L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D38** Wiertło parowe (drill_rig L2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D39** Infrastruktura poziomów 1–3 (1/2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-D40** Infrastruktura poziomów 1–3 (2/2) (DO DECYZJI) — 1 obr., P3
- [ ] **G2-K01** Klucz nastroju: Granitowe Korzenie i Grzybowe Groty (referencja) (referencja) — 1 obr., P2

### G3 — Towarzysze i drużyna
- [ ] **G3-S01** Świętosława Gostomirówna — karta tożsamości — 1 obr., P0
- [ ] **G3-S02** Świętosława — karta części A — 1 obr., P0
- [ ] **G3-S03** Świętosława — karta części B — 1 obr., P0
- [ ] **G3-S04** Świętosława — portrety 1/2 — 1 obr., P0
- [ ] **G3-T01** Wilga z Kręgu Korzeni — karta tożsamości — 1 obr., P0
- [ ] **G3-T02** Wilga z Kręgu Korzeni — karta części A — 1 obr., P0
- [ ] **G3-T03** Wilga z Kręgu Korzeni — karta części B — 1 obr., P0
- [ ] **G3-T04** Wilga z Kręgu Korzeni — portrety 1/2 — 1 obr., P0
- [ ] **G3-T05** Wilga z Kręgu Korzeni — portrety 2/2 — 1 obr., P1
- [ ] **G3-T06** Bolko Ćwik — karta tożsamości — 1 obr., P0
- [ ] **G3-T07** Bolko Ćwik — karta części A — 1 obr., P0
- [ ] **G3-T08** Bolko Ćwik — karta części B — 1 obr., P0
- [ ] **G3-T09** Bolko Ćwik — portrety 1/2 — 1 obr., P0
- [ ] **G3-T10** Bolko Ćwik — portrety 2/2 — 1 obr., P1
- [ ] **G3-T11** Mirosz zwany Kaligrafem — karta tożsamości — 1 obr., P0
- [ ] **G3-T12** Mirosz zwany Kaligrafem — karta części A — 1 obr., P0
- [ ] **G3-T13** Mirosz zwany Kaligrafem — karta części B — 1 obr., P0
- [ ] **G3-T14** Mirosz zwany Kaligrafem — portrety 1/2 — 1 obr., P0
- [ ] **G3-T15** Mirosz zwany Kaligrafem — portrety 2/2 — 1 obr., P1
- [ ] **G3-T16** Iskra Zębatka — karta tożsamości — 1 obr., P0
- [ ] **G3-T17** Iskra Zębatka — karta części A — 1 obr., P0
- [ ] **G3-T18** Iskra Zębatka — karta części B — 1 obr., P0
- [ ] **G3-T19** Iskra Zębatka — portrety 1/2 — 1 obr., P0
- [ ] **G3-T20** Iskra Zębatka — portrety 2/2 — 1 obr., P1
- [ ] **G3-T21** Drahomira z Chóru Głębi — karta tożsamości — 1 obr., P0
- [ ] **G3-T22** Drahomira z Chóru Głębi — karta części A — 1 obr., P0
- [ ] **G3-T23** Drahomira z Chóru Głębi — karta części B — 1 obr., P0
- [ ] **G3-T24** Drahomira z Chóru Głębi — portrety 1/2 — 1 obr., P0
- [ ] **G3-T25** Drahomira z Chóru Głębi — portrety 2/2 — 1 obr., P1
- [ ] **G3-T26** Żarko z Popielnych — karta tożsamości — 1 obr., P0
- [ ] **G3-T27** Żarko z Popielnych — karta części A — 1 obr., P0
- [ ] **G3-T28** Żarko z Popielnych — karta części B — 1 obr., P0
- [ ] **G3-T29** Żarko z Popielnych — portrety 1/2 — 1 obr., P0
- [ ] **G3-T30** Żarko z Popielnych — portrety 2/2 — 1 obr., P1
- [ ] **G3-T31** Dzierżko Tarczownik — portrety 2/2 — 1 obr., P1
- [ ] **G3-T32** Ludmir Kruszec — portrety 2/2 — 1 obr., P1
- [ ] **G3-T33** Świętosława Gostomirówna — portrety 2/2 — 1 obr., P1
- [ ] **G3-W01** Wilga: forma — Niedźwiedź (karta wzorcowa) — 1 obr., P1
- [ ] **G3-W02** Wilga: forma — Niedźwiedź (karta części) — 1 obr., P1
- [ ] **G3-W03** Wilga: forma — Kret (karta wzorcowa) — 1 obr., P1
- [ ] **G3-W04** Wilga: forma — Kret (karta części) — 1 obr., P1
- [ ] **G3-W05** Wilga: forma — Nietoperz (karta wzorcowa) — 1 obr., P1
- [ ] **G3-W06** Wilga: forma — Nietoperz (karta części) — 1 obr., P1
- [ ] **G3-W07** Wilga: forma — Salamandra (karta wzorcowa) — 1 obr., P1
- [ ] **G3-W08** Wilga: forma — Salamandra (karta części) — 1 obr., P1
- [ ] **G3-W09** Przemiana druidzka — elementy efektu — 1 obr., P2
- [ ] **G3-N01** Ślepa Magda — karta tożsamości — 1 obr., P1
- [ ] **G3-N02** Ślepa Magda — karta części — 1 obr., P1
- [ ] **G3-N03** Ślepa Magda — portrety (4) — 1 obr., P1
- [ ] **G3-N04** Stary Bór w formie niedźwiedzia — karta wzorcowa — 1 obr., P1
- [ ] **G3-N05** Stary Bór — karta części — 1 obr., P1
- [ ] **G3-N06** Stary Bór jako druid (portret z pamięci, Krążek) — 1 obr., P2

### G4 — Głębokie biomy, bossowie, Raróg
- [ ] **G4-F01** Popielni ♂ (górnik żarytu) — karta tożsamości — 1 obr., P1
- [ ] **G4-F02** Popielni ♂ — karta części — 1 obr., P1
- [ ] **G4-F03** Popielni ♀ — karta tożsamości i części — 1 obr., P2
- [ ] **G4-F04** Popielni — głowy (6) i kapłan Żaru — 1 obr., P2
- [ ] **G4-F05** Matka Popielica — karta tożsamości — 1 obr., P1
- [ ] **G4-F06** Matka Popielica — karta części i portrety — 1 obr., P1
- [ ] **G4-F07** Matka Popielica — portrety (4) — 1 obr., P1
- [ ] **G4-F08** Popiela — karta tożsamości — 1 obr., P1
- [ ] **G4-F09** Popiela — karta części — 1 obr., P1
- [ ] **G4-F10** Popiela — portrety (4) — 1 obr., P1
- [ ] **G4-F11** Poseł księcia Nadrzecza (człowiek) — karta tożsamości — 1 obr., P2
- [ ] **G4-F12** Poseł Nadrzecza — karta części i portrety — 1 obr., P2
- [ ] **G4-F13** Ciszomir — echo głosu w pieczęci (portret widmowy) — 1 obr., P2
- [ ] **G4-S01** Węgorz głębinowy — karta wzorcowa — 1 obr., P1
- [ ] **G4-S02** Węgorz głębinowy — karta części — 1 obr., P1
- [ ] **G4-S03** Topielec — karta wzorcowa — 1 obr., P1
- [ ] **G4-S04** Topielec — karta części — 1 obr., P1
- [ ] **G4-S05** Krab skalny — karta wzorcowa — 1 obr., P2
- [ ] **G4-S06** Krab skalny — karta części — 1 obr., P2
- [ ] **G4-S07** Golem kryształowy — karta wzorcowa — 1 obr., P1
- [ ] **G4-S08** Golem kryształowy — karta części — 1 obr., P1
- [ ] **G4-S09** Mroźna ćma — karta wzorcowa — 1 obr., P2
- [ ] **G4-S10** Mroźna ćma — karta części — 1 obr., P2
- [ ] **G4-S11** Troll jaskiniowy — karta wzorcowa — 1 obr., P1
- [ ] **G4-S12** Troll jaskiniowy — karta części — 1 obr., P1
- [ ] **G4-S13** Salamandra — karta wzorcowa — 1 obr., P1
- [ ] **G4-S14** Salamandra — karta części — 1 obr., P1
- [ ] **G4-S15** Ognisty chochlik — karta wzorcowa — 1 obr., P2
- [ ] **G4-S16** Ognisty chochlik — karta części — 1 obr., P2
- [ ] **G4-S17** Robak magmowy — karta wzorcowa — 1 obr., P1
- [ ] **G4-S18** Robak magmowy — karta części — 1 obr., P1
- [ ] **G4-S19** Upiór — karta wzorcowa — 1 obr., P1
- [ ] **G4-S20** Upiór — karta części — 1 obr., P1
- [ ] **G4-S21** Prastary konstrukt — karta wzorcowa — 1 obr., P1
- [ ] **G4-S22** Prastary konstrukt — karta części — 1 obr., P1
- [ ] **G4-S23** Cieniostwór — karta wzorcowa — 1 obr., P1
- [ ] **G4-S24** Cieniostwór — karta części — 1 obr., P1
- [ ] **G4-B01** Lewiatan Jeziora — karta wzorcowa — 1 obr., P1
- [ ] **G4-B02** Lewiatan Jeziora — karta części — 1 obr., P1
- [ ] **G4-B03** Kryształowy Kolos — karta wzorcowa — 1 obr., P1
- [ ] **G4-B04** Kryształowy Kolos — karta części — 1 obr., P1
- [ ] **G4-B05** Pradawny Robak Magmowy — karta wzorcowa — 1 obr., P1
- [ ] **G4-B06** Pradawny Robak Magmowy — karta części — 1 obr., P1
- [ ] **G4-B07** Odźwierny (Strażnik Ruin, ostatni Ociosany) — karta wzorcowa — 1 obr., P1
- [ ] **G4-B08** Odźwierny (Strażnik Ruin, ostatni Ociosany) — karta części — 1 obr., P1
- [ ] **G4-B09** Odźwierny — portrety (4) — 1 obr., P1
- [ ] **G4-R01** Raróg — karta wzorcowa (skala vs krasnolud) — 1 obr., P0
- [ ] **G4-R02** Raróg — karta części A (głowa, tułów, kajdany) — 1 obr., P0
- [ ] **G4-R03** Raróg — karta części B (ramiona, dłonie, płachty popiołu) — 1 obr., P0
- [ ] **G4-R04** Czarny płomień — elementy efektu — 1 obr., P1
- [ ] **G4-R05** Raróg — trzy fazy walki (ilustracja kluczowa) — 1 obr., P2
- [ ] **G4-E01** Nakrycia głowy 3 (nurek, mróz, żar, adamant, kryształowy filtr) — 1 obr., P1
- [ ] **G4-E02** Zbroja płytowa — strój — 1 obr., P1
- [ ] **G4-E03** Zbroja adamantowa — strój — 1 obr., P2
- [ ] **G4-E04** Strój ze skóry węgorza (nurek) — strój — 1 obr., P1
- [ ] **G4-E05** Ocieplany kubrak i pancerz z rdzeniem mrozu — stroje — 1 obr., P1
- [ ] **G4-E06** Szata z łuski salamandry — strój — 1 obr., P1
- [ ] **G4-E07** Narzędzia i światła poziomów 4–7 — 1 obr., P1
- [ ] **G4-E08** Broń poziomów 4–7 — 1 obr., P1
- [ ] **G4-E09** Plecy i ozdoby: nosidło parowe, płaszcz run, amulety — 1 obr., P2
- [ ] **G4-I01** Surowce głębin 1/2 (sól, kruszce, klejnoty) — 1 obr., P1
- [ ] **G4-I02** Surowce głębin 2/2 i dropy Zatopionych — 1 obr., P1
- [ ] **G4-I03** Dropy Kryształowych, Magmy i Prastarych — 1 obr., P1
- [ ] **G4-I04** Dropy prastare i trofea bossów głębin — 1 obr., P1
- [ ] **G4-I05** Materiały poziomu 4 — 1 obr., P1
- [ ] **G4-I06** Materiały poziomu 5 — 1 obr., P1
- [ ] **G4-I07** Materiały poziomu 6 i Klucz Serca — 1 obr., P1
- [ ] **G4-I08** Materiały poziomu 7 i Wielki Krążek — 1 obr., P1
- [ ] **G4-I09** Przedmioty poziomu 4 — 1 obr., P1
- [ ] **G4-I10** Przedmioty poziomu 5 — 1 obr., P1
- [ ] **G4-I11** Przedmioty poziomu 6 — 1 obr., P1
- [ ] **G4-I12** Przedmioty poziomu 7 — 1 obr., P1
- [ ] **G4-D01** Wielkie Palenisko (hearth L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D02** Skarbiec (storehouse L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D03** Komnaty (quarters L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D04** Wielka kuchnia (kitchen L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D05** Browar mistrzowski (brewery L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D06** Ogród świetlny (farm L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D07** Tartak parowy (carpentry L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D08** Szlifiernia mistrzowska (masonry L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D09** Huta szkła (kiln L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D10** Kuźnia magmowa (smelter L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D11** Kuźnia mistrzowska (forge L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D12** Fabryka parowa (workshop L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D13** Laboratorium eteryczne (alchemy L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D14** Archiwum (lore_hall L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D15** Sala bohaterów (barracks L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D16** Działo runiczne (defense_tower L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D17** Pompa parowa (pump_station L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D18** Turbina magmowa (power_plant L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D19** Winda parowa (lift L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D20** Parowa kolejka (rail_depot L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D21** Sanktuarium (infirmary L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D22** Biesiadna sala (tavern L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D23** Runiczny jubiler (jeweler L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D24** Wiertło magmowe (drill_rig L3) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D25** Infrastruktura głębin (poziomy 4–7) (DO DECYZJI) — 1 obr., P3
- [ ] **G4-D26** Lokacja fabularna: Gardziel — pionowa rozpadlina z czerwonym pulsem (DO DECYZJI) — 1 obr., P2
- [ ] **G4-D27** Lokacja fabularna: Słupy Akordów (DO DECYZJI) — 1 obr., P2
- [ ] **G4-D28** Lokacja fabularna: Pierwsza Pieczęć (DO DECYZJI) — 1 obr., P2
- [ ] **G4-D29** Lokacja fabularna: Zatopione Archiwum (DO DECYZJI) — 1 obr., P2
- [ ] **G4-D30** Lokacja fabularna: Kopuła Popielnych (DO DECYZJI) — 1 obr., P2
- [ ] **G4-D31** Lokacja fabularna: Brama Popiołu (DO DECYZJI) — 1 obr., P2
- [ ] **G4-D32** Lokacja fabularna: Kuźnia Przemiany i popielne posągi (DO DECYZJI) — 1 obr., P2
- [ ] **G4-D33** Lokacja fabularna: Brama Serca i Kowadło Serca (DO DECYZJI) — 1 obr., P2
- [ ] **G4-K34** Klucz nastroju: Zatopione Głębie (referencja) (referencja) — 1 obr., P2
- [ ] **G4-K35** Klucz nastroju: Kryształowe Głębie (referencja) (referencja) — 1 obr., P2
- [ ] **G4-K36** Klucz nastroju: Pas Magmy (referencja) (referencja) — 1 obr., P2
- [ ] **G4-K37** Klucz nastroju: Prastare Głębiny (referencja) (referencja) — 1 obr., P2
- [ ] **G4-K38** Klucz nastroju: Serce Góry (referencja) (referencja) — 1 obr., P2

### G5 — Reszta i dekoracje
- [ ] **G5-D01** Wielkie Dzieło: Posąg Przodka (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D02** Wielkie Dzieło: Wielka Brama (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D03** Wielkie Dzieło: Sala Tysiąca Kufli (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D04** Wielkie Dzieło: Most nad Otchłanią (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D05** Wielkie Dzieło: Archiwum Wieków (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D06** Wielkie Dzieło: Kryształowa Kopuła (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D07** Wielkie Dzieło: Gwiezdna Kuźnia (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D08** Wielkie Dzieło: Latarnia Głębin (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D09** Krążnica (sala Krążków Królewskich) (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D10** Sala Tronowa (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D11** Pracownia Wynalazków (gnomy) (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D12** Ściana Szychty (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D13** Kapliczka Skarbnika i kaplica solna (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D14** Osadnik na odpadach huty (DO DECYZJI) — 1 obr., P3
- [ ] **G5-D15** Święto Lampy — dekoracje (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U01** UI: Herby frakcji i ludów (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U02** UI: Mierniki fabularne (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U03** UI: Zagrożenia biomów 1/2 (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U04** UI: Zagrożenia biomów 2/2 (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U05** UI: Kategorie budowli i stany badań (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U06** UI: Statusy postaci (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U07** UI: Role finału i zakończenia (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U08** UI: Herby biomów (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U09** UI: Znaki mapy mierniczego (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U10** UI: Bóstwa Panteonu i rodzaje Krążków (DO DECYZJI) — 1 obr., P3
- [ ] **G5-U11** UI: Kursory i wskaźniki (DO DECYZJI) — 1 obr., P3
- [ ] **G5-I01** Ilustracja główna (key art) — 1 obr., P2
- [ ] **G5-I02** Tło menu głównego — 1 obr., P2
- [ ] **G5-I03** Ekran ładowania: Akt I „Powrót” — 1 obr., P3
- [ ] **G5-I04** Ekran ładowania: Akt II „Pieczęć” — 1 obr., P3
- [ ] **G5-I05** Ekran ładowania: Akt III „Pamięć” — 1 obr., P3
- [ ] **G5-I06** Ekran ładowania: Akt IV „Popiół” — 1 obr., P3
- [ ] **G5-I07** Ekran ładowania: Akt V „Serce” — 1 obr., P3
- [ ] **G5-I08** Wizja Krążka: Noc Czarnego Płomienia — 1 obr., P2
- [ ] **G5-I09** Wizja Krążka: Wielkie Zgaśnięcie — 1 obr., P2
- [ ] **G5-I10** Wizja Krążka: Pierwszy Wybór — 1 obr., P2
- [ ] **G5-I11** Wizja Krążka: budowa maszyny-góry — 1 obr., P3
- [ ] **G5-I12** Wizja Krążka: katastrofa Szkłodołu — 1 obr., P3
- [ ] **G5-I13** Wizja Krążka: wygnanie — 1 obr., P3
- [ ] **G5-I14** Wizja Krążka: Krążek Gostomira — spowiedź — 1 obr., P2
- [ ] **G5-I15** Zakończenie „Kołysanka” — 1 obr., P2
- [ ] **G5-I16** Zakończenie „Zgaszenie” — 1 obr., P2
- [ ] **G5-I17** Zakończenie „Korona Żaru” — 1 obr., P2
- [ ] **G5-I18** Plansza epilogu: los towarzysza (szablon) — 1 obr., P3
- [ ] **G5-I19** Ikona aplikacji (Windows, macOS, Android) — 1 obr., P2
- [ ] **G5-I20** Baner instalatora i strony demo — 1 obr., P3

## 10. Do decyzji właściciela
- **Budowle, rekwizyty, infrastruktura, UI i tła: kod czy obraz?** Dziś wszystko poza krasnoludami robi kod (decyzja 2026-12-05 zmienia CHARTER §4 tylko dla postaci). Wiersze DO DECYZJI mają gotowe prompty — mogą posłużyć jako koncept dla zespołu nawet przy wyborze kodu. Rekomendacja: turniej na jednej budowli (Dymarka G1-D10: kod vs obraz) przed decyzją dla całości.
- **Stworzenia jako wycinanka?** Katalog zakłada, że stworzenia idą tą samą ścieżką co krasnoludy (karty części na rigu). Jeśli właściciel woli kod dla potworów, karty wzorcowe zostają jako koncepty.
- **Następca (Uczeń Lampy):** katalog idzie za propozycją quest-designera (`docs/narrative/quests/samouczek-gostomir.md` §4, do akceptacji lead-narrative): trzech kandydatów do wyboru przez gracza — Bogna, Radosz, Wszebor — każdy z pełnym zestawem (G1-U01…U15). Jeśli obsada się zmieni, te karty do podmiany. Jeśli gracz ma wybierać także płeć następcy, każdy kandydat potrzebuje drugiej wersji (+15 obrazów).
- **Świętosława** nie występuje w samouczku (tylko list króla) — jej karty przeniosłem do G3 (G3-S01…S04) z priorytetem P0, bo jest potrzebna od KM1 w Akcie I.
- **Bossowie Aktów I–II w G2, nie w G4** — umieściłem ich przy biomach, w których walczy się z nimi (Wilczy Herszt i Królowa Nietoperzy w Akcie I). G4 trzyma bossów głębin i Raroga.
- **Krasnoludki bez brody** — jak na karcie właściciela `karta-czesci-k.jpg`; biblia tego nie przesądza.
- **Rozdzielczość:** jeśli Gemini nie daje 2048 px, czy zespół może powiększać (upscaler lokalny) przed cięciem?
