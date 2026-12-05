# Turniej nr 4 — model i ruch krasnoluda (F3-1, runda 1)

**Status: runda 1 zakończona (12 wariantów × 4 role × 11 ujęć, zamrożony build 566cc91, światło L12).**
**Finaliści do rundy 2: d06 „Kontur” (79,0), d04 „Wycinanka” (77,2), d11 „Kowadło+” (75,3)** — wyniki w §6,
rekomendacja skali w §6.3. Lider: animator-ta; zespół i briefy: `docs/team/dwarf-team/BRIEFS.md`.

![Plansza dla właściciela: finaliści × Izba / Gród / Okolica / chód / kopanie](04-dwarf/r1_owner.jpg)

## 1. Pytanie

Z jakiej konstrukcji i w jakich proporcjach zbudować krasnoluda-robotnika, żeby w ilustrowanym przekroju
(baza i08 „Głębia warstw”, światło gry **L12** — decyzja właściciela 2026-11-28) gracz w 1 s odczytał **rolę** (nakrycie głowy + narzędzie + element na
plecach), **stan społeczny** (jeden akcent barwy) i **czy postać jest w świetle** — na zoomach Izba (~220 px),
Gród (~75 px) i Okolica (~24 px), w plamie lampy i na jej skraju — a 200 krasnoludów zmieściło się w budżecie?
Drugie pytanie (to samo stanowisko): czy rig proceduralny i cykle (spoczynek, chód, kopanie, wspinaczka,
noszenie) dają ruch „ciężki i pewny” bez ślizgania stóp i z czytelną antycypacją uderzenia. Trzecie (zasada
właściciela „świat skaluje się do modeli”): **jaka skala postaci** — wzrost w kaflach i w px na każdym zoomie —
daje najlepszą czytelność i detal; skala jest parametrem (`CHARACTER_SCALE`), świat i budowle dostosują się do wyniku.

## 2. Protokół

- **Kontrakt zespołu** (wspólny dla wszystkich wariantów): `src/render/anim/types.ts` (osie, kości, poza,
  wejścia z `path.moves` / `agent.progress` / zdarzeń symulacji, notify, animator), `src/render/characters/types.ts`
  (krasnolud jako dane: części, proporcje, rola, paleta, seed; siatka; renderer tłumu; ujęcia; metryki),
  `src/render/characters/direction.ts` (kierunek artystyczny jako dane, `referenceJoints`).
- **Jedna anatomia, wiele technik**: każdy wariant buduje te same części (karta `docs/art/concepts/dwarf.md`)
  inną techniką lub w innych proporcjach; ten sam rig, te same cykle, te same palety z tych samych seedów,
  te same materiały (płaska barwa 2–3 tony + obrys W1 o stałej grubości w px), to samo światło L12
  (`LAB_LIGHT_VARIANT`). Kontrakt v2 (2026-11-28): jednostki modelu + `CHARACTER_SCALE.worldPerModel`,
  zoomy z wysokości wzorcowego krasnoluda w px (`ZOOMS.dwarfPx`), LOD0 bez oszczędzania (miękki budżet 4000 tr.).
- **Stanowisko**: `dwarves.html` (własny świat: izba, tunel z przodkiem i szyb, korytarze pasków, ściana drabin,
  ciemny tunel z jedną pochodnią, sieć dla tłumu), łańcuch światła z laboratorium importowany bez zmian.
  Świat i kamery liczone ze skali i wysokości wzorcowej — identyczne dla wszystkich wariantów.
  Zrzuty 960×540 jako wycinki 1:1 ekranu 1080p (krasnolud ~218 / ~75 / ~24 px); szerokości kreski silnika
  przeskalowane ×2 do tej gęstości (`LAB_FRAME`).
- **Ujęcia** (identyczne dla każdego wariantu): `izba`, `grod`, `okolica`, `walk8`, `dig8`, `climb8`, `carry8`,
  `swiatlo`, `sil75`, `sil24`, `seq30` (opis w kontrakcie i briefie W3).
- **Zamrożony build** (vite build → serwer statyczny), sprawdzenie id wariantu, zero błędów konsoli.
- **Powtórzenie przebiegu**: `bash scripts/dwarf-e3run.sh <out> [warianty|all] ["scale=1.2&pxGrod=95"]`
  (build, `scripts/dwarf-tournament.mjs`, plansze `scripts/contact-sheet.py`, tabela
  `python3 scripts/dwarf-evaltable.py <out>` z podocenami metrycznymi czytelności i wydajności).

## 3. Warianty rundy 1 (12)

| id | Technika | Proporcje | Yaw | Co testuje |
|---|---|---|---|---|
| d01 | prymitywy wg karty | A „Kowadło” 3,4 gł. | 40° | kontrola — dosłownie tabela karty |
| d02 | bryły toczone i wyciągane | A | 40° | gładki obrys beczki, hełmu i butów |
| d03 | fasetowany low-poly | A | 40° | rysunkowa faseta vs koszt |
| d04 | wycinanka 2.5D | A | 0° (profil) | płaskie karty w 3 warstwach — najbliżej rysunku |
| d05 | figurka z drewna z fazami | A | 40° | „ciężka geometria podhalańska” w postaci |
| d06 | kontur 2D wyciągnięty z fazą | A | 25° | sylwetka projektowana w 2D, objętość „poduszki” |
| d07 | części instancjonowane | A (= d01) | 40° | bliźniak kosztowy d01 (inne wywołania rysowania) |
| d08 | glina SDF, jedna skóra | A | 40° | ciągła skóra z wagami 2 kości (objętość w stawach) |
| d09 | prymitywy | B „Beczka” 3,2 gł. | 40° | czy krąglej = słodziej |
| d10 | prymitywy | C „Słup” 3,6 gł. | 40° | czy wyżej = mniej krasnoludzko |
| d11 | prymitywy | A+ (barki 0,68, dłoń 0,16, broda 0,40) | 40° | przerysowane kowadło |
| d12 | prymitywy | 3,0 gł. | 40° | dolna granica wizji (strażnik przeciw chibi) |

Każdy wariant w 4 rolach: **hajer** (hełm-kopuła z kagankiem i kitką, kilof, tylnik), **cieśla** (kaptur ze
szpicem, topór, belka na barku), **tragarz** (opaska, nosidło z koszem nad barkami), **kowal** (czapa z osłoną
karku i okularem z miki, młot i szczypce, długi fartuch z przodu).

**Techniki w praktyce** (raport W1): jedna lista części (anatomia + ekwipunek ról z grupami tożsamości), techniki tylko
interpretują kształty; LOD1 strojone ręcznie nadpisaniami części, wspólny żeton LOD2 (trapez z butami, ≤ 60 tr.),
tułów eliptyczny (głębokość 0,74 szerokości), broda-klin z pasm przylegających do beczki tułowia.
- d01, d09–d12: prymitywy, segmenty z obwodu elipsy, gładkie normalne.
- d02: splajny beczki i spódnicy, głowa-jajo, nakrycia z profilu, kończyny z wybrzuszeniem, trzonki z gałką i okuciem.
- d03: 4–6 segmentów, płaskie cieniowanie, „struganie” wierzchołków z seeda.
- d04: profil części jako karta 0,02–0,032 w warstwach z −0,25 / 0 / +0,25; płaskie fartuchy w skrócie ~35°.
- d05: fazowane prostopadłościany i kliny, ośmioboki z fazowanymi końcami, kule strugane w ośmiokąty.
- d06: profil 2D wyciągnięty przez głębokość części z mocną zaokrągloną fazą.
- d07: siatki d01 w przestrzeni kości, osobny obrys na część (instancjonowanie części).
- d08: SDF + gładkie minimum, surface nets w łańcuchach, wagi 2 kości; tylko LOD0 (LOD1/2 jak d01).

## 3a. Ruch — wspólny dla wszystkich wariantów (W2)

| Klip | Sterowanie | Fazy i czasy | Notify | Okno przerwania |
|---|---|---|---|---|
| `idle` | czas, oddech 3–4 s | przenoszenie ciężaru, broda z opóźnieniem, odwiedzenie ud 14° (rozstaw stóp z karty) | — | zawsze |
| `walk` / `jog` | **droga** (faza = droga / krok podwójny) | blend po prędkości: chód → trucht z fazą lotu; miednica i nogi w profilu wzdłuż ruchu, tułów ku kamerze | 2 × `FOOT_DOWN` na cykl | zawsze (kontakt stopy) |
| `dig` | czas | **zamach 0,35 s → przytrzymanie 0,08 s → uderzenie 0,15 s → powrót 0,32 s**; narzędzie jako bryła w obu pięściach | `DIG_WINDUP`, `TOOL_SWOOSH`, `DIG_HIT` w klatce końca uderzenia, w punkcie lica kafla (błąd < 2 mm) | [trafienie, 1) i [0, 20% zamachu) |
| `build` | czas | rytm `dig` z młotem / toporem, belka cieśli odłożona | jak `dig` | jak `dig` |
| `climb` | **wysokość** (cykl = 2 szczeble) | każda kończyna 1 szczebel na ruch (60% taktu), biodra do drabiny, górny tułów skręcony 30° na prawy bok, narzędzia na plecach | 4 × `RUNG_GRAB` na cykl | między ruchami |
| `carry` | warstwa | pochylenie 8°, cięższy krok, `LOAD` widoczny tylko z ładunkiem | jak `walk` | — |
| `stunned`, `flee`, ledge, drop, land, ride | proste wersje rundy 1 | drop balistycznie, land z siłą od wysokości | `LAND` | — |

Pomiary (preset A): poślizg stopy podporowej 0,005% (chód 1,1 kafla/s) i 0,003% (2,5 kafla/s), szew cykli 0, stopy i dłonie
na szczeblach przy skalach 1,0 / 1,2 / 1,4; koszt animacji 200 krasnoludów 1,19 ms (Node, bundle), 0,68 ms przy
`setDetail(2)` dla Okolicy. **Kadencja przy 1,1 kafla/s: skala 1,0 → 2,95 kroku/s, 1,2 → 2,61, 1,4 → 2,42**
(karta: 2,22) — argument w rekomendacji skali (§7).

## 4. Metryki (automatyczne, `scripts/dwarf-tournament.mjs`)

| Metryka | Definicja | Cel |
|---|---|---|
| rozróżnialność ról 75 px / 24 px | 1 − IoU czarnych sylwetek par ról (wyrównanie środków ciężkości); min. para; trafność klasyfikacji najbliższym wzorcem spoczynku dla 8 póz × 4 role | min. para jak największa; trafność 75 px ≥ 90%, 24 px ≥ 75% |
| kontrast postaci do tła | średnie L\* wypełnienia vs pierścień 6–12 px poza obrysem, w plamie i na skraju | ΔL\* ≥ 15 |
| akcent | udział pikseli wypełnienia z C\* > 30 | ≤ 10% sylwetki |
| poślizg stóp | maks. prędkość stopy podporowej / prędkość chodu (chód koncepcyjny i 2,5 kafla/s) | < 2% |
| ciągłość cyklu | skok kości na szwie cyklu | ≤ 0,01 kafla |
| stabilność sylwetki | średnie i min. IoU kolejnych klatek 30 kl./s (`seq30`) | wysokie, bez zapadnięć |
| koszt | trójkąty na LOD (budżet 4000 miękki / 400 / 60), wywołania rysowania 1 vs 200, czas klatki 0 vs 200, ms animacji 200 | 200 krasnoludów w kilku wywołaniach |

## 5. Rubryka (ocena lidera, CLAUDE.md)

czytelność 25 · wow 25 · atmosfera 15 · spójność z wizją 10 · skalowalność 10 · wydajność 10 · oryginalność 5.
Czytelność i wydajność opierają się na metrykach; wow, atmosfera, spójność i oryginalność — na planszach
(Izba, Gród, Okolica, paski ruchu) z uzasadnieniem w tabeli ocen. Odrzucenie z urzędu: chibi (głowa > ⅓
wzrostu bez nakrycia), rola nieczytelna z sylwetki przy 75 px, podobieństwo do postaci z referencji lub innej gry.

## 5a. Przebieg prac zespołu

- **E1 (2026-11-28)** — odbiór: `docs/team/dwarf-team/E1-REVIEW.md`. Działają: 11 wariantów × 4 role × 3 LOD,
  rig z IK i lokomocją bez poślizgu (0%), stanowisko z 11 ujęciami (26 s na wariant), 200 krasnoludów w 8 wywołaniach
  rysowania. Do poprawy przed turniejem: odpowiedź materiału postaci na światło L12 (akcent C\* > 30 w 67–88%
  wypełnienia, strój za jasny), światło stanowiska za jasne, obrys rwany w L12, broda „deska”, kitka i kaganek jak
  rogi, żetony LOD2 bez szerokiej podstawy, trzymanie kilofa i topora.
- **E2 (2026-11-28)** — W1: 12 wariantów (d08 SDF), broda-klin z pasm, kitka-pędzel, żeton LOD2 z szeroką
  podstawą, cięższy młot i dłuższe szczypce; W2: kopanie, budowa, wspinaczka, maszyna stanów, `pose()` czyste,
  `setDetail` dla Okolicy; W3: światło stanowiska jak w scenach tonu, materiał `DWARF_TONE`, obrys ciągły w L12,
  parametry `scale`, `pxIzba/pxGrod/pxOkolica`, `lightgain`, benchmark lustra (`split` ~35% taniej od `discard`).
  Uwaga W3 dla silnika: w Chromium `gl.finish` nie czeka na GPU — czasy laboratorium (`src/lab/frametime.ts`)
  mogą być zaniżone; stanowisko mierzy zegarem ściennym między dwoma odczytami 1 px.
- **Reguła ruchu (z E1)**: przy lokomocji miednica i nogi w profilu wzdłuż ruchu (stopy bez dryfu), tułów, broda
  i głowa skręcone ku kamerze o yaw wariantu; w spoczynku i przy pracy całe ciało pod yaw wariantu.

## 6. Wyniki rundy 1

Przebieg: `bash scripts/dwarf-e3run.sh /tmp/underhearth-dwarf/r1 all` na commicie 566cc91 — 12 wariantów, 464 s,
0 błędów konsoli, 0 błędów póz. Plansze: `04-dwarf/r1_izba.jpg`, `r1_grod.jpg`, `r1_walk8.jpg`, `r1_dig8.jpg`,
`r1_climb8.jpg`, `r1_swiatlo.jpg`, `r1_sil75.jpg`; wycinki 1:1 (krasnolud 218 / 75 px): `r1_izba_1to1.jpg`,
`r1_grod_1to1.jpg`; dane: `r1_table.md`, `r1_eval.json`. Warunki: skala 1,0, zoomy 218 / 75 / 24 px,
`lightgain=0,5`, materiał `DWARF_TONE` wspólny dla wszystkich.

### 6.1 Tabela metryk

| wariant | tr. LOD0/1/2 | sylw. 75 px: min 1−IoU / trafność | sylw. 24 px: min / trafność | |ΔL\*| światło / mrok | ΔL\*≥15 | akcent C\*>30 maks. | stab. min IoU | klatka 0→200 [ms] | wywołania 200 | anim. 200 [ms] | wzrost | czytelność (metr.) | wydajność (metr.) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| d01-karta | 3775/374/60 | 0,34 / 0,81 | 0,28 / 0,75 | 19,2 / 10,5 | 0,69 | 0,04 | 0,826 | 285→496 | 8 | 3,6 | 1,28 | 6,47 | 9,26 |
| d02-toczone | 4640/382/60 | 0,34 / 0,81 | 0,28 / 0,75 | 19,1 / 10,5 | 0,69 | 0,04 | 0,831 | 306→507 | 8 | 3,7 | 1,28 | 6,46 | 9,47 |
| d03-fasety | 1635/374/60 | 0,35 / 0,78 | 0,28 / 0,75 | 19,2 / 9,4 | 0,69 | 0,04 | 0,819 | 298→495 | 8 | 3,3 | 1,28 | 6,28 | 9,46 |
| d04-wycinanka | 3384/372/60 | 0,35 / 0,84 | 0,34 / 0,78 | 22,0 / 13,2 | 0,75 | 0,04 | 0,636 | 308→583 | 8 | 4,5 | 1,28 | 7,08 | 8,91 |
| d05-drewno | 4631/374/60 | 0,34 / 0,81 | 0,28 / 0,75 | 19,3 / 9,8 | 0,69 | 0,04 | 0,826 | 346→512 | 8 | 4,9 | 1,28 | 6,47 | 10,00 |
| d06-kontur | 4319/372/60 | 0,25 / 0,84 | 0,28 / 0,81 | 23,8 / 14,7 | 0,81 | 0,04 | 0,807 | 284→507 | 8 | 3,5 | 1,28 | 6,61 | 9,15 |
| d07-czesci | 3775/374/60 | 0,34 / 0,81 | 0,28 / 0,75 | 19,2 / 10,5 | 0,69 | 0,04 | 0,826 | 287→533 | 274 | 6,7 | 1,28 | 6,46 | 6,48 |
| d08-glina | 5107/374/60 | 0,34 / 0,81 | 0,28 / 0,75 | 19,2 / 10,5 | 0,69 | 0,04 | 0,826 | 299→479 | 8 | 3,4 | 1,28 | 6,47 | 9,62 |
| d09-beczka | 3775/374/60 | 0,34 / 0,75 | 0,32 / 0,81 | 18,2 / 8,8 | 0,62 | 0,04 | 0,832 | 286→499 | 8 | 3,1 | 1,21 | 6,32 | 9,24 |
| d10-slup | 3775/374/60 | 0,34 / 0,84 | 0,26 / 0,81 | 21,2 / 9,9 | 0,69 | 0,04 | 0,798 | 295→505 | 8 | 3,8 | 1,39 | 6,76 | 9,32 |
| d11-kowadlo | 3839/374/60 | 0,34 / 0,78 | 0,26 / 0,75 | 19,3 / 9,6 | 0,62 | 0,04 | 0,819 | 279→496 | 8 | 5,2 | 1,28 | 6,13 | 9,17 |
| d12-trzy-glowy | 3811/374/60 | 0,34 / 0,81 | 0,28 / 0,81 | 19,4 / 9,8 | 0,69 | 0,04 | 0,834 | 285→513 | 8 | 3,4 | 1,29 | 6,65 | 9,11 |

Czasy klatki to SwiftShader (CPU) — porównywalne tylko względnie; różnice ±40 ms między wariantami o tym samym koszcie
to szum (por. klatka bez krasnoludów 279–346 ms przy identycznej scenie).

**Najważniejsze obserwacje z metryk:**
1. **Technika różnicuje przede wszystkim zoom Izba.** LOD1 większości technik wraca do wspólnych kształtów bazowych
   (budżet 400 tr.), a LOD2 jest wspólnym żetonem — w Grodzie d01, d02, d05, d07 i d08 mają identyczne sylwetki
   i kontrast, w Okolicy wszystkie 12 wariantów są takie same. Własne LOD1 mają tylko d04 i d06 (i to one różnią
   się w metrykach Grodu). Wniosek dla rundy 2: technika finalisty musi mieć **własne LOD1**.
2. **Role czytają się z sylwetki**: trafność klasyfikacji 75–84% (75 px) i 75–81% (24 px); najbliższa para to prawie
   zawsze **hajer–kowal** (kopułowe nakrycie + narzędzie, 1 − IoU 0,26–0,35) — zadanie rundy 2.
3. **Kontrast figury do tła** w plamie lampy 18–24 L\* (cel ≥ 15) we wszystkich wariantach; poza plamą 9–15 L\*;
   najlepiej d06 (23,8 / 14,7) i d04 (22,0 / 13,2). Tragarz poza plamą ma jasny kosz na ciemnym tle (ΔL\* +2…+3).
4. **Akcent** ≤ 4% pikseli postaci z C\* > 30 (cel ≤ 10%) — reguła „nasycenie = informacja” spełniona.
5. **Stabilność** kolejnych klatek 30 kl./s: chód 0,94–0,98, kopanie 0,80–0,83, ale **d04 0,64** (kopanie) i 0,71
   (kucie) — płaskie karty obracające się przy szybkim zamachu „przeskakują”.
6. **Koszt**: 200 krasnoludów = 8 wywołań rysowania (role × wypełnienie/obrys), Okolica 9; **d07 (części) 274**
   i +2,4 ms wysyłki macierzy — instancjonowanie części przegrywa ze spawaną siatką skórowaną. Animacja + wysyłka
   200 krasnoludów w przeglądarce 3,1–5,2 ms (SwiftShader; Node 1,19 ms, z `setDetail(2)` 0,68 ms). Lustro przez
   osobne kubełki kierunku (`split`) jest ~35% tańsze od `discard` przy tym samym obrazie (benchmark W3).

### 6.2 Rubryka (lider)

Czytelność = podocena metryczna (`dwarf-evaltable.py`) × 2,5 z korektą za wady widoczne na planszach; wydajność
równa dla wariantów w granicach szumu, obniżona tylko za realny koszt (d07 wywołania, d04 wypełnienie kart).

| Wariant | Czytelność 25 | Wow 25 | Atmosfera 15 | Spójność 10 | Skalowalność 10 | Wydajność 10 | Oryginalność 5 | **Suma** |
|---|---|---|---|---|---|---|---|---|
| **d06 Kontur** | 16,0 | 19 | 13 | 8,5 | 8,5 | 9,5 | 4,5 | **79,0** |
| **d04 Wycinanka** | 16,7 | 19 | 12,5 | 8 | 8,5 | 8 | 4,5 | **77,2** |
| **d11 Kowadło+** | 15,3 | 17,5 | 11 | 9 | 9 | 9,5 | 4 | **75,3** |
| d02 Toczone | 16,2 | 17 | 11 | 9 | 8,5 | 9,5 | 3,5 | 74,7 |
| d10 Słup | 16,9 | 17 | 11 | 7,5 | 9 | 9,5 | 3,5 | 74,4 |
| d01 Karta | 16,2 | 16 | 11 | 9 | 9 | 9,5 | 3 | 73,7 |
| d05 Drewno | 16,2 | 16 | 11 | 8 | 8,5 | 9,5 | 4 | 73,2 |
| d08 Glina | 16,2 | 16,5 | 11 | 9 | 7,5 | 9,5 | 3,5 | 73,2 |
| d03 Fasety | 15,7 | 14 | 11 | 7,5 | 9 | 9,5 | 3,5 | 70,2 |
| d12 Trzy głowy | 16,6 | 14 | 11 | 6,5 | 9 | 9,5 | 2,5 | 69,1 |
| d09 Beczka | 15,8 | 14 | 10,5 | 7 | 9 | 9,5 | 3 | 68,8 |
| d07 Części | 16,2 | 16 | 11 | 9 | 7 | 6,5 | 3 | 68,7 |

**Uzasadnienie:**
- **d06 „Kontur”** — najcięższa, najbardziej „kowadłowa” bryła (profil 2D wyciągnięty z grubą zaokrągloną fazą);
  w L12 najlepszy kontrast w plamie i poza nią (23,8 / 14,7 L\*), stabilny ruch; ciemna masa z jasnym okiem lampki
  najwierniej realizuje biblię §2.3. Wada: najbliższa para ról przy 75 px (hajer–cieśla 0,25) i LOD0 4319 tr.
- **d04 „Wycinanka”** — najbardziej ilustracyjny (płaskie karty jak wycinanka papierowa, czysta sylwetka, najwyższa
  podocena czytelności 7,08 i najlepsza rozróżnialność przy 24 px 0,34). Wady: czysty profil gubi szerokość barków
  (kowadło widać słabiej), kaptur cieśli w profilu z czerwonym chwostem grozi skojarzeniem z ogrodowym krasnalem,
  karty przeskakują przy szybkim zamachu (stabilność 0,64), wyższy koszt wypełnienia.
- **d11 „Kowadło+”** — wygrywa jako proporcje: przerysowane dłonie, barki i broda najlepiej realizują wizję („wielkie
  dłonie i narzędzia, ciężko i pewnie”); technika jak d01. W rundzie 2 jako **dawca proporcji** dla d06 i d04.
- d02 i d10 blisko podium: d02 to najstaranniejsze bryły (gładki obrys), ale w Grodzie nieodróżnialny od d01;
  d10 „Słup” jest szlachetny i najlepiej czytelny z proporcji, ale traci krasnoludzkość (1,39 kafla, węższe barki).
- d09 „Beczka” i d12 „Trzy głowy” potwierdzają ryzyka z karty: krąglej i z większą głową = słodziej (spójność).
- d07 — ten sam obraz co d01 za 34× więcej wywołań rysowania: **instancjonowanie części odrzucone**, w grze spawana
  siatka skórowana z teksturą kości.
- d08 — gładka skóra SDF różni się od d01 tylko w zbliżeniu Izby (LOD1/2 to prymitywy), a kosztuje 5107 tr. i czas
  budowy; zostaje jako technika dla postaci bohaterskich (towarzysze w zbliżeniu), nie dla tłumu.

**Ślepy test oryginalności** (CHARTER §4) — do przeprowadzenia przez game-director na planszy finalistów w rundzie 2.

### 6.3 Rekomendacja skali (zasada właściciela „świat skaluje się do modeli”)

Eksperyment na finalistach (`dwarf-e3run.sh` z `pxGrod=95`, `pxGrod=115`, `scale=1.4&pxGrod=95`, `lightgain=1`;
plansza `04-dwarf/r1_scale_d06.jpg`). Uwaga metodyczna: przy 95 i 115 px siatka ujęć sylwetek wychodzi poza kadr,
więc metryki sylwetek i stabilności z tych przebiegów są nieważne — o pikselach rozstrzygają kadry Grodu
i kontrast (ten nie zmienia się istotnie: d06 23,8 → 23,8 → 24,2 L\* w plamie).

| Gród (1080p) | Co widać (d06) | Ocena |
|---|---|---|
| 75 px | role czytelne z sylwetki, twarze i brody to plamy; w kadrze ~14 wysokości krasnoluda | za mało detalu dla „głównych postaci” |
| **95 px** | lampka, twarz, broda i dłoń na narzędziu czytelne; w kadrze ~11 wysokości krasnoluda | **najlepszy kompromis** |
| 115 px | detal jak w małej Izbie, ale kadr obejmuje jeden odcinek tunelu — gród przestaje być widoczny | za ciasno na widok roboczy |

| Skala | Wzrost | Kafel na ekranie przy 95 px | Ruch (W2) |
|---|---|---|---|
| 1,0 | 1,29 kafla | 73 px/kafel; w kadrze 1080p ~14,7 kafla w pionie | strop 2 kafle nad stopami poza zasięgiem 3 ról; kadencja 2,95 kroku/s przy 1,1 kafla/s |
| **1,4** | **1,81 kafla** | **52 px/kafel; ~20,6 kafla w pionie** | **zasięg stropu dla wszystkich ról, szczeble dokładne, kadencja 2,42 kroku/s (karta 2,22), ciało nadal 2 wiersze nawigacji** |

**Rekomendacja:** **skala 1,4 (krasnolud 1,81 kafla) i Gród 95 px** przy 1080p. Daje to jednocześnie **większe
postacie** (95 zamiast 75 px — detal twarzy, brody, lampki, narzędzi) i **więcej świata w kadrze** (kafel 52 zamiast
58 px, ~20 kafli w pionie zamiast ~19), bo świat dostosowuje się do krasnoluda. Izba zostaje przy ~218 px (już pełny
detal); Okolicę proponuję podnieść z 24 do ~30 px (do sprawdzenia w rundzie 2 — przy 24 px wszystkie techniki dają
ten sam żeton). Skutki dla innych działów (punkt kontrolny „Weryfikacja skali”): tunel minimalny 2 kafle = 1,1
wysokości krasnoluda (ciasno, ale czytelnie — rozważyć 3 kafle dla korytarzy grodu), szczeble co 0,25 kafla (~0,7 nogi),
prędkości nawigacji w kaflach/s do przeliczenia (chód 1,1 kafla/s przy skali 1,4 to krok 0,455 kafla).
W prawdziwym świetle gry (`lightgain=1`) kontrast trzyma się (12–18 L\* poza plamą), ale akcent rośnie do 8–13%
pikseli postaci — strojenie `figDesat` w rundzie 2.

## 7. Konflikt do rozstrzygnięcia: prędkość chodu a anatomia (analiza lidera)

Nawigacja liczy chód krasnoluda jako **400 ms/kafel = 2,5 kafla/s** (`src/sim/nav`, model balansu). Karta konceptu
każe chodzić **„ciężko i pewnie”: 2 kroki / 0,9 s** przy nogach **0,30 kafla** (23% wzrostu).
- Długość kroku przy takiej nodze (udo + goleń ≈ 0,22, but 0,22 z przetaczaniem stopy): ~0,33–0,40 kafla →
  przy kadencji z karty prędkość **~0,75–0,9 kafla/s**.
- Liczba Froude'a v² / (g·L) dla L = 0,30 m: przy 0,8 m/s ≈ 0,22 (spokojny chód), przy 2,5 m/s ≈ **2,1 (bieg)**;
  naturalne przejście chód → bieg wypada przy Fr ≈ 0,5, czyli **~1,2 kafla/s**.
- Wniosek: przy 2,5 kafla/s każdy krasnolud w grodzie musiałby stale truchtać z kadencją ~4 kroków/s albo
  ślizgać stopami — oba wyniki łamią wizję („ruch ciężki i pewny”, „bez gagów”).
- **Rekomendacja** (do systems-designer + gameplay, decyzja game-director/producenta): chód **1,0–1,2 kafla/s**
  (~850–1000 ms/kafel) jako domyślny, trucht 2,0–2,5 kafla/s tylko dla ucieczki, alarmu i rozkazu „biegiem”;
  utratę przepustowości logistyki oddać przez tory, windy i tragarzy (to i tak oś postępu gry). Do tego czasu
  animator obsługuje cały zakres (blend chód ↔ trucht po prędkości, faza sterowana drogą — bez poślizgu).

### 7a. Skala postaci — dane z rigu (W2, preset A)

| Skala (`worldPerModel`) | Wzrost [kafle] | Kadencja przy 1,1 kafla/s | Chód koncepcyjny (2,22 kroku/s) | Zasięg stropu 2 kafle nad stopami | Ciało w nawigacji |
|---|---|---|---|---|---|
| 1,0 | 1,29 | 2,95 kroku/s | 0,69 kafla/s | tylko część: hajer brakuje 0,16, cieśla 0,37, kowal 0,50 | 2 wiersze |
| 1,2 | 1,55 | 2,61 | 0,83 | hajer tak, cieśla brakuje 0,06, kowal nie | 2 wiersze |
| **1,4** | **1,81** | **2,42** (karta 2,22) | 0,97 | **wszystkie 3 role** | 2 wiersze |
| ≥ 1,55 | ≥ 2,0 | — | — | strop się odsuwa | **3 wiersze** (nowa geometria tuneli) |

Wniosek z ruchu: **skala ~1,4** spełnia jednocześnie zasięg pracy do stropu dla wszystkich ról, dokładne szczeble
i kadencję bliską karcie przy tymczasowej prędkości 1,1 kafla/s, nie zmieniając jeszcze wysokości ciała w nawigacji
(2 wiersze). Ostateczna rekomendacja (z czytelnością w px) — §6.3.

## 8. Plan rundy 2

**Start 2026-11-28** (decyzja producenta: skala 1,4 i Gród 95 px tymczasowo, do decyzji właściciela). Briefy i kontrakt
v3: `docs/team/dwarf-team/BRIEFS-R2.md`. **Priorytet producenta: skok jakości detalu w Izbie** (twarz, broda jako masa
włosa z warkoczami i znakami cechu, detal stroju, narzędzia z materiałem; LOD0 do 8000 tr.), przy 95 px rola, twarz
i lampka w 1 s, maszyna stanów na prawdziwej symulacji (`src/sim`, tylko odczyt), reguła tonu stroju dla concept-artist.
**Warianty rundy 2**: `r2-kontur-a` (d06, A), `r2-kontur-ap` (d06, A+), `r2-wycinanka-ap` (d04, A+, yaw 15–20°),
`r2-karta-ap` (kontrola = d11 z detalem rundy 2); nowe ujęcia `twarze` (zbliżenia 218 px) i `sim8` (prawdziwa symulacja).

**Poziom szczegółowości (wejście właściciela 2026-11-29, `BRIEFS-R2.md` R2.1)**: z lokalnych ilustracji innego studia
(tylko jako inspiracja poziomu detalu, nigdy w repo ani na planszach, bez kształtów i proporcji) przenosimy cztery cechy:
linie wewnętrzne tuszem na granicach części, fałdach, szwach i łatach; faktura włosa, brody i futra kreską wzdłuż włosa
oraz kreskowanie cienia; twarz zawsze czytelna (oczy tuszem z kontrastem jasne/ciemne, brwi, nos); gruby obrys o zmiennej
grubości. **Nowa metryka — gęstość tuszu wewnątrz sylwetki**: postać przeskalowana do H px (218 / 95), piksel tuszu =
L\* < 35 i (maksimum L\* w oknie (2r+1)², r = max(1, round(H/110))) − L\* > 25, wnętrze = maska wypełnienia zerodowana
o max(2, round(0,018 H)) px; gęstość = udział pikseli tuszu we wnętrzu.

| Pomiar | 218 px | 95 px |
|---|---|---|
| referencje właściciela (3 postacie, tylko liczby) | 0,14–0,25 | 0,15–0,19 |
| runda 1, przybliżenie z kadrów izby (d01 / d04 / d06 / d11, średnia ról) | 0,12 / 0,12 / 0,07 / 0,12 | 0,10 / 0,10 / 0,06 / 0,10 |
| **cel rundy 2** | **0,15–0,28** | **0,12–0,20** (górna granica: faktura, nie szum) |

Wrażliwość definicji: próg luźniejszy (L\* < 28, różnica > 15) liczy cieniowanie ciemnych strojów jako tusz i zawyża
naszą rundę 1 do poziomu referencji (0,13–0,18) — dlatego wiąże próg ostrzejszy. Wniosek: tusz (L\* ~9) czyta się
dopiero na powierzchni o L\* ≥ ~34, więc strój w plamie trzymamy w górnej części pasma 26–36.
Zadania z rundy 1:
1. **Własne LOD1 techniki** (≤ 400 tr.) — w Grodzie finalista ma wyglądać jak w Izbie, nie jak wspólny prymityw.
2. **Hajer ≠ kowal z sylwetki**: kowal dostaje płaski kapelusz z osłoną karku zamiast kopuły albo wyższy komin
   czapy; cel: najbliższa para ról 1 − IoU ≥ 0,35 przy 75 px i ≥ 0,30 przy 24 px, trafność ≥ 90% / 80%.
3. **d04**: usunąć „przeskakiwanie” kart przy zamachu (stabilność kopania ≥ 0,80) — obrót kart ograniczony do
   osi widoku albo podział zamachu na pozy kluczowe; wariant d04 z lekkim skrętem 15–20° (szerokość barków);
   kaptur cieśli bez skojarzenia z ogrodowym krasnalem (szpic krótszy, opadający, chwost w barwie stanu, nie czerwień).
4. **Ton materiału** (`DWARF_TONE`): strój 26–36 L\* w plamie, ≥ 24 w Grodzie, kontrast ≥ 15 — strojenie wspólne
   dla finalistów; jasny kosz tragarza przyciemnić na skraju światła.
5. **Skala i piksele** — przyjąć rekomendację §6.3 do wszystkich ujęć rundy 2 (świat stanowiska przeliczony).
6. **Integracja**: lustro `split` jako domyślne, `setDetail(2)` dla Okolicy, kontrakt v3 (prośby W2: `setDetail`,
   `NOTIFY.TOOL_HIT`, `worldPerModel` i nachylenie w `ClipContext`, rozstaw szczebli ~0,7 nogi; `ShotDwarf.z`
   przez `probe.playZ`), test oryginalności na ślepo (game-director).

Runda 2 domyka też **pełną maszynę stanów** na prawdziwej symulacji (`src/sim/dwarves.ts`).

**Stany i wejścia** (kontrakt `AS`, `AnimInput`, `AnimEdge`, `AnimEvent`):

| Stan | Wejście z symulacji | Klip / logika | Wyjście |
|---|---|---|---|
| IDLE | `SIM.IDLE`, brak krawędzi | `idle` + trzymanie wg roli, wiercenie z seeda co 6–12 s | każda krawędź, praca, zagrożenie |
| WALK | krawędź `WALK_L/R` | blend `walk` ↔ `jog` po prędkości krawędzi, faza z drogi | koniec ścieżki → IDLE (krok domykający na kontakcie stopy) |
| LEDGE | `STEP_UL/UR` (700 ms, półka 1 kafel) | wspięcie: dłonie na krawędzi półki → kolano → wstanie; korzeń po łuku | WALK / IDLE |
| STAIRS | `STAIR_*` (600 / 500 ms) | chód z IK stóp na stopniach (`probe.floorAt`) | WALK |
| DROP → LAND | `DROP_L/R`, `FALL` (`rows`) | odbicie / puszczenie szczebla, lot balistyczny, przysiad lądowania z siłą od `rows`; `fell.damage > 0` → STUNNED | IDLE / WALK |
| CLIMB | `UP` / `DOWN` (900 / 600 ms na wiersz) | `climb` plecami do kamery, faza z wysokości, wejście i zejście z drabiny jako osobne pół-cykle | WALK / IDLE |
| RIDE | `LINK` (winda, tory, lina, most) | stanie / trzymanie się / chód po moście | wg następnej krawędzi |
| DIG / BUILD | `SIM.WORK` + `WORK.DIG` / `BUILD` | `dig` / `build`, cel z `workX/workY` (przed stopami, przed głową, pod stopami, strop) | `digDone` → ostatnie uderzenie i powrót → IDLE |
| FLEE | `SIM.FLEE`, `danger = 1` | `jog` + osłona głowy, spojrzenie przez ramię | IDLE po wyjściu spod stropu |
| STUNNED | `SIM.STUNNED` | przysiad, kołysanie, wstawanie | IDLE |
| HIDDEN | `SIM.BURIED`, `SIM.DEAD` | nic nie rysujemy (tragedia przez odejmowanie); zgaszona lampka zostaje w świecie | `rescued` → STUNNED |

**Przejścia** (czasy blendu): domyślnie 0,15–0,2 s; do DIG/BUILD 0,15 s z dosunięciem stóp; do FLEE i HIDDEN
natychmiast lub 0,08 s; z DIG tylko w oknie przerwania (od trafienia do 20% kolejnego zamachu) — **gameplay czyta
`canCancel()`** i kończy akcję po uderzeniu (wymaga uzgodnienia z gameplay-programmer); zmiana kierunku = lustro
w klatce kontaktu stopy.

**Zdarzenia animacji** (dla vfx-artist i sound-designer, przez `drainNotifies`):

| Notify | Kiedy | Dane | Odbiorca |
|---|---|---|---|
| `FOOT_DOWN` | kontakt pięty (2 na cykl chodu) | pozycja stopy, siła (ładunek, trucht) | dźwięk kroku per podłoże, pył |
| `DIG_WINDUP` | start zamachu | pozycja narzędzia | dźwięk napięcia (opcjonalnie) |
| `TOOL_SWOOSH` | środek uderzenia | pozycja głowicy | świst |
| `DIG_HIT` | klatka uderzenia (koniec fazy 0,15 s) | punkt `strike` w świecie, siła (ostatnie uderzenie = 1) | iskry/pył (F3-2), dźwięk per materiał (F3-4), synchronizacja z `digCrack` |
| `RUNG_GRAB` | dłoń na szczeblu | pozycja dłoni | stuk drewna |
| `LAND` | lądowanie | siła od `rows` | tąpnięcie, pył |
| `PICK_UP` / `PUT_DOWN` | podjęcie / odłożenie ładunku | pozycja `LOAD` | dźwięk worka / kamienia |

**Synchronizacja kopania z symulacją**: liczba uderzeń na kafel = zaokrąglony czas kopania / długość cyklu;
cykl rozciągany ±15%, żeby **ostatnie uderzenie trafiło w `digDone`**, a pęknięcia `digCrack` (25/50/75%)
wypadły na kolejnych `DIG_HIT` — wymaga od gameplay odczytu postępu (`dig.progressAt`) i przewidywanego czasu.

**Integracja z silnikiem** (lista otwarta, uzupełniana raportem W3): materiał postaci i obrys skórowany jako
część stylu w `src/render/` (dziś kopia w `src/render/characters/render/`), lampki krasnoludów w polu światła
(dziś światła dynamiczne ≤ 12), obrys W1 postaci a kreska terenu (2,6 px w laboratorium vs 4 px w biblii).

## 9. Turniej ścieżek produkcji postaci (prototyp, 2026-12-05)

**Pytanie (właściciel)**: czy krasnoludy powstają proceduralnie w 3D (dotychczasowy turniej), jako **ilustrowana
wycinanka** z karty postaci właściciela (obrazy z generatora, części na kartach animowanych tym samym rigiem), czy jako
**rysunek kodem** (SVG pisany ręcznie w kodzie). Plan zatwierdzony przez właściciela; właściciel świadomie przyjmuje
podobieństwo stylu karty do referencji detalu (ślepy test oryginalności tylko informacyjnie).

**Zasada repozytorium**: obrazy właściciela, atlas i manifest wycinanki oraz plansza z ich pochodnymi leżą tylko
lokalnie (`.reference/owner-art/`, `/tmp/underhearth-dwarf/paths/`) — trafią do repo dopiero, jeśli ścieżka wygra.

**Trzy kolumny, te same ujęcia L12 (skala 1,4, Izba 218 / Gród 95 / Okolica 24 px), górnik:**
| Kolumna | Jak powstaje | Ruch | Koszt |
|---|---|---|---|
| Proceduralne 3D (`r2-karta-ap`) | anatomia jako dane + prymitywy z detalem rundy 2 (twarz, broda, pasy, łaty, nity) | rig + IK W2, wszystkie cykle | 6488 / 468 / 60 tr. (LOD0/1/2), 8 wywołań na 200 krasnoludów |
| Ilustrowana wycinanka (`art-gornik`) | `scripts/art-slice.py` tnie widok „BOK” karty na 20 części → atlas 512 × 1024 + manifest; `buildArtDwarf` (W1) stawia karty-quady na kościach, materiał z atlasem i światłem L12 (W3) | ten sam rig W2 (stawy zmierzone na rysunku) | 40 tr. na krasnoluda |
| Rysunek kodem (`scripts/dwarf-svg-miner.py`) | ścieżki SVG, pociągnięcia z seeda, filtry plamistości i nierówności kreski | brak (1 poza) | — |

**Gęstość tuszu wewnątrz sylwetki** (metryka z §8; tylko liczby):
| Źródło | 218 px | 95 px |
|---|---|---|
| referencje poziomu detalu (inne studio) | 0,14–0,25 | 0,15–0,19 |
| karta właściciela (wycinanka złożona w spoczynku) | 0,12 | 0,105 |
| proceduralne `r2-karta-ap` (przybliżenie z kadru izby) | 0,105 | 0,087 |
| rysunek kodem (SVG) | 0,10 | 0,06 |
Wniosek: ilość kreski wewnątrz sylwetki jest u trzech ścieżek podobna (0,10–0,12); różnica widoczna gołym okiem to
**jakość i charakter linii** (rysunek ręczny z fakturą vs geometria vs wektor), nie ich liczba.

**Metryki stanowiska (przebieg końcowy, zamrożony build 48d575e, atlas i materiał po poprawkach W1/W3, L12, skala 1,4):**
| Metryka | Proceduralne `r2-karta-ap` | Wycinanka `art-gornik` | Uwagi |
|---|---|---|---|
| trójkąty na krasnoluda (LOD0/1/2) | 6488 / 468 / 60 | 40 / 40 / 40 | wycinanka = 20 kart |
| wywołania rysowania, 200 krasnoludów | 8 | 4 | wycinanka bez skorupy obrysu |
| klatka 0 → 200 krasnoludów (SwiftShader, względnie) | 210 → 274 ms | 244 → 281 ms | w granicach szumu |
| kontrast figury do tła, górnik w plamie / na skraju | −16,9 / −11,6 L\* | −14,4 / −9,3 L\* | rysunek jaśniejszy od stroju proceduralnego |
| akcent C\* > 30 (maks.) | 3% | 8% | barwy rysunku nie są odbarwiane |
| stabilność kolejnych klatek: chód / kopanie (min. IoU) | 0,95 / 0,84 | 0,92 / 0,64 | karty jednego rysunku przy szybkim zamachu |
| jasna obwódka (piksele L\* > 85 w pasie 2 px wokół sylwetki, izba) | 15 na zewnątrz | 0 | po poprawce W1/W3: erozja, dekontaminacja, alfa premnożona |
| wzrost (z kagankiem) | 1,28 | 1,62 | kaganek na rysunku stoi nad hełmem |
| rozróżnialność ról | 1 − IoU 0,27, trafność 84% | — | w prototypie wszystkie role = górnik (nieporównywalne) |

**Ograniczenia prototypu (uczciwie):**
1. **Jedna rola, jeden widok**: tylko górnik, profil z karty „BOK” odbity lustrem; pozostałe role w wariancie to górnik.
   Ujęcia z 4 rolami (rozróżnialność ról z sylwetki) są dla wycinanki nieporównywalne.
2. **Brakujące części ciała**: karta pokazuje postać w jednej pozie — tułów pod ręką i brodą, pas i spódnica pod dłonią
   uzupełnione prostym inpaintingiem, udo zbudowane z brzegu spódnicy, daleka ręka i noga to przyciemnione kopie
   bliskich; nogi wychodzą wąskie z małym butem. Prawdziwa poprawka = **karta części od właściciela** (każda część
   osobno, płaskie tło, neutralne światło, te same widoki) — szablon promptu przygotowuje producent.
3. **Rozdzielczość źródła**: postać na karcie ma ~325 px (z kagankiem ~400 px); w Izbie (218 px) rysunek jest
   zmniejszany, ale kilof (powiększony ×2,07 z detalu karty) jest lekko rozmyty.
4. **Ruch z modelu 3D na płaskim rysunku**: przy szybkim zamachu karty przeskakują (stabilność kopania 0,64 przy 0,84
   w 3D); rękawica zaciśnięta na trzonku leży dobrze w pozie „kilof na barku” (sprawdzone w zbliżeniu Izby).
5. **Światło**: rysunek ma wypalone cienie; światło L12 działa jako mnożnik (bez przemalowania) — akcent C\* > 30
   do 8% (proceduralne 3%), w granicy celu.
6. **Rysunek kodem** to 1 statyczna poza bez światła gry i bez ruchu — kontrola jakości ręcznie pisanego wektora.
7. Gęstość tuszu wycinanki z kadru stanowiska nie jest mierzalna moim przybliżeniem (rysunek nie ma ciągłego ciemnego
   obrysu, na którym opiera się maska); wartość 0,12 / 0,105 pochodzi ze złożonej karty w spoczynku.

**Plansza dla właściciela** (lokalnie, z pochodnymi rysunku właściciela — nie w repo):
`/tmp/underhearth-dwarf/paths/plansza_sciezki.jpg` (wiersze: proceduralne 3D / ilustrowana wycinanka / rysunek kodem;
kolumny: Izba / Gród / Okolica / chód / kopanie; górnik w wycinkach 1:1).

**Ocena lidera (do decyzji właściciela)**: wycinanka z karty właściciela daje wyraźnie bogatszy, „ilustracyjny”
detal (faktura brody, rdza hełmu, kreska ręczna) przy 40 trójkątach i 4 wywołaniach rysowania; proceduralne 3D wygrywa
skalą produkcji (dowolna rola, ekwipunek i poza bez nowych obrazów), stabilnością ruchu i rozróżnialnością ról;
rysunek kodem wyraźnie odstaje jakością. Jeśli właściciel wybierze wycinankę, warunkiem produkcji jest seria kart
części (role, towarzysze, ekwipunek, stworzenia) w stałym szablonie — bez tego brakujące części zostaną protezami.
