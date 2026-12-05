/**
 * Tutorial texts (PL source; EN when final). Owner: writer W1 "Głos Króla" (lines), quest-designer (structure).
 * Status `review` = W1 rewrite handed to the quest-designer; `draft` = quest-designer's pass kept as is (objectives, hints, Chronicle). Voice sheet: docs/team/writers-team/BRIEFS.md §2.
 * Speakers: `gostomir` = the king's spoken lines (the player's persona), `player` = order acknowledgements.
 */
import type { TextEntry, TextTable } from './questsSchema';

const d = (kind: TextEntry['kind'], pl: string, speaker?: string, dir?: string): TextEntry =>
  ({ kind, pl, speaker, dir, status: 'draft' });
/** W1 rewrite handed to the quest-designer (status `review`). */
const R = (kind: TextEntry['kind'], pl: string, speaker?: string, dir?: string): TextEntry =>
  ({ kind, pl, speaker, dir, status: 'review' });
const KR = (pl: string, dir?: string) => R('line', pl, 'gostomir', dir);

export const TEXT_TUTORIAL: TextTable = {
  'tut.title': d('title', 'Ostatni Pamiętający'),

  // 1. Uczeń Lampy (character choice spoken as the king). From here on the king calls the lamp-bearer "Lampo".
  'tut.s01.obj': d('objective', 'Wybierz, kto poniesie twoją lampę'),
  'tut.s01.l1': KR('Trzysta lat. A łąka pachnie tak samo. Zdradliwa ta łąka.', 'król schodzi z wozu sam, odpycha pomocną rękę; patrzy na górę, nie na łąkę'),
  'tut.s01.l2': R('line', 'Wasza Wysokość, połowa wozu jest wasza. Druga połowa należy do Wagi. Liczę ją dwa razy.', 'ludmir', 'sucho, bez złośliwości; sygnet Wagi błyska; tabliczka woskowa w ręku'),
  'tut.s01.l3': KR('Licz, Ludmirze. Ja będę pamiętał. Zobaczymy, kto pierwszy się pomyli.', 'życzliwie; to ich stara gra'),
  'tut.s01.l4': KR('Król nie nosi własnej lampy. Taki zwyczaj, nie lenistwo. No, trochę lenistwo.', 'patrzy po trzech kandydatach; kamera na każdym 1 s'),
  'tut.c.lampbearer.prompt': KR('Kto poniesie lampę? Uprzedzam: kto ją niesie, ten słucha mojego gadania.'),
  'tut.c.lampbearer.bogna': d('choice', 'Bogna Hajerówna. Ręce jak imadło, język jak kilof.'),
  'tut.c.lampbearer.bogna_r': R('line', 'Ojciec mówił, że lampy się nie nosi, tylko pilnuje. To upilnuję.', 'bogna', 'bierze lampę jak narzędzie, sprawdza knot; ani śladu wzruszenia'),
  'tut.c.lampbearer.radosz': d('choice', 'Radosz z Ósmej. Zastawny, a stoi prosto.'),
  'tut.c.lampbearer.radosz_r': R('line', 'Mój dług świeci dłużej niż ta lampa. Ale dobrze, poniosę. Za darmo, dla odmiany.', 'radosz', 'gorzko-wesoło; Dzierżko za jego plecami kiwa głową'),
  'tut.c.lampbearer.wszebor': d('choice', 'Wszebor z Chóru. Słyszy skałę, zanim w nią zapuka.'),
  'tut.c.lampbearer.wszebor_r': R('line', 'Brat Cichosław mówi, że za dużo słucham. Ale lampy nie trzeba słuchać, prawda?', 'wszebor', 'cicho, poważnie; naprawdę pyta'),

  // 2. Przyjazd
  'tut.s02.obj': d('objective', 'Postaw Ognisko obozowe i skład na łące'),
  'tut.s02.h1': d('hint', 'Twoje rozkazy wydaje król. Wskaż miejsce budowy, a krasnoludy przyniosą materiał same.'),
  'tut.s02.l1': KR('Za mną, Lampo. Gród zaczyna się od ognia, nie od murów.', 'pierwszy raz „Lampo”: od teraz król tak woła Ucznia'),
  'tut.s02.l2': R('line', 'A potem od piwa. Murami nikt się jeszcze nie upił.', 'warzyk', 'z wozu, nie odwracając się; turla beczkę'),
  'tut.s02.l3': KR('Szczęść Głębi!', 'rytuał: król kładzie dłoń na ziemi przy pierwszym ogniu; mówi to do góry, nie do ludzi'),
  'tut.s02.l4': R('bark', 'Szczęść Głębi!', 'crowd', 'chórem, nierówno; jeden głos spóźniony o pół sekundy, ktoś parska'),

  // 3. Pierwsze kopanie
  'tut.s03.obj': d('objective', 'Wysłuchaj zbocza i wykop 10 kafli w wyrobisku'),
  'tut.s03.h1': d('hint', 'Pieśń Nasłuchu pokazuje, co kryje skała. Śpiewa król, więc musi stać blisko.'),
  'tut.s03.h2': d('hint', 'Zaznacz kafle do kopania. Urobek trafia do składu.'),
  'tut.s03.l1': KR('Zanim uderzysz w skałę, zapukaj. Trzy razy. Skała pamięta, kto był grzeczny.', 'król puka knykciami; rytuał, który przechodzi w Pieśń Nasłuchu'),
  'tut.s03.l2': R('line', 'Najjaśniejszy, my naprawdę pukamy? Czy to dla dzieci?', 'successor', 'szeptem, żeby załoga nie słyszała'),
  'tut.s03.l2b': KR('Dzieciom śpiewa się kołysanki. Pukają dorośli, którzy chcą zostać starzy.'),
  'tut.s03.l3': KR('Glina, kamień, glina. Uczciwa skała. A wzdłuż warstwy, bo stara baba nie lubi, jak ją czesać pod włos.', 'po Nasłuchu, zadowolony jak z dobrego piwa'),
  'tut.s03.l4': KR('Pierwszy kamień do składu, drugi pod ognisko. Tak robił mój dziad, a dożył czterystu.'),

  // 4. Światło (first Lullaby: hummed, never finished)
  'tut.s04.obj': d('objective', 'Uspokój załogę Kołysanką i postaw 4 pochodnie'),
  'tut.s04.h1': d('hint', 'Przytrzymaj przycisk Pieśni, żeby śpiewać. Śpiew zużywa Oddech króla.'),
  'tut.s04.l1': R('bark', 'Nie widzę własnych rąk!', 'crowd', 'krasnolud zatrzymuje się w mroku; ikona grozy'),
  'tut.s04.l2': KR('W ciemności krasnolud pracuje jak człowiek. Powoli i narzekając.'),
  'tut.s04.l3': KR('Cicho. Posłuchajcie starego.', 'pierwsza Kołysanka: nucona, bez słów, tylko pierwsza fraza zwrotki I (kolysanka.md)'),
  'tut.s04.l4': R('line', 'Co to było, Najjaśniejszy? Ręce przestały mi się trząść.', 'successor', 'patrzy na swoje dłonie'),
  'tut.s04.l5': KR('Kołysanka. Matka śpiewała ją mnie, ja śpiewam skale. Skała starsza, ale też nie lubi się bać.'),

  // 5. Kwatery, jedzenie, piwo
  'tut.s05.obj': d('objective', 'Zbuduj Legowiska, kuchnię i browar'),
  'tut.s05.h1': d('hint', 'Głodny i niewyspany krasnolud pracuje wolniej. Potrzeby widać po najechaniu na krasnoluda.'),
  'tut.s05.l1': KR('Bez piwa nikt tu nie zejdzie głębiej niż do piwnicy.'),
  'tut.s05.l2': R('line', 'Wasza Wysokość pamięta, że ziarno jest na kredyt?', 'ludmir', '„Wasza Wysokość” przez zęby, uprzejmie'),
  'tut.s05.l3': R('line', 'Wszystko jest na kredyt, Ludmirze. Nawet król. Zwłaszcza król.', 'warzyk', 'zanim król zdąży odpowiedzieć; król się śmieje (ta kwestia wraca w s12)'),
  'tut.s05.l4': KR('Teraz to obóz. Za rok będzie gród. Za dziesięć Nadrzecze zacznie się z nami kłócić o cło.', 'z dumą, jakby kłótnia o cło była nagrodą'),
  'tut.c.beer.prompt': R('line', 'Pierwsza beczka, Najjaśniejszy. Pić czy chować na lepsze czasy?', 'warzyk', '„Najjaśniejszy” z drwiną; w cztery oczy mówi mu po imieniu'),
  'tut.c.beer.first': d('choice', 'Pić. Dziś wróciliśmy do domu.'),
  'tut.c.beer.first_r': KR('Pierwszy kufel dla tego, kto ostatni zszedł z wozu. Czyli dla mnie. Tradycja, od dziś.'),
  'tut.c.beer.save': d('choice', 'Chować. Wypijemy na Pierwszym Progu.'),
  'tut.c.beer.save_r': KR('Zakorkuj, Warzyku. Na Pierwszym Progu wypijemy za tych, co nie wrócili.', 'Warzyk przestaje się uśmiechać; nikt nie pyta, kogo król ma na myśli'),

  // 6. Miedź
  'tut.s06.obj': d('objective', 'Znajdź żyłę miedzi i wydobądź 10 rudy'),
  'tut.s06.h1': d('hint', 'Złoża mają swój kształt. Miedź rośnie w skale jak zielone gałązki.'),
  'tut.s06.l1': KR('Widzisz te zielone gałązki? Miedź rośnie w skale jak paproć. Tylko wolniej płaci.'),
  'tut.s06.l2': R('line', 'Zauważy[[łem|łam]] je pierwsz[[y|a]], Najjaśniejszy. Zanim pokazaliście.', 'successor', 'trochę za głośno; duma i strach, że to bezczelność'),
  'tut.s06.l3': KR('Wiem. Patrzyłem, czy zauważysz, a nie na miedź.'),

  // 7. Piec i huta
  'tut.s07.obj': d('objective', 'Postaw piec i hutę, wytop pierwszą sztabę miedzi'),
  'tut.s07.h1': d('hint', 'Ruda idzie do huty, węgiel drzewny z pieca. Łańcuch produkcji pracuje sam, jeśli ma zapasy.'),
  'tut.s07.l1': KR('Ruda to obietnica, a sztaba to dotrzymana obietnica. Rzadki towar w naszym królestwie.'),
  'tut.s07.l2': KR('Pierwsza sztaba w Kuźnicy od trzystu lat. Uderzę raz. Na szczęście, nie na pokaz.', 'rytuał: Młot Pamięci dzwoni pierwszą frazą Kołysanki; motyw muzyczny'),
  'tut.s07.l3': R('line', 'Młot śpiewa tak samo jak wy, Najjaśniejszy. Tylko nie fałszuje.', 'successor', 'wymsknęło się; załoga zamiera, król parska pierwszy'),

  // 8. Pierwsze badanie
  'tut.s08.obj': d('objective', 'Postaw Salę Wiedzy i zbadaj kowalstwo'),
  'tut.s08.h1': d('hint', 'Zakryte węzły drzewka odsłaniają się, gdy znajdziesz kluczowy surowiec.'),
  'tut.s08.l1': KR('Nie wszystko pamiętam. Reszta jest w skale, trzeba ją przeczytać.'),
  'tut.s08.l2': KR('Trzysta lat temu znałem każdy korytarz. Dziś pamiętam zapach, trzy nazwy i gdzie dziad chował gorzałkę.'),

  // 9. Noc i wilki, ognisko, list
  'tut.s09.obj': d('objective', 'Postaw drzwi, odeprzyj watahę i utrzymaj załogę przy linii'),
  'tut.s09.h1': d('hint', 'Nocą przychodzą drapieżniki. Drzwi i warta trzymają je z dala od kwater.'),
  'tut.s09.h2': d('hint', 'Kołysanka uspokaja grozę w promieniu króla. Śpiewaj, gdy załoga zaczyna uciekać.'),
  'tut.s09.l1': KR('Słońce schodzi. Na łące jesteśmy gośćmi, a goście zamykają drzwi.'),
  'tut.s09.l2': R('line', 'Wataha. Dwanaście par oczu przy borze.', 'dzierzko', 'mówi mało; tarcza z wypalonym „8” już w ręku'),
  'tut.s09.l3': KR('Wilki nie są złe. Są głodne. To gorzej.'),
  'tut.s09.l4': R('bark', 'Jeden leży! Trzymać linię, nie gonić!', 'dzierzko'),
  'tut.s09.l5': KR('Siadajcie. Pod tą górą śpiewał kiedyś chór chłopięcy. Ja stałem trzeci od lewej, za niski, żeby mnie widzieli, ale wszyscy mnie słyszeli. Śpiewałem najwyżej. Potem głos mi się złamał. Jak wszystkim.', 'opowieść przy ognisku (jedyna długa kwestia przed zawałem); król nuci zwrotkę I i urywa przed IV; Warzyk patrzy w ogień'),
  'tut.s09.l6': R('line', 'Czemu nigdy nie kończycie tej melodii, Najjaśniejszy?', 'successor'),
  'tut.s09.l7': KR('Bo ostatnią zwrotkę śpiewa się tylko raz. Dość. Przynieś pergamin, piszemy do wnuczki.', 'pierwsze zdanie lekko, drugie za szybko'),
  'tut.c.letter.prompt': KR('„Moja droga Świętosławo…” Pisz, Lampo. I nie poprawiaj mi ortografii.'),
  'tut.c.letter.truth': d('choice', '„Nie jesteś gotowa na koronę. Ja też nie byłem. Ucz się na moich błędach, nie na swoich.”'),
  'tut.c.letter.truth_r': KR('Będzie zła. Dobrze. Zła uczy się szybciej niż zadowolona.'),
  'tut.c.letter.tender': d('choice', '„Jestem z ciebie dumny. Góra jest piękna. Napiszę więcej, gdy zejdziemy niżej.”'),
  'tut.c.letter.tender_r': KR('Nie napisałem jej o długu ani o następstwie. Stary tchórz, co?'),
  'tut.c.letter.come': d('choice', '„Przyjedź. Nie po koronę, tylko żeby zobaczyć, czego się od nas chce.”'),
  'tut.c.letter.come_r': KR('Jak nie przyjedzie sama, przywiezie ją Waga. Wolę, żeby sama.'),

  // 10. Zejście szybem
  'tut.s10.obj': d('objective', 'Zejdź szybem do Sali Pierwszego Progu'),
  'tut.s10.h1': d('hint', 'Drabiny łączą poziomy. Pieśń Ostrzeżenia pokazuje pęknięcia stropu na czerwono.'),
  'tut.s10.l1': KR('Tu był Pierwszy Próg. Stąd śpiewaliśmy… stąd zaczynał się dom.', 'pauza w pół zdania; zmiana tonu muzyki'),
  'tut.s10.l2': KR('Słyszysz? Strop płacze. Jeszcze nie krzyczy. Zaśpiewam, zobaczysz gdzie.', 'pierwsza Pieśń Ostrzeżenia: czerwona siatka na osypie w szybie'),
  'tut.s10.l3': KR('Nisza chóru. Nic się nie zmieniła. Ja trochę.', 'staje w progu sali; nie wchodzi od razu'),
  'tut.s10.l4': R('line', 'Stemple zbutwiałe. Wszystkie sześć. Moi pod to nie wejdą, dopóki nie postawię nowych.', 'dzierzko', 'stuka kostką w stempel nr 4; brzmi jak inne (cięcie jest od strony ściany)'),

  // 11. Stemple (s11_props). The king walks into the choir niche to sing from the resonator: in both branches
  // (props held / props failed) he is in the niche when prop 4 snaps.
  'tut.s11.obj': d('objective', 'Postaw 4 stemple, zanim strop runie'),
  'tut.s11.h1': d('hint', 'Czerwona siatka to strop, który spadnie. Stempel podpiera strop do 3 kafli wysokości.'),
  'tut.s11.h2': d('hint', 'Kołysanka króla wydłuża odliczanie. Trzymaj ją, gdy stemple są w drodze.'),
  'tut.s11.l1': KR('Słyszysz? Strop płacze. Stemple, zanim zacznie krzyczeć!', 'trzeci kafel ściany wschodniej odpada; król podnosi głowę pierwszy, zanim ktokolwiek usłyszy trzask; ostro, ale bez paniki'),
  'tut.s11.l2': KR('Ukołyszę go z niszy. Chór nie stał tam dla urody.', 'w biegu do zachodniej niszy chóru, Młot w ręku; od tej chwili król stoi przy rozecie (rezonator) — w obu wariantach kroku'),
  'tut.s11.l3': KR('Trzyma. Ani jednego krzyku. Tylko moje kolana trzeszczą.', 'oddech ulgi; załoga się śmieje, ktoś klepie stempel; muzyka schodzi do jednego tonu'),
  'tut.s11.l4': KR('Dajcie mi chwilę z tą rozetą. Mamy stare porachunki.', 'król zostaje w niszy, kładzie dłoń płasko na rozecie; rozeta odpowiada mu cicho tonem Kołysanki; Uczeń zostaje z lampą przy wyjściu; kamera robi krok w tył — gracz ma widzieć, jak daleko jest nisza od szybu'),

  // 11b. Kołysanka (s11_lullaby): the collapse. The player holds the Song; the king's lines fall between verses
  // (lyrics and staging: docs/narrative/texts/samouczek/kolysanka.md, scene: zawal.md).
  'tut.s11b.obj': d('objective', 'Trzymaj Kołysankę, aż załoga dotrze do szybu'),
  'tut.s11b.h1': d('hint', 'Trzymaj przycisk Pieśni. Każda sekunda śpiewu to kolejny krasnolud przy drabinie.'),
  'tut.s11b.l1': R('bark', 'Czwarty pękł! Nie utrzymamy!', 'dzierzko', 'suchy trzask drewna, który nie brzmi jak butwina; osyp zamyka wejście do niszy z królem w środku; czerwona siatka rusza na wschód, ku załodze'),
  'tut.s11b.l2': KR('Nie kopcie do mnie. Kopcie stąd.', 'spokojnie, prawie rozbawiony; król już wie; kamera nie odjeżdża od niego; nikt mu nie odpowiada'),
  'tut.s11b.l3': KR('Trzysta lat ćwiczyłem ostatnią zwrotkę. Niech nikt mi nie przerywa.', 'unosi Młot; zaraz po tej kwestii gracz przejmuje Pieśń; pierwsze pierścienie w stropie wchodzą z pierwszym słowem zwrotki I'),
  'tut.s11b.l4': R('bark', 'Połowa przy drabinie! Nie oglądać się, dalej!', 'dzierzko', 'z dołu szybu; Dzierżko wpycha ludzi na drabinę, sam wchodzi ostatni'),
  'tut.s11b.l5': R('narration', 'Pieśń urywa się w pół wersu. Strop spada.', undefined, 'cisza po huku trwa 2 s; potem tylko pył i lampa Ucznia przy osypie'),

  // 11c. "Idź." (s11_go, parallel with the Lullaby): the only order the player may give.
  'tut.s11c.obj': d('objective', 'Odeślij Ucznia Lampy'),
  'tut.s11c.l1': R('line', 'Najjaśniejszy! Dwa kafle, tylko dwa! Przekopię się!', 'successor', 'wraca pod prąd uciekających; stawia lampę na ziemi i kopie gołymi rękami w osypie'),
  'tut.s11c.l2': KR('Zostaw kamień, Lampo. Ja mam zajęte ręce, ty nie.', 'między wersami, ciszej; „Lampo” to przezwisko, którym król woła Ucznia od pierwszej sceny'),
  'tut.c.go.prompt': KR('Ostatni rozkaz. Słuchaj, bo nie powtórzę.', 'cień uśmiechu; żart jest dosłowny i obaj to wiedzą'),
  'tut.c.go.go': d('choice', '„Idź.”'),
  'tut.c.go.go_r': KR('I nie oglądaj się. Skała tego nie lubi. Ja też nie.', 'Uczeń podnosi lampę i idzie tyłem dwa kroki, potem się odwraca; król wraca do śpiewu w pół słowa'),

  // 12. Ostatnie słowa (s12_last_words)
  'tut.s12.obj': d('objective', 'Odkop niszę chóru'),
  'tut.s12.h1': d('hint', 'Rumosz kopie się szybko i gołymi rękami. Ratunek ma najwyższy priorytet.'),
  'tut.s12.l1': R('line', 'Kopać! Ósma, do niszy! Rękami, jak trzeba!', 'dzierzko', 'pierwszy wraca z szybu; zrzuca tarczę z „8” i kopie'),
  'tut.s12.l2': KR('Wnuczka zechce korony, Waga głębi, Strażnicy ciszy. A ty… ty słuchaj skały.', 'przygnieciony do pasa, Młot w dłoni, obuch pęknięty; mówi z przerwami, patrzy tylko na Ucznia'),
  'tut.s12.l3': KR('Przed górą i przed wami: oto {steward} Kuźnicy. Do czasu, aż góra wybierze króla.', 'głośniej, do świadków: Dzierżko, Ludmir, brat Cichosław; ostatni raz głosem króla, nie starca'),
  'tut.s12.l4': R('line', 'Wasza Wysokość… tu nie ma pisarza. Ani pieczęci.', 'ludmir', 'cicho, odruchowo; tytuł bez zgrzytu pierwszy raz; sam się dziwi, że to powiedział; pierwszy raz bez rachunku w głosie'),
  'tut.s12.l5': KR('To zapisz na kredyt, Ludmirze. Jak wszystko.', 'z uśmiechem; ktoś parska przez łzy; Ludmir zdejmuje okulary'),
  'tut.s12.l6': KR('Tym razem ja zostałem po złej stronie…', 'do nikogo; patrzy na zasypaną rozetę, nie na ludzi; gracz zrozumie w Akcie IV'),
  'tut.c.counsel.prompt': KR('Hej. Lampo. Jeszcze jedno, zanim zapomnę…', 'wraca do Ucznia z wysiłkiem; ręka szuka jego ręki'),
  'tut.c.counsel.stone': d('choice', '„Pytaj skały, zanim zapytasz ludzi. Ona pamięta więcej niż ja.”'),
  'tut.c.counsel.people': d('choice', '„Nikogo nie zostawiaj w przodku. Ani człowieka, ani długu.”'),
  'tut.c.counsel.depth': d('choice', '„Nie wierz nikomu, kto obiecuje ci głębię. Mnie też nie wierz.”'),

  // 13. Pogrzeb i następca (s13_funeral): the player's voice is now the successor's.
  'tut.s13.obj': d('objective', 'Wykuj grób króla w niszy chóru'),
  'tut.s13.h1': d('hint', 'Teraz rozkazy wydajesz ty. Krasnoludy słuchają {steward.gen}.'),
  'tut.s13.h2': d('hint', 'Kołysanka milknie: nikt w grodzie nie umie jej jeszcze śpiewać.'),
  'tut.s13.l1': R('bark', 'Tak jest… {steward.voc}? Znaczy… tak jest.', 'crowd', 'pierwsza odpowiedź na rozkaz w nowym głosie; krasnolud zerka na innych, czy dobrze powiedział; nikt się nie śmieje, choć jest śmiesznie'),
  'tut.s13.l2': R('line', 'Niesiemy go my. Ósma. Nikt inny.', 'dzierzko', 'zastawni dźwigają ciało na tarczach; nikt nie protestuje'),
  'tut.s13.l3': R('line', 'Chór słyszał jego wolę i nie zapomni. Mara bierze, skała trzyma.', 'cichoslaw', 'podniośle, formuła pogrzebowa; pierwsze zdanie jest polityczne i Ludmir to słyszy'),
  'tut.s13.l4': R('line', 'Kwaśne, mówi. Stary cap. Pierwszy kamień od Lampy, drugi ode mnie.', 'warzyk', 'łamie mu się głos na „ode mnie”'),
  'tut.s13.l5': R('narration', 'Młot Pamięci jest cięższy, niż wyglądał w jego ręku. W obuchu został jeden odłamek Krążka. Pięć zabrała skała.', undefined, 'gracz pierwszy raz trzyma Młot; ikona odłamka w ekwipunku'),

  // 14. Ścięty stempel (optional, opens KM1)
  'tut.s14.obj': d('objective', 'Obejrzyj pień stempla nr 4'),
  'tut.s14.l1': R('line', 'To nie butwina. Ktoś tu był z piłą.', 'dzierzko', 'kuca przy pniu, wodzi kciukiem po cięciu; mówi do siebie, nie do gracza'),
  'tut.ev.cut_prop': d('examine', 'Równe cięcie piły przez trzy czwarte pnia. W nacięciu grudka popiołu, choć w sali nic nie płonęło.'),
  'tut.chr.cut_prop': d('chronicle', 'Stempel nie złamał się. Ktoś go przeciął.'),

  // Ending (chronicle wording: writer W3 sets the Chronicle tone; these are W1 placeholders in that tone)
  'tut.e.title': d('title', 'Lampa przechodzi z rąk do rąk'),
  'tut.e.summary': R('journal', 'Król Gostomir zginął w zawale Sali Pierwszego Progu. Trzymał Kołysankę, aż załoga dotarła do szybu. Przed śmiercią ogłosił następcę: {successor}, {steward} Kuźnicy.'),
  'tut.e.price': R('journal', 'Gród stracił jedynego, który pamiętał górę, i jedyny głos, który umiał ją uśpić. Władzę {successor} opiera tylko na słowie zmarłego.'),
  'tut.e.dzierzko': R('line', 'Król został, a zastawni wyszli. Pierwszy raz widzę to w tej kolejności.', 'dzierzko', 'przy grobie, do następcy, cicho; pierwsze zdanie jest hołdem, drugie oskarżeniem wszystkich królów przed nim'),
  'tut.epitaph.base': d('epitaph', 'Gostomir, Ostatni Pamiętający. Znał pieśń do końca.'),
  'tut.chr.death': d('chronicle', 'Król Gostomir zginął w Sali Pierwszego Progu. Śpiewał, dopóki starczyło mu tchu.'),
  'tut.chr.all_escaped': d('chronicle', 'Z sali wyszli wszyscy poza królem. Ósma Szychta mówi: „Nikt nie został w przodku”.'),
  'tut.chr.some_died': d('chronicle', 'Nie wszyscy zdążyli do szybu. Ich imiona wyryto obok imienia króla.'),
  // Lullaby verses and lines between them (W1, zawal.md §4; accepted by the lead 2026-12-05)
  'tut.song.lullaby.v1': KR('Cicho, cicho, skała śpi, / pod pierzyną z wapnia. / Kto ma oczy, niech je zmruży, / kto ma ogień, zgaśnie.', 'śpiew; napis zwrotki I'),
  'tut.song.lullaby.v2': KR('Lulaj, lulaj, stary stropie, / nie tobie dziś pękać. / Młot na haku, lampa w niszy, / matka będzie czekać.', 'śpiew; napis zwrotki II'),
  'tut.song.lullaby.v3': KR('Śpij i ty, co leżysz w dole, / za dziewiątą głębią. / Nikt nie woła, nikt nie stuka, / my śpiewamy z tobą.', 'śpiew; o oktawę niżej'),
  'tut.song.lullaby.v4': KR('A kto śpiewa, ten zostaje, / skała go utuli, / niech mu…', 'śpiew; urywa się zawsze na „niech mu…”, wcześniej, jeśli gracz puści; wers 1 do decyzji lead-narrative'),
  'tut.s11b.l3b': KR('Fałszuję. Matka zdzieliłaby mnie warząchwią.', 'w pauzie po zwrotce I; mówione, z uśmiechem'),
  'tut.s11b.l4b': KR('Połowa. Dla Wagi to byłby dobry wynik.', 'po krzyku Dzierżka; gorzko; Ludmir słyszy to w szybie'),
  'tut.s11b.l4c': KR('Jeszcze jeden. Zawsze jest jeszcze jeden.', 'ciszej, nie do nikogo; podtekst: −312, wtedy nie czekał'),
  'tut.c.counsel.last': KR('I powiedz Warzykowi… że piwo było kwaśne. Zawsze było.', 'ostatnie słowa; uśmiech zostaje na twarzy'),
  'tut.s12.l7': R('narration', 'Gostomir, Ostatni Pamiętający, nie dodał już nic.', undefined, '3 s ciszy, potem pierwszy oddech Ucznia'),
};
