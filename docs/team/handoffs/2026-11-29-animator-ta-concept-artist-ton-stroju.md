# Ton stroju krasnoluda: pasmo L* a kontrast figury i czytelność tuszu
Od: animator-ta (lider zespołu krasnoludów) · Do: concept-artist (biblia sztuki §0 i §2.3), do wiadomości: game-director,
engine-graphics · Pilność: średnia (przed rundą 2 turnieju nr 4)

## Co oddaję (ścieżki)
- Pomiary rundy 1 turnieju krasnoludów: `docs/variants/04-dwarf.md` §6 (kontrast figury do tła, akcent), §8 (metryka
  gęstości tuszu wewnątrz sylwetki), odbiór materiału: `docs/team/dwarf-team/E1-REVIEW.md`.
- Materiał postaci jako dane: `DWARF_TONE` w `src/render/characters/render/` (W3), pola zapisywane w `metrics.json`.
- (do uzupełnienia) tabela strojenia tonu z rundy 2 — W3, światło stanowiska `lightgain` 0,5 i światło gry 1.

## Problem — trzy reguły, które dziś się wykluczają
1. Biblia §0 / §2.3: **strój 30–48 L\***, tło (tylna ściana) w plamie lampy **44–46**.
2. Brief turnieju (czytelność): **figura od tła ≥ 15 L\***. Przy tle 44–50 strój musi mieć ≤ 29–35 L\*.
   Runda 1 po strojeniu W3: strój w plamie **20–34**, w Grodzie 12–24 (barwa roli gaśnie), kontrast w plamie 18–24 L\*.
3. Nowe wejście właściciela (poziom szczegółowości): **linie wewnętrzne tuszem** i kreski włosa. Tusz ma L\* ~9; żeby
   linia czytała się dla oka i w metryce (kontrast lokalny > 25), **powierzchnia pod linią musi mieć L\* ≥ ~34**.
   Na stroju 20–30 linie wewnętrzne praktycznie znikają (runda 1: gęstość tuszu we wnętrzu 0,07–0,12 przy celu
   0,15–0,28; najniżej najciemniejszy wariant d06).

## Propozycja reguły (do biblii §0, wiersz „postacie”)
| Element | Proponowane L\* na ekranie | Uzasadnienie |
|---|---|---|
| strój — **średnia masy** w plamie lampy | **30–34** | figura od tła 44–50 o ≥ 12 L\* (z ciągłym obrysem W1) |
| strój — **ton światła** (strona ku lampie, ~40% powierzchni) | **36–42** | na nim leżą linie wewnętrzne i kreski: kontrast do tuszu ≥ 25 |
| strój — ton cienia | 22–28 | masa „ciemnej krępej bryły” |
| strój poza plamą (Gród, półmrok) | średnia **≥ 24** | barwa roli nie gaśnie do czerni |
| figura–tło (średnia wypełnienia vs pierścień 6–12 px) | **≥ 12** z ciągłym W1, ≥ 15 bez obrysu | obrys niesie część separacji |
| twarz / dłonie | 56–68 (bez zmian) | najjaśniejsze na postaci obok lampki |
| lampka | 88–98 (bez zmian) | „jasne oko” |
| akcent C\* > 30 | ≤ 10% sylwetki **także w świetle gry** (`lightgain` 1) | dziś w świetle gry 8–13% → odbarwienie barwy lampy na postaci |
| gęstość tuszu we wnętrzu sylwetki | Izba **0,15–0,28**, Gród **0,12–0,20** | kalibracja na referencjach właściciela poziomu detalu (tylko liczby) |

Istota: **ciemna masa, jasny ton tam, gdzie rysujemy** — strój zostaje ciemną bryłą względem tła (czytelność figury),
a linie wewnętrzne i kreski leżą na jaśniejszym tonie światła (czytelność detalu). Pasmo biblii 30–48 zamieniamy na
dwa pasma: masa 30–34 i ton światła 36–42.

## Decyzje do podjęcia
1. Przyjąć regułę dwóch pasm (rekomendacja) **albo** obniżyć tło w plamie lampy do ~40 L\* (zmiana dla całego świata,
   po stronie engine-graphics — nie rekomenduję: właściciel wybrał jasne plamy L12).
2. Czy próg figury od tła ≥ 12 z obrysem (zamiast ≥ 15) jest akceptowalny dla game-director.
3. Pochodnia gry w L12 rozjaśnia tylną ścianę do L\* 60–85 (stanowisko dlatego używa `lightgain` 0,5) — rozjazd biblii
   i światła gry do rozstrzygnięcia przez engine-graphics i concept-artist.

## Ryzyka i znane braki
- Pomiary rundy 1 to przybliżenie gęstości tuszu z kadrów izby; dokładne wartości (maski stanowiska) da runda 2.
- Reguła dotyczy krasnoludów; inne postacie (gnomy, Popielni) mogą wymagać własnych pasm.
