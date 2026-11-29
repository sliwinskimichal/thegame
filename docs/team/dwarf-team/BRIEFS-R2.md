# Zespół krasnoludów — runda 2 (F3-1): briefy

> Lider: animator-ta · 2026-11-28 · Obowiązują zasady z `BRIEFS.md` §0–§1 (własność plików, zakazy, bramki)
> i kontrakt **v3** (poniżej). Wyniki rundy 1: `docs/variants/04-dwarf.md` §6, odbiory: `E1-REVIEW.md`.
> Pytania do lidera: SendMessage; awaryjnie `docs/team/dwarf-team/QUESTIONS-W<n>.md`.

## Kontrakt v3 (wiążący)
1. **Skala 1,4 i Gród 95 px** jako wartości domyślne (`CHARACTER_SCALE.worldPerModel = 1.4`, `ZOOMS.grod.dwarfPx = 95`;
   decyzja właściciela w toku — jeśli zmieni, zmieni się tylko ta stała). **Testy nie mogą zależeć od wartości
   domyślnej skali** — każdy test ruchu i stanowiska podaje skalę jawnie (`worldPerModel`) albo ją ustawia i przywraca.
2. **Budżety trójkątów**: LOD0 miękki **8000** (raportowany), LOD1 twardy **600** (twarz, lampka i rola przy 95 px),
   LOD2 twardy 60.
3. **`PartDef.ink`** i atrybut skorupy **`aInk`**: waga linii obrysu części (1 = W1 sylwetki, ~0,31 = Wd detalu: pasy,
   łaty, sprzączki, pasma brody; 0 = bez obrysu: oczy, płomień). Renderer mnoży szerokość skorupy przez `aInk`.
4. **`NOTIFY.TOOL_HIT`** (uderzenie przy budowie/kuciu; `DIG_HIT` tylko kopanie); `ClipContext.worldPerModel?`,
   `slope?`; `DwarfAnimator.setDetail?(0–3)` (LOD animacji).
5. **Nowe ujęcia**: `twarze` (zbliżenia głów i barków 4 ról w plamie lampy, gęstość Izby 218 px, widok 3/4)
   i `sim8` (8 klatek co 0,5 s z małej **prawdziwej** symulacji kolonii sterującej animatorami).
6. **Warianty rundy 2** (ids wiążące, każdy 4 role × 3 LOD):
   | id | technika | proporcje | yaw | uwagi |
   |---|---|---|---|---|
   | `r2-kontur-a` | d06 outline | A | 25° | finalista 1 |
   | `r2-kontur-ap` | d06 outline | A+ (z d11) | 25° | finalista 1 + proporcje d11 |
   | `r2-wycinanka-ap` | d04 papercut | A+ | 15–20° (nie 0) | finalista 2 + proporcje d11; karty bez „przeskakiwania” |
   | `r2-karta-ap` | primitives | A+ | 40° | kontrola = d11 z detalem rundy 2 |
   Warianty rundy 1 (`d01`–`d12`) zostają w rejestrze bez zmian (porównanie, testy).

## Priorytet rundy 2 (od producenta, ważniejsze niż kosmetyka metryk)
**Skok jakości detalu w Izbie** — dziś przy 218 px krasnoludy czytają się jak figurki z prostych brył: twarze giną
w cieniu nakryć, broda to zwisające pasma, strój bez detalu. Cel: **główne postacie, wyraźne i bogate w detal**.
Przy 95 px (Gród) **rola, twarz i lampka** czytają się w 1 s. Hajer odróżnia się od kowala z samej sylwetki.

---

## W1 „Modelarz” — detal i własne LOD1
Pliki: `src/render/characters/model/**`, `tests/anim/model/**` (bez zmian zasad).
1. **Twarz (wszystkie warianty, LOD0)**: wydatny nos z nozdrzami, łuki brwi jako mocne daszki (barwa brody), oczy jako
   ciemne migdały z jaśniejszym białkiem/odblaskiem (część `ink: 0`), policzki i kości policzkowe, uszy, zmarszczki
   czoła jako Wd (`ink` ~0,31). **Nakrycia głowy nie mogą zasłaniać oczu**: daszek hełmu i kaptur kończą się nad
   brwiami; twarz wysunięta przed rondo w widoku 3/4.
2. **Broda jako masa włosa**: jedna bryła o nieregularnym obrysie (pukle na krawędzi, rozwidlenie albo szpic z seeda
   bohatera), na niej pasma jako płytkie wypukłości z liniami Wd, **warkocze ze znakami cechu** (koraliki/okucia:
   1 warkocz hajer, 2 rzemieślnik), wąsy zachodzące na brodę. Zero „palców”.
3. **Detal stroju**: pas z klamrą i sakwą, sprzączki, łaty innego odcienia, nity i ćwieki na skórze (tylnik, fartuch,
   naramienniki), szwy jako linie Wd, mankiety, kołnierz, sznurowanie butów, okucia butów. Kolory łat i skóry w
   slotach FIXED/TUNIC2 — akcent C\* > 30 dalej tylko kitka/chwost/węzeł/piórko.
4. **Narzędzia z materiałem**: trzonek z drewna (słoje jako pasy barwy + Wd, wytarty jaśniejszy chwyt), kuta głowica
   (fazy, jaśniejsza krawędź ostrza +20 L\*, klin w oku głowicy), owijka skórzana na chwycie.
5. **Hajer ≠ kowal z sylwetki**: kowal dostaje nakrycie o innym konturze niż kopuła hajera — np. płaska filcowa czapa
   z szerokim nakarczkiem do barków i okularem nad czołem albo skórzany kaptur kowalski; cel: najbliższa para ról
   1 − IoU ≥ 0,35 przy 95 px i ≥ 0,30 przy 24 px.
6. **Cieśla bez skojarzenia z ogrodowym krasnalem**: szpic kaptura krótszy i opadający, chwost w barwie stanu
   (nie czerwień), kaptur w barwie wełny.
7. **Własne LOD1 (≤ 600 tr.)** dla technik `outline` i `papercut` (wyglądają w Grodzie jak w Izbie: ta sama faza /
   karty), z twarzą (nos, brwi, oczy jako 2 kropki), lampką i elementami roli. LOD0 do 8000 tr. (raportuj).
8. **Wycinanka**: karty grubsze (~0,04–0,05) z fazą krawędzi i warianty z yaw 15–20° — bez „przeskakiwania” przy
   zamachu (cel: stabilność kopania ≥ 0,80 w `seq30`; współpraca z W2 przez lidera).
9. Tragarz: kosz i rama ciemniejsze (na skraju światła kosz nie może być jaśniejszy od tła).
**Gotowe**: 4 warianty `r2-*` + d01–d12 budują się, testy modelu zielone (budżety v3, `ink` w skorupie, warianty r2),
podgląd `DWARF_PREVIEW` z 4 wariantami r2, raport: trójkąty LOD0/1/2, decyzje, prośby.

## W2 „Animator ruchu” — symulacja, twarz w ruchu, porządki v3
Pliki: `src/render/anim/**` (bez `types.ts`), `tests/anim/rig/**`.
1. **Najpierw**: testy jawnie ze skalą (dziś 6 testów zakłada skalę 1,0 z wartości domyślnej; po v3 domyślna to 1,4).
2. **Adapter symulacji** (tylko odczyt): `src/render/anim/sim.ts` — z `Dwarves` (`src/sim/dwarves.ts`: stany `DS`,
   praca, ładunek), `NavAgent` (ścieżka: `path.moves`, `cells`, `step`, `progress`, koszt krawędzi) i zdarzeń EventBus
   (`SimEvents`: dig*, caveInWarning, dwarfFell, dwarfBuried/Rescued, itemsPicked/Stored, jobDone…) buduje co klatkę
   `AnimInput` + `AnimEvent[]` dla każdego krasnoluda i karmi animatory. **Plików symulacji nie zmieniasz** (brakujące
   pola → prośba w raporcie). Synchronizacja kopania: liczba uderzeń na kafel z przewidywanego czasu kopania,
   ostatnie `DIG_HIT` w klatce `digDone` (cykl rozciągany ±15%).
3. **Testy na prawdziwej symulacji**: mała kolonia (helpery z `tests/sim/`) przez ~30 s czasu gry: stany animacji zgodne
   z symulacją, brak NaN, stopy przypięte na prawdziwych ścieżkach (poślizg < 2%), `DIG_HIT` przed `digDone` w tym
   samym kaflu, `HIDDEN` dla zasypanych, determinizm.
4. **Twarz w ruchu**: głowa dodatkowo zwrócona ku kamerze (+10–15° ponad tułów) w chodzie, noszeniu i pracy;
   w wspinaczce profil przez ramię co drugi cykl — twarz widoczna przy 95 px.
5. **v3**: `TOOL_HIT` dla budowy/kucia, `setDetail` w interfejsie, `worldPerModel`/`slope` w `ClipContext`.
6. **Wycinanka**: opcja ograniczenia skrętu tułowia/głowy dla wariantu papercut (karty bez krawędzi do kamery) — na
   prośbę W1 przez lidera.
**Gotowe**: tsc + `tests/anim` zielone, adapter z testami, raport: tabela stanów symulacja → animacja, synchronizacja
kopania, koszt 200 krasnoludów na prawdziwej symulacji, prośby do gameplay (brakujące pola).

## W3 „Technical artist” — stanowisko r2, twarze, ton
Pliki: `src/render/characters/render/**`, `src/render/characters/lab/**`, `lab.ts`, `dwarves.html`,
`scripts/dwarf-tournament.mjs`, `tests/anim/render/**`.
1. **Najpierw**: definicje ujęć `twarze` i `sim8` (dziś `tests/anim/render/stand.test.ts` czerwony: nowe `SHOT_IDS`);
   testy stanowiska jawnie ze skalą; świat stanowiska przeliczony dla skali 1,4 (tunele, rozstawy, drabiny).
2. **`twarze`**: 4 role, głowa + barki, gęstość Izby (218 px), widok 3/4, w plamie lampy — kadr do zbliżeń na
   planszy właściciela; metryka „twarz”: średnie L\* twarzy (cel 56–68) i kontrast twarz–broda/nakrycie ≥ 15 L\*.
3. **`sim8`**: mała kolonia z prawdziwej symulacji (adapter W2 z `anim/index.ts`) w świecie stanowiska albo własnym
   świecie testowym; 8 klatek co 0,5 s, Gród 95 px.
4. **Materiał — twarz zawsze w świetle**: slot SKIN dostaje ton jasny niezależnie od klucza formy (bez cienia
   nakrycia), lekki odblask lampy własnej; oczy (ink 0) jako ciemne punkty widoczne przy 95 px.
5. **Linie Wd postaci**: szerokość skorupy × `aInk` (W1 Wd 1,25 px w Izbie i Grodzie, w Okolicy bez Wd).
6. **Ton stroju** (zadanie producenta): pogódź L\* stroju z kontrastem do tła — wyznacz `DWARF_TONE`, przy którym
   strój ma 26–36 L\* w plamie i ≥ 24 w Grodzie, a kontrast postać–tło ≥ 15 (lub ≥ 12 przy ciągłym W1), w świetle
   stanowiska (`lightgain` 0,5) **i** w świetle gry (`lightgain` 1) z akcentem ≤ 10%; przygotuj tabelę pomiarów do
   propozycji reguły dla concept-artist (lider ją zapisze).
7. Domyślne lustro `split`; sprite latarek LOD2; metryki sylwetek przy 95 px i przy `pxOkolica` 24 / 30
   (siatka ujęć sylwetek nie może wychodzić poza kadr przy żadnych pikselach).
**Gotowe**: tsc + `tests/anim` + build zielone, pełny przebieg 4 wariantów r2 + d06/d04/d11 bez błędów, raport:
zrzuty `twarze` i `sim8`, tabela tonu, koszt (LOD0 do 8000 tr.).

## Lider
Kontrakt v3 (zrobione), odbiór przyrostowy (zrzuty `twarze` co etap), przebieg końcowy rundy 2, ocena, dokument,
plansza właściciela (finaliści × Izba / Gród / Okolica / chód / kopanie + zbliżenia twarzy przy 218 px),
propozycja reguły tonu dla concept-artist.
