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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
REFERENCE IMAGES: if images are attached, copy their drawing style, line weight, colouring and character design exactly, but NOT their background, NOT their paper texture, NOT any white tabs or white borders, and NOT any text.

DWARF PROPORTIONS: about 3.4 heads tall without headgear (about 1.3 m); very broad shoulders; barrel-shaped torso; short sturdy legs (about a quarter of the height); oversized hands (a hand is about a third of the head height) and big heavy boots; large expressive nose; heavy brows.
```

## 4. Szablony
Nawiasy `[...]` wypełnij; reszta bez zmian. Gotowe prompty w plikach grup są z tych szablonów złożone.

### 4.1 Karta tożsamości postaci (zawsze pierwsza)
```text
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
STYLE: hand-inked 2D game illustration for a cosy-but-grim underground dwarf colony seen in cross-section. Bold, slightly uneven warm-black ink outline (#201812) that fully closes around every shape; fine inner ink lines for folds, wood grain, rivets, stitches and wear; flat muted colours with subtle painterly mottling and fine grain; earthy, slightly dark palette (ochre, rust, oxidised iron, moss green, wine red, soot grey, undyed wool); Slavic mountain-miner folk details (embroidered six-petal rosettes, brass buttons, leather straps, patched wool). Grounded and hand-made, a little weathered, never cute, never glossy, no 3D-render look, no anime look.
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
| swietoslawa | G1-W09 | najprostsza postawa, warkocze wokół głowy pod srebrnym diademem, płaszcz `#6A3436` do ziemi, sztylet |
| wolf | G1-S01 | szaro-bura sierść z ciemnym siodłem, kryza na szyi, bursztynowe oczy, blizny na pysku |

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

### G1 — Pionowy wycinek M4 / samouczek (M4)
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
| G1-W09 | Świętosława Gostomirówna — karta tożsamości | karta tożsamości | 1 | P1 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W10 | Świętosława — karta części A | karta części | 1 | P1 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-W11 | Świętosława — karta części B | karta części | 1 | P1 | [`G1-swiadkowie.md`](G1-swiadkowie.md) |
| G1-R01 | Gostomir — portrety 1/2 (spokój, ciepło, śmiech, zmęczenie) | portrety (4) | 1 | P0 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R02 | Gostomir — portrety 2/2 (troska, rozkaz, wina, pożegnanie) | portrety (4) | 1 | P0 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R03 | Dzierżko — portrety 1/2 | portrety (4) | 1 | P0 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R04 | Ludmir — portrety 1/2 | portrety (4) | 1 | P1 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R05 | Cichosław — portrety (4) | portrety (4) | 1 | P1 | [`G1-portrety.md`](G1-portrety.md) |
| G1-R06 | Świętosława — portrety 1/2 | portrety (4) | 1 | P1 | [`G1-portrety.md`](G1-portrety.md) |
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
| G1-I09 | Przedmioty fabularne samouczka | arkusz ikon (8) | 1 | P0 | [`G1-ikony.md`](G1-ikony.md) |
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

**Licznik G1:** 65 obrazów do produkcji + 18 do decyzji (kod czy obraz) + 1 referencyjnych = **84**.

## 8. Liczniki łącznie
| Grupa | Nazwa | Kamień milowy | pozycji | do produkcji | do decyzji | referencje | razem |
|---|---|---|---|---|---|---|---|
| G1 | Pionowy wycinek M4 / samouczek | M4 | 84 | 65 | 18 | 1 | 84 |
| **Σ** | | | 84 | **65** | **18** | **1** | **84** |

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
- [ ] **G1-W09** Świętosława Gostomirówna — karta tożsamości — 1 obr., P1
- [ ] **G1-W10** Świętosława — karta części A — 1 obr., P1
- [ ] **G1-W11** Świętosława — karta części B — 1 obr., P1
- [ ] **G1-R01** Gostomir — portrety 1/2 (spokój, ciepło, śmiech, zmęczenie) — 1 obr., P0
- [ ] **G1-R02** Gostomir — portrety 2/2 (troska, rozkaz, wina, pożegnanie) — 1 obr., P0
- [ ] **G1-R03** Dzierżko — portrety 1/2 — 1 obr., P0
- [ ] **G1-R04** Ludmir — portrety 1/2 — 1 obr., P1
- [ ] **G1-R05** Cichosław — portrety (4) — 1 obr., P1
- [ ] **G1-R06** Świętosława — portrety 1/2 — 1 obr., P1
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

## 10. Do decyzji właściciela
- **Budowle, rekwizyty, infrastruktura, UI i tła: kod czy obraz?** Dziś wszystko poza krasnoludami robi kod (decyzja 2026-12-05 zmienia CHARTER §4 tylko dla postaci). Wiersze DO DECYZJI mają gotowe prompty — mogą posłużyć jako koncept dla zespołu nawet przy wyborze kodu. Rekomendacja: turniej na jednej budowli (Dymarka G1-D10: kod vs obraz) przed decyzją dla całości.
- **Stworzenia jako wycinanka?** Katalog zakłada, że stworzenia idą tą samą ścieżką co krasnoludy (karty części na rigu). Jeśli właściciel woli kod dla potworów, karty wzorcowe zostają jako koncepty.
- **Kim jest Namiestnik (następca, postać gracza po samouczku)?** Decyzja narracji F2-8; po niej dopiszę kartę tożsamości i portrety (G1).
- **Świętosława w samouczku?** Jeśli nie, G1-W09…W11 i G1-R06 przechodzą do G3.
- **Bossowie Aktów I–II w G2, nie w G4** — umieściłem ich przy biomach, w których walczy się z nimi (Wilczy Herszt i Królowa Nietoperzy w Akcie I). G4 trzyma bossów głębin i Raroga.
- **Krasnoludki bez brody** — jak na karcie właściciela `karta-czesci-k.jpg`; biblia tego nie przesądza.
- **Rozdzielczość:** jeśli Gemini nie daje 2048 px, czy zespół może powiększać (upscaler lokalny) przed cięciem?
