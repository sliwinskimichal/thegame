# Manifest ścieżki „ilustrowana wycinanka” (`art-gornik`) — format dla W3

> W1 · 2026-12-05 · kontrakt v3.2 · generator: `scripts/art-slice.py` (+ wielokąty `scripts/art-parts-gornik.json`),
> model: `src/render/characters/art/` (eksport przez `model/index.ts`: `buildArtDwarf`, typ `ArtManifest`).

**Prawa i repozytorium:** źródłem jest lokalna karta właściciela `.reference/owner-art/gornik-karta-b.jpg`
(git-ignored). Atlas, manifest i podglądy powstają w `.reference/owner-art/derived/gornik/` (git-ignored) i w kopii
`/tmp/underhearth-dwarf/art/gornik/`. **Nigdy nie commitujemy** obrazu, atlasu ani manifestu (ani kopii w `public/`).
Stanowisko ładuje je w przeglądarce (fetch) z katalogu serwowanego lokalnie.

Regeneracja: `python3 scripts/art-slice.py [--out DIR] [--copy DIR]` (≈1 s).

## Pliki
| plik | zawartość |
|---|---|
| `atlas.png` | RGBA, 512 × 1024, **alfa prosta** (nie premultiplied), kolor przelany w przezroczyste piksele (bez ciemnych obwódek przy filtrowaniu i mipmapach) |
| `manifest.json` | opis części (niżej) |
| `assembled.png`, `overlay.png`, `exploded.png` | kontrola: złożenie w pozie spoczynkowej, wielokąty na karcie, atlas na tle |

## Pola `manifest.json` (`format: "underhearth-art-cutout/1"`)
- `atlas: { file, width, height, alpha: "straight", colourBleed: true }`.
- `units.modelPerPx` — jednostki modelu na piksel postaci (krasnolud 1,294 do szczytu hełmu; kontrakt v2).
- `bones` — 26 nazw w kolejności `BONE` (wielkimi literami, klucze `BONE`).
- `rest.drawn` — stawy **zmierzone na rysunku** (`[x, y, z]` na kość, jednostki modelu). Wyjątek od kontraktu
  tylko dla tego wariantu (zgoda lidera): proporcje rysunku (duża głowa, krótkie nogi) różnią się od presetu A.
  `rest.reference` = `referenceJoints(A)` do porównania. `buildArtDwarf` wpisuje `rest.drawn` do `RigInput.rest`.
- `lamp: { bone: "HEAD", offset: [x, y, z], radius }` — płomień kaganka (na rysunku kaganek stoi NA hełmie).
- `parts[]` — jedna karta (quad) na część:
  | pole | znaczenie |
  |---|---|
  | `name`, `bone`, `boneId` | część i kość (sztywnie, waga 1) |
  | `layer` | −1 strona daleka, 0 ciało, +1 strona bliska → z −0,25 / 0 / +0,25 |
  | `order` | kolejność w warstwie (wyżej = bliżej kamery; `buildArtDwarf` dodaje 0,004 × ranga) |
  | `rect: [x, y, w, h]` | prostokąt w atlasie, px, **początek w lewym górnym rogu** |
  | `pivotPx: [u, v]` | staw kości w obrazie części (px od lewego górnego rogu) |
  | `anchorModel: [x, y]` | pozycja **lewego górnego rogu** karty w przestrzeni modelu (spoczynek) |
  | `sizeModel: [w, h]` | rozmiar karty w jednostkach modelu |
  | opcjonalnie | `ident` (headgear / tool), `flow`, `ink`, `tool` (ToolInfo kilofa), `synthetic`, `copyOf`, `inpaintedPx`, `note` |

## Siatka z `buildArtDwarf` (v3.2)
- Atrybuty: `MESH_ATTRIBUTES` + **`aUv` vec2 (v w górę: v = 1 − y / H)** + `aFlow` (zero poza brodą), `color` biały,
  `aSlot` FIXED, `aEmissive` 0, `aLayer` = warstwa. Normalne (0, 0, 1) — karty jednostronne od strony kamery,
  lustro kierunku wymaga `DoubleSide` albo poprawki cullingu jak dla wypełnienia.
- `DwarfMesh.textured = true`, `hull = null` (obrys jest w rysunku), LOD0 = LOD1 = LOD2 (te same 20 kart, 40 tr.).
- `DwarfModel.atlas = { url: "art/gornik/atlas.png", width, height }` (URL względem strony; zmiana przez
  `buildArtDwarf(m, spec, { atlasUrl })`). `viewYawDeg = 0`.
- Każda rola buduje górnika (ograniczenie prototypu: 1 rola, 1 widok — profil).

## Uczciwe ograniczenia prototypu
- 1 rola, 1 widok (profil z lustrem); postać na karcie ma ~325 px do szczytu hełmu (~400 px z kagankiem) — w Izbie
  (218 px) atlas jest zmniejszany (dobrze), w Grodzie 95 px potrzebne mipmapy.
- Inpainting (dyfuzja) tam, gdzie jedna część zasłaniała drugą na rysunku: tułów pod ręką i brodą (6378 px),
  spódnica i pas pod dłonią (1485 + 1100 px) — widoczne dopiero przy dużym wychyleniu ręki/brody.
- Udo syntetyczne (rozciągnięta goleń, w rysunku zakryte spódnicą); daleka ręka i noga = przyciemnione kopie bliskich.
- Kilof z „KILOF (DETAL)” (rysunek w innej skali) powiększony ×2,07 do długości kilofa z widoku „PRZÓD” — lekko
  rozmyty w Izbie.
- Tylnik z rysunku to okrągła tarcza na plecach (`BACK`, `RigInput.back = "none"`: sztywno z tułowiem).
