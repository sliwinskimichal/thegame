/**
 * The persona's voice: order acknowledgements ("rozkazy jako głos króla", owner's decision 2026-11-28).
 * Owner: writer W1 (Gostomir, sets `king_*`) and W2 (successor, sets `successor_*`; W1 merges this file).
 * Every set needs >= 3 lines; the runtime avoids repeats. Orders speak character, not instructions.
 *
 * `when` variants (request to the gameplay-programmer, see the W1 report): the runtime should pick the most
 * specific set whose `when` holds, in this order: roof_warning > is_night > base set. Both flags are runtime
 * state flags: `is_night` between nightBegan and dawn, `roof_warning` while a caveInWarning countdown runs
 * within the persona's song radius. During `s11_lullaby` no order voice plays (the only order is "Idź.").
 */
import type { Cond, OrderVoice, TextEntry, TextTable } from './questsSchema';

const o = (pl: string, dir?: string): TextEntry => ({ kind: 'order', speaker: 'player', pl, dir, status: 'draft' });
const k = (pl: string, dir?: string): TextEntry => ({ kind: 'order', speaker: 'player', pl, dir, status: 'review' });

const NIGHT: Cond = { t: 'flag', flag: 'is_night', value: true };
const ROOF: Cond = { t: 'flag', flag: 'roof_warning', value: true };

/** Ids voice.king.<set>.<n> for n = 1..count. */
const ids = (set: string, count: number): string[] => Array.from({ length: count }, (_, i) => `voice.king.${set}.${i + 1}`);

export const ORDER_VOICES: readonly OrderVoice[] = [
  { id: 'king_dig', persona: 'gostomir', order: 'dig', lines: ids('dig', 8) },
  { id: 'king_build', persona: 'gostomir', order: 'build', lines: ids('build', 7) },
  { id: 'king_haul', persona: 'gostomir', order: 'haul', lines: ids('haul', 6) },
  { id: 'king_support', persona: 'gostomir', order: 'support', lines: ids('support', 6) },
  { id: 'king_rescue', persona: 'gostomir', order: 'rescue', lines: ids('rescue', 6) },
  { id: 'king_cancel', persona: 'gostomir', order: 'cancel', lines: ids('cancel', 5) },
  { id: 'king_priority', persona: 'gostomir', order: 'priority', lines: ids('priority', 5) },
  { id: 'king_move', persona: 'gostomir', order: 'move', lines: ids('move', 6) },
  { id: 'king_stockpile', persona: 'gostomir', order: 'stockpile', lines: ids('stockpile', 5) },
  { id: 'king_song', persona: 'gostomir', order: 'song', lines: ids('song', 6) },
  // night
  { id: 'king_dig_night', persona: 'gostomir', order: 'dig', when: NIGHT, lines: ids('dig_night', 3) },
  { id: 'king_build_night', persona: 'gostomir', order: 'build', when: NIGHT, lines: ids('build_night', 3) },
  { id: 'king_haul_night', persona: 'gostomir', order: 'haul', when: NIGHT, lines: ids('haul_night', 3) },
  { id: 'king_move_night', persona: 'gostomir', order: 'move', when: NIGHT, lines: ids('move_night', 3) },
  { id: 'king_song_night', persona: 'gostomir', order: 'song', when: NIGHT, lines: ids('song_night', 3) },
  // cracking roof
  { id: 'king_dig_roof', persona: 'gostomir', order: 'dig', when: ROOF, lines: ids('dig_roof', 3) },
  { id: 'king_support_roof', persona: 'gostomir', order: 'support', when: ROOF, lines: ids('support_roof', 4) },
  { id: 'king_rescue_roof', persona: 'gostomir', order: 'rescue', when: ROOF, lines: ids('rescue_roof', 3) },
  { id: 'king_move_roof', persona: 'gostomir', order: 'move', when: ROOF, lines: ids('move_roof', 3) },
  { id: 'king_song_roof', persona: 'gostomir', order: 'song', when: ROOF, lines: ids('song_roof', 3) },
  // successor (writer W2)
  { id: 'successor_dig', persona: 'successor', order: 'dig', lines: ['voice.succ.dig.1', 'voice.succ.dig.2', 'voice.succ.dig.3'] },
];

export const TEXT_VOICE: TextTable = {
  // ---- Gostomir (W1). Register: warm, dry, short; proverbs made up on the spot; age jokes, digs at the Scales.
  'voice.king.dig.1': k('Zapukać i kopać. W tej kolejności.'),
  'voice.king.dig.2': k('Wzdłuż warstwy. Skała nie lubi, jak ją ktoś czesze pod włos.'),
  'voice.king.dig.3': k('Kopcie. Skała nie ucieknie, ale ja się starzeję.'),
  'voice.king.dig.4': k('Tu. Mój dziad by tu kopał, a znał się na skale lepiej niż na ludziach.'),
  'voice.king.dig.5': k('Ostrożnie. Co raz wykopiesz, tego już nie zakopiesz.', 'ciszej niż reszta; podtekst: −312'),
  'voice.king.dig.6': k('Kopać! Waga liczy, ale kilofy mamy my.'),
  'voice.king.dig.7': k('Na szczęście. I na urobek, bo samo szczęście raty nie spłaci.'),
  'voice.king.dig.8': k('Tędy. Pamiętam, że tędy. Prawie na pewno.', 'autoironia pamięci; krótka pauza przed „prawie”'),

  'voice.king.build.1': k('Stawiać tutaj. Krzywo, to rozbiorę osobiście.'),
  'voice.king.build.2': k('Tu ma stanąć. Za sto lat ktoś mi podziękuje. Albo przeklnie.'),
  'voice.king.build.3': k('Budujcie. Ja popatrzę, to też robota.'),
  'voice.king.build.4': k('Nisko i mocno. Wysokie rzeczy przewracają się pierwsze. Wiem, jestem królem.'),
  'voice.king.build.5': k('Na kamieniu, nie na obietnicy. Obietnice za długo schną.'),
  'voice.king.build.6': k('Tu stało kiedyś coś pięknego. Postawcie coś porządnego, piękne przyjdzie samo.'),
  'voice.king.build.7': k('Gród zaczyna się od pierwszej belki. I od pierwszej kłótni o nią.'),

  'voice.king.haul.1': k('Do składu. Co leży luzem, to nie urobek, tylko bałagan.'),
  'voice.king.haul.2': k('Ruszcie to. Kamień sam nie przyjdzie, choć czasem by się chciało.'),
  'voice.king.haul.3': k('Do składu. Ludmir liczy, ja wierzę na słowo. Nie wiem, co gorsze.'),
  'voice.king.haul.4': k('Nieść, nie wlec. Plecy macie jedne, a droga długa.'),
  'voice.king.haul.5': k('Wszystko do składu. Nawet to, co wygląda na śmieci. Zwłaszcza to.'),
  'voice.king.haul.6': k('Przenieść. Pomógłbym, ale wtedy wszyscy by się przyzwyczaili.'),

  'voice.king.support.1': k('Stemplować. Strop to stara baba: podeprzyj, zanim się obrazi.'),
  'voice.king.support.2': k('Podeprzeć. Mojego dziada też podpierali pod koniec. Działało.'),
  'voice.king.support.3': k('Najpierw stempel, potem odwaga. W odwrotnej kolejności chowamy ludzi.'),
  'voice.king.support.4': k('Drewno pod strop. Skała ma czas, my nie.'),
  'voice.king.support.5': k('Stemple. Wolę stracić drewno niż was.'),
  'voice.king.support.6': k('Porządnie. Krzywy stempel to tylko wolniejszy zawał.'),

  'voice.king.rescue.1': k('Wyciągnąć go! Rękami, jak trzeba.'),
  'voice.king.rescue.2': k('Kopać do niego. Nikogo nie zostawię pod skałą. Już nie.', 'ostatnie dwa słowa ciszej, jakby do siebie; podtekst: −312, Akt IV'),
  'voice.king.rescue.3': k('Szybko, ale z głową. Dwóch pod gruzem to gorzej niż jeden.'),
  'voice.king.rescue.4': k('Do niego! Żywy krasnolud jest wart więcej niż cała ta miedź.'),
  'voice.king.rescue.5': k('Kopcie i mówcie do niego. Pod kamieniem najgorsza jest cisza.'),
  'voice.king.rescue.6': k('Ratować. Rachunki potem, Ludmir poczeka.'),

  'voice.king.cancel.1': k('Zostawcie. Pomyliłem się. Zapiszcie datę, rzadko się zdarza.'),
  'voice.king.cancel.2': k('Stać. Jednak nie tu.'),
  'voice.king.cancel.3': k('Odwołuję. Stary jestem, mam prawo się rozmyślić.'),
  'voice.king.cancel.4': k('Nie, nie, nie. Zostawcie to skale.'),
  'voice.king.cancel.5': k('Zmieniłem zdanie. Tylko skała się nie myli, i to nie zawsze.'),

  'voice.king.priority.1': k('To najpierw. Reszta poczeka, robota nie zając.'),
  'voice.king.priority.2': k('Teraz to. Jutro może być za późno, a pojutrze na pewno.'),
  'voice.king.priority.3': k('Rzucić wszystko, to ważniejsze. Nawet piwo. No, prawie.'),
  'voice.king.priority.4': k('Najpierw to. Wiem, co mówię. Zwykle.'),
  'voice.king.priority.5': k('To pierwsze. Kto robi wszystko naraz, ten nic nie kończy.'),

  'voice.king.move.1': k('Idę. Powoli, ale idę.'),
  'voice.king.move.2': k('Już, już. Kolana mam jeszcze z czasów królestwa.'),
  'voice.king.move.3': k('Świeć, Lampo. Mam jedno oko, i to leniwe.', 'król jest ślepy na lewe oko; „Lampo” do Ucznia'),
  'voice.king.move.4': k('Tam? Byłem tam, zanim wasi dziadowie nauczyli się chodzić.'),
  'voice.king.move.5': k('Idę. Król, który stoi w miejscu, to pomnik.'),
  'voice.king.move.6': k('Krok za krokiem. Góra też nie urosła w jeden dzień.'),

  'voice.king.stockpile.1': k('Tu skład. Porządek w składzie, porządek w głowie.'),
  'voice.king.stockpile.2': k('Składujcie tu. Ludmir policzy, a ja udam, że rozumiem.'),
  'voice.king.stockpile.3': k('Tu. Każdy kamień na swoim miejscu, jak słowo w dobrej pieśni.'),
  'voice.king.stockpile.4': k('Skład tutaj. Co mamy, to mamy. O tym, co winni, pogadamy potem.'),
  'voice.king.stockpile.5': k('Tu. I pilnujcie go lepiej, niż ja pilnowałem skarbca.'),

  'voice.king.song.1': k('Cicho teraz. Skała mówi szeptem.'),
  'voice.king.song.2': k('Posłuchajmy, co stara ma do powiedzenia.'),
  'voice.king.song.3': k('Zaśpiewam. Uszy zatykać na własne ryzyko.'),
  'voice.king.song.4': k('Ciii… Głos już nie ten, ale skała nie wybrzydza.'),
  'voice.king.song.5': k('Śpiewałem już w tej górze. Dawno. I za wysoko.', 'podtekst: chór chłopięcy, −312; bez smutku w głosie, raczej zdziwienie'),
  'voice.king.song.6': k('Słuchajcie. Pieśń jest starsza od nas i mądrzejsza ode mnie.'),

  'voice.king.dig_night.1': k('Po nocy kopią tylko strach i Waga. No, i my.'),
  'voice.king.dig_night.2': k('Kopcie przy lampie, nie przy pamięci.'),
  'voice.king.dig_night.3': k('Noc. Skała śpi, to i kopiemy ciszej.'),
  'voice.king.build_night.1': k('Budować po nocy? Dobrze, ale przy ogniu.'),
  'voice.king.build_night.2': k('Szybko, póki wilki myślą, że śpimy.'),
  'voice.king.build_night.3': k('Ciemno jak w sumieniu lichwiarza. Stawiajcie przy ogniu.'),
  'voice.king.haul_night.1': k('Nieście blisko ognia. Ciemność lubi gubić rzeczy.'),
  'voice.king.haul_night.2': k('Do składu i do środka. Noc nie jest nasza.'),
  'voice.king.haul_night.3': k('Szybciej. Po nocy każdy worek waży dwa razy tyle.'),
  'voice.king.move_night.1': k('Idę. Po ciemku król to też tylko krasnolud.'),
  'voice.king.move_night.2': k('Świeć, Lampo. Noc jest ciemniejsza, niż pamiętam.'),
  'voice.king.move_night.3': k('Prowadź. Wilki nie pytają, kto tu jest królem.'),
  'voice.king.song_night.1': k('Cicho, dzieci. Nikt nie śpi, kiedy wilki śpiewają lepiej od nas.'),
  'voice.king.song_night.2': k('Zaśpiewam wam. Matka mi śpiewała przy gorszych wilkach.'),
  'voice.king.song_night.3': k('Ciii. Noc słucha. Niech słucha czegoś ładnego.'),

  'voice.king.dig_roof.1': k('Lekko! Nad nami coś się namyśla.'),
  'voice.king.dig_roof.2': k('Kopać, ale pod stemplem. Strop już płacze.'),
  'voice.king.dig_roof.3': k('Ostrożnie. Każde uderzenie strop sobie liczy.'),
  'voice.king.support_roof.1': k('Stemple, szybko! Zanim zacznie krzyczeć!'),
  'voice.king.support_roof.2': k('Pod strop, już! Ja go zagadam.'),
  'voice.king.support_roof.3': k('Drewno pod strop! Szybciej niż szybko!'),
  'voice.king.support_roof.4': k('Podeprzeć! Stara się budzi i ma zły humor.'),
  'voice.king.rescue_roof.1': k('Wyciągać, ale patrzcie w górę!'),
  'voice.king.rescue_roof.2': k('Do niego! I bez gadania, strop słucha.'),
  'voice.king.rescue_roof.3': k('Szybko i ostrożnie. Tak, jedno i drugie naraz.'),
  'voice.king.move_roof.1': k('Idę! Biegać już nie umiem, ale nogi pamiętają.'),
  'voice.king.move_roof.2': k('Nie pchajcie króla. Strop i tak się nie spieszy.'),
  'voice.king.move_roof.3': k('Idę, idę. Stara baba skała jeszcze się namyśla.'),
  'voice.king.song_roof.1': k('Śpij, stara. Jeszcze nie twoja pora.', 'wejście w Kołysankę pod pękającym stropem'),
  'voice.king.song_roof.2': k('Ciii… No już. Nikt cię nie budził.'),
  'voice.king.song_roof.3': k('Zagadam go. Wy nieście drewno.'),

  // ---- successor (W2)
  'voice.succ.dig.1': o('Tutaj… Kopcie tutaj.', 'pierwsze tygodnie: niepewnie, potem pewniej (W2: warianty wg Autorytetu)'),
  'voice.succ.dig.2': o('Wzdłuż warstwy. Tak by kazał.'),
  'voice.succ.dig.3': o('Kopać. Zapukajcie najpierw.'),
};
