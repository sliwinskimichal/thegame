/**
 * Tutorial "Ostatni Pamiętający" (Act 0, ~60 min): the player IS King Gostomir (owner's decision 2026-11-28).
 * Design: docs/narrative/quests/samouczek-gostomir.md (proposal replacing 02-campaign.md section 2).
 * Texts: questsTextTutorial.ts (writer W1 owns the lines, the quest-designer owns this structure).
 */
import type { Quest } from './questsSchema';

const HALL = 'first_threshold_hall';
const NICHE = 'choir_niche';

export const TUTORIAL: Quest = {
  id: 'tut_last_rememberer',
  kind: 'tutorial',
  act: 0,
  title: 'tut.title',
  persona: 'gostomir',
  giver: 'gostomir',
  biomes: ['foothills', 'limestone'],
  durationMin: [55, 70],
  party: { max: 0 },
  available: { t: 'flag', flag: 'new_game', value: true },
  doc: 'docs/narrative/quests/samouczek-gostomir.md',
  systems: ['build', 'dig', 'haul', 'storage', 'light', 'needs', 'ore_reading', 'production', 'research', 'night',
    'defense', 'navigation', 'songs', 'supports', 'cave_in', 'rescue'],
  areas: [
    { id: 'meadow_camp', biome: 'foothills', namePl: 'Obóz na łące Nadrzecza', layoutPl: 'płaska łąka u podnóża zbocza, miejsce na wóz, Ognisko obozowe i skład; bór na zachód' },
    { id: 'slope_cut', biome: 'foothills', namePl: 'Pierwsze wyrobisko', layoutPl: 'zbocze z gliną i kamieniem na wysokości obozu; po 6 kaflach w głąb robi się ciemno (pole światła), tu stoi pierwsza pochodnia' },
    { id: 'copper_seam', biome: 'foothills', namePl: 'Zielone gałązki', layoutPl: 'żyła miedzi (dendryty) widoczna po Nasłuchu 10–14 kafli od wyrobiska; tu Uczeń Lampy pierwszy ją zauważa' },
    { id: 'first_shaft', biome: 'limestone', namePl: 'Szyb Pierwszego Progu', layoutPl: 'stary szyb zasypany do połowy; 6 drabin w dół; rysy w wapieniu, mały osyp przy trzeciej drabinie (Pieśń Ostrzeżenia)' },
    { id: HALL, biome: 'limestone', namePl: 'Sala Pierwszego Progu', layoutPl: 'sala robocza 14×3 kafli (wymiary robocze do weryfikacji skali), 30 kafli pod powierzchnią; 6 zbutwiałych stempli (jeden podcięty: nr 4 od wschodu), ryte rozety na ścianach; żyła miedzi za ścianą wschodnią; wyjście do szybu na wschodzie' },
    { id: NICHE, biome: 'limestone', namePl: 'Nisza chóru', layoutPl: 'zachodnia nisza dawnego chóru, sklepienie wyższe niż zasięg stempla (stempel podpiera do 3 kafli: niszy NIE da się podeprzeć zgodnie z prawdziwą regułą); rozeta-rezonator na tylnej ścianie' },
    { id: 'grave_niche', biome: 'limestone', namePl: 'Grób Króla', layoutPl: 'nisza chóru po zawale; tu Namiestnik wykuwa grób (2 kafle) — stały punkt grodu' },
  ],
  hook: {
    apparentPl: 'Gracz-król wraca z wyprawą do góry i uczy załogę zakładać gród; Sala Pierwszego Progu ma być pierwszą kopalnią miedzi.',
    realPl: 'Zawał nie był wypadkiem: stempel nr 4 ktoś przeciął, a król, trzymając Kołysankę, ratuje załogę i ginie. Gracz zostaje następcą, który dziedziczy dług, gród i pytanie „kto?”.',
    twistStep: 's11_lullaby',
    evidence: [
      {
        id: 'ev_cut_prop', object: 'cut_prop', area: HALL, examine: 'tut.ev.cut_prop', chronicle: 'tut.chr.cut_prop',
        provesPl: 'Pień stempla nr 4 ma równe cięcie piły na 3/4 grubości i grudkę popiołu w nacięciu, choć w sali nic nie płonęło: ktoś podciął stempel przed zejściem wyprawy, a odłamek 1 Krążka pokaże szarą dłoń, która dopchnęła go w chwili zawału (otwiera KM1).',
      },
    ],
  },
  metrics: [
    { id: 'escaped', agg: 'count', event: 'dwarfEscaped', where: 'first_shaft', designPl: 'ilu krasnoludów z sali dotarło do szybu, zanim spadł strop (z 9 w sali poza królem i Uczniem)' },
    { id: 'lullaby_held', agg: 'max', event: 'songEnded', field: 'heldSec', match: { song: 'lullaby', singer: 'gostomir' }, designPl: 'jak długo gracz trzymał Kołysankę w zawale (s)' },
    { id: 'died_in_hall', agg: 'count', event: 'dwarfDied', where: HALL, designPl: 'zginęli w zawale poza królem' },
  ],
  hooks: {
    tut_persona_king: 'kamera i rozkazy w głosie Gostomira; Pieśni dostępne tylko w promieniu 10 kafli od króla; król jest postacią na mapie (rozkaz „Przejdź”), nie pracuje',
    tut_breath: 'pasek Oddechu króla: trzymanie Pieśni go zużywa, odnawia się w spoczynku; wartości: systems-designer',
    tut_cut_prop: 'stempel nr 4 pęka (supportRemoved, cause SCRIPT); dalej strop liczy prawdziwa reguła stropów',
    tut_seal_niche: 'pierwszy osyp zamyka wejście do niszy chóru (król w środku, poza zasięgiem ratunku do końca Kołysanki)',
    tut_lullaby_hold: 'trzymanie Kołysanki = structure.extendTimers dla sali co sekundę + uspokojenie grozy; puszczenie lub koniec Oddechu = koniec Pieśni (songEnded.heldSec)',
    tut_disc_shatters: 'Krążek w obuchu Młota pęka na 6 odłamków w chwili urwania Pieśni (1 zostaje w Młocie, 5 rozsypuje się w szczeliny)',
    tut_king_to_niche: 'król idzie do niszy chóru razem z kwestią tut.s11.l2 (w chwili ostrzeżenia), w obu wariantach stempli',
    tut_orders_silent: 'wycisza głos rozkazów persony (on: true od zawału do ostatnich słów; jedynym słowem króla jest „Idź.”)',
    tut_persona_switch: 'persona gracza przechodzi na Ucznia Lampy: głos rozkazów, kamera, przycisk Pieśni szary („Nikt już nie śpiewa”)',
  },
  steps: [
    {
      id: 's01_lampbearer', objective: 'tut.s01.obj', requires: [], systems: ['council'], minutes: [0, 2],
      onStart: [{ t: 'script', hook: 'tut_persona_king' }],
      done: { t: 'event', event: 'dialogueEnded', match: { dialogue: 'tut_lampbearer' } },
      choice: 'c_lampbearer',
      beats: [{ on: 'start', lines: ['tut.s01.l1', 'tut.s01.l2', 'tut.s01.l3', 'tut.s01.l4'] }],
      levelPl: 'wóz na łące o świcie; trzech kandydatów stoi przy wozie (Bogna z kilofem, Radosz z wypalonym „8” na rękawie, Wszebor z kamertonem); król wybiera, kto poniesie jego lampę',
    },
    {
      id: 's02_arrival', objective: 'tut.s02.obj', hints: ['tut.s02.h1'], requires: ['s01_lampbearer'],
      systems: ['build', 'storage', 'haul'], minutes: [2, 5],
      done: { t: 'all', of: [{ t: 'built', building: 'hearth', level: 1, where: 'meadow_camp' }, { t: 'built', building: 'storehouse', level: 1 }] },
      beats: [
        { on: 'start', lines: ['tut.s02.l1', 'tut.s02.l2'] },
        { on: 'complete', lines: ['tut.s02.l3', 'tut.s02.l4'] },
      ],
    },
    {
      id: 's03_first_dig', objective: 'tut.s03.obj', hints: ['tut.s03.h1', 'tut.s03.h2'], requires: ['s02_arrival'],
      systems: ['dig', 'haul', 'songs'], minutes: [5, 10],
      done: { t: 'all', of: [
        { t: 'event', event: 'songEnded', match: { song: 'listening', singer: 'gostomir' } },
        { t: 'event', event: 'digDone', where: 'slope_cut', count: 10 },
        { t: 'have', item: 'stone', n: 20 },
      ] },
      beats: [
        { on: 'start', lines: ['tut.s03.l1', 'tut.s03.l2', 'tut.s03.l2b'] },
        { on: { t: 'event', event: 'songEnded', match: { song: 'listening' } }, lines: ['tut.s03.l3'] },
        { on: 'complete', lines: ['tut.s03.l4'] },
      ],
    },
    {
      id: 's04_light', objective: 'tut.s04.obj', hints: ['tut.s04.h1'], requires: ['s03_first_dig'],
      systems: ['light', 'songs'], minutes: [10, 15],
      done: { t: 'all', of: [
        { t: 'event', event: 'songEnded', match: { song: 'lullaby', singer: 'gostomir' } },
        { t: 'infra', id: 'torch', n: 4, where: 'slope_cut' },
      ] },
      beats: [
        { on: 'start', lines: ['tut.s04.l1', 'tut.s04.l2', 'tut.s04.l3'] },
        { on: { t: 'event', event: 'songEnded', match: { song: 'lullaby' } }, lines: ['tut.s04.l4'] },
        { on: 'complete', lines: ['tut.s04.l5'] },
      ],
      levelPl: 'po 6 kaflach wyrobisko ciemnieje; dwóch krasnoludów staje (groza) — pierwsza, krótka Kołysanka (ok. 5 s) uczy „trzymaj, żeby śpiewać”',
    },
    {
      id: 's05_needs', objective: 'tut.s05.obj', hints: ['tut.s05.h1'], requires: ['s04_light'],
      systems: ['needs', 'build', 'production'], minutes: [15, 22],
      done: { t: 'all', of: [
        { t: 'built', building: 'quarters', level: 1 },
        { t: 'built', building: 'kitchen', level: 1 },
        { t: 'built', building: 'brewery', level: 1 },
      ] },
      choice: 'c_beer',
      beats: [
        { on: 'start', lines: ['tut.s05.l1', 'tut.s05.l2', 'tut.s05.l3'] },
        { on: 'complete', lines: ['tut.s05.l4'] },
      ],
    },
    {
      id: 's06_copper', objective: 'tut.s06.obj', hints: ['tut.s06.h1'], requires: ['s05_needs'],
      systems: ['ore_reading', 'dig'], minutes: [22, 27],
      done: { t: 'all', of: [
        { t: 'event', event: 'resourceDiscovered', match: { resource: 'copper_ore' } },
        { t: 'have', item: 'copper_ore', n: 10 },
      ] },
      beats: [
        { on: 'start', lines: ['tut.s06.l1', 'tut.s06.l2'] },
        { on: 'complete', lines: ['tut.s06.l3'] },
      ],
    },
    {
      id: 's07_smelt', objective: 'tut.s07.obj', hints: ['tut.s07.h1'], requires: ['s06_copper'],
      systems: ['production', 'research'], minutes: [27, 33],
      done: { t: 'all', of: [
        { t: 'built', building: 'kiln', level: 1 },
        { t: 'built', building: 'smelter', level: 1 },
        { t: 'crafted', recipe: 'copper_bar', n: 1 },
      ] },
      beats: [
        { on: 'start', lines: ['tut.s07.l1'] },
        { on: 'complete', lines: ['tut.s07.l2', 'tut.s07.l3'] },
      ],
      levelPl: 'pierwsza sztaba: król uderza w nią Młotem Pamięci (rytuał), obuch dzwoni tonem Kołysanki — motyw muzyczny pierwszy raz',
    },
    {
      id: 's08_research', objective: 'tut.s08.obj', hints: ['tut.s08.h1'], requires: ['s07_smelt'],
      systems: ['research'], minutes: [33, 37],
      done: { t: 'all', of: [{ t: 'built', building: 'lore_hall', level: 1 }, { t: 'research', tech: 'smithing' }] },
      beats: [{ on: 'start', lines: ['tut.s08.l1', 'tut.s08.l2'] }],
    },
    {
      id: 's09_night', objective: 'tut.s09.obj', hints: ['tut.s09.h1', 'tut.s09.h2'], requires: ['s08_research'],
      systems: ['night', 'defense', 'songs'], minutes: [37, 46],
      done: { t: 'all', of: [
        { t: 'infra', id: 'wooden_door', n: 1, where: 'meadow_camp' },
        { t: 'event', event: 'raidRepelled' },
        { t: 'event', event: 'songEnded', match: { song: 'lullaby', singer: 'gostomir' } },
      ] },
      choice: 'c_letter',
      beats: [
        { on: 'start', lines: ['tut.s09.l1', 'tut.s09.l2'] },
        { on: { t: 'event', event: 'raidStarted' }, lines: ['tut.s09.l3'] },
        { on: { t: 'killed', creature: 'wolf', n: 1 }, lines: ['tut.s09.l4'] },
        { on: 'complete', lines: ['tut.s09.l5', 'tut.s09.l6', 'tut.s09.l7'] },
      ],
      levelPl: 'noc; wataha wilków; w czasie ataku załoga panikuje — druga Kołysanka (dłuższa, ok. 10 s) uspokaja i trzyma linię; potem ognisko: król nuci motyw, opowiada o chórze chłopięcym, dyktuje list do wnuczki',
    },
    {
      id: 's10_shaft', objective: 'tut.s10.obj', hints: ['tut.s10.h1'], requires: ['s09_night'],
      systems: ['navigation', 'songs', 'supports'], minutes: [46, 51],
      done: { t: 'all', of: [
        { t: 'infra', id: 'ladder', n: 6, where: 'first_shaft' },
        { t: 'event', event: 'songEnded', match: { song: 'warning', singer: 'gostomir' } },
        { t: 'reach', area: HALL, who: 'persona' },
      ] },
      beats: [
        { on: 'start', lines: ['tut.s10.l1'] },
        { on: { t: 'event', event: 'caveInWarning', where: 'first_shaft' }, lines: ['tut.s10.l2'] },
        { on: 'complete', lines: ['tut.s10.l3', 'tut.s10.l4'] },
      ],
    },
    {
      id: 's11_props', objective: 'tut.s11.obj', hints: ['tut.s11.h1', 'tut.s11.h2'], requires: ['s10_shaft'],
      systems: ['supports', 'songs', 'cave_in'], minutes: [51, 55],
      done: { t: 'all', of: [
        { t: 'infra', id: 'wooden_prop', n: 4, where: HALL },
        { t: 'event', event: 'caveInAverted', where: HALL },
      ] },
      fail: { t: 'event', event: 'caveIn', where: HALL },
      onFail: { effects: [{ t: 'flag', flag: 'tut_props_failed', value: true }], goto: 's11_lullaby' },
      beats: [
        { on: { t: 'event', event: 'digDone', where: HALL, count: 3 }, lines: ['tut.s11.l1', 'tut.s11.l2'], effects: [{ t: 'script', hook: 'tut_king_to_niche' }] },
        { on: 'complete', lines: ['tut.s11.l3', 'tut.s11.l4'] },
      ],
      levelPl: 'wykop trzeciego kafla w ścianie wschodniej (miedź) wywołuje ostrzeżenie stropu; Kołysanka króla wydłuża odliczanie o 30 s (decyzja 2026-11-27); 4 stemple w składzie obok; sukces = caveInAverted',
    },
    {
      id: 's11_lullaby', objective: 'tut.s11b.obj', hints: ['tut.s11b.h1'], requires: ['s11_props'],
      systems: ['songs', 'cave_in', 'rescue'], minutes: [55, 58],
      onStart: [{ t: 'script', hook: 'tut_cut_prop' }, { t: 'script', hook: 'tut_seal_niche' }, { t: 'script', hook: 'tut_lullaby_hold' }, { t: 'script', hook: 'tut_orders_silent', args: { on: true } }],
      done: { t: 'all', of: [
        { t: 'event', event: 'songEnded', match: { song: 'lullaby', singer: 'gostomir' } },
        { t: 'event', event: 'caveIn', where: HALL },
      ] },
      onComplete: [{ t: 'script', hook: 'tut_disc_shatters' }],
      beats: [
        { on: 'start', lines: ['tut.s11b.l1', 'tut.s11b.l2', 'tut.s11b.l3', 'tut.song.lullaby.v1'] },
        { on: { t: 'elapsed', sec: 22 }, lines: ['tut.song.lullaby.v2'] },
        { on: { t: 'metric', metric: 'escaped', cmp: '>=', value: 2 }, lines: ['tut.s11b.l3b'] },
        { on: { t: 'elapsed', sec: 44 }, lines: ['tut.song.lullaby.v3'] },
        { on: { t: 'metric', metric: 'escaped', cmp: '>=', value: 5 }, lines: ['tut.s11b.l4', 'tut.s11b.l4b'] },
        { on: { t: 'metric', metric: 'escaped', cmp: '>=', value: 8 }, lines: ['tut.s11b.l4c'] },
        { on: { t: 'elapsed', sec: 66 }, lines: ['tut.song.lullaby.v4'] },
        { on: 'complete', lines: ['tut.s11b.l5'] },
      ],
      levelPl: 'król w niszy przy rozecie, wejście zasypane; czerwona siatka biegnie na wschód ku załodze; gracz trzyma Kołysankę — pierścienie Pieśni w stropie, pasek Oddechu maleje; załoga ucieka do szybu',
    },
    {
      id: 's11_go', objective: 'tut.s11c.obj', requires: ['s11_props'], systems: ['songs', 'rescue'],
      done: { t: 'event', event: 'dialogueEnded', match: { dialogue: 'tut_go' } },
      choice: 'c_go',
      beats: [{ on: 'start', lines: ['tut.s11c.l1', 'tut.s11c.l2'] }],
      levelPl: 'w trakcie Kołysanki Uczeń Lampy wraca do osypu i zaczyna kopać do niszy; jedyny rozkaz króla, jaki gracz może wydać, to odesłanie go',
    },
    {
      id: 's12_last_words', objective: 'tut.s12.obj', hints: ['tut.s12.h1'], requires: ['s11_lullaby', 's11_go'],
      systems: ['rescue', 'dig'], minutes: [58, 61],
      levelPl: 'gracz zaznacza kafle ratunku bez głosu rozkazów (król przysypany, persona jeszcze nie przeszła); kwestie wołają Dzierżko i załoga',
      done: { t: 'all', of: [
        { t: 'event', event: 'digDone', where: NICHE, count: 2 },
        { t: 'event', event: 'dialogueEnded', match: { dialogue: 'tut_last_words' } },
      ] },
      choice: 'c_counsel',
      beats: [
        { on: 'start', lines: ['tut.s12.l1'] },
        { on: { t: 'event', event: 'digDone', where: NICHE, count: 2 }, lines: ['tut.s12.l2', 'tut.s12.l3', 'tut.s12.l4', 'tut.s12.l5', 'tut.s12.l6'] },
      ],
    },
    {
      id: 's13_funeral', objective: 'tut.s13.obj', hints: ['tut.s13.h1', 'tut.s13.h2'], requires: ['s12_last_words'],
      systems: ['dig', 'build'], minutes: [61, 66],
      onStart: [{ t: 'script', hook: 'tut_orders_silent', args: { on: false } }, { t: 'script', hook: 'tut_persona_switch' }],
      done: { t: 'all', of: [
        { t: 'event', event: 'digDone', where: 'grave_niche', count: 2 },
        { t: 'event', event: 'dialogueEnded', match: { dialogue: 'tut_funeral' } },
      ] },
      ending: 'e_successor',
      beats: [
        { on: 'start', lines: ['tut.s13.l1', 'tut.s13.l2'] },
        { on: { t: 'event', event: 'digDone', where: 'grave_niche', count: 2 }, lines: ['tut.s13.l3', 'tut.s13.l4', 'tut.s13.l5'] },
      ],
      levelPl: 'pierwszy rozkaz w nowym głosie: wykuć grób w niszy chóru; załoga odpowiada niepewnie („Tak… {steward}?”); każdy kładzie kamień; Dzierżko z Ósmą Szychtą niesie ciało',
    },
    {
      id: 's14_cut_prop', objective: 'tut.s14.obj', requires: ['s12_last_words'], optional: true, systems: ['cave_in'],
      done: { t: 'examined', evidence: 'ev_cut_prop' },
      beats: [{ on: 'complete', lines: ['tut.s14.l1'] }],
      levelPl: 'pień stempla nr 4 leży w rumoszu przy wyjściu; podświetlony dopiero po pogrzebie (nie rozprasza sceny śmierci)',
    },
  ],
  choices: [
    {
      id: 'c_lampbearer', prompt: 'tut.c.lampbearer.prompt',
      options: [
        { id: 'bogna', text: 'tut.c.lampbearer.bogna', reply: ['tut.c.lampbearer.bogna_r'], effects: [{ t: 'flag', flag: 'successor_origin', value: 1 }] },
        { id: 'radosz', text: 'tut.c.lampbearer.radosz', reply: ['tut.c.lampbearer.radosz_r'], effects: [{ t: 'flag', flag: 'successor_origin', value: 2 }, { t: 'trust', companion: 'dzierzko', delta: 5 }] },
        { id: 'wszebor', text: 'tut.c.lampbearer.wszebor', reply: ['tut.c.lampbearer.wszebor_r'], effects: [{ t: 'flag', flag: 'successor_origin', value: 3 }, { t: 'faction', faction: 'wardens', delta: 5 }] },
      ],
    },
    {
      id: 'c_beer', prompt: 'tut.c.beer.prompt',
      options: [
        { id: 'first_barrel', text: 'tut.c.beer.first', reply: ['tut.c.beer.first_r'], effects: [{ t: 'stat', stat: 'morale', delta: 3, days: 1 }] },
        { id: 'save_grain', text: 'tut.c.beer.save', reply: ['tut.c.beer.save_r'], effects: [{ t: 'flag', flag: 'tut_saved_grain', value: true }] },
      ],
    },
    {
      id: 'c_letter', prompt: 'tut.c.letter.prompt',
      options: [
        { id: 'truth', text: 'tut.c.letter.truth', reply: ['tut.c.letter.truth_r'], effects: [{ t: 'flag', flag: 'letter_tone', value: 1 }] },
        { id: 'tender', text: 'tut.c.letter.tender', reply: ['tut.c.letter.tender_r'], effects: [{ t: 'flag', flag: 'letter_tone', value: 2 }] },
        { id: 'come', text: 'tut.c.letter.come', reply: ['tut.c.letter.come_r'], effects: [{ t: 'flag', flag: 'letter_tone', value: 3 }] },
      ],
    },
    {
      id: 'c_go', prompt: 'tut.c.go.prompt',
      options: [{ id: 'go', text: 'tut.c.go.go', reply: ['tut.c.go.go_r'] }],
    },
    {
      id: 'c_counsel', prompt: 'tut.c.counsel.prompt',
      options: [
        { id: 'stone', text: 'tut.c.counsel.stone', reply: ['tut.c.counsel.last', 'tut.s12.l7'], effects: [{ t: 'flag', flag: 'king_counsel', value: 1 }] },
        { id: 'people', text: 'tut.c.counsel.people', reply: ['tut.c.counsel.last', 'tut.s12.l7'], effects: [{ t: 'flag', flag: 'king_counsel', value: 2 }] },
        { id: 'depth', text: 'tut.c.counsel.depth', reply: ['tut.c.counsel.last', 'tut.s12.l7'], effects: [{ t: 'flag', flag: 'king_counsel', value: 3 }] },
      ],
    },
  ],
  endings: [
    {
      id: 'e_successor',
      title: 'tut.e.title',
      summary: 'tut.e.summary',
      price: {
        text: 'tut.e.price',
        costs: [
          { t: 'npc', npc: 'gostomir', fate: 'dies' },
          { t: 'stat', stat: 'morale', delta: -10, days: 3 },
          { t: 'stat', stat: 'authority', delta: -20 },
        ],
      },
      effects: [
        { t: 'disc', disc: 'disc_shard_1', action: 'grant' },
        { t: 'unlock', questBuilding: 'kings_grave' },
        { t: 'chronicle', text: 'tut.chr.death' },
      ],
      graded: [
        { when: { t: 'metric', metric: 'escaped', cmp: '>=', value: 9 }, effects: [{ t: 'trust', companion: 'dzierzko', delta: 10 }, { t: 'flag', flag: 'tut_all_escaped', value: true }], chronicle: 'tut.chr.all_escaped' },
        { when: { t: 'metric', metric: 'died_in_hall', cmp: '>=', value: 1 }, effects: [{ t: 'flag', flag: 'shift_wall_names', value: true }], chronicle: 'tut.chr.some_died' },
      ],
      loyalty: [
        { companion: 'dzierzko', trust: 0, reaction: 'tut.e.dzierzko', when: 'always' },
      ],
      echoes: [
        { id: 'grave', kind: 'epitaph', designPl: 'Grób Króla w niszy chóru: stały punkt grodu; napis nadaje KM1 (Z1/Z2/Z3); w rocznicę zdarzenie „Król przemawia” z odłamka 1', texts: ['tut.epitaph.base'] },
        { id: 'song_gone', kind: 'audio', designPl: 'motyw Kołysanki Gostomira znika z muzyki grodu aż do pierwszego wyszkolonego śpiewaka; wraca w Akcie II jako akord Słupów (ta sama melodia — gracz ją rozpozna)' },
        { id: 'letter', kind: 'npc', designPl: 'list do Świętosławy (letter_tone) leży w jej rękach w „Woli Króla”: prawda → Z −10 na start i chłodny ton; czułość → Z +10, nie wie o następstwie; prośba → przyjeżdża dzień wcześniej, Z 0, jest gotowa słuchać' },
        { id: 'counsel', kind: 'finale_dialogue', designPl: 'rada króla (king_counsel) wraca jako ostatnia myśl Namiestnika przed Bramą Serca w KM5 i w zwrocie Aktu IV („głosem zawału był Gostomir”) — ten sam głos, który gracz przez godzinę był' },
      ],
      finalePl: 'W Akcie IV odłamek spowiedzi ujawnia, że Gostomir był najwyższym głosem chóru, który zawalił Bramę Popiołu; gracz grał nim przez godzinę, więc zwrot uderza w niego samego.',
    },
  ],
};
