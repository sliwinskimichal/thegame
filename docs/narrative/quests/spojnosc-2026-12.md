# Raport spójności 2026-12: samouczek „Gostomir”, Krążki, Akt I a biblia

> W4 „Strażnik Kanonu” · 2026-12-05 · stan: szkic samouczka lidera (`samouczek-gostomir.md`, `questsTutorial.ts`),
> **pierwsze oddanie W1** (sceny s11–s14 w statusie `review` w `questsTextTutorial.ts`, głos rozkazów w
> `questsVoice.ts`), odłamek 1 w `questsDiscs.ts` (szkic lidera). **W3 jeszcze nie oddał** (spowiedź, Krążki samouczka,
> Kronika); **W2 nie oddał** (Akt I). Te części przejrzę po ich oddaniu (§4).
> Biblii nie edytuję: każda pozycja ma propozycję poprawki i właściciela decyzji. Statusy: **PRZYJĘTE** (lider już
> wdrożył w kontrakcie, briefach §1a albo szkicu), **DO DECYZJI**, **DO POPRAWKI** (tekst scenarzysty).

## 1. Rozbieżności biblia ↔ samouczek

| ID | Cytat (gdzie) | Fakt / konflikt | Propozycja poprawki | Właściciel | Status |
|---|---|---|---|---|---|
| S-1 | 02 §2: „Sala Pierwszego Progu — 14×6 kafli”; dane `first_threshold_hall`: „14×3 kafli” | stempel podpiera do 3 kafli (DECISIONS 2026-11-27); sala 6 kafli wysokości uczyłaby fałszywej reguły | biblia: „sala robocza 14×3 (do Weryfikacji skali); nisza chóru wyższa niż zasięg stempla”; 05 §4.1 (zawał sal > 6 kafli szerokości) pasuje bez zmian | lead-narrative + level-systems | DO DECYZJI (rekomendacja: przyjąć dane) |
| S-2 | 02 §2: Kołysanka „podtrzymuje strop przez 8 s”; 01 §7.1: „stabilizuje strop przez 60 s”; dane: Kołysanka trzymana do końca Oddechu, w s11 +30 s | trzy różne reguły jednej Pieśni | 01 §7.1: „Kołysanka: **trzymana**; dopóki śpiewak ma Oddech, wydłuża odliczanie stropu i uspokaja grozę w promieniu 6; liczby: systems”; 02 §2: usunąć „8 s” | lead-narrative + systems-designer | DO DECYZJI |
| S-3 | 02 §2: „4 stemple w 60 s” | dane: ostrzeżenie wapienia 30 s + do 30 s z Kołysanki | biblia: „30 s ostrzeżenia + do 30 s Kołysanki” | lead-narrative | DO DECYZJI |
| S-4 | 02 §2: „Porażka: … dwóch hajerów z Ósmej Szychty zostaje uwięzionych (dodatkowy cel ratunkowy)” | w danych porażka stempli daje tylko flagę `tut_props_failed`; nie ma celu ratunkowego dla dwóch hajerów | albo dodać krok opcjonalny „Dwóch z Ósmej” w gałęzi porażki (spina się z `died_in_hall` i Ścianą Szychty), albo usunąć zdanie z biblii | quest-designer | DO DECYZJI (rekomendacja: dodać krok, bo wzmacnia Dzierżka) |
| S-5 | 02 §2: Krążek pęka, „gdy król przygnieciony”; szkic: pęka w chwili urwania Pieśni | 01 §9 zna tylko Krążki nagrywane świadomie przed śmiercią; nie wiadomo, jak Krążek mógł zapisać chwilę zawału | 01 §9 dopisać regułę: „Krążek w obuchu Młota Pamięci zapisuje to, co właściciel śpiewa przez Młot; Kołysanka w zawale nagrała ostatnie sekundy” | lead-narrative | DO DECYZJI (rekomendacja: przyjąć) |
| S-6 | KM1: „szara dłoń na stemplu”; dane: król zamknięty w zachodniej niszy, stempel nr 4 „od wschodu” | z niszy król musi widzieć stempel nr 4, a sprawczyni musi wejść do sali i z niej wyjść niezauważona przy 9 krasnoludach | **stempel nr 4 stoi przy wejściu do niszy** (jego pęknięcie zamyka niszę: przyczyna i skutek w jednym obrazie); za nim **szczelina krasowa** łącząca salę z Kominem Popiołu (y 30–70), zasypana zawałem: stąd ciepło na plecach i trop sadzy w KM1. Cięcie na 3/4 grubości od strony ściany, dlatego Dzierżko widzi tylko butwinę (s10.l4) | level-systems + quest-designer | DO DECYZJI |
| S-7 | 03 §3.3: „odłamek Krążka Gostomira z Młota pokazuje fragment woli króla”, opcja (c) „zniszczyć odłamek” | odłamek 1 jest dowodem KM1 i źródłem rocznicy „Król przemawia”; jego zniszczenie psuje KM1 i grób | wola króla na **odłamku 2** (znaleziony w Akcie I); (c) niszczy odłamek 2; spowiedź musi wytrzymać brak odłamka 2 | lead-narrative, W2, W3 | **PRZYJĘTE** (BRIEFS §1a); do poprawy w 03 §3.3 |
| S-8 | 02 §2 i dane (`tut_disc_shatters`): „pięć rozsypuje się w szczeliny”; QDD-L9: odłamek 6 Popiela „zabrała z gruzu jako trofeum”; W1 `tut.s13.l5`: „Pięć zabrała skała” | narracja mówi głosem wszechwiedzącym rzecz nieprawdziwą (jeden zabrała Popiela) | `tut.s13.l5`: „…W obuchu został jeden odłamek Krążka. Pięciu nie ma.”; hak `tut_disc_shatters`: „4 w szczeliny, 1 zostaje w gruzie (zabiera go Popiela, QDD-L9)” | W1, quest-designer | DO POPRAWKI |
| S-9 | szkic §8: odłamek 6 = „Znam tę pieśń do końca. Zawsze ją znałem”; QDD-L9: odłamek 6 = „Byłem głosem, który zamknął Bramę. Wracam, żeby ją otworzyć.” | dwie różne treści tego samego odłamka | odłamek 6 zawiera oba zdania: pierwsze jako echo zawału, drugie jako wyznanie (kluczowe dla L9, nie zmieniać sensu) | W3 | DO POPRAWKI (przy oddaniu W3) |
| S-10 | szkic §0 (stara wersja) i `tut.s13.h2`: „nikt w grodzie nie umie śpiewać”; KM1 krok 2: Ostrzeżenie śpiewa brat Cichosław | sprzeczność | milknie tylko Kołysanka; Cichosław śpiewa z nakazu Chóru (Odczyt, Ostrzeżenie w KM1), Wszebor ma Nasłuch | quest-designer, W1 | **PRZYJĘTE** w szkicu; `tut.s13.h2` DO POPRAWKI (W1) |
| S-11 | NPC `warzyk`: „rówieśnik króla z wygnania” | rówieśnik pamiętałby górę, a Gostomir jest „ostatnim pamiętającym” (01 §2) | urodzony na wygnaniu, ok. 268 lat | quest-designer | **PRZYJĘTE** (NPC, BRIEFS) |
| S-12 | `tut.s01.l1`: „Trzysta dwanaście lat” | karta głosu: król nie mówi o −312 dokładnie | „Trzysta lat.” | W1 | **PRZYJĘTE** w szkicu; w danych DO POPRAWKI |
| S-13 | `tut.title` = „Ostatni Pamiętający”; KM1 = „Ostatni Pamiętający” | dwa zadania o tym samym tytule w dzienniku | samouczek: „Lampa Pierwszego Progu”; KM1 zostaje (to przydomek króla, a KM1 to śledztwo w jego sprawie) | lead-narrative + quest-designer | DO DECYZJI |
| S-14 | KM1 §6: napis na grobie Z1/Z2/Z3; QDD-L9 §6: napis na grobie Z1/Z2/Z3 | dwa zadania nadpisują ten sam napis; nie wiadomo, który wygrywa | grób ma 3 wiersze: (1) bazowy z samouczka, (2) werdykt KM1, (3) od Aktu IV werdykt L9 dopisany **pod** werdyktem KM1. Gracz widzi, jak gród zmieniał zdanie | quest-designer | DO DECYZJI |
| S-15 | 01 §2: Strażnicy „śpiewem walą tunele Bramy Popiołu”; 01 §7.1: żadna z 6 Pieśni nie wali skały; szkic §8: „ta sama Kołysanka … zamurowała Popielnych” | mechanizm zbrodni z −312 nie istnieje w zasadach magii | 01 §7.1: Kołysanka ma 4 zwrotki; **czwarta, „zwrotka Bramy”, puszcza skałę zamiast ją trzymać**, śpiewana raz, w −312. Pasuje do „ostatnią zwrotkę śpiewa się tylko raz” (s09) i do urwania Pieśni w pół zwrotki w zawale. Kołysanka W1 (`kolysanka.md`) musi to uwzględnić, ale w samouczku nie może tego zdradzać | lead-narrative, W1 | DO DECYZJI (pilne dla `kolysanka.md`) |
| S-16 | 02 §2 beat 9: „Stąd śpiewaliśmy…”; W1 s10.l3: „Nisza chóru. Tam stałem.” | biblia nie mówi, skąd chór śpiewał w −312 | ustalić: chór śpiewał z niszy Pierwszego Progu (rozety to rezonatory połączone z Gardzielą). Król ginie w miejscu swojej winy, co jest siłą zwrotu Aktu IV. W samouczku nie może paść, **co** stamtąd śpiewano | lead-narrative | DO DECYZJI (rekomendacja: przyjąć) |
| S-17 | 03 §3.3: „Świętosława Gostomirówna”, wnuczka | „-ówna” dosłownie znaczy „córka” | GLOSARIUSZ: „-ówna” to nazwisko rodowe (od rodu Gostomirowiców) | lead-narrative | wpisane w GLOSARIUSZ |
| S-18 | 01 §4.1: „Ród Gostomirowiców”; QDD-L3: król z −312 to prapradziad Świętosławy, czyli dziad Gostomira | ród nazwany od Gostomira, a królem był już jego dziad | ród nosi imię protoplasty Gostomira I (ok. −1900); nasz król jest jego imiennikiem | lead-narrative | DO DECYZJI (niski priorytet) |
| S-19 | szkic §4: Radosz z Ósmej jako następca | Namiestnik będący zastawnym może dekretem umorzyć własny dług (01 §5); Dzierżko, rekrutacja (a): „Ósma pracuje dalej jako zwykli zastawni” | W2 musi przewidzieć kwestie o konflikcie interesów (Ludmir, Gniewko) i własną reakcję Radosza na dekret | W2 | uwaga dla W2 |
| S-20 | `tut.e.dzierzko` (W1): „Król został, a zastawni wyszli.” przy `when: 'always'` | gdy ktoś zginął (`died_in_hall` ≥ 1), kwestia jest fałszywa | dwa warianty kwestii: wszyscy wyszli / ktoś zginął (np. „Król został. I nie tylko on.”) | W1 + quest-designer (warunek) | DO POPRAWKI |
| S-21 | W1 `tut.s11.l2`: król idzie do niszy już w fazie stempli (w obu wariantach); dane `s11.l4` i `levelPl`: po sukcesie idzie „dotknąć rozety” | inny moment wejścia do niszy | przyjąć wersję W1 (nisza = rezonator, z którego Kołysanka sięga sali; nie zależy od wyniku gracza) i poprawić `levelPl` w s11 | quest-designer | DO POPRAWKI (struktura) |
| S-22 | W1 `tut.s12.l4`: Ludmir mówi „Najjaśniejszy…”, choć jego forma to „Wasza Wysokość” | to dobra kwestia, jeśli wybór jest świadomy | ustalić kanonicznie: **jedyny raz**, kiedy Ludmir mówi „Najjaśniejszy”, to przy umierającym królu; dlatego `tut.s01.l2` (szkic: „Najjaśniejszy, wóz…”) DO POPRAWKI na „Wasza Wysokość” | W1 | DO POPRAWKI |
| S-23 | `tut.s06.l2`, `s07.l3`, `s09.l6`: „Pan” | KANON §4: w grodzie nie ma „Pan/Pani” | „Zanim wyście pokazali”, „jak wy”, „czemu nie skończyliście” | W1 | DO POPRAWKI (szkic sprzed rewizji W1) |
| S-24 | KM1: księga kantoru, wpis „za milczenie”; Ludmir zdobywa ją przy Z ≥ 20 | nie wiadomo, czy Ludmir wiedział o wpisie; od tego zależą jego kwestie w W2 | Ludmir wie, że wpis istnieje, nie wie, za co zapłacono (przemilcza, nie kłamie: zgodne z kartą) | lead-narrative, W2 | DO DECYZJI |

**Zgodne (sprawdzone, bez zmian)**: wyzwalacz zawału (3. kafel ściany wschodniej), król w zachodniej niszy w obu
wariantach, świadkowie z trzech stanów, kanoniczne ostatnie słowa (W1 zachował sens), Młot w dłoni i pęknięty
obuch, Dzierżko i Ósma niosą króla (podstawa KM1 §5), grób w niszy, ścięty stempel jako hak KM1, list do Świętosławy
zgodny z „przybywa z eskortą Wagi” (03 §3.3), wiek Gostomira (321 = 9 lat w −312).

## 2. Przegląd oryginalności (nazwy i zwroty, które mogą brzmieć jak cudze)
Przejrzane: teksty W1 (s11–s14, głos rozkazów króla), szkic lidera samouczka, odłamek 1, NPC oraz nazwy biblii, na
których te teksty stoją. Teksty W1 nie zawierają cytatów ani powiedzonek z cudzych dzieł. Ryzyka są w biblii.

| ID | Co | Do czego podobne | Ryzyko | Propozycja | Właściciel |
|---|---|---|---|---|---|
| O-1 | Bolko (oszust bez krzepy) + Mirosz (oczytany, łagodny, **dwa toporki**) + **ślepa paserka** wychowująca sieroty-złodziei | „Kłamstwa Locke'a Lamory” (00-research §4 sam opisuje tę trójkę); nazwy są nasze, ale cały zestaw postaci jest zdjęty 1:1 | **wysokie** | zmienić co najmniej dwa wyróżniki: Mirosz walczy **ciężkim pyrlikiem skryby** (młot z rysikiem w trzonku), nie parą toporków; Magda **niema**, nie ślepa: mówi pismem, czego uczy Mirosza („Niema Magda”) | lead-narrative (03 §3.5–3.6) |
| O-2 | Dzierżko: były żołnierz, który przez rozkaz stracił **brata**, prowadzi oddział dłużników wysyłanych na śmierć | „Droga królów” (przywódca oddziału mostowego i śmierć brata) | **średnio-wysokie** | Dzierżko zostawił w zalanym szybie **całą Siódmą Szychtę** (nie brata); dlatego prowadzi Ósmą. Mechanizm wspólnoty zostaje, zbieżność biografii znika | lead-narrative (03 §3.1, QDD-L1) |
| O-3 | biom `heart` EN „Heart of the Mountain”; skała EN „heartstone” | epitet Arcyklejnotu u Tolkiena; jedna litera od nazwy gry Blizzarda | średnie (dotyczy tylko EN) | EN: „Mountain's Core”, „corestone”; PL „Serce Góry”, „sercokamień” zostają | lead-narrative → producent (`biomes.ts`, `materials.ts`) |
| O-4 | wypalone „8” na tarczy Dzierżka i rękawie Radosza | znak oddziału na ciele/sprzęcie (00-research §3: „nie wolno: tatuażu-glifu”) | niskie-średnie | znak zastawnego to **mosiężna blaszka z numerem długu** (znak hańby, który Szychta zamienia w dumę) albo osiem karbów na stylisku | lead-narrative + art-director |
| O-5 | Strażnicy ukrywają, że pieczęć wymaga **ofiary** śpiewaka; zakończenie przez poświęcenie | sekret zakonu strażników w Dragon Age: Origins | średnie | zostawiamy (u nas ofiara głosu, 3 zakończenia, wina zakonu wobec Popielnych). Unikać słów „szarzy”, „przyłączenie”, „ostatni cios” | lead-narrative (świadomie) |
| O-6 | Ociosani → krasnoludy przez Pierwszy Wybór | Earthen i „klątwa ciała” z WoW (00-research §2 przerabia to świadomie) | niskie | zostawiamy; w tekstach nigdy „klątwa ciała”, „tytani” | — |
| O-7 | król trzyma strop, żeby drużyna uciekła, i ginie w głębi | poświęcenie maga na moście u Tolkiena; „trzymaj drzwi” | niskie (inna mechanika i scena) | zakazane zwroty w GLOSARIUSZ §5; W1 je omija („Idź.”, „Kopcie stąd.”) | W1 |
| O-8 | Raróg | brzmieniowo bliski „balrog” | niskie | prawdziwa nazwa z folkloru słowiańskiego, decyzja właściciela; nie zmieniać | — |

## 3. Uwagi do tekstów W1 (pierwsze oddanie, poza tabelą §1)
- Ton zgodny z §2.1: humor obok śmierci działa („To zapisz na kredyt, Ludmirze. Jak wszystko.”, „Stary cap był mi
  winien kufel”). Test kwestii przechodzi; żadna kwestia króla nie tłumaczy mechaniki.
- Głos rozkazów: podtekst „Już nie.” (`voice.king.rescue.2`), „I za wysoko.” (`voice.king.song.5`), „Co raz wykopiesz,
  tego już nie zakopiesz.” (`voice.king.dig.5`) mieści się w warstwie 0: gracz nie ułoży z nich faktu z Aktu IV.
  Pilnować tylko, żeby takie kwestie nie padały częściej niż co kilka minut, bo wtedy z podtekstu robi się wskazówka.
  To prośba do gameplay-programmera o wagę losowania.
- Przezwisko „Lampo”: dobre i spójne. Dopisać do GLOSARIUSZA po akceptacji lidera (wołacz od „Lampa”).
- `tut.s13.l1` „Tak jest… {steward}? Znaczy… tak jest.”: mianownik zamiast wołacza jest tu zgodny z charakterem
  (krasnolud się myli). Zostawić świadomie.

## 4. Do przeglądu po kolejnych oddaniach
- **W3**: odłamki 1–6 (S-8, S-9, warstwy prawdy z KANON §3, odłamek 2 = wola króla, brak imienia Raróg), Krążki
  samouczka (reguła R3: zawsze za zagrożeniem; limit kategorii), ton Kroniki.
- **W1**: `kolysanka.md` (S-15), reszta samouczka s01–s10 (S-12, S-22, S-23), warianty `tut.e.dzierzko` (S-20).
- **W2**: KM1 i rekrutacje: S-19, S-24, napis na grobie (S-14), liczby zgodne z 03/04.

## 5. Podsumowanie decyzji dla lead-narrative-designera
Pilne (blokują tekst): **S-15** (zwrotka Bramy, przed `kolysanka.md`), **S-6** (geometria sabotażu, przed
level designem sali), **O-1** i **O-2** (przed misjami rekrutacyjnymi Aktu II i L1). Pozostałe: S-1–S-5, S-13, S-14,
S-16, S-18, S-24, O-3, O-4. Po akceptacji do przepisania w biblii: 01 §7.1 i §9, 02 §2, 03 §3.1/§3.3/§3.5–3.6,
04 KM1 i QDD-L9 (grób, odłamek 6), README (słowniczek: Uczeń Lampy, Lampa Pierwszego Progu, Oddech).
