# Samouczek „Ostatni Pamiętający”: gracz gra Gostomirem (propozycja zamiany 02-campaign §2)

> Autor: quest-designer · 2026-12-05 · Status: **propozycja do akceptacji lead-narrative-designera** (spójność z biblią)
> i właściciela (wybór następcy, §4). Podstawa: decyzja właściciela z 2026-11-28 („gracz musi się z nim zżyć”),
> ustalenia producenta (`docs/team/DECISIONS.md`: persona gracza, Kołysanka trzymana przez gracza, król ginie zawsze,
> sala 14×3, Pieśń wydłuża ostrzeżenie o 30 s), wytyczna stylu dialogów z 2026-12-05.
> Dane: `src/content/questsTutorial.ts` (struktura), `questsTextTutorial.ts` (szkic kwestii), `questsDiscs.ts` (odłamek 1).
> Teksty ostateczne pisze W1 według `docs/team/writers-team/BRIEFS.md`.

## Meta
- **Akt**: 0 (samouczek), Podgórze → Wapienne Progi (łąka Nadrzecza, pierwsze wyrobisko, Szyb i Sala Pierwszego Progu).
- **Czas**: 60–66 min (14 kroków, cele tempa w `minutes`).
- **Persona**: **Gostomir** (321 lat, ślepy na lewe oko, Młot Pamięci z Krążkiem w obuchu). Po jego śmierci:
  **Uczeń Lampy**, następca i Namiestnik (§4).
- **Drużyna**: brak wyprawy (`party.max = 0`); obecni: Uczeń Lampy, Dzierżko z Ósmą Szychtą, faktor Ludmir, brat
  Cichosław, piwowar Warzyk, załoga ok. 12 krasnoludów.
- **Wymagania systemowe**: budowa, kopanie, noszenie, światło, potrzeby, czytanie rud, produkcja, badania, noc
  i obrona, nawigacja, **Pieśni króla (Nasłuch, Ostrzeżenie, Kołysanka) z paskiem Oddechu**, stemple i stropy,
  zawał i ratunek.

## 0. Co znaczy „grać Gostomirem” w grze o kolonii
1. **Głos**: każdy rozkaz gracza (kop, buduj, noś, podpora, ratunek) potwierdza Gostomir krótką kwestią z charakterem
   (`OrderVoice`, persona `gostomir`). Gracz nie klika w interfejs; wydaje polecenia jako król.
2. **Ciało**: król jest postacią na mapie. Nie pracuje, chodzi na rozkaz „Przejdź” i trzeba go chronić (noc, osyp
   w szybie). Pieśni działają tylko w promieniu ok. 10 kafli od niego, więc gracz uczy się prowadzić bohatera po mapie
   tak samo, jak później poprowadzi Namiestnika na wyprawie. Samouczek nie uczy innej gry niż dalsza gra.
3. **Moc**: Pieśni króla to moce gracza. **Trzymanie przycisku = śpiew**, pasek **Oddechu** maleje i odnawia się
   w spoczynku. Kołysankę gracz ćwiczy cztery razy, coraz dłużej: krótko w mroku (s04), dłużej przy wilkach (s09),
   na stemplach dla dodatkowych 30 s (s11), wreszcie w zawale do końca tchu (s11b).
4. **Wybory w jego imieniu**: pięć wyborów kwestii (kto niesie lampę, piwo teraz czy pod ziemią, list do wnuczki,
   „Idź.”, ostatnia rada). Każdy ma echo po jego śmierci, więc słowa gracza-króla wracają w grze.
5. **Utrata mechaniczna**: po śmierci Kołysanka na przycisku Pieśni robi się szara (nikt nie zna jej do końca; Nasłuch
   ma tylko Wszebor, Odczyt śpiewa Cichosław), a rozkazy potwierdza
   niepewny głos następcy. Gracz czuje brak króla w dłoniach, nie tylko w scenie.

## 1. Hak
- **Cel pozorny**: wrócić z wyprawą pod Kuźnicę, założyć gród i otworzyć pierwszą kopalnię miedzi w Sali Pierwszego
  Progu, gdzie król śpiewał jako chłopiec.
- **Zwrot z dowodem**: po udanym podparciu stropu (gracz wygrał!) pęka **stempel nr 4**. Pierwszy osyp zamyka
  niszę chóru z królem w środku, a czerwona siatka biegnie ku załodze. Po pogrzebie gracz może obejrzeć
  **pień stempla nr 4**: równe cięcie piły przez trzy czwarte grubości i **grudkę popiołu w nacięciu**, choć w sali
  nic nie płonęło (`ev_cut_prop`, wpis Kroniki: „Stempel nie złamał się. Ktoś go przeciął.”). **Odłamek 1** Krążka
  z obucha Młota zapisał ciepło na plecach króla i **szarą wąską dłoń na stemplu** (odtwarzany w KM1).
- **Cel rzeczywisty**: przeżyć utratę i przejąć gród jako następca, z długiem Weksla, sporem o koronę i pytaniem,
  kto przeciął stempel.

## 2. Stawka
- **Osobista**: gracz przez godzinę był królem: jego żarty, rytuały, list do wnuczki. Na końcu sam, własną ręką,
  trzyma Kołysankę i sam wydaje mu ostatni rozkaz („Idź.”) dla Ucznia. Śmierć z ręki gracza, nie wbrew niemu.
- **Polityczna**: Waga uznaje tylko żywego dłużnika (KM1: podwojona rata), Świętosława ma krew, a następca tylko
  słowo umierającego przy świadkach z trzech stanów (Ósma Szychta, Waga, Strażnicy). Kto słyszał ostatnie słowa,
  ten ma głos w radzie.

## 3. Przebieg: 12 beatów dla level designu i scenarzystów
Numeracja beatów jak w biblii; w danych 14 kroków (beat 1 = s01+s02, beat 11 = s11b+s11c).

| # | Beat (min) | Cel gracza (jako król) | Uczony system | Więź: rytuał, humor, relacja | Kwestia króla (szkic) |
|---|---|---|---|---|---|
| 1 | Przyjazd (0–5) | wybierz Ucznia Lampy; postaw Ognisko obozowe i skład | wybór kwestii, budowa, magazyn | wybór towarzysza na całą grę; pierwsze „Szczęść Głębi!”; Ludmir liczy wóz | „Trzysta lat. A łąka pachnie tak samo. Zdradliwa ta łąka.” |
| 2 | Pierwsze kopanie (5–10) | wysłuchaj zbocza (Nasłuch), wykop 10 kafli | Pieśń Nasłuchu, rozkazy kopania, urobek | rytuał pukania w skałę; Uczeń pyta, czy to dla dzieci | „Pukanie jest dla dorosłych, którzy chcą zostać starzy.” |
| 3 | Światło (10–15) | uspokój załogę Kołysanką, postaw 4 pochodnie | pole światła, groza, **pierwsza Kołysanka (5 s)** | król nuci kołysankę matki | „W ciemności krasnolud pracuje jak człowiek. Powoli i narzekając.” |
| 4 | Kwatery, jedzenie, piwo (15–22) | Legowiska, kuchnia, browar; wybór: pić czy chować pierwszą beczkę | potrzeby, nastrój | Warzyk i Ludmir: „wszystko jest na kredyt, nawet król” | „Bez piwa nikt tu nie zejdzie głębiej niż do piwnicy.” |
| 5 | Miedź (22–27) | znajdź żyłę (dendryty), 10 rudy | czytanie rud | Uczeń zauważa żyłę pierwszy; król „patrzył, czy zauważysz” | „Miedź rośnie w skale jak paproć. Tylko wolniej płaci.” |
| 6 | Piec i huta (27–33) | piec, huta, pierwsza sztaba | łańcuch produkcji | **rytuał pierwszej sztaby**: Młot dzwoni tonem Kołysanki (motyw muzyczny) | „Ruda to obietnica. Sztaba to dotrzymana obietnica.” |
| 7 | Pierwsze badanie (33–37) | Sala Wiedzy, Kowalstwo | zakryte drzewko | król przyznaje się do dziur w pamięci | „Nie wszystko pamiętam. Reszta jest w skale.” |
| 8 | Noc i wilki (37–46) | drzwi, warta, odparcie watahy; ognisko: list do Świętosławy | noc, obrona, **Kołysanka w walce (ok. 10 s)** | opowieść o chórze chłopięcym (najwyższy głos); melodia niedokończona; **list do wnuczki** (3 tony) | „Wilki nie są złe. Są głodne. To gorzej.” |
| 9 | Zejście szybem (46–51) | 6 drabin w dół, Pieśń Ostrzeżenia nad osypem | nawigacja, **Ostrzeżenie** | zmiana tonu muzyki; król pokazuje swoje miejsce w niszy chóru | „Tu był Pierwszy Próg. Stąd śpiewaliśmy… stąd zaczynał się dom.” |
| 10 | Sala Pierwszego Progu (51–55) | 4 stemple, zanim runie strop (Kołysanka +30 s) | stemple (do 3 kafli wys.), stropy, **Kołysanka na czas** | gracz wygrywa: strop trzyma, król chwali, idzie dotknąć rozety | „Trzyma. Dobra robota. Widzisz, ani jednego krzyku.” |
| 11 | **Zawał** (55–58) | trzymaj Kołysankę, aż załoga dotrze do szybu; odeślij Ucznia | zawał, ratunek, **Kołysanka do końca Oddechu** | humor obok tragedii; jedyny rozkaz: „Idź.” | „Nie kopcie do mnie. Kopcie stąd.” |
| 12 | Namiestnik (58–66) | odkop niszę; ostatnie słowa i rada; **pierwszy rozkaz jako następca: grób w kamieniu** | ratunek, przejście persony, przejście w zlecenia | Ósma niesie ciało; każdy kładzie kamień; pierwszy kamień od Ucznia | „Przed górą i przed wami: oto Namiestnik Kuźnicy. Do czasu, aż góra wybierze króla.” |

### 3.1 Sekwencja zawału (scenariusz dla level designu, skryptu i scenarzystów)
- **Lokacja**: Sala Pierwszego Progu, **14×3 kafli** (wymiary robocze do weryfikacji skali), 30 kafli pod powierzchnią,
  wapień; 6 zbutwiałych stempli (rekwizyt `rotten_prop`), w tym **nr 4 podcięty** (`cut_prop`); ryte rozety. Na
  zachodzie **nisza chóru** ze sklepieniem wyższym niż zasięg stempla: **niszy nie da się podeprzeć zgodnie
  z prawdziwą regułą** (stempel do 3 kafli), więc gracz nie uczy się fałszywej reguły.
- **Faza A: stemple (s11)**. Wykop trzeciego kafla w ścianie wschodniej (miedź) wywołuje ostrzeżenie stropu. Król
  śpiewa Ostrzeżenie (czerwona siatka), potem gracz trzyma Kołysankę, która wydłuża odliczanie o 30 s. Załoga nosi
  4 stemple ze składu obok. **Sukces = `caveInAverted`**. Porażka (strop spada przed czasem) prowadzi do fazy B
  z flagą `tut_props_failed`: więcej osób w strefie, trudniej wyprowadzić wszystkich.
- **Faza B: Kołysanka (s11b, s11c)**. Król idzie sam do niszy dotknąć rozety. Stempel nr 4 pęka (hak `tut_cut_prop`,
  przyczyna SCRIPT; dalej strop liczy prawdziwa reguła). **Pierwszy osyp zamyka wejście do niszy z królem w środku,
  zanim gracz cokolwiek zrobi** (`tut_seal_niche`). Tak pokazujemy nieuchronność obrazem, bez komunikatu: król jest
  odcięty, rozeta-rezonator jest jedynym miejscem, z którego Pieśń sięga całej sali. Siatka biegnie na wschód,
  ku 9 krasnoludom przy żyle.
  - Gracz **trzyma Kołysankę**: pierścienie Pieśni w stropie, `extendTimers` co sekundę, pasek Oddechu maleje
    (zapas dobierze systems-designer tak, by uważny gracz wyprowadził wszystkich, a nieuważny część).
  - W trakcie Uczeń Lampy wraca do osypu i kopie gołymi rękami. **Jedyny rozkaz króla to „Idź.”** (`c_go`). Gracz
    sam odsyła ostatnią osobę, która mogłaby go ratować.
  - Puszczenie przycisku albo koniec Oddechu: Pieśń urywa się w połowie zwrotki, strop spada. Krążek w obuchu pęka
    w tej chwili (rezonans urwanej Pieśni): 1 odłamek zostaje w Młocie, 5 znika w szczelinach (`tut_disc_shatters`).
  - **Król ginie zawsze**, niezależnie od czasu trzymania. Od trzymania zależy tylko, ilu wyszło (metryka `escaped`,
    wynik w `graded`): wszyscy → Dzierżko Z +10 i wpis „Nikt nie został w przodku”; ktoś zginął → imiona obok króla
    na grobie (później Ściana Szychty).
- **Faza C: ostatnie słowa (s12)**. Odkopanie 2 kafli rumoszu (ratunek, priorytet 9, gołymi rękami). Król
  przygnieciony, Młot w dłoni, obuch pęknięty. Świadkowie: Dzierżko (Ósma Szychta), Ludmir (Waga), brat Cichosław
  (Strażnicy). Kwestie kanoniczne z biblii zostają sensem („Wnuczka będzie chciała korony…”, „oto Namiestnik
  Kuźnicy…”, „Tym razem ja zostałem po złej stronie…”). Gracz wybiera ostatnią radę (`c_counsel`: skała / ludzie /
  nie wierz obietnicom głębi). Król oddaje Młot Uczniowi.
- **Faza D: pogrzeb i przejście (s13)**. Kamera podnosi się z króla na Ucznia; Kołysanka na przycisku Pieśni szarzeje; pierwszy
  rozkaz w nowym głosie to wykucie grobu w niszy chóru. Załoga odpowiada niepewnie („Tak… Namiestniku?”), Ósma niesie
  ciało, każdy kładzie kamień. Po pogrzebie w rumoszu świeci pień stempla nr 4 (opcjonalny s14, otwiera KM1). Panel
  celów zmienia się w **zlecenia**: koniec samouczka, płynne przejście w grę swobodną.

### 3.2 Jak gracz zżywa się z królem w 60 minut (lista kontrolna dla W1)
| Narzędzie | Gdzie | Po co |
|---|---|---|
| Humor z charakteru | co beat, min. 1 kwestia | śmiech buduje sympatię szybciej niż ekspozycja; żart zostaje do śmierci |
| Rytuały | pukanie w skałę (b2), „Szczęść Głębi!” (b1), pierwsza sztaba pod Młotem (b6), opowieść przy ognisku (b8) | rytuał, który zniknie, boli po śmierci; po zawale nikt nie puka (echo) |
| Relacje | Uczeń Lampy (cały samouczek), Dzierżko, Ludmir, Warzyk; wnuczka przez list | gracz widzi króla w oczach innych |
| Wybory w jego imieniu | lampa, piwo, list, „Idź.”, rada | gracz współtworzy postać i odpowiada za jej słowa |
| Motyw muzyczny | nucony w b3, dzwon Młota w b6, niedokończony w b8, pełny i urwany w b11 | melodia wraca w Akcie II jako akord Słupów; gracz ją rozpozna |
| Moc w dłoniach | Kołysanka 4 razy, coraz dłużej | śmierć to utrata zdolności, którą gracz ćwiczył |
| Wina bez nazwy | „za długo żyję, żeby wszystko pamiętać…”, niedokończona zwrotka, ostatnie słowa | podłoże pod zwrot Aktu IV |

## 4. Następca: propozycja
**Rekomendacja: Uczeń Lampy, wybrany przez gracza-króla w pierwszej minucie spośród trzech kandydatów.**
Król nie nosi własnej lampy (zwyczaj), więc wybiera, kto poniesie **Lampę Pierwszego Progu**. To wybór kwestii
w głosie króla, a naprawdę wybór postaci, którą gracz poprowadzi przez 40 godzin. Uczeń jest przy królu cały
samouczek (dostaje kwestie w każdym beacie), w zawale to on wraca kopać i to jego król odsyła, a na końcu przy
świadkach dostaje Młot i tytuł Namiestnika.

| Kandydat | Stan | Co wnosi | Skutek startowy (propozycja) |
|---|---|---|---|
| **Bogna Hajerówna** | wolna hajerka, córka górnika | „głos hajerów”; najbliżej rady króla „słuchaj skały” | morale hajerów +; neutralnie wobec frakcji |
| **Radosz z Ósmej** | zastawny z Ósmej Szychty Dzierżka | Namiestnik z długiem dziedzicznym, który sam podlega Wekslowi; najostrzejszy konflikt z Wagą | Dzierżko Z +5; Waga patrzy na niego jak na swoją własność (kwestie w KM1, „Weksel Kuźnicy”) |
| **Wszebor, nowicjusz Chóru** | Strażnicy (nowicjusz) | słyszy skałę: po śmierci króla zostaje mu sam Nasłuch (nie Kołysanka) | Strażnicy +5; Mirosz i Drahomira traktują go inaczej |

- **Dlaczego nie Świętosława ani nikt z towarzyszy**: biblia stawia Świętosławę naprzeciw Namiestnika (KM1, „Wola
  Króla”), a towarzysze muszą mieć własne misje rekrutacji.
- **Dlaczego wybór, a nie jedna postać**: więź z następcą zaczyna się w samouczku, a nie po śmierci króla; wybór
  trojga ze stanów grodu (hajerzy, zastawni, Strażnicy) od pierwszej minuty uczy mapy stanów. **Koszt produkcji**
  ograniczamy regułą: pochodzenie zmienia najwyżej 12 kwestii w Akcie I i jedną reakcję na towarzysza; dalej
  Namiestnik jest wspólny. Imię gracz może zmienić; płeć z formami `[[m|f]]`.
- **Wariant tańszy** (jeśli właściciel woli): jedna stała postać, np. Bogna, i tylko zmiana imienia. Dane działają
  bez zmian (flaga `successor_origin` = 1).
- **Decyzja**: lead-narrative-designer (zgodność), właściciel (czy wybór, imiona).

## 5. Zakończenie z ceną (jedno: samouczek nie rozgałęzia fabuły)
- **„Lampa przechodzi z rąk do rąk”**. *Cena*: król ginie; jedyny żyjący, który pamiętał górę, i jedyny głos, który
  umiał ją uśpić; morale −10 na 3 dni; Autorytet startuje 20 punktów niżej (słowo zmarłego to nie korona).
- **Wynik stopniowany** (`graded`): ilu wyszło z sali (patrz §3.1).

## 6. Lojalność (natychmiast)
- **Dzierżko**: „Wyszli wszyscy, których dało się wyprowadzić. Zapamiętam, kto śpiewał.” Wszyscy wyszli: Z +10
  (start rekrutacji „Przodek bez stempli” z kredytem zaufania). Ktoś zginął: Z 0, a Ósma wymaga Ściany Szychty.
- **Świętosława** (zdalnie, przez list): prawda → Z −10 i chłodny start; czułość → Z +10, ale nic nie wie
  o następstwie, więc szok w radzie jest większy; prośba → przyjeżdża sama, dzień wcześniej niż eskorta Wagi.
- **Kandydaci, których gracz nie wybrał**, zostają w grodzie jako nazwane postacie (Bogna przy przodku, Radosz
  w Ósmej, Wszebor przy Cichosławie) z jedną kwestią żalu albo ulgi; materiał na drobne echa w Akcie I.

## 7. Echa w świecie
1. **Grób Króla** w niszy chóru (stały punkt grodu): epitafium bazowe „Gostomir, Ostatni Pamiętający. Znał pieśń
   do końca.”, nadpisywane przez werdykt KM1; rocznica „Król przemawia” z odłamka 1.
2. **Muzyka**: motyw Kołysanki znika z muzyki grodu do pierwszego wyszkolonego śpiewaka i wraca w Akcie II jako
   akord Słupów (ta sama melodia: gracz rozpozna, czym była kołysanka króla).
3. **List do wnuczki** leży w rękach Świętosławy w „Woli Króla” (zmienia jej start i kwestie).
4. **Ostatnia rada** wraca jako myśl Namiestnika w zwrocie Aktu IV i przed Bramą Serca w KM5.
5. **Zachowanie załogi**: po zawale nikt nie puka w skałę przed kopaniem, dopóki Namiestnik sam tego nie zrobi
   (przy pierwszym kopaniu w Akcie I, gest w animacji, bez kosztu); od tej chwili rytuał wraca.

## 8. Wpływ na finał
- Zwrot Aktu IV („głosem zawału Bramy Popiołu był Gostomir”) uderza w gracza, bo przez godzinę był tym głosem:
  ta sama Kołysanka, którą trzymał w zawale, zamurowała Popielnych w −312.
- Odłamki 2–6 składają spowiedź (W3). Odłamek 6 w Akcie IV: „Znam tę pieśń do końca. Zawsze ją znałem”. To zdanie
  gracz słyszał z własnych ust w zawale i teraz rozumie, skąd.

## 9. Różnice wobec biblii (do decyzji lead-narrative-designera)
| Biblia (02-campaign §2) | Propozycja | Powód |
|---|---|---|
| król przewodnikiem obok gracza | **król jest personą gracza** | decyzja właściciela 2026-11-28 |
| sala 14×6, 4 stemple w 60 s | **sala 14×3**, Kołysanka +30 s do odliczania | decyzja producenta 2026-11-27 (prawdziwa reguła stempla do 3 kafli) |
| król śpiewa Kołysankę 8 s (skrypt) | **gracz trzyma Kołysankę** do końca Oddechu | decyzja 2026-11-28: śmierć z ręki gracza |
| sukces/porażka stempli decyduje, co się zawala | stemple da się wygrać; zawał wywołuje podcięty stempel nr 4 | gracz uczy się, że podpory działają; zawał to zbrodnia, nie błąd gracza (silniejszy hak KM1) |
| Krążek pęka, gdy król przygnieciony | Krążek pęka w chwili urwania Pieśni (rezonans) | spina moc gracza z odłamkami |
| Namiestnik bez tożsamości | **Uczeń Lampy** (1 z 3 kandydatów) | następca poznany w samouczku |
| 12 beatów | 12 beatów zachowane, 14 kroków danych, 60–66 min | pogrzeb jako pierwszy rozkaz następcy |
| brak wątku wnuczki w samouczku | list do Świętosławy (wybór w imieniu króla) | relacja z wnuczką bez jej obecności (KM1 wprowadza ją osobiście) |

**Do poprawienia w biblii po akceptacji**: 02-campaign §2 (cała sekcja), 03-companions §3.3 (list w „Woli Króla”),
04-quests KM1 (odłamek 1 = chwila urwania Pieśni; skąd szara dłoń: podcięty stempel dopchnięty w chwili zawału),
README (słowniczek: Uczeń Lampy, Lampa Pierwszego Progu, Oddech).

## 10. Prośby do innych ról
- **gameplay-programmer**: zdarzenia `songStarted/songEnded (heldSec)`, `dwarfEscaped`, `dialogueEnded`,
  `objectExamined`, `resourceDiscovered`, `raidStarted/raidRepelled`, `buildingCompleted`, `recipeCrafted`,
  `researchDone`; haki `tut_*` z listy w `questsTutorial.ts` (persona, Oddech, podcięcie stempla, zamknięcie niszy,
  trzymanie Kołysanki przez `extendTimers`, pęknięcie Krążka, przejście persony).
- **systems-designer**: pasek Oddechu (zapas, odnowa), długość Kołysanki w s04/s09/s11, próg „wszyscy wyszli”;
  Autorytet −20 na start.
- **level-systems-designer**: obszary samouczka (`areas` w danych), nisza chóru wyższa niż 3 kafle, rekwizyty
  `cut_prop`, `rotten_prop`, `choir_rosette`.
- **composer**: motyw Kołysanki Gostomira (nucony / dzwon Młota / pełny i urwany / akord Słupów w Akcie II).
- **ui-ux-designer**: przycisk Pieśni z trzymaniem i paskiem Oddechu; stan szary po śmierci króla.
