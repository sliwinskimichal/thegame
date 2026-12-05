/**
 * Tutorial texts (PL source; EN when final). Owner: writer W1 "Głos Króla" (lines), quest-designer (structure).
 * Status `draft` = quest-designer's first pass, to be rewritten by W1. Voice sheet: docs/team/writers-team/BRIEFS.md §2.
 * Speakers: `gostomir` = the king's spoken lines (the player's persona), `player` = order acknowledgements.
 */
import type { TextEntry, TextTable } from './questsSchema';

const d = (kind: TextEntry['kind'], pl: string, speaker?: string, dir?: string): TextEntry =>
  ({ kind, pl, speaker, dir, status: 'draft' });
const K = (pl: string, dir?: string) => d('line', pl, 'gostomir', dir);

export const TEXT_TUTORIAL: TextTable = {
  'tut.title': d('title', 'Ostatni Pamiętający'),

  // 1. Uczeń Lampy (character choice spoken as the king)
  'tut.s01.obj': d('objective', 'Wybierz, kto poniesie twoją lampę'),
  'tut.s01.l1': K('Trzysta dwanaście lat. A łąka pachnie tak samo. Zdradliwa ta łąka.', 'król schodzi z wozu sam, odpycha pomocną rękę'),
  'tut.s01.l2': d('line', 'Najjaśniejszy, wóz rozładowany do połowy, a druga połowa należy do Wagi. Liczę ją dwa razy.', 'ludmir', 'sucho, bez złośliwości; sygnet Wagi błyska'),
  'tut.s01.l3': K('Licz, Ludmirze. Ja będę pamiętał. Zobaczymy, co się szybciej skończy.'),
  'tut.s01.l4': K('Król nie nosi własnej lampy. Taki zwyczaj, nie lenistwo. Kto z was ma najpewniejszą rękę?', 'patrzy po trzech kandydatach; kamera na każdym 1 s'),
  'tut.c.lampbearer.prompt': K('Lampa Pierwszego Progu. Kto ją poniesie?'),
  'tut.c.lampbearer.bogna': d('choice', 'Bogna Hajerówna. Córka górnika, ręce jak imadło.'),
  'tut.c.lampbearer.bogna_r': d('line', 'Ojciec mówił, że lampy się nie niesie, tylko pilnuje. Upilnuję, Najjaśniejszy.', 'bogna'),
  'tut.c.lampbearer.radosz': d('choice', 'Radosz z Ósmej. Zastawny, ale stoi prosto.'),
  'tut.c.lampbearer.radosz_r': d('line', 'Ja? Mój dług jest dłuższy niż ta lampa świeci… Dobrze. Poniosę.', 'radosz'),
  'tut.c.lampbearer.wszebor': d('choice', 'Wszebor, nowicjusz Chóru. Słyszy skałę, zanim zapuka.'),
  'tut.c.lampbearer.wszebor_r': d('line', 'Brat Cichosław mówi, że za dużo słucham. Ale lampy nie upuszczę.', 'wszebor'),

  // 2. Przyjazd
  'tut.s02.obj': d('objective', 'Postaw Ognisko obozowe i skład na łące'),
  'tut.s02.h1': d('hint', 'Twoje rozkazy wydaje król. Wskaż miejsce budowy, a krasnoludy przyniosą materiał same.'),
  'tut.s02.l1': K('Najpierw ogień. Gród zaczyna się od ognia, nie od murów.'),
  'tut.s02.l2': d('line', 'A potem piwo.', 'warzyk', 'z wozu, nie odwracając się'),
  'tut.s02.l3': K('Szczęść Głębi!', 'rytuał: król dotyka ziemi przy ognisku; załoga odpowiada chórem'),
  'tut.s02.l4': d('bark', 'Szczęść Głębi!', 'crowd'),

  // 3. Pierwsze kopanie
  'tut.s03.obj': d('objective', 'Wysłuchaj zbocza i wykop 10 kafli w wyrobisku'),
  'tut.s03.h1': d('hint', 'Pieśń Nasłuchu pokazuje, co kryje skała. Śpiewa król, więc musi stać blisko.'),
  'tut.s03.h2': d('hint', 'Zaznacz kafle do kopania. Urobek trafia do składu.'),
  'tut.s03.l1': K('Zanim uderzysz w skałę, zapukaj. Trzy razy. Grzeczność nic nie kosztuje, a skała pamięta.', 'król puka knykciami; to wejście do Pieśni Nasłuchu'),
  'tut.s03.l2': d('line', 'Najjaśniejszy, my naprawdę pukamy, czy to dla dzieci?', 'successor'),
  'tut.s03.l2b': K('Dla dzieci jest kołysanka. Pukanie jest dla dorosłych, którzy chcą zostać starzy.'),
  'tut.s03.l3': K('Glina, kamień, glina. Uczciwa skała. Kop wzdłuż warstwy: skała, jak każda stara baba, nie lubi, jak ktoś idzie pod włos.'),
  'tut.s03.l4': K('Dobrze. Pierwszy kamień do składu, drugi na ognisko. Tak robił mój dziad.'),

  // 4. Światło
  'tut.s04.obj': d('objective', 'Uspokój załogę Kołysanką i postaw 4 pochodnie'),
  'tut.s04.h1': d('hint', 'Przytrzymaj przycisk Pieśni, żeby śpiewać. Śpiew zużywa Oddech króla.'),
  'tut.s04.l1': d('bark', 'Nie widzę własnych rąk!', 'crowd', 'krasnolud zatrzymuje się w mroku; ikona grozy'),
  'tut.s04.l2': K('W ciemności krasnolud pracuje jak człowiek. Powoli i narzekając.'),
  'tut.s04.l3': K('Cicho. Posłuchajcie starego.', 'pierwsza Kołysanka: nucona, nie śpiewana pełnym głosem'),
  'tut.s04.l4': d('line', 'Co to było, Najjaśniejszy? Ręce przestały mi się trząść.', 'successor'),
  'tut.s04.l5': K('Kołysanka. Śpiewała mi ją matka, a ja ją śpiewam skale. Skała jest starsza, ale też nie lubi się bać.'),

  // 5. Kwatery, jedzenie, piwo
  'tut.s05.obj': d('objective', 'Zbuduj Legowiska, kuchnię i browar'),
  'tut.s05.h1': d('hint', 'Głodny i niewyspany krasnolud pracuje wolniej. Potrzeby widać po najechaniu na krasnoluda.'),
  'tut.s05.l1': K('Bez piwa nikt tu nie zejdzie głębiej niż do piwnicy.'),
  'tut.s05.l2': d('line', 'Wasza Wysokość wie, że ziarno jest na kredyt?', 'ludmir'),
  'tut.s05.l3': d('line', 'Wszystko jest na kredyt, Ludmirze. Nawet król. Zwłaszcza król.', 'warzyk'),
  'tut.s05.l4': K('Teraz wygląda to na obóz. Za rok będzie wyglądało na gród. Za dziesięć będzie się z nami kłócić Nadrzecze.'),
  'tut.c.beer.prompt': d('line', 'Pierwsza beczka gotowa, Najjaśniejszy. Pić czy chować?', 'warzyk'),
  'tut.c.beer.first': d('choice', 'Pić. Dziś wróciliśmy do domu.'),
  'tut.c.beer.first_r': K('Pierwszy kufel dla tego, kto ostatni zszedł z wozu. Czyli dla mnie. Tradycja.'),
  'tut.c.beer.save': d('choice', 'Chować. Wypijemy, kiedy zejdziemy na Pierwszy Próg.'),
  'tut.c.beer.save_r': K('Zakorkuj, Warzyku. Napijemy się pod ziemią, jak przystało.'),

  // 6. Miedź
  'tut.s06.obj': d('objective', 'Znajdź żyłę miedzi i wydobądź 10 rudy'),
  'tut.s06.h1': d('hint', 'Złoża mają swój kształt. Miedź rośnie w skale jak zielone gałązki.'),
  'tut.s06.l1': K('Widzisz te zielone gałązki? Miedź rośnie w skale jak paproć. Tylko wolniej płaci.'),
  'tut.s06.l2': d('line', 'Zauważy[[łem|łam]] je pierwsz[[y|a]], Najjaśniejszy. Zanim Pan pokazał.', 'successor'),
  'tut.s06.l3': K('Wiem. Patrzyłem, czy zauważysz. Lampa i oczy, więcej nie trzeba.'),

  // 7. Piec i huta
  'tut.s07.obj': d('objective', 'Postaw piec i hutę, wytop pierwszą sztabę miedzi'),
  'tut.s07.h1': d('hint', 'Ruda idzie do huty, węgiel drzewny z pieca. Łańcuch produkcji pracuje sam, jeśli ma zapasy.'),
  'tut.s07.l1': K('Ruda to obietnica. Sztaba to dotrzymana obietnica.'),
  'tut.s07.l2': K('Pierwsza sztaba w Kuźnicy od trzystu lat. Uderzę w nią raz. Na szczęście.', 'rytuał: Młot Pamięci dzwoni tonem Kołysanki; motyw muzyczny'),
  'tut.s07.l3': d('line', 'Ten dźwięk… Młot śpiewa tak samo jak Pan.', 'successor'),

  // 8. Pierwsze badanie
  'tut.s08.obj': d('objective', 'Postaw Salę Wiedzy i zbadaj kowalstwo'),
  'tut.s08.h1': d('hint', 'Zakryte węzły drzewka odsłaniają się, gdy znajdziesz kluczowy surowiec.'),
  'tut.s08.l1': K('Nie wszystko pamiętam. Reszta jest w skale. Trzeba ją przeczytać.'),
  'tut.s08.l2': K('Trzysta lat temu znałem każdy korytarz. Dziś pamiętam zapach i trzy nazwy. Starczy, żeby zacząć.'),

  // 9. Noc i wilki
  'tut.s09.obj': d('objective', 'Postaw drzwi, odeprzyj watahę i utrzymaj załogę przy linii'),
  'tut.s09.h1': d('hint', 'Nocą przychodzą drapieżniki. Drzwi i warta trzymają je z dala od kwater.'),
  'tut.s09.h2': d('hint', 'Kołysanka uspokaja grozę w promieniu króla. Śpiewaj, gdy załoga zaczyna uciekać.'),
  'tut.s09.l1': K('Słońce schodzi. Na łące jesteśmy gośćmi, a goście zamykają drzwi.'),
  'tut.s09.l2': d('line', 'Wataha. Dwanaście par oczu przy borze.', 'dzierzko', 'mówi mało; tarcza z wypalonym „8” już w ręku'),
  'tut.s09.l3': K('Wilki nie są złe. Są głodne. To gorzej.'),
  'tut.s09.l4': d('bark', 'Uciekają! Trzymać linię!', 'dzierzko'),
  'tut.s09.l5': K('Siadajcie. Opowiem wam, jak śpiewał chór chłopięcy pod tą górą. Ja śpiewałem najwyżej. Głos mi się potem złamał, jak wszystkim.', 'ognisko; król nuci motyw Kołysanki; nie kończy melodii'),
  'tut.s09.l6': d('line', 'A czemu Pan nie skończył tej melodii?', 'successor'),
  'tut.s09.l7': K('Bo ostatnią zwrotkę śpiewa się tylko raz. Dość. Przynieś pergamin, napiszemy do mojej wnuczki.'),
  'tut.c.letter.prompt': K('„Moja droga Świętosławo…” I co dalej? Pisz, co powiem.'),
  'tut.c.letter.truth': d('choice', '„Nie jesteś gotowa na koronę. Ja też nie byłem. Ucz się na moich błędach, nie na swoich.”'),
  'tut.c.letter.truth_r': K('Będzie zła. Dobrze. Zła się uczy szybciej niż zadowolona.'),
  'tut.c.letter.tender': d('choice', '„Jestem z ciebie dumny. Góra jest piękna. Napiszę więcej, gdy zejdziemy niżej.”'),
  'tut.c.letter.tender_r': K('Nie napisałem jej o długu ani o następstwie. Stary tchórz ze mnie, co?'),
  'tut.c.letter.come': d('choice', '„Przyjedź. Nie po koronę, tylko żeby zobaczyć, czego się od nas chce.”'),
  'tut.c.letter.come_r': K('Waga ją przywiezie, jeśli ona sama nie przyjedzie. Wolę, żeby przyjechała sama.'),

  // 10. Zejście szybem
  'tut.s10.obj': d('objective', 'Zejdź szybem do Sali Pierwszego Progu'),
  'tut.s10.h1': d('hint', 'Drabiny łączą poziomy. Pieśń Ostrzeżenia pokazuje pęknięcia stropu na czerwono.'),
  'tut.s10.l1': K('Tu był Pierwszy Próg. Stąd śpiewaliśmy… stąd zaczynał się dom.', 'pauza; zmiana tonu muzyki'),
  'tut.s10.l2': K('Słyszysz? Strop płacze. Jeszcze nie krzyczy. Zaśpiewam, to zobaczysz gdzie.', 'pierwsza Pieśń Ostrzeżenia: czerwona siatka na osypie w szybie'),
  'tut.s10.l3': K('Nisza chóru. Tam stałem. Trzeci od lewej, za niski, żeby mnie widzieli, ale wszyscy słyszeli.'),
  'tut.s10.l4': d('line', 'Najjaśniejszy, stemple są zbutwiałe. Wszystkie sześć.', 'dzierzko'),

  // 11. Stemple
  'tut.s11.obj': d('objective', 'Postaw 4 stemple, zanim strop runie'),
  'tut.s11.h1': d('hint', 'Czerwona siatka to strop, który spadnie. Stempel podpiera strop do 3 kafli wysokości.'),
  'tut.s11.h2': d('hint', 'Kołysanka króla wydłuża odliczanie. Trzymaj ją, gdy stemple są w drodze.'),
  'tut.s11.l1': K('Słyszysz? Strop płacze. Stemple! Szybko, zanim zacznie krzyczeć!'),
  'tut.s11.l2': K('Ja go uśpię na chwilę. Wy nieście drewno. Nie patrzcie na mnie, patrzcie w górę.'),
  'tut.s11.l3': K('Trzyma. Dobra robota. Widzisz, ani jednego krzyku.'),
  'tut.s11.l4': K('Daj mi chwilę. Muszę dotknąć tej rozety. Trzysta lat czekała.', 'król idzie sam do niszy chóru; Uczeń zostaje z lampą przy wyjściu'),

  // 11b. Kołysanka (the collapse)
  'tut.s11b.obj': d('objective', 'Trzymaj Kołysankę, aż załoga dotrze do szybu'),
  'tut.s11b.h1': d('hint', 'Trzymaj przycisk Pieśni. Każda sekunda śpiewu to kolejny krasnolud przy drabinie.'),
  'tut.s11b.l1': d('bark', 'Stempel! Czwarty pękł!', 'dzierzko', 'trzask drewna; pierwszy osyp zamyka wejście do niszy'),
  'tut.s11b.l2': K('Nie kopcie do mnie. Kopcie stąd.', 'spokojnie; król już wie; kamera nie odjeżdża od niego'),
  'tut.s11b.l3': K('Znam tę pieśń do końca. Zawsze ją znałem.', 'pierwsze słowa pełnej Kołysanki; pierścienie Pieśni w stropie'),
  'tut.s11b.l4': d('bark', 'Połowa przy drabinie! Dalej, dalej!', 'dzierzko'),
  'tut.s11b.l5': d('narration', 'Pieśń urywa się w połowie zwrotki. Strop spada.'),

  // 11c. "Idź."
  'tut.s11c.obj': d('objective', 'Odeślij Ucznia Lampy'),
  'tut.s11c.l1': d('line', 'Najjaśniejszy! Przekopię się, dwa kafle, tylko dwa…', 'successor', 'kopie gołymi rękami w osypie; lampa stoi obok'),
  'tut.s11c.l2': K('Lampa ma świecić tym, którzy wychodzą.', 'pomiędzy wersami Kołysanki, ciszej'),
  'tut.c.go.prompt': K('Słuchaj mnie. Ostatni rozkaz.'),
  'tut.c.go.go': d('choice', '„Idź.”'),
  'tut.c.go.go_r': K('Idź. I nie oglądaj się. Skała tego nie lubi.'),

  // 12. Ostatnie słowa
  'tut.s12.obj': d('objective', 'Odkop niszę chóru'),
  'tut.s12.h1': d('hint', 'Rumosz kopie się szybko i gołymi rękami. Ratunek ma najwyższy priorytet.'),
  'tut.s12.l1': d('line', 'Kopać! Wszyscy, do niszy!', 'dzierzko'),
  'tut.s12.l2': K('Wnuczka będzie chciała korony. Waga będzie chciała głębi. Strażnicy będą chcieli ciszy. Ty… ty słuchaj skały.', 'przygnieciony; Młot w dłoni, obuch pęknięty'),
  'tut.s12.l3': K('Przed górą i przed wami: oto {steward} Kuźnicy. Do czasu, aż góra wybierze króla.'),
  'tut.s12.l4': d('line', 'Najjaśniejszy, Waga tego nie uzna.', 'ludmir', 'cicho; pierwszy raz bez rachunku w głosie'),
  'tut.s12.l5': d('line', 'Słyszeliśmy. Chór słyszał. To wystarczy.', 'cichoslaw'),
  'tut.s12.l6': K('Tym razem ja zostałem po złej stronie…', 'do nikogo, ciszej; gracz zrozumie w Akcie IV'),
  'tut.c.counsel.prompt': K('Jeszcze jedno. Zapamiętaj…'),
  'tut.c.counsel.stone': d('choice', '„…skała pamięta więcej niż ja. Pytaj jej, zanim zapytasz ludzi.”'),
  'tut.c.counsel.people': d('choice', '„…nikogo nie zostawiaj w przodku. Ani długu, ani człowieka.”'),
  'tut.c.counsel.depth': d('choice', '„…nie wierz nikomu, kto obiecuje ci głębię. Mnie też nie wierz.”'),

  // 13. Pogrzeb i następca
  'tut.s13.obj': d('objective', 'Wykuj grób króla w niszy chóru'),
  'tut.s13.h1': d('hint', 'Teraz rozkazy wydajesz ty. Krasnoludy słuchają {steward}.'),
  'tut.s13.h2': d('hint', 'Pieśni milkną: nikt w grodzie nie umie jeszcze śpiewać.'),
  'tut.s13.l1': d('bark', 'Tak… {steward}?', 'crowd', 'pierwsze potwierdzenie rozkazu w nowym głosie; niepewnie'),
  'tut.s13.l2': d('line', 'Niesiemy go my. Ósma. Nikt inny.', 'dzierzko'),
  'tut.s13.l3': d('line', 'Pochówek w kamieniu. Mara bierze, skała trzyma.', 'cichoslaw'),
  'tut.s13.l4': d('line', 'Pierwszy kamień od Ucznia Lampy.', 'warzyk', 'każdy krasnolud kładzie kamień; gracz kładzie pierwszy'),
  'tut.s13.l5': d('narration', 'Młot Pamięci jest ciężki. Krążek w obuchu ma jeden odłamek. Pięć zniknęło w szczelinach skały.'),

  // 14. Ścięty stempel (optional, opens KM1)
  'tut.s14.obj': d('objective', 'Obejrzyj pień stempla nr 4'),
  'tut.s14.l1': d('line', 'To nie butwina. Ktoś tu był z piłą.', 'dzierzko'),
  'tut.ev.cut_prop': d('examine', 'Równe cięcie piły przez trzy czwarte pnia. W nacięciu grudka popiołu, choć w sali nic nie płonęło.'),
  'tut.chr.cut_prop': d('chronicle', 'Stempel nie złamał się. Ktoś go przeciął.'),

  // Ending
  'tut.e.title': d('title', 'Lampa przechodzi z rąk do rąk'),
  'tut.e.summary': d('journal', 'Król Gostomir zginął w zawale Sali Pierwszego Progu, trzymając Kołysankę, aż załoga dotarła do szybu. Przed śmiercią ogłosił następcę: {successor}, {steward} Kuźnicy.'),
  'tut.e.price': d('journal', 'Gród stracił króla, jedynego, który pamiętał górę, i jedyny głos, który umiał ją uśpić. Waga i rada uznają tylko słowo zmarłego.'),
  'tut.e.dzierzko': d('line', 'Wyszli wszyscy, których dało się wyprowadzić. Zapamiętam, kto śpiewał.', 'dzierzko'),
  'tut.epitaph.base': d('epitaph', 'Gostomir, Ostatni Pamiętający. Znał pieśń do końca.'),
  'tut.chr.death': d('chronicle', 'Król Gostomir zginął w Sali Pierwszego Progu. Śpiewał, dopóki starczyło mu tchu.'),
  'tut.chr.all_escaped': d('chronicle', 'Z sali wyszli wszyscy poza królem. Ósma Szychta mówi: „Nikt nie został w przodku”.'),
  'tut.chr.some_died': d('chronicle', 'Nie wszyscy zdążyli do szybu. Ich imiona wyryto obok imienia króla.'),
};
