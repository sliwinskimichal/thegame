/**
 * Quest contract (F2-6, writers' team v1). Quests, their texts, Memory Discs and Chronicle entries are plain
 * data validated by `questsCheck.ts` (run by tests/content/quests.test.ts).
 *
 * Rules the data must satisfy (QDD template, docs/narrative/04-quests.md):
 *  - every step is reachable from a start step; no cycles in `requires`;
 *  - milestone / recruitment / loyalty quests: a twist bound to a step, with at least one piece of evidence
 *    placed in a declared area; 2-3 mutually exclusive endings; every ending has a price (text + at least one
 *    cost effect), at least two echoes of two different kinds, and an immediate loyalty impact;
 *  - companions with expectations have a "failed expectation" reaction and consequence;
 *  - every quest uses colony systems (at least one step condition on buildings, stock, infrastructure,
 *    crafting or a simulation event) - no stand-alone minigames;
 *  - every player-facing string is a TextId resolved in the text tables (PL now, EN later).
 *
 * Dialogue style (owner's guideline 2026-12-05, binding for every text): a family of style inspired by the
 * dialogues of a well-known Polish dark-fantasy RPG - adult conversation, dry and earthy humour, irony and
 * banter even in grave scenes, vivid Polish with a miners' and Slavic folk colouring, swearing sparingly and in
 * character, every character in their own register (class, faction), short lines and retorts with subtext,
 * moral grey. Never quotes, names, characters or catchphrases from that game. Details and model exchanges:
 * docs/team/writers-team/BRIEFS.md section 2.
 *
 * Ids are stable snake_case (they end up in save files). Text ids are dotted: `<namespace>.<path>`.
 * Numbers here are design proposals; the systems-designer owns final values.
 */
import type { SimEvents } from '../sim/events';
import type { BiomeId } from './types';

// ------------------------------------------------------------------------------------------ who is who

export type CompanionId =
  | 'dzierzko'
  | 'wilga'
  | 'swietoslawa'
  | 'ludmir'
  | 'bolko'
  | 'mirosz'
  | 'iskra'
  | 'drahomira'
  | 'zarko';

export const COMPANION_IDS: readonly CompanionId[] = [
  'dzierzko', 'wilga', 'swietoslawa', 'ludmir', 'bolko', 'mirosz', 'iskra', 'drahomira', 'zarko',
];

/** The six factions of 01-world.md section 4 plus the outside powers. */
export type FactionId = 'crown' | 'scales' | 'wardens' | 'roots' | 'convent' | 'ashen' | 'riverland';

export const FACTION_IDS: readonly FactionId[] = ['crown', 'scales', 'wardens', 'roots', 'convent', 'ashen', 'riverland'];

/**
 * Who speaks a line. Companions, named NPCs (`NPCS` in questsNpcs.ts) and three special voices:
 * `player` = the current player persona (Gostomir in the tutorial, the successor afterwards; the quest's
 * `persona` decides), `narrator` = journal and chronicle voice, `crowd` = unnamed dwarves (barks).
 */
export type SpeakerId = CompanionId | 'player' | 'narrator' | 'crowd' | (string & {});

/** Whose voice the player is during a quest (owner's decision 2026-11-28: the player plays Gostomir). */
export type Persona = 'gostomir' | 'successor';

// ------------------------------------------------------------------------------------------ texts (i18n)

export type TextKind =
  | 'line' //       dialogue line (speaker required)
  | 'bark' //       short reaction, order acknowledgement, ambient line (speaker required)
  | 'order' //      the persona's voice when the player issues an order (speaker: player)
  | 'choice' //     a dialogue / decision option shown to the player
  | 'objective' //  journal objective (imperative, <= 80 chars)
  | 'hint' //       tutorial hint panel
  | 'narration' //  caption / scene text
  | 'journal' //    journal summary of a quest or ending
  | 'chronicle' //  Chronicle entry (past tense, third person)
  | 'disc' //       a line inside a Memory Disc projection
  | 'examine' //    text when the player examines an object (evidence)
  | 'epitaph' //    inscription (graves, Shift Wall)
  | 'title'; //     quest / ending / disc title

export type TextStatus = 'stub' | 'draft' | 'review' | 'final';

export interface TextEntry {
  kind: TextKind;
  speaker?: SpeakerId;
  /** Polish text (source language). `stub` entries may hold a placeholder starting with "TODO". */
  pl: string;
  /** English text; required once status is `final` (i18n PL/EN). */
  en?: string;
  /** Direction for voice, staging or animation (PL, never shown to the player). */
  dir?: string;
  status: TextStatus;
}

/** Text tables are keyed by TextId; every writer owns their own table file (questsText*.ts). */
export type TextTable = Readonly<Record<string, TextEntry>>;

export const TEXT_ID_RE = /^[a-z0-9_]+(\.[a-z0-9_]+)+$/;
/**
 * Variables allowed inside texts, filled in by the runtime: `{successor}` = the successor's name (chosen in the
 * tutorial), `{steward}` = the title "Namiestnik/Namiestniczka" in the right gender, `{colony}` = colony name.
 * Polish cases: `{successor.gen}`, `{steward.voc}` etc. (suffixes in TEXT_CASES; no suffix = nominative).
 */
export const TEXT_TOKENS: readonly string[] = ['successor', 'steward', 'colony'];
export const TEXT_CASES: readonly string[] = ['nom', 'gen', 'dat', 'acc', 'ins', 'loc', 'voc'];
/**
 * Gendered forms that depend on the successor (Polish verbs and adjectives): `[[masculine|feminine]]`,
 * e.g. "Dobrze [[zrobiłeś|zrobiłaś]]". The runtime picks the form from the successor's gender.
 */
export const GENDER_FORM_RE = /\[\[([^|\][]+)\|([^|\][]+)\]\]/g;
/** Soft limits checked by the validator (UI space). */
export const TEXT_LIMITS: Readonly<Partial<Record<TextKind, number>>> = {
  objective: 80,
  choice: 110,
  bark: 140,
  order: 90,
  title: 48,
  epitaph: 90,
};

// ------------------------------------------------------------------------------------------ events

/** Events the simulation already emits (src/sim/events.ts). */
export type SimEventName = keyof SimEvents;

/**
 * Events quests need that the simulation does not emit yet. Each is a request to the gameplay-programmer
 * (handoff note); the payload fields quests filter on are listed in `PLANNED_EVENT_FIELDS`.
 */
export type PlannedEventName =
  | 'buildingPlaced'
  | 'buildingCompleted'
  | 'infraBuilt'
  | 'recipeCrafted'
  | 'researchDone'
  | 'resourceDiscovered'
  | 'creatureKilled'
  | 'raidStarted'
  | 'raidRepelled'
  | 'nightBegan'
  | 'dawn'
  | 'areaEntered'
  | 'objectExamined'
  | 'songStarted'
  | 'songEnded'
  | 'discPlayed'
  | 'dialogueEnded'
  | 'hearthTalk'
  | 'dwarfEscaped'
  | 'needMet';

export const PLANNED_EVENT_FIELDS: Readonly<Record<PlannedEventName, readonly string[]>> = {
  buildingPlaced: ['building', 'level', 'x', 'y'],
  buildingCompleted: ['building', 'level', 'x', 'y'],
  infraBuilt: ['infra', 'x', 'y'],
  recipeCrafted: ['recipe', 'building', 'n'],
  researchDone: ['tech'],
  resourceDiscovered: ['resource'],
  creatureKilled: ['creature', 'x', 'y'],
  raidStarted: ['raid'],
  raidRepelled: ['raid', 'losses'],
  nightBegan: ['day'],
  dawn: ['day'],
  areaEntered: ['area', 'who'],
  objectExamined: ['object', 'area'],
  songStarted: ['song', 'singer', 'x', 'y'],
  songEnded: ['song', 'singer', 'heldSec', 'reason'],
  discPlayed: ['disc', 'where'],
  dialogueEnded: ['dialogue', 'choice'],
  hearthTalk: ['companion', 'topic'],
  dwarfEscaped: ['dwarf', 'area'],
  needMet: ['need', 'dwarf'],
};

export type QuestEventName = SimEventName | PlannedEventName;

/** Pieśni Kamienia (01-world.md section 7.1). */
export type SongId = 'listening' | 'warning' | 'lullaby' | 'key' | 'reading' | 'seal';

// ------------------------------------------------------------------------------------------ conditions

export type Cmp = '>=' | '<=' | '==';
export type StatId = 'authority' | 'awakening' | 'greed' | 'morale' | 'debtRate' | 'shiftBond';
export type Who = 'persona' | 'party' | 'any_dwarf' | CompanionId;

/** A condition evaluated by the quest runner; listens to game events and reads colony state. */
export type Cond =
  /** `count` (default 1) matching events since the step started; `where` limits x/y to a quest area. */
  | { t: 'event'; event: QuestEventName; where?: string; match?: Readonly<Record<string, string | number>>; count?: number }
  /** Colony stock (all stockpiles) holds at least n of a resource. */
  | { t: 'have'; item: string; n: number }
  /** n buildings of the type stand at least at `level` (optionally inside an area). */
  | { t: 'built'; building: string; level?: 1 | 2 | 3; n?: number; where?: string }
  /** n pieces of infrastructure stand (optionally inside an area). */
  | { t: 'infra'; id: string; n: number; where?: string }
  /** n crafts of a recipe completed since the step started. */
  | { t: 'crafted'; recipe: string; n: number }
  | { t: 'research'; tech: string }
  | { t: 'killed'; creature: string; n?: number }
  | { t: 'reach'; area: string; who: Who }
  | { t: 'examined'; evidence: string }
  | { t: 'step'; step: string }
  | { t: 'quest'; quest: string; ending?: string }
  | { t: 'flag'; flag: string; value?: number | boolean }
  | { t: 'stat'; stat: StatId; cmp: Cmp; value: number }
  | { t: 'trust'; companion: CompanionId; cmp: Cmp; value: number }
  | { t: 'faction'; faction: FactionId; cmp: Cmp; value: number }
  | { t: 'inParty'; companion: CompanionId }
  | { t: 'metric'; metric: string; cmp: Cmp; value: number }
  /** Seconds since the step started (game time, paused when the game is paused). */
  | { t: 'elapsed'; sec: number }
  | { t: 'all'; of: readonly Cond[] }
  | { t: 'any'; of: readonly Cond[] }
  | { t: 'not'; c: Cond };

/** Conditions that prove the quest is played through colony systems (rule 6). */
export const COLONY_CONDS: readonly Cond['t'][] = ['have', 'built', 'infra', 'crafted', 'research', 'event'];

/**
 * A number the quest runner tracks for graded outcomes (e.g. seconds the Lullaby was held, dwarves that
 * escaped). `sum` adds payload field `field` of matching events, `count` counts them, `max` keeps the maximum.
 */
export interface QuestMetric {
  id: string;
  agg: 'count' | 'sum' | 'max';
  event: QuestEventName;
  field?: string;
  match?: Readonly<Record<string, string | number>>;
  where?: string;
  designPl: string;
}

// ------------------------------------------------------------------------------------------ effects

export type LoyaltyState = 'none' | 'loyal' | 'broken';

export type Effect =
  | { t: 'trust'; companion: CompanionId; delta: number }
  | { t: 'loyalty'; companion: CompanionId; set: LoyaltyState }
  | { t: 'faction'; faction: FactionId; delta: number }
  /** `days` > 0 = temporary modifier. */
  | { t: 'stat'; stat: StatId; delta: number; days?: number }
  /** Negative n = the colony pays (taken from stock). */
  | { t: 'resource'; id: string; n: number }
  | { t: 'unlock'; building?: readonly [string, 1 | 2 | 3]; tech?: string; recipe?: string; infra?: string; questBuilding?: string }
  | { t: 'recruit'; companion: CompanionId }
  | { t: 'lose'; companion: CompanionId; how: 'leaves' | 'dies' | 'imprisoned' | 'delayed' }
  /** A named NPC dies or leaves the story. */
  | { t: 'npc'; npc: string; fate: 'dies' | 'leaves' | 'exiled' | 'hostile' | 'joins' }
  /** Ordinary colonists lost (n, or a metric-driven count resolved by the runner). */
  | { t: 'colonists'; delta: number }
  | { t: 'flag'; flag: string; value: number | boolean }
  | { t: 'chronicle'; text: string }
  | { t: 'disc'; disc: string; action: 'grant' | 'publish' | 'keep' | 'destroy' }
  /** Schedules a world event (raid, sabotage, visit) `inDays` later. */
  | { t: 'schedule'; event: string; inDays: number }
  /** Time the colony loses (stoppage, detour), in game days. */
  | { t: 'delay'; days: number }
  /** Script hook implemented by the gameplay-programmer (`hooks` list in the quest documents it). */
  | { t: 'script'; hook: string; args?: Readonly<Record<string, string | number | boolean>> };

/** Stats where a positive delta hurts the player (Awakening, greed, debt rate). */
export const STAT_BAD_WHEN_UP: ReadonlySet<StatId> = new Set<StatId>(['awakening', 'greed', 'debtRate']);

/** True when the effect is a cost for the player (used to verify every ending has a price). */
export function isCost(e: Effect): boolean {
  switch (e.t) {
    case 'trust':
    case 'faction':
      return e.delta < 0;
    case 'stat':
      return STAT_BAD_WHEN_UP.has(e.stat) ? e.delta > 0 : e.delta < 0;
    case 'resource':
    case 'colonists':
      return (e.t === 'resource' ? e.n : e.delta) < 0;
    case 'loyalty':
      return e.set === 'broken';
    case 'lose':
    case 'delay':
      return true;
    case 'npc':
      return e.fate !== 'joins';
    case 'disc':
      return e.action === 'destroy';
    default:
      return false;
  }
}

// ------------------------------------------------------------------------------------------ quest parts

export type QuestKind = 'tutorial' | 'milestone' | 'recruitment' | 'loyalty' | 'side';
/** 0 = tutorial, 1..5 = acts, 6 = after the game. */
export type Act = 0 | 1 | 2 | 3 | 4 | 5 | 6;

/** Colony systems a quest is built on (rule 6). The tutorial also uses them as "taught systems". */
export type SystemTag =
  | 'build'
  | 'dig'
  | 'haul'
  | 'storage'
  | 'light'
  | 'needs'
  | 'production'
  | 'ore_reading'
  | 'research'
  | 'night'
  | 'defense'
  | 'navigation'
  | 'supports'
  | 'cave_in'
  | 'rescue'
  | 'songs'
  | 'water'
  | 'trade'
  | 'debt'
  | 'hazard'
  | 'expedition'
  | 'council'
  | 'logistics';

/**
 * A named place the level designer creates (generator anchor or hand-built room). Sizes are working values
 * for the "scale verification" checkpoint - never baked into code (owner's scale rule, 2026-11-28).
 */
export interface QuestArea {
  id: string;
  biome: BiomeId;
  namePl: string;
  /** Layout brief for level-systems-designer: shape, props, light, hazards, working size. */
  layoutPl: string;
}

/** A physical object in the world that proves the twist (rule 1). */
export interface Evidence {
  id: string;
  /** Prop / object / item the level designer places (content id or a new prop id to be added). */
  object: string;
  area: string;
  /** Shown when examined (TextId, kind `examine`). */
  examine: string;
  /** Optional Chronicle entry written when examined (TextId, kind `chronicle`). */
  chronicle?: string;
  /** What the evidence proves (design note). */
  provesPl: string;
}

export interface QuestHook {
  apparentPl: string;
  realPl: string;
  /** Step during which the twist lands; the evidence is examinable from there on. */
  twistStep: string;
  evidence: readonly Evidence[];
}

export interface Stakes {
  personalPl: string;
  politicalPl: string;
}

/** A line or a short exchange played by the runner (TextIds in order). */
export interface Beat {
  /** When it plays: on step start, on completion, or when a condition becomes true during the step. */
  on: 'start' | 'complete' | Cond;
  lines: readonly string[];
  /** Effects applied when the beat plays (e.g. a script hook moving a character with the line). */
  effects?: readonly Effect[];
  /** Plays once per save (default true). */
  once?: boolean;
}

/**
 * A step of a quest. Runner semantics: a step starts when all `requires` are resolved (completed, or failed
 * with `onFail.goto`), or when a choice / failure jumps to it; parallel steps are allowed. The quest ends when
 * a step or a choice option leads to an ending.
 */
export interface QuestStep {
  id: string;
  /** Journal objective (TextId, kind `objective`). */
  objective: string;
  /** Tutorial hint panels (TextIds, kind `hint`). */
  hints?: readonly string[];
  /** Steps that must be complete first (all of them). Empty = a start step. */
  requires: readonly string[];
  /** Completion condition. */
  done: Cond;
  /** Optional failure: the runner applies `onFail`. */
  fail?: Cond;
  onFail?: { effects?: readonly Effect[]; goto?: string; ending?: string };
  onStart?: readonly Effect[];
  onComplete?: readonly Effect[];
  /** Choice presented when the step completes (id in `choices`). */
  choice?: string;
  /** Ending reached directly when the step completes (no choice). */
  ending?: string;
  optional?: boolean;
  beats?: readonly Beat[];
  /** Systems taught or exercised by this step. */
  systems: readonly SystemTag[];
  /** Pacing target, minutes from quest start [from, to] (tutorial beats, level design). */
  minutes?: readonly [number, number];
  /** Level-design brief for this step (PL). */
  levelPl?: string;
}

export interface ChoiceOption {
  id: string;
  /** TextId, kind `choice`. */
  text: string;
  /** Option shown only when true (greyed with `lockedHint` otherwise). */
  requires?: Cond;
  lockedHint?: string;
  effects?: readonly Effect[];
  /** Next step to unlock, or an ending. Exactly one of them (or neither for a flavour option). */
  goto?: string;
  ending?: string;
  /** Lines played after picking the option. */
  reply?: readonly string[];
}

export interface QuestChoice {
  id: string;
  /** TextId of the prompt line. */
  prompt: string;
  options: readonly ChoiceOption[];
  /** Seconds to decide (timed choice), otherwise the game waits. */
  timedSec?: number;
}

/** Immediate reaction of a companion to an ending (rule 4). */
export interface LoyaltyImpact {
  companion: CompanionId;
  trust: number;
  /** TextId (kind `line`, speaker = companion). */
  reaction: string;
  /** Applies only if the companion is in the party / recruited (default: recruited). */
  when?: 'inParty' | 'recruited' | 'always';
  /** Extra consequences (e.g. leaves the party until the next act). */
  effects?: readonly Effect[];
}

/** What a companion expects from the quest and what happens if the player lets them down (rule 4). */
export interface Expectation {
  companion: CompanionId;
  expectsPl: string;
  /** Endings that meet the expectation. */
  metBy: readonly string[];
  /** TextId spoken when let down. */
  letDown: string;
  consequence: readonly Effect[];
}

export type EchoKind =
  | 'npc' //             NPC behaviour change
  | 'chronicle' //       Chronicle entry
  | 'upgrade' //         unique upgrade / building / item
  | 'finale_dialogue' // changed lines in the finale
  | 'world_event' //     scheduled event
  | 'epitaph' //         inscription in the world
  | 'economy' //         prices, rates, production
  | 'audio' //           music / ambience layer
  | 'colony_ai'; //      what ordinary dwarves do (paths, needs)

export interface Echo {
  id: string;
  kind: EchoKind;
  designPl: string;
  effects?: readonly Effect[];
  /** Player-facing texts of the echo (TextIds). */
  texts?: readonly string[];
}

export interface Price {
  /** TextId (kind `journal`): the price as the journal states it. */
  text: string;
  /** At least one effect must be a cost (`isCost`). */
  costs: readonly Effect[];
}

export interface QuestEnding {
  id: string;
  title: string;
  /** TextId (kind `journal`). */
  summary: string;
  price: Price;
  effects?: readonly Effect[];
  loyalty: readonly LoyaltyImpact[];
  echoes: readonly Echo[];
  /**
   * Graded outcome: extra effects applied when `when` holds at the moment the ending resolves (checked in
   * order, all matching entries apply). Used where the player's performance scales the result (e.g. how many
   * dwarves escaped while the Lullaby was held) without changing which ending it is.
   */
  graded?: readonly { when: Cond; effects: readonly Effect[]; chronicle?: string }[];
  /** How it changes the finale (KM5), design note. */
  finalePl?: string;
}

export interface Quest {
  id: string;
  kind: QuestKind;
  act: Act;
  /** TextId (kind `title`). */
  title: string;
  persona: Persona;
  /** Who gives the quest (speaker id). */
  giver: SpeakerId;
  /** Companion whose recruitment / loyalty the quest is about. */
  companion?: CompanionId;
  biomes: readonly BiomeId[];
  areas: readonly QuestArea[];
  /** Pacing target in minutes [min, max]. */
  durationMin: readonly [number, number];
  party: { max: number; required?: readonly CompanionId[]; recommended?: readonly CompanionId[] };
  /** When the quest becomes available. */
  available: Cond;
  hook?: QuestHook;
  stakes?: Stakes;
  systems: readonly SystemTag[];
  metrics?: readonly QuestMetric[];
  steps: readonly QuestStep[];
  choices: readonly QuestChoice[];
  endings: readonly QuestEnding[];
  expectations?: readonly Expectation[];
  /** Script hooks this quest needs from the gameplay-programmer (name -> what it does). */
  hooks?: Readonly<Record<string, string>>;
  /** QDD source (doc path + section). */
  doc: string;
}

// ------------------------------------------------------------------------------------------ Memory Discs, Chronicle

export type DiscCategory = 'royal' | 'makers' | 'wardens' | 'ashen' | 'personal' | 'shard';

/** Planned totals (01-world.md section 9) + the 6 shards of Gostomir's disc. */
export const DISC_QUOTA: Readonly<Record<DiscCategory, number>> = {
  royal: 9,
  makers: 12,
  wardens: 12,
  ashen: 7,
  personal: 8,
  shard: 6,
};

export interface MemoryDisc {
  id: string;
  category: DiscCategory;
  /** TextId (kind `title`). */
  title: string;
  /** Who recorded it (speaker id) and when (years from the Return; negative = before). */
  recorder: SpeakerId;
  year: number;
  /** Where it lies (quest area id or a level-design placement note) and in which biome. */
  biome: BiomeId;
  placePl: string;
  /** What the projection shows (staging for VFX, PL). */
  visionPl: string;
  /** Lines of the projection (TextIds, kind `disc`). */
  lines: readonly string[];
  /** Chronicle entry written on first play (TextId). */
  chronicle: string;
  /** Can be published in the Krążnica (changes faction relations) or kept secret. */
  publish?: { effects: readonly Effect[]; keepEffects?: readonly Effect[] };
  /** Research nodes revealed (tech ids). */
  revealsTech?: readonly string[];
  /** Shards: index 1..6 in the confession. */
  shard?: number;
}

/** A Chronicle entry not tied to a quest effect (world events, anniversaries). */
export interface ChronicleEntry {
  id: string;
  text: string;
  /** Condition that writes the entry. */
  when: Cond;
}

// ------------------------------------------------------------------------------------------ the persona's voice

/** Player orders that get a spoken acknowledgement in the persona's voice ("rozkazy jako głos króla"). */
export type OrderKind = 'dig' | 'build' | 'haul' | 'support' | 'rescue' | 'cancel' | 'priority' | 'move' | 'stockpile' | 'song';

/**
 * Lines spoken when the player issues an order: Gostomir's in the tutorial, the successor's afterwards.
 * The runtime picks one at random (seeded) and never repeats the last 2. `when` narrows a set (e.g. at night,
 * under a failing roof, after the king's death).
 */
export interface OrderVoice {
  id: string;
  persona: Persona;
  order: OrderKind;
  when?: Cond;
  /** TextIds, kind `order`. */
  lines: readonly string[];
}

/** Named non-companion characters. */
export interface Npc {
  id: string;
  namePl: string;
  faction?: FactionId | 'eighth_shift' | 'none';
  rolePl: string;
  /** Act in which the character leaves the story (death etc.), if fixed by the campaign. */
  exitAct?: Act;
}
