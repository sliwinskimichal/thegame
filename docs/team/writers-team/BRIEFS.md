# Zespół scenarzystów (F2-6, F2-7, F2-8): kontrakt i briefy

> Lider: **quest-designer** · Data: 2026-12-05 · Decyzje właściciela: zespół lider + 4 scenarzystów
> (`docs/team/DECISIONS.md` 2026-11-28), start przyspieszony („zajmij się fabułą i questami teraz”), **gracz gra
> Gostomirem** w samouczku (2026-11-28), **styl dialogów z rodziny dialogów Wiedźmina 3** (2026-12-05, §2.1).
> Producent uruchamia pracowników dokładnie na tych briefach i przekazuje liderowi ich raporty.
> Pytania do lidera: przez producenta albo awaryjnie w pliku `docs/team/writers-team/QUESTIONS-W<n>.md`
> (każdy pracownik pisze tylko swój).

## 0. Zasady wspólne (obowiązują każdego scenarzystę)

1. **Przeczytaj przed pracą**: `CLAUDE.md`, `docs/team/CHARTER.md` §5–§7, `docs/narrative/README.md`, `01-world.md`
   (całość), `02-campaign.md`, `03-companions.md`, w `04-quests.md` przynajmniej KM1 i Twoje zadania, propozycję samouczka
   `docs/narrative/quests/samouczek-gostomir.md` oraz ten plik w całości.
2. **Kontrakt w kodzie** (własność lidera, nie zmieniasz go; potrzebę zmiany zgłaszasz w raporcie):
   - `src/content/questsSchema.ts`: typy zadania, kroku, warunku (`Cond`), efektu (`Effect`), wyboru, zakończenia
     z ceną, lojalności, oczekiwań, ech, Krążków Pamięci, wpisów Kroniki, głosu rozkazów i tekstów (`TextEntry`);
   - `src/content/questsCheck.ts`: walidator (`checkQuests`) z regułami kompletności;
   - `src/content/quests.ts`: rejestr. **Swój plik dopisujesz tam jedną linią** (tablica `QUESTS` albo `TABLES`).
     To jedyna dozwolona zmiana w cudzym pliku, a jeśli dwie osoby edytują rejestr naraz, scala lider.
   - test: `tests/content/quests.test.ts`.
3. **Własność plików** (każdy pisze tylko swoje):
   | Scenarzysta | Kod (`src/content/`) | Dokumenty |
   |---|---|---|
   | W1 „Głos Króla” | `questsTextTutorial.ts` (teksty), `questsVoice.ts` (głos rozkazów Gostomira) | `docs/narrative/texts/samouczek/` |
   | W2 „Akt I” | `questsAct1.ts` (dane zadań), `questsTextAct1.ts` (teksty), w `questsVoice.ts` tylko zestawy `successor_*` (uzgadniacie z W1 przez lidera; W1 scala plik) | `docs/narrative/texts/akt1/` |
   | W3 „Krążki i Kronika” | `questsDiscs.ts` (Krążki i ich teksty), `questsChronicle.ts` (wpisy Kroniki spoza zadań) | `docs/narrative/texts/krazki/` |
   | W4 „Strażnik Kanonu” | `questsNpcs.ts` (tylko poprawki nazw i ról, nowe postacie po akceptacji lidera) | `docs/narrative/texts/KANON.md`, `docs/narrative/texts/GLOSARIUSZ.md`, raport spójności w `docs/narrative/quests/` |
   Struktura samouczka (`questsTutorial.ts`) należy do lidera: zmiany kroków, wyborów i ech zgłaszasz w raporcie.
4. **Teksty są danymi.** Każdy napis widoczny dla gracza to wpis `TextEntry` z identyfikatorem
   `<przestrzeń>.<ścieżka>` (np. `tut.s04.l3`, `act1.km1.c.verdict.prompt`, `disc.shard_2.l1`). Pole `pl` jest językiem
   źródłowym; `en` jest wymagane dopiero przy statusie `final` (i18n PL/EN — tłumaczenia zrobimy po zamknięciu PL).
   - Statusy: `stub` (wolno „TODO: …”), `draft`, `review` (oddane liderowi), `final` (zaakceptowane, z EN).
   - `speaker` jest wymagany dla kwestii (`line`, `bark`, `order`, `disc`) i musi istnieć: towarzysz, NPC z
     `questsNpcs.ts`, `player`, `narrator`, `crowd`. Rozkazy (`order`) mówi zawsze `player` (aktualna persona).
   - `dir` to wskazówka dla aktora, animacji i sceny (po polsku, gracz jej nie widzi).
   - Zmienne: `{successor}` (imię następcy), `{steward}` (Namiestnik/Namiestniczka), `{colony}`, z przypadkami
     `{steward.gen}`, `{steward.voc}` itd. (nom, gen, dat, acc, ins, loc, voc; bez sufiksu = mianownik); formy rodzajowe
     zależne od następcy: `[[zrobiłeś|zrobiłaś]]` (męska|żeńska). Inne zmienne walidator odrzuci.
   - Limity znaków (walidator): cel 80, wybór 110, bark 140, rozkaz 90, tytuł 48, epitafium 90.
   - **Żadnych osieroconych tekstów**: każdy wpis musi być użyty przez zadanie, Krążek, Kronikę albo głos rozkazów.
5. **Reguły zadań (QDD, `04-quests.md`)** pilnowane przez walidator: cel pozorny / zwrot z dowodem w świecie
   (`hook.evidence` z obiektem i miejscem) / cel rzeczywisty; stawka osobista i polityczna; 2–3 wykluczające się
   zakończenia, każde z ceną (`price.costs` z co najmniej jednym kosztem); co najmniej 2 echa dwóch różnych rodzajów;
   natychmiastowy wpływ na lojalność (reakcja mówiona przez tego towarzysza); oczekiwanie towarzysza i skutek jego
   zawiedzenia; co najmniej jeden krok kończony przez systemy kolonii (budowa, zapas, infrastruktura, wytwarzanie,
   badanie, zdarzenie symulacji). Zdarzenia, których symulacja jeszcze nie emituje, są w `PlannedEventName`
   (prośba do gameplay-programmera). Nowe rekwizyty dopisuj do `NEW_PROPS` w raporcie, a lider je wpisze.
6. **Zakazy właściciela**: żadnego oswajania stworzeń ani stworzeń-pracowników; pracują krasnoludy, gnomy i maszyny.
   Nazwy własne tylko nasze (słowiańsko-górnicze). Przeciwnik to Raróg, bez nazw i szczegółów z Tolkiena.
   Żadnych cytatów, postaci, nazw ani powiedzonek z cudzych gier i książek (także z Wiedźmina, patrz §2.1).
7. **Przed oddaniem**: `npx tsc --noEmit -p .` i `npx vitest run tests/content/quests.test.ts` muszą przechodzić
   (podaj wynik w raporcie). Nie commitujesz, nie edytujesz plików wspólnych. Pracuj etapami i zapisuj od razu
   (limit użycia). Raport końcowy: CHARTER §7 (ścieżki, dowody, otwarte kwestie, propozycje zmian w cudzych plikach).
8. **Umiejętności pisarskie**: wolno używać umiejętności dostępnych w sesji, m.in. `anthropic-skills:humanizer`
   (usuwanie „sztucznych” zwrotów z prozy), `anthropic-skills:copy-editing` (redakcja), `anthropic-skills:scenarzysta`
   (tylko do drabinki scen, np. zawału; nie przekazuj dalej do skryptu ujęć). Żadna z nich nie zmienia kanonu ani
   kontraktu. Umiejętność z GitHuba: tylko bez połączeń z systemami zewnętrznymi i wyłącznie przez zgłoszenie liderowi,
   który przekazuje ją producentowi do przeczytania przed instalacją. Na dziś lider nie zgłasza żadnej.

## 1. Kontrakt v1: skrót dla scenarzysty

| Element | Typ | Najważniejsze pola | Uwagi |
|---|---|---|---|
| Zadanie | `Quest` | `kind`, `act`, `persona`, `areas`, `hook`, `stakes`, `steps`, `choices`, `endings`, `expectations`, `hooks`, `doc` | `persona: 'gostomir'` tylko w samouczku |
| Krok | `QuestStep` | `objective`, `requires`, `done: Cond`, `fail`/`onFail`, `choice`, `ending`, `beats`, `systems`, `minutes`, `levelPl` | kroki równoległe dozwolone; `requires` spełnia krok ukończony albo nieudany z `goto` |
| Warunek | `Cond` | `event` (zdarzenie gry z filtrem i obszarem), `have`, `built`, `infra`, `crafted`, `research`, `killed`, `reach`, `examined`, `step`, `quest`, `flag`, `stat`, `trust`, `faction`, `inParty`, `metric`, `elapsed`, `all/any/not` | identyfikatory sprawdzane z `src/content/` |
| Scenka | `Beat` | `on: 'start' | 'complete' | Cond`, `lines` | kolejność linii = kolejność odtwarzania |
| Wybór | `QuestChoice` / `ChoiceOption` | `prompt`, `options[].text`, `requires` + `lockedHint`, `effects`, `goto` / `ending`, `reply` | opcja zablokowana musi mówić, czego brakuje |
| Zakończenie | `QuestEnding` | `price {text, costs}`, `effects`, `graded`, `loyalty[]`, `echoes[]`, `finalePl` | `graded` = skutki zależne od wyniku gracza |
| Lojalność | `LoyaltyImpact`, `Expectation` | `trust`, `reaction` (kwestia towarzysza), `letDown`, `consequence` | |
| Echo | `Echo` | `kind` (npc, chronicle, upgrade, finale_dialogue, world_event, epitaph, economy, audio, colony_ai), `designPl`, `effects`, `texts` | |
| Krążek Pamięci | `MemoryDisc` | `category`, `recorder`, `year`, `placePl`, `visionPl`, `lines`, `chronicle`, `publish`, `revealsTech`, `shard` | limity: 9 królewskich, 12 Prakowali, 12 Strażników, 7 Popielnych, 8 osobistych, 6 odłamków |
| Głos rozkazów | `OrderVoice` | `persona`, `order`, `when`, `lines` (≥ 3) | „rozkazy jako głos króla” |

Wzorzec: `src/content/questsTutorial.ts` (pełny samouczek jako dane) i `questsTextTutorial.ts` (szkic lidera).

## 1a. Ustalenia kanonu (2026-12-05, po KANON.md W4; wiążące)
- **Źródło kanonu postaci i nazw**: `docs/narrative/texts/KANON.md` i `GLOSARIUSZ.md` (W4). Czytać przed pisaniem.
- Do króla: „Najjaśniejszy” + forma „wy”, nigdy „Pan”. Ludmir mówi „Wasza Wysokość”. Gostomir mówi „trzysta lat”,
  nie podaje daty −312; dokładną liczbę zna Ludmir.
- Imię **Raróg** nie pada przed Aktem IV, także w Krążkach i Kronice.
- Odłamek 1 nie zdradza warstwy IV (w słowach nic o szarej skórze; szara dłoń tylko w obrazie projekcji).
- Warzyk urodził się na wygnaniu: Gostomir pozostaje jedynym, który pamięta górę.
- Po śmierci króla milknie **Kołysanka**, nie wszystkie Pieśni: Cichosław śpiewa Odczyt w KM1, Wszebor ma Nasłuch.
- Tytuł w przypadkach: `{steward.gen}`, `{steward.voc}` itd. (kontrakt v1.1).
- **Wola króla dla Świętosławy jest na odłamku 2**, nie 1 (W2: „Wola Króla” opcja (c) niszczy odłamek 2; odłamek 1
  zostaje w Młocie jako dowód KM1 i zapis do „Król przemawia”). W3 uwzględnia to w planie spowiedzi.

## 2. Przewodnik głosu

### 2.1 Styl dialogów (wytyczna właściciela 2026-12-05, obowiązuje wszystkich)
Właściciel: „Zainspiruj się dialogami z Wiedźmina 3: chodzi o styl, język, żarty, humor”. To **rodzina stylu, nie
źródło do kopiowania**: zero cytatów, postaci, nazw i powiedzonek z tamtej gry. Przenosimy:
- **dialog jako rozmowa dorosłych ludzi**: suchy, rubaszny humor, ironia i docinki także w poważnych scenach; żart
  często rozbraja napięcie, ale go nie kasuje;
- **żywa, mocna polszczyzna** z ludowo-rzemieślniczym zabarwieniem; u nas to gwara górnicza i słowiańskie korzenie
  (przodek, sztygar, szychta, urobek, stempel, hajer, Skarbnik, „Szczęść Głębi!”); przekleństwa z umiarem i tylko
  tam, gdzie pasują do postaci (Dzierżko klnie rzadko i krótko, Ludmir nigdy, Warzyk chętnie);
- **każda postać mówi swoim głosem**, a rejestr zależy od stanu i frakcji: dwór mówi pełnymi zdaniami, Waga mówi
  liczbami i klauzulami, hajerzy i zastawni krótko i dosadnie, Strażnicy podniośle i z cytatem z Prawa Głębi;
- **krótkie kwestie i riposty zamiast wykładów**; podtekst ważniejszy od tego, co powiedziane; ekspozycja przemycona
  w kłótni, żarcie, robocie;
- **humor wynika z charakteru i sytuacji**, nie jest doklejonym gagiem; nie łamiemy czwartej ściany;
- **moralna szarość**: wybory bez dobrego wyjścia, a humor obok tragedii. Przy śmierci Gostomira żart nie znika:
  król żartuje do końca, bo tak żył, i właśnie to boli.

Test kwestii (każdy scenarzysta stosuje go do swoich tekstów): (1) czy da się poznać mówiącego bez etykiety?
(2) czy kwestia ma najwyżej dwa zdania, chyba że to opowieść? (3) czy coś zostaje niedopowiedziane? (4) czy żart
pasuje do tej postaci w tej chwili? (5) czy nie brzmi jak cytat z cudzej gry albo książki?

### 2.2 Wzorce tonu: przykładowe wymiany (napisane od zera dla naszych postaci)
Nie są kanonem samouczka. To kamerton: tak ma brzmieć rozmowa w Underhearth.

**A. Gostomir i Ludmir: dług przy ognisku** (Akt 0, wieczór)
> **Ludmir**: Najjaśniejszy, rata za ziarno, liny i tego muła, który zdechł pod Nadrzeczem.
> **Gostomir**: Za muła też płacimy?
> **Ludmir**: Muł był na kredyt. Śmierć muła nie umarza kredytu.
> **Gostomir**: Szkoda. Liczyłem, że umrę przed tobą i zostawię ci wszystkie długi.
> **Ludmir**: Liczyłem na to samo, Najjaśniejszy. Tylko odwrotnie.
> **Gostomir**: To czemu tu siedzisz po nocy?
> **Ludmir**: Bo wdowa po Wiercioku też liczy. I u niej nie ma klauzul.

**B. Gostomir i Dzierżko: zbutwiałe stemple** (Akt 0, Sala Pierwszego Progu)
> **Dzierżko**: Te stemple pamiętają twojego dziada.
> **Gostomir**: Mojego dziada też coś podpierało pod koniec. Głównie laska i złośliwość.
> **Dzierżko**: Laska pękła?
> **Gostomir**: Nie. On pierwszy.
> **Dzierżko**: Moi nie wejdą pod ten strop, dopóki nie postawię nowych.
> **Gostomir**: Twoi? Myślałem, że Ósma należy do Wagi.
> **Dzierżko**: Dług jest Wagi. Ludzie są moi.

**C. Ludmir i Dzierżko: rachunek za ratunek** (Akt I, po zawale)
> **Ludmir**: Dwa dni przestoju, dwudziestu ludzi przy rumoszu zamiast przy przodku. Ktoś to musi wpisać.
> **Dzierżko**: Wpisz. Pod spodem dopisz, że wyszli żywi.
> **Ludmir**: Księga nie ma takiej rubryki.
> **Dzierżko**: To kiepska księga.
> **Ludmir**: Najlepsza w Nadrzeczu. Dlatego nikt w niej nie przeżywa.

**D. Gostomir i Uczeń Lampy: śmierć z żartem** (Akt 0, zawał; wzorzec rejestru sceny, ostateczne kwestie pisze W1)
> **Uczeń**: Najjaśniejszy, dwa kafle! Tylko dwa…
> **Gostomir**: Dwa kafle, sto lat, wszystko jedno. Lampa ma świecić tym, którzy wychodzą.
> **Uczeń**: A Pan?
> **Gostomir**: Ja zostaję. Ktoś musi dośpiewać, a ty fałszujesz od świtu.
> **Gostomir** (rozkaz): Idź.

### 2.3 Karty głosów (skrót; rozwija W4 w `docs/narrative/texts/KANON.md`)
| Postać | Rejestr | Czego nie mówi nigdy | Humor |
|---|---|---|---|
| **Gostomir** (persona gracza) | ciepły, sucho dowcipny, krótkie zdania, przysłowia zmyślone na poczekaniu; „ty” do wszystkich, „Najjaśniejszy” tylko o sobie z kpiną | nie nazywa swojej winy wprost; nie mówi o −312 dokładnie | autoironia wieku, docinki Wadze, „stara baba skała” |
| **Uczeń Lampy / {steward}** | z początku niepewny, pyta; po śmierci króla oszczędny, powtarza jego słowa i z czasem je zmienia | nie przemawia jak król w samouczku | pytania naiwne, które trafiają w sedno |
| **Dzierżko** | mało słów, rozkazy, „moi ludzie”; po trzecim zdaniu milknie | nie przeprasza wprost | czarny, jednozdaniowy |
| **Ludmir** | uprzejmy, liczby, klauzule, „Wasza Wysokość” przez zęby; nigdy nie klnie | nie kłamie wprost (przemilcza) | suchy, księgowy |
| **brat Cichosław** | podniośle, cytuje Prawo Głębi, ucina dyskusję | nie mówi o Popielnych | prawie żaden; gdy żartuje, wszyscy milkną |
| **Warzyk** | rubaszny, przekleństwa, urodzony na wygnaniu (ok. 268 lat), najstarszy przyjaciel króla, mówi mu po imieniu w cztery oczy; góry nie pamięta | nie mówi „Najjaśniejszy” bez drwiny | jedzenie, piwo, starość |
| **Bogna / Radosz / Wszebor** (kandydaci na Ucznia) | Bogna: konkret hajerki; Radosz: gorzki żart zastawnego o długu; Wszebor: słucha skały, mówi cicho, cytuje Chór | — | Bogna sucho, Radosz gorzko, Wszebor nieświadomie |

## 3. Briefy

### W1 „Głos Króla”: samouczek, w którym gracz jest Gostomirem
- **Cel**: przepisać wszystkie teksty samouczka tak, żeby gracz przez 60 minut **był** Gostomirem i się z nim zżył,
  a jego śmierć w zawale była szokiem i motywacją. Struktura i 14 kroków: `src/content/questsTutorial.ts`;
  uzasadnienie i scena po scenie: `docs/narrative/quests/samouczek-gostomir.md` (propozycja lidera).
- **Zakres**:
  1. Kwestie króla w pierwszej osobie, `speaker: 'gostomir'`, we wszystkich 13 beatach i 5 wyborach (lampa, piwo,
     list do wnuczki, „Idź.”, ostatnia rada). Szkic lidera w `questsTextTutorial.ts` (status `draft`) to punkt
     wyjścia; możesz go przepisać w całości, ale identyfikatory zostają (nowe dopisujesz, zbędne zgłaszasz).
  2. **Głos rozkazów** (`questsVoice.ts`): zestawy `king_*` dla `dig`, `build`, `haul`, `support`, `rescue`, `cancel`,
     `priority`, `move`, `stockpile`, `song`, po 5–8 kwestii (≤ 90 znaków), plus warianty `when` dla nocy i pękającego
     stropu. Rozkazy mówią **charakter**, nie instrukcję („Zapukać i kopać. W tej kolejności.”).
  3. **Więź w 60 minut**: humor (min. 1 żart na beat, z charakteru), rytuały (pukanie w skałę, „Szczęść Głębi!”,
     pierwsza sztaba pod Młotem, opowieść przy ognisku), relacje (Uczeń Lampy, Dzierżko, Ludmir, Warzyk, wnuczka przez
     list), wybory kwestii w imieniu króla, motyw muzyczny Kołysanki (nucony, nigdy dokończony przed zawałem).
  4. **Scena Kołysanki** (kroki `s11_props`, `s11_lullaby`, `s11_go`): gracz sam trzyma Pieśń; król jest zamknięty
     w niszy, zanim gracz zacznie śpiewać (nieuchronność widać, nie trzeba jej mówić); kwestie króla wplecione między
     wersy; humor obok tragedii (§2.1); jedyny rozkaz gracza to „Idź.” do Ucznia. Napisz też **tekst Kołysanki**
     (4 zwrotki, ostatnia urwana w połowie; w `dir` rytm i melodia dla kompozytora) w
     `docs/narrative/texts/samouczek/kolysanka.md`.
  5. **Ostatnie słowa, pogrzeb, następca** (`s12_last_words`, `s13_funeral`): kanoniczne kwestie z 02-campaign §2
     („Wnuczka będzie chciała korony…”, „oto Namiestnik Kuźnicy”, „Tym razem ja zostałem po złej stronie…”) zostają
     sensem, brzmienie możesz poprawić; pierwsze rozkazy w głosie następcy: niepewne barki załogi; pochówek w kamieniu.
  6. Formy rodzajowe następcy `[[m|f]]` wszędzie, gdzie ktoś mówi o nim lub do niego.
- **Kryteria odbioru**: test przechodzi; każdy beat ma min. jedną kwestię z humorem i jedną z podtekstem; żadna kwestia
  króla nie tłumaczy mechaniki (od tego są `hint`); ≤ 2 zdania na kwestię poza opowieścią przy ognisku; czytanie
  na głos całej sceny zawału trwa 2–3 min; raport z listą kwestii, które wymagają decyzji (np. imiona kandydatów).
- **Wejście / zależności**: §2 tego pliku; W4 dostarczy kartę kanonu (możesz zacząć bez niej).

### W2 „Akt I”: zadania jako dane
- **Cel**: zamienić zadania Aktu I na dane kontraktu z tekstami: **KM1 „Ostatni Pamiętający”** (04-quests KM1) oraz
  4 rekrutacje: **„Przodek bez stempli”** (Dzierżko), **„Martwy Strumień”** (Wilga), **„Wola Króla”** (Świętosława,
  splecione z KM1), **„Weksel Kuźnicy”** (Ludmir) (03-companions §3.1–3.4).
- **Zakres**: `src/content/questsAct1.ts` (tablica `ACT1_QUESTS`, dopisana do `QUESTS` w rejestrze),
  `src/content/questsTextAct1.ts` (`TEXT_ACT1`). Na każde zadanie: obszary (`layoutPl` dla level designu), hak
  z dowodem (obiekt + obszar + tekst `examine`), stawka, kroki z warunkami ze zdarzeń i systemów kolonii, wybory,
  zakończenia z ceną, `graded` tam, gdzie wynik zależy od tempa, lojalność, oczekiwania, echa. Teksty: cele, wybory,
  kwestie kluczowe (rada przy Palenisku, werdykt, reakcje lojalności, epitafia na grobie króla Z1/Z2/Z3) w statusie
  `draft`; pozostałe dialogi mogą być `stub`.
- **Pamiętaj o samouczku**: następca to Uczeń Lampy (flaga `successor_origin` 1/2/3: Bogna, Radosz, Wszebor); list do
  wnuczki (`letter_tone` 1/2/3) zmienia start „Woli Króla”; rada króla (`king_counsel`) i to, czy wszyscy wyszli
  (`tut_all_escaped`), mogą zmieniać kwestie (najwyżej 12 wariantów pochodzenia w całym Akcie I). Ostrze obsydianowe
  i odłamek 1 (`disc_shard_1`) to dowody KM1. Głos rozkazów następcy: zestawy `successor_*` z wariantem `when` dla
  niskiego i wysokiego Autorytetu.
- **Liczby** (rata, Zaufanie, frakcje) bierz z 04-quests/03-companions; gdzie ich brak, wpisz propozycję i oznacz
  w raporcie dla systems-designera.
- **Kryteria odbioru**: 5 zadań przechodzi walidator; każdy zwrot ma dowód fizyczny w świecie; żaden krok nie jest
  „idź, zabij, wróć”; każde zakończenie KM1 ma echo na grobie króla; lista zdarzeń `PlannedEventName`, z których
  korzystasz, w raporcie (dla gameplay-programmera).

### W3 „Krążki i Kronika”: Krążki Pamięci samouczka i spowiedź Gostomira
- **Cel**: napisać Krążki Pamięci samouczka i plan całej spowiedzi z 6 odłamków Krążka Gostomira.
- **Zakres**:
  1. `questsDiscs.ts`: **6 odłamków** (`category: 'shard'`, `shard: 1..6`) jako jedna spowiedź króla rozbita
     na części: kolejność odkrywania = kolejność aktów (1: zawał, Młot; 2–5: Akty I–IV; 6: Akt IV, „głosem zawału byłem
     ja”). Każdy odłamek: `visionPl` (co widać w projekcji), 2–5 kwestii (`disc`), wpis Kroniki, `placePl` zgodny
     z regułą R3 (`05-level-systems.md`: Krążki zawsze za zagrożeniem). Odłamek 1 jest w szkicu lidera; popraw go.
  2. **2–3 Krążki samouczka** w limitach kategorii, np. Krążek osobisty górnika z −312 w szybie Pierwszego Progu
     (ostatnie słowa przed ucieczką) i Krążek Imienia jednego z kandydatów na Ucznia. Muszą być osiągalne w samouczku
     (W1 i lider dopiszą krok opcjonalny) i nie mogą zdradzać prawdy z Aktów III–IV wprost (warstwy prawdy, 01-world §11).
  3. **Kronika**: ton wpisów (czas przeszły, trzecia osoba, 1–2 zdania, sucho jak kronikarz-górnik), wpisy samouczka
     (śmierć króla, warianty `graded`) i `questsChronicle.ts` z wpisami spoza zadań (pierwsza noc, pierwsza sztaba,
     rocznica „Król przemawia”).
- **Kryteria odbioru**: test przechodzi; spowiedź czytana po kolei ma łuk (żart, wahanie, wyznanie, prośba); każdy
  odłamek ma jeden konkretny szczegół, którego nie ma w innym; żaden nie przeczy KM1 (szara dłoń, ciepło, popiół).

### W4 „Strażnik Kanonu”: spójność z biblią
- **Cel**: pilnować, żeby nowy samouczek, Akt I i Krążki zgadzały się z biblią, oraz przygotować propozycje zmian
  biblii dla lead-narrative-designera.
- **Zakres**:
  1. `docs/narrative/texts/KANON.md`: karty głosów (rozwinięcie §2.3), fakty stałe (wiek, daty, kto gdzie stoi
     w zawale, co wie kto i kiedy), zakazane spoilery per akt (01-world §11).
  2. `docs/narrative/texts/GLOSARIUSZ.md`: nazwy własne, odmiana przez przypadki (np. Kuźnica, Gardziel, Raróg),
     słownik gwary górniczej do użytku zespołu.
  3. **Raport spójności** `docs/narrative/quests/spojnosc-2026-12.md`: rozbieżności między propozycją samouczka
     (`samouczek-gostomir.md`, `questsTutorial.ts`) a `02-campaign.md` §2, `03-companions.md`, `04-quests.md` KM1
     i `05-level-systems.md` (np. sala 14×3 vs 14×6, Kołysanka 8 s vs trzymana przez gracza, następca, kto niesie
     króla, gdzie jest Młot w chwili zawału, skąd szara dłoń na odłamku 1); dla każdej: cytat, propozycja poprawki
     tekstu biblii, właściciel decyzji. Biblii nie edytujesz.
  4. Przegląd oryginalności: lista nazw i zwrotów w tekstach W1–W3, które mogą brzmieć jak cudze (Tolkien, Wiedźmin,
     inne gry), z propozycją zamiany.
- **Kryteria odbioru**: każda rozbieżność ma rekomendację; zero nazw spoza naszego świata; KANON.md mieści się
  na 4 ekranach.

## 4. Kolejność i rytm
1. Start równoległy W1–W4 (limit 4 agentów: w czasie sprintu zespołu inne zadania tylko kończą rozpoczęte etapy).
2. W1 oddaje najpierw scenę zawału (s11–s13) i głos rozkazów króla; reszta samouczka potem.
3. W4 oddaje KANON.md i GLOSARIUSZ.md jak najwcześniej; raport spójności po pierwszym oddaniu W1 i W3.
4. Lider scala, uruchamia walidator i test, oddaje producentowi raport z otwartymi decyzjami (lead-narrative:
   zgodność z biblią; systems-designer: liczby; level-systems-designer: obszary i rekwizyty; gameplay-programmer:
   zdarzenia planowane i haki skryptów).
