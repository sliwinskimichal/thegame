# Scena zawału: s11–s13 (scenariusz czytany na głos)

> Scenarzysta W1 „Głos Króla” · status: **review** · dane: `src/content/questsTextTutorial.ts` (id `tut.s11*`,
> `tut.s12*`, `tut.s13*`, `tut.c.go.*`, `tut.c.counsel.*`, `tut.e.*`), tekst pieśni: `kolysanka.md`.
> Gracz **jest** Gostomirem aż do `s13`. Zasada sceny: nieuchronność widać (nisza zamknięta, zanim gracz zaśpiewa),
> nikt jej nie mówi; król żartuje do końca, bo tak żył — i to boli.

## 1. Funkcja w grze
- **Mechanika = emocja**: gracz sam trzyma Kołysankę. Każda sekunda to krasnolud przy drabinie, a pasek Oddechu
  kończy się zawsze przed IV zwrotką. Gracz nie „przegrywa” śmierci króla: wybiera tylko, ilu wyjdzie (metryka
  `escaped`, `graded` w zakończeniu).
- **Jedyny rozkaz**: „Idź.” do Ucznia Lampy. To pierwsza i ostatnia decyzja, w której persona gracza oddaje
  lampę: od tej chwili Uczeń niesie ją dla siebie, a w `s13` gracz mówi już jego głosem.
- **Przezwisko „Lampo”**: król woła tak Ucznia od `s01` (propozycja do przepisania s01–s10). W zawale pada
  trzy razy; w Akcie I nikt już tak nie mówi (W2: tylko Warzyk, raz, przy grobie).

## 2. Przebieg (kolejność odtwarzania = dane)
| Moment | Id | Kto | Kwestia |
|---|---|---|---|
| 3. kafel ściany wsch. | `tut.s11.l1` | Gostomir | Słyszysz? Strop płacze. Stemple, zanim zacznie krzyczeć! |
| | `tut.s11.l2` | Gostomir | Ukołyszę go z niszy. Chór nie stał tam dla urody. |
| *(gracz stawia stemple, krótka Kołysanka z niszy wydłuża odliczanie)* | | | |
| stemple stoją | `tut.s11.l3` | Gostomir | Trzyma. Ani jednego krzyku. Tylko moje kolana trzeszczą. |
| | `tut.s11.l4` | Gostomir | Dajcie mi chwilę z tą rozetą. Mamy stare porachunki. |
| **pęka stempel nr 4** | `tut.s11b.l1` | Dzierżko | Czwarty pękł! Nie utrzymamy! |
| *(osyp zamyka niszę z królem w środku)* | `tut.s11b.l2` | Gostomir | Nie kopcie do mnie. Kopcie stąd. |
| | `tut.s11b.l3` | Gostomir | Trzysta lat ćwiczyłem ostatnią zwrotkę. Niech nikt mi nie przerywa. |
| *Kołysanka, zwrotka I (gracz trzyma)* | | | |
| Uczeń wraca do osypu | `tut.s11c.l1` | Uczeń | Najjaśniejszy! Dwa kafle, tylko dwa! Przekopię się! |
| | `tut.s11c.l2` | Gostomir | Zostaw kamień, Lampo. Ja mam zajęte ręce, ty nie. |
| | `tut.c.go.prompt` | Gostomir | Ostatni rozkaz. Słuchaj, bo nie powtórzę. |
| wybór | `tut.c.go.go` | gracz | „Idź.” |
| | `tut.c.go.go_r` | Gostomir | I nie oglądaj się. Skała tego nie lubi. Ja też nie. |
| *zwrotka II* | | | |
| `escaped ≥ 5` | `tut.s11b.l4` | Dzierżko | Połowa przy drabinie! Nie oglądać się, dalej! |
| *zwrotka III, IV urwana na „niech mu…”* | | | |
| koniec Pieśni | `tut.s11b.l5` | narracja | Pieśń urywa się w pół wersu. Strop spada. |
| `s12` start | `tut.s12.l1` | Dzierżko | Kopać! Ósma, do niszy! Rękami, jak trzeba! |
| odkopane 2 kafle | `tut.s12.l2` | Gostomir | Wnuczka zechce korony, Waga głębi, Strażnicy ciszy. A ty… ty słuchaj skały. |
| | `tut.s12.l3` | Gostomir | Przed górą i przed wami: oto {steward} Kuźnicy. Do czasu, aż góra wybierze króla. |
| | `tut.s12.l4` | Ludmir | Wasza Wysokość… tu nie ma pisarza. Ani pieczęci. |
| | `tut.s12.l5` | Gostomir | To zapisz na kredyt, Ludmirze. Jak wszystko. |
| | `tut.s12.l6` | Gostomir | Tym razem ja zostałem po złej stronie… |
| | `tut.c.counsel.prompt` | Gostomir | Hej. Lampo. Jeszcze jedno, zanim zapomnę… |
| wybór rady | `tut.c.counsel.*` | gracz (głos króla) | skała / ludzie / głębia |
| `s13` (głos następcy) | `tut.s13.l1` | załoga | Tak jest… {steward.voc}? Znaczy… tak jest. |
| | `tut.s13.l2` | Dzierżko | Niesiemy go my. Ósma. Nikt inny. |
| grób wykuty | `tut.s13.l3` | brat Cichosław | Chór słyszał jego wolę i nie zapomni. Mara bierze, skała trzyma. |
| | `tut.s13.l4` | Warzyk | Pierwszy kamień od Lampy. Drugi ode mnie. Stary cap był mi winien kufel, niech ma kamień. |
| | `tut.s13.l5` | narracja | Młot Pamięci jest cięższy, niż wyglądał w jego ręku. W obuchu został jeden odłamek Krążka. Pięć zabrała skała. |
| zakończenie | `tut.e.dzierzko` | Dzierżko | Król został, a zastawni wyszli. Pierwszy raz widzę to w tej kolejności. |

**Czas czytania na głos**: ok. 330 słów mówionych (≈ 2 min 10 s w tempie sceny z pauzami) + śpiew trzymany
przez gracza (40–60 s) = **ok. 2,5–3 min**. Kwestie w trakcie akcji (s11b, s11c) mają ≤ 12 słów.

## 3. Humor i podtekst — beat po beacie
| Beat | Żart (z charakteru) | Podtekst |
|---|---|---|
| s11_props | „Tylko moje kolana trzeszczą” (autoironia wieku) | „Mamy stare porachunki” z rozetą: wina sprzed 312 lat |
| s11_lullaby | „Trzysta lat ćwiczyłem ostatnią zwrotkę” | znał ostatnią zwrotkę, bo śpiewał ją w Noc Czarnego Płomienia |
| s11_go | „Ja mam zajęte ręce, ty nie”; „nie powtórzę” (dosłownie) | król oddaje lampę: następstwo, zanim ktokolwiek je ogłosi |
| s12 | „Zapisz na kredyt. Jak wszystko.” (spłata z s05: „wszystko jest na kredyt, nawet król”) | „po złej stronie”: w −312 stał po bezpiecznej stronie zawału |
| s13 | niezręczne „Tak jest… {steward.voc}?”; kufel Warzyka | Dzierżko: zastawni wyszli, król został — oskarżenie wszystkich królów przed nim |

## 4. Propozycje zmian struktury — PRZYJĘTE przez lidera 2026-12-05 (beaty, reply, `tut_orders_silent`, `tut_king_to_niche`; teksty przeniesione do `TEXT_TUTORIAL`)
Gotowe teksty poniżej: lider dopisuje beat i przenosi wpis do `TEXT_TUTORIAL` (bez tego byłyby osierocone).

1. **Kwestie króla między zwrotkami** (`s11_lullaby.beats`), żeby kwestie padały w pauzach pieśni, a nie wszystkie
   na starcie:
   ```ts
   { on: { t: 'elapsed', sec: 22 }, lines: ['tut.song.lullaby.v2'] },
   { on: { t: 'metric', metric: 'escaped', cmp: '>=', value: 2 }, lines: ['tut.s11b.l3b'] },
   { on: { t: 'elapsed', sec: 44 }, lines: ['tut.song.lullaby.v3'] },
   { on: { t: 'metric', metric: 'escaped', cmp: '>=', value: 5 }, lines: ['tut.s11b.l4', 'tut.s11b.l4b'] }, // zamiast obecnego
   { on: { t: 'metric', metric: 'escaped', cmp: '>=', value: 8 }, lines: ['tut.s11b.l4c'] },
   { on: { t: 'elapsed', sec: 66 }, lines: ['tut.song.lullaby.v4'] },
   ```
   oraz `tut.song.lullaby.v1` na końcu beatu `start` (po `tut.s11b.l3`). Wersy pieśni jako napisy (`line`, mówi
   `gostomir`, `dir: śpiew`): odtwarzacz pokazuje je jako napis, dźwięk daje kompozytor.
2. **Ostatni żart po radzie**: `reply: ['tut.c.counsel.last', 'tut.s12.l7']` w każdej opcji `c_counsel`.
   Wtedy `tut.s13.l4` (Warzyk) odpowiada na ten żart (wariant niżej).
3. **Rozkazy w `s12`**: król jest przysypany, a gracz wydaje rozkazy ratunku. Proponuję wyciszyć głos rozkazów
   w `s12` (albo przełączyć personę już na starcie `s12`, a nie `s13`). W `s11_lullaby` głos rozkazów milczy
   (jedynym rozkazem jest „Idź.”) — do haka `tut_lullaby_hold`.
4. **Gałąź porażki stempli** (`s11_props` → `onFail.goto`): `tut.s11.l3`/`l4` się nie odtworzą, ale król jest już
   w niszy dzięki `tut.s11.l2` (pada w chwili ostrzeżenia). Prośba do level designu: skrypt prowadzi króla do niszy
   razem z `tut.s11.l2` w obu wariantach.

### Teksty do przeniesienia po akceptacji
```ts
'tut.song.lullaby.v1': KR('Cicho, cicho, skała śpi, / pod pierzyną z wapnia. / Kto ma oczy, niech je zmruży, / kto ma ogień, zgaśnie.', 'śpiew; napis zwrotki I'),
'tut.song.lullaby.v2': KR('Lulaj, lulaj, stary stropie, / nie tobie dziś pękać. / Młot na haku, lampa w niszy, / matka będzie czekać.', 'śpiew; napis zwrotki II'),
'tut.song.lullaby.v3': KR('Śpij i ty, co leżysz w dole, / za dziewiątą głębią. / Nikt nie woła, nikt nie stuka, / my śpiewamy z tobą.', 'śpiew; o oktawę niżej'),
'tut.song.lullaby.v4': KR('A kto śpiewa, ten zostaje, / skała go utuli, / niech mu…', 'śpiew; urywa się zawsze na „niech mu…”, wcześniej, jeśli gracz puści'),
'tut.s11b.l3b': KR('Fałszuję. Matka zdzieliłaby mnie warząchwią.', 'w pauzie po zwrotce I; mówione, z uśmiechem'),
'tut.s11b.l4b': KR('Połowa. Dla Wagi to byłby dobry wynik.', 'po krzyku Dzierżka; gorzko; Ludmir słyszy to w szybie'),
'tut.s11b.l4c': KR('Jeszcze jeden. Zawsze jest jeszcze jeden.', 'ciszej, nie do nikogo; podtekst: −312, wtedy nie czekał'),
'tut.c.counsel.last': KR('I powiedz Warzykowi… że piwo było kwaśne. Zawsze było.', 'ostatnie słowa; uśmiech zostaje na twarzy'),
'tut.s12.l7': R('narration', 'Gostomir, Ostatni Pamiętający, nie dodał już nic.', undefined, '3 s ciszy, potem pierwszy oddech Ucznia'),
// wariant tut.s13.l4 po przyjęciu propozycji 2:
'tut.s13.l4': R('line', 'Kwaśne, mówi. Stary cap. Pierwszy kamień od Lampy, drugi ode mnie.', 'warzyk', 'łamie mu się głos na „ode mnie”'),
```
