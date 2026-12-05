/**
 * Quest registry: every quest, text table, Memory Disc, Chronicle entry and NPC in one bundle.
 * Writers add their files here (one line each); tests/content/quests.test.ts validates the bundle.
 */
import { DISCS, TEXT_DISCS } from './questsDiscs';
import { NPCS } from './questsNpcs';
import type { QuestBundle } from './questsCheck';
import type { ChronicleEntry, Quest, TextTable } from './questsSchema';
import { TEXT_TUTORIAL } from './questsTextTutorial';
import { TUTORIAL } from './questsTutorial';
import { ORDER_VOICES, TEXT_VOICE } from './questsVoice';

export const QUESTS: readonly Quest[] = [TUTORIAL];

/** Chronicle entries written by world events rather than quest effects. */
export const CHRONICLE: readonly ChronicleEntry[] = [];

/** Merges text tables; a duplicate id is reported by `textTableClashes`. */
const TABLES: readonly TextTable[] = [TEXT_TUTORIAL, TEXT_DISCS, TEXT_VOICE];
export const TEXTS: TextTable = Object.assign({}, ...TABLES);
export const textTableClashes = (): string[] => {
  const seen = new Set<string>();
  const out: string[] = [];
  for (const t of TABLES) for (const id of Object.keys(t)) { if (seen.has(id)) out.push(id); seen.add(id); }
  return out;
};

/** Props quests place that are not content objects yet (request to level-systems-designer). */
export const NEW_PROPS: readonly string[] = ['cut_prop', 'rotten_prop', 'choir_rosette'];

export const QUEST_BUNDLE: QuestBundle = {
  quests: QUESTS, texts: TEXTS, discs: DISCS, chronicle: CHRONICLE, npcs: NPCS, orderVoices: ORDER_VOICES, newProps: NEW_PROPS,
};
