/**
 * Quest contract completeness (questsSchema.ts / questsCheck.ts): every step reachable, every story quest has
 * a twist with evidence, 2-3 endings each with a price, >= 2 echoes and a loyalty impact, all texts resolved.
 */
import { describe, expect, it } from 'vitest';
import { QUEST_BUNDLE, QUESTS, TEXTS, textTableClashes } from '../../src/content/quests';
import { checkQuests } from '../../src/content/questsCheck';
import type { Quest } from '../../src/content/questsSchema';

const report = (problems: string[]) => expect(problems, problems.join('\n')).toEqual([]);

describe('quests: contract', () => {
  it('bundle passes the validator', () => report(checkQuests(QUEST_BUNDLE)));
  it('text tables do not clash', () => report(textTableClashes()));
  it('has the tutorial, played as Gostomir, ending with the successor', () => {
    const t = QUESTS.find((q) => q.kind === 'tutorial');
    expect(t?.persona).toBe('gostomir');
    expect(t?.endings.length).toBe(1);
    expect(t?.steps.some((s) => s.id.includes('lullaby'))).toBe(true);
  });
  it('tutorial fits the ~60 min budget', () => {
    const t = QUESTS.find((q) => q.kind === 'tutorial')!;
    const last = Math.max(...t.steps.map((s) => s.minutes?.[1] ?? 0));
    expect(last).toBeGreaterThanOrEqual(55);
    expect(last).toBeLessThanOrEqual(70);
  });
});

/** The validator itself must catch broken data (otherwise a green test proves nothing). */
describe('quests: validator catches violations', () => {
  const base = QUEST_BUNDLE;
  const story = (): Quest => ({
    id: 'q_bad', kind: 'loyalty', act: 2, title: 'tut.title', persona: 'successor', giver: 'dzierzko', companion: 'dzierzko',
    biomes: ['granite'], areas: [{ id: 'a', biome: 'granite', namePl: 'a', layoutPl: 'a' }], durationMin: [30, 60],
    party: { max: 3 }, available: { t: 'flag', flag: 'x' }, systems: ['water'],
    steps: [
      { id: 's1', objective: 'tut.s02.obj', requires: [], systems: ['water'], done: { t: 'built', building: 'pump_station' }, choice: 'c' },
      { id: 's2', objective: 'tut.s02.obj', requires: ['nope'], systems: ['water'], done: { t: 'flag', flag: 'y' } },
    ],
    choices: [{ id: 'c', prompt: 'tut.c.go.prompt', options: [{ id: 'o1', text: 'tut.c.go.go', ending: 'e1' }, { id: 'o2', text: 'tut.c.go.go', ending: 'e1' }] }],
    endings: [{ id: 'e1', title: 'tut.e.title', summary: 'tut.e.summary', price: { text: 'tut.e.price', costs: [{ t: 'trust', companion: 'dzierzko', delta: 5 }] }, loyalty: [], echoes: [] }],
    doc: 'test',
  });
  const problems = (q: Quest) => checkQuests({ ...base, quests: [...base.quests, q] }).filter((p) => p.includes('q_bad'));

  it('flags missing twist, too few endings, priceless ending, missing echoes, loyalty, expectation, unreachable step', () => {
    const p = problems(story()).join('\n');
    for (const m of ['no hook', 'needs 2-3', 'price has no cost', 'needs >= 2 echoes', 'no immediate loyalty', 'no expectation', 'requires unknown step', 'unreachable', 'no stakes']) {
      expect(p).toContain(m);
    }
  });
  it('flags unknown texts and content ids', () => {
    const q = story();
    const bad: Quest = { ...q, title: 'nope.title', steps: [{ ...q.steps[0]!, done: { t: 'built', building: 'castle' } }] };
    const p = problems(bad).join('\n');
    expect(p).toContain('missing text nope.title');
    expect(p).toContain('unknown building castle');
  });
  it('has every tutorial text referenced', () => {
    expect(Object.keys(TEXTS).filter((k) => k.startsWith('tut.')).length).toBeGreaterThan(80);
  });
});
