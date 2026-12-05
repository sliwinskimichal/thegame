/**
 * Named non-companion characters used as speakers and effect targets in quest data.
 * Source: docs/narrative/01-world.md, 02-campaign.md, 03-companions.md, 04-quests.md.
 * New characters need lead-narrative-designer approval (names are ours only).
 */
import type { Npc } from './questsSchema';

export const NPCS: readonly Npc[] = [
  { id: 'gostomir', namePl: 'Gostomir, Ostatni Pamiętający', faction: 'crown', rolePl: 'stary król; persona gracza w samouczku; ginie w zawale', exitAct: 0 },
  // Successor: one id, the name and origin are chosen in the tutorial (proposal: docs/narrative/quests/samouczek-gostomir.md).
  { id: 'successor', namePl: 'Uczeń Lampy (następca, przyszły Namiestnik)', faction: 'none', rolePl: 'niesie lampę króla w samouczku; po jego śmierci persona gracza' },
  { id: 'cichoslaw', namePl: 'brat Cichosław', faction: 'wardens', rolePl: 'Strażnik przy wyprawie, świadek ostatnich słów króla' },
  { id: 'gniewko', namePl: 'Gniewko Zastaw', faction: 'scales', rolePl: 'nadsztygar i mistrz zastawów Wagi' },
  { id: 'radko', namePl: 'Radko Zastaw', faction: 'scales', rolePl: 'syn Gniewka; zakłada Windykatorów (KM1 Z1)' },
  { id: 'hanek', namePl: 'zwiadowca Hanek', faction: 'scales', rolePl: 'zwiadowca opłacony za milczenie (KM1)' },
  { id: 'magda', namePl: 'Ślepa Magda', faction: 'none', rolePl: 'paserka, wychowała Bolka i Mirosza' },
  { id: 'stary_bor', namePl: 'Stary Bór', faction: 'roots', rolePl: 'zaginiony mistrz Wilgi' },
  { id: 'trybik', namePl: 'arcymistrz Trybik', faction: 'convent', rolePl: 'mistrz Iskry' },
  { id: 'ciszomir', namePl: 'Ciszomir', faction: 'wardens', rolePl: 'mistrz Drahomiry, głos wpleciony w pieczęć' },
  { id: 'popiela', namePl: 'Popiela', faction: 'ashen', rolePl: 'siostra Żarka' },
  { id: 'odzwierny', namePl: 'Odźwierny', faction: 'none', rolePl: 'ostatni Ociosany, strażnik Bramy Serca' },
  { id: 'matka_popielica', namePl: 'Matka Popielica', faction: 'ashen', rolePl: 'kapłanka Popielnych' },
  // Tutorial crew (names proposed by the quest-designer, to be approved by lead-narrative).
  { id: 'bogna', namePl: 'Bogna Hajerówna', faction: 'none', rolePl: 'wolna hajerka; kandydatka na Ucznia Lampy' },
  { id: 'radosz', namePl: 'Radosz z Ósmej', faction: 'eighth_shift', rolePl: 'zastawny z Ósmej Szychty; kandydat na Ucznia Lampy' },
  { id: 'wszebor', namePl: 'Wszebor, nowicjusz Chóru', faction: 'wardens', rolePl: 'nowicjusz Strażników z darem Nasłuchu; kandydat na Ucznia Lampy' },
  { id: 'warzyk', namePl: 'stary Warzyk', faction: 'none', rolePl: 'piwowar i kucharz wyprawy, urodzony na wygnaniu (ok. 268 lat), najstarszy przyjaciel króla; góry nie pamięta (komizm)' },
];
