/**
 * Quest data validator: completeness rules of the quest contract (questsSchema.ts). Pure function that
 * returns a list of problems (empty = valid); tests/content/quests.test.ts asserts it is empty, and writers
 * can call it on their own tables while drafting.
 */
import { BUILDINGS, INFRASTRUCTURE } from './buildings';
import { RECIPES } from './recipes';
import { RES } from './resources';
import { CREATURES, OBJECTS } from './sources';
import { TECH_BY_ID } from './tech';
import {
  COLONY_CONDS, COMPANION_IDS, DISC_QUOTA, FACTION_IDS, PLANNED_EVENT_FIELDS, TEXT_ID_RE, TEXT_LIMITS, TEXT_TOKENS, TEXT_CASES, GENDER_FORM_RE, isCost,
} from './questsSchema';
import type {
  ChronicleEntry, Cond, Effect, MemoryDisc, Npc, OrderVoice, Quest, TextEntry, TextKind, TextTable,
} from './questsSchema';

export interface QuestBundle {
  quests: readonly Quest[];
  texts: TextTable;
  discs: readonly MemoryDisc[];
  chronicle: readonly ChronicleEntry[];
  npcs: readonly Npc[];
  orderVoices: readonly OrderVoice[];
  /** Props and objects that quests place but content does not define yet (requested from level design). */
  newProps: readonly string[];
}

const STORY_KINDS = new Set(['milestone', 'recruitment', 'loyalty']);
const SPEAKING_KINDS = new Set<TextKind>(['line', 'bark', 'order', 'disc']);
const SIM_EVENTS = new Set([
  'tileChanged', 'tileRevealed', 'propsRemoved', 'fluidChanged', 'fluidDisplaced', 'digStarted', 'digCrack',
  'digBlocked', 'digResumed', 'digDone', 'digLoot', 'supportPlaced', 'supportRemoved', 'caveInWarning',
  'caveInAverted', 'caveIn', 'buried', 'itemsDropped', 'itemsPicked', 'itemsStored', 'itemsBuried', 'jobOrdered',
  'jobClaimed', 'jobDone', 'jobCancelled', 'jobBlacklisted', 'jobReopened', 'dwarfSpawned', 'dwarfFell',
  'dwarfFled', 'dwarfBuried', 'dwarfRescued', 'dwarfDied',
]);

export function checkQuests(b: QuestBundle): string[] {
  const p: string[] = [];
  const used = new Set<string>();
  const npcIds = new Set(b.npcs.map((n) => n.id));
  const companions = new Set<string>(COMPANION_IDS);
  const factions = new Set<string>(FACTION_IDS);
  const buildings = new Set(BUILDINGS.map((x) => x.id));
  const infra = new Set(INFRASTRUCTURE.map((x) => x.id));
  const recipes = new Set(RECIPES.map((x) => x.id));
  const creatures = new Set(CREATURES.map((x) => x.id));
  const objects = new Set([...OBJECTS.map((x) => x.id), ...infra, ...b.newProps]);
  const questIds = new Set(b.quests.map((q) => q.id));
  const discIds = new Set(b.discs.map((d) => d.id));
  const isSpeaker = (s: string) => s === 'player' || s === 'narrator' || s === 'crowd' || companions.has(s) || npcIds.has(s);

  // ---- texts -----------------------------------------------------------------------------------
  for (const [id, t] of Object.entries(b.texts)) checkText(id, t, p, isSpeaker);
  const text = (where: string, id: string | undefined, kinds?: readonly TextKind[]) => {
    if (id === undefined) return;
    used.add(id);
    const t = b.texts[id];
    if (!t) p.push(`${where}: missing text ${id}`);
    else if (kinds && !kinds.includes(t.kind)) p.push(`${where}: text ${id} is ${t.kind}, expected ${kinds.join('|')}`);
  };

  // ---- unique ids --------------------------------------------------------------------------------
  dupes('quest', b.quests.map((q) => q.id), p);
  dupes('disc', b.discs.map((d) => d.id), p);
  dupes('npc', b.npcs.map((n) => n.id), p);
  dupes('chronicle', b.chronicle.map((c) => c.id), p);
  for (const n of b.npcs) if (companions.has(n.id)) p.push(`npc ${n.id}: clashes with a companion id`);

  // ---- quests ------------------------------------------------------------------------------------
  for (const q of b.quests) {
    const W = `quest ${q.id}`;
    const steps = new Map(q.steps.map((s) => [s.id, s]));
    const choices = new Map(q.choices.map((c) => [c.id, c]));
    const endings = new Set(q.endings.map((e) => e.id));
    const areas = new Set(q.areas.map((a) => a.id));
    const metrics = new Set((q.metrics ?? []).map((m) => m.id));
    const evidence = new Set((q.hook?.evidence ?? []).map((e) => e.id));
    dupes(`${W} step`, q.steps.map((s) => s.id), p);
    dupes(`${W} choice`, q.choices.map((c) => c.id), p);
    dupes(`${W} ending`, q.endings.map((e) => e.id), p);
    dupes(`${W} area`, q.areas.map((a) => a.id), p);

    text(W, q.title, ['title']);
    if (!isSpeaker(q.giver)) p.push(`${W}: unknown giver ${q.giver}`);
    if (q.companion && !companions.has(q.companion)) p.push(`${W}: unknown companion ${q.companion}`);
    if (q.persona === 'gostomir' && q.kind !== 'tutorial') p.push(`${W}: Gostomir persona only in the tutorial`);
    if (q.kind === 'tutorial' && q.persona !== 'gostomir') p.push(`${W}: the tutorial is played as Gostomir`);
    if ((q.kind === 'recruitment' || q.kind === 'loyalty') && !q.companion) p.push(`${W}: ${q.kind} needs a companion`);
    if (q.durationMin[0] <= 0 || q.durationMin[1] < q.durationMin[0]) p.push(`${W}: bad durationMin`);
    if (q.party.max < 0 || q.party.max > 3) p.push(`${W}: party.max must be 0..3 (steward + 3)`);
    if (q.systems.length === 0) p.push(`${W}: no colony systems`);
    if (q.steps.length === 0) p.push(`${W}: no steps`);

    const cond = (where: string, c: Cond) => checkCond(where, c, {
      p, steps, areas, metrics, evidence, questIds, companions, factions, buildings, infra, recipes, creatures,
      quests: b.quests,
    });
    const effects = (where: string, es: readonly Effect[] | undefined) => {
      for (const e of es ?? []) checkEffect(where, e, { p, text, companions, factions, npcIds, buildings, infra, recipes, discIds });
    };
    cond(`${W} available`, q.available);

    // steps: references, reachability (requires graph), choices and endings wiring
    const reachedEndings = new Set<string>();
    const usedChoices = new Set<string>();
    let colony = false;
    const gotoTargets = new Set<string>();
    for (const s of q.steps) {
      const S = `${W} step ${s.id}`;
      text(S, s.objective, ['objective']);
      for (const h of s.hints ?? []) text(S, h, ['hint']);
      for (const r of s.requires) if (!steps.has(r)) p.push(`${S}: requires unknown step ${r}`);
      cond(`${S} done`, s.done);
      if (s.fail) cond(`${S} fail`, s.fail);
      if (s.fail && !s.onFail) p.push(`${S}: fail without onFail`);
      if (s.onFail?.goto) { gotoTargets.add(s.onFail.goto); if (!steps.has(s.onFail.goto)) p.push(`${S}: onFail.goto unknown ${s.onFail.goto}`); }
      if (s.onFail?.ending) { reachedEndings.add(s.onFail.ending); if (!endings.has(s.onFail.ending)) p.push(`${S}: onFail.ending unknown`); }
      effects(`${S} onStart`, s.onStart);
      effects(`${S} onComplete`, s.onComplete);
      effects(`${S} onFail`, s.onFail?.effects);
      if (s.choice) { usedChoices.add(s.choice); if (!choices.has(s.choice)) p.push(`${S}: unknown choice ${s.choice}`); }
      if (s.ending) { reachedEndings.add(s.ending); if (!endings.has(s.ending)) p.push(`${S}: unknown ending ${s.ending}`); }
      if (s.systems.length === 0) p.push(`${S}: no systems`);
      for (const bt of s.beats ?? []) {
        if (typeof bt.on === 'object') cond(`${S} beat`, bt.on);
        if (bt.lines.length === 0) p.push(`${S}: empty beat`);
        for (const l of bt.lines) text(`${S} beat`, l);
        effects(`${S} beat`, bt.effects);
      }
      if (walk(s.done).some((c) => COLONY_CONDS.includes(c.t))) colony = true;
    }
    if (!colony) p.push(`${W}: no step is completed through colony systems (rule 6)`);

    for (const c of q.choices) {
      const C = `${W} choice ${c.id}`;
      if (!usedChoices.has(c.id)) p.push(`${C}: never presented by a step`);
      text(C, c.prompt);
      if (c.options.length < 2 && q.kind !== 'tutorial') p.push(`${C}: fewer than 2 options`);
      dupes(`${C} option`, c.options.map((o) => o.id), p);
      for (const o of c.options) {
        const O = `${C} option ${o.id}`;
        text(O, o.text, ['choice']);
        if (o.requires) cond(`${O} requires`, o.requires);
        if (o.requires && !o.lockedHint && q.kind !== 'tutorial') p.push(`${O}: gated option without lockedHint`);
        if (o.lockedHint) text(O, o.lockedHint);
        if (o.goto && o.ending) p.push(`${O}: both goto and ending`);
        if (o.goto) { gotoTargets.add(o.goto); if (!steps.has(o.goto)) p.push(`${O}: goto unknown step ${o.goto}`); }
        if (o.ending) { reachedEndings.add(o.ending); if (!endings.has(o.ending)) p.push(`${O}: unknown ending ${o.ending}`); }
        for (const r of o.reply ?? []) text(`${O} reply`, r);
        effects(O, o.effects);
      }
    }

    // Reachability: start steps have no requires; a step is reachable when all its requires are reachable,
    // or when a choice / failure jumps to it (branch steps).
    const reach = new Set<string>();
    let grew = true;
    while (grew) {
      grew = false;
      for (const s of q.steps) {
        if (reach.has(s.id)) continue;
        const ok = s.requires.length === 0 ? !isBranchOnly(s.id, q) : s.requires.every((r) => reach.has(r));
        if (ok || gotoTargets.has(s.id)) { reach.add(s.id); grew = true; }
      }
    }
    for (const s of q.steps) if (!reach.has(s.id)) p.push(`${W} step ${s.id}: unreachable`);
    if (hasCycle(q)) p.push(`${W}: cycle in step requires`);
    for (const e of q.endings) if (!reachedEndings.has(e.id)) p.push(`${W} ending ${e.id}: unreachable`);

    // story rules
    const story = STORY_KINDS.has(q.kind);
    if (story) {
      if (q.endings.length < 2 || q.endings.length > 3) p.push(`${W}: needs 2-3 mutually exclusive endings (has ${q.endings.length})`);
      if (!q.hook) p.push(`${W}: no hook (apparent goal / twist / real goal)`);
      if (!q.stakes) p.push(`${W}: no stakes`);
    } else if (q.endings.length < 1) p.push(`${W}: no ending`);
    if (q.hook) {
      if (!steps.has(q.hook.twistStep)) p.push(`${W}: twistStep unknown ${q.hook.twistStep}`);
      if (q.hook.evidence.length === 0) p.push(`${W}: twist without evidence`);
      for (const e of q.hook.evidence) {
        const E = `${W} evidence ${e.id}`;
        if (!areas.has(e.area)) p.push(`${E}: unknown area ${e.area}`);
        if (!objects.has(e.object) && !RES.has(e.object)) p.push(`${E}: unknown object ${e.object} (add to newProps)`);
        text(E, e.examine, ['examine']);
        text(E, e.chronicle, ['chronicle']);
        if (!e.provesPl.trim()) p.push(`${E}: provesPl empty`);
      }
    }
    for (const m of q.metrics ?? []) {
      if (!SIM_EVENTS.has(m.event) && !(m.event in PLANNED_EVENT_FIELDS)) p.push(`${W} metric ${m.id}: unknown event`);
      if (m.agg !== 'count' && !m.field) p.push(`${W} metric ${m.id}: ${m.agg} needs a field`);
      if (m.where && !areas.has(m.where)) p.push(`${W} metric ${m.id}: unknown area`);
    }
    for (const e of q.endings) {
      const N = `${W} ending ${e.id}`;
      text(N, e.title, ['title']);
      text(N, e.summary, ['journal']);
      text(N, e.price.text, ['journal']);
      effects(`${N} price`, e.price.costs);
      effects(N, e.effects);
      for (const g of e.graded ?? []) {
        cond(`${N} graded`, g.when);
        effects(`${N} graded`, g.effects);
        text(`${N} graded`, g.chronicle, ['chronicle']);
      }
      if (!e.price.costs.some(isCost)) p.push(`${N}: price has no cost effect`);
      const echoMin = story ? 2 : 1;
      if (e.echoes.length < echoMin) p.push(`${N}: needs >= ${echoMin} echoes`);
      if (story && new Set(e.echoes.map((x) => x.kind)).size < 2) p.push(`${N}: echoes must be of 2 different kinds`);
      dupes(`${N} echo`, e.echoes.map((x) => x.id), p);
      for (const x of e.echoes) {
        if (!x.designPl.trim()) p.push(`${N} echo ${x.id}: designPl empty`);
        effects(`${N} echo ${x.id}`, x.effects);
        for (const t of x.texts ?? []) text(`${N} echo ${x.id}`, t);
      }
      if (story && e.loyalty.length === 0) p.push(`${N}: no immediate loyalty impact`);
      for (const l of e.loyalty) {
        if (!companions.has(l.companion)) p.push(`${N}: loyalty unknown companion ${l.companion}`);
        text(`${N} loyalty ${l.companion}`, l.reaction, ['line', 'bark']);
        const t = b.texts[l.reaction];
        if (t && t.speaker !== l.companion) p.push(`${N}: reaction ${l.reaction} not spoken by ${l.companion}`);
        effects(`${N} loyalty`, l.effects);
      }
    }
    if (story && q.companion) {
      const ex = q.expectations ?? [];
      if (!ex.some((x) => x.companion === q.companion)) p.push(`${W}: no expectation for ${q.companion} (rule 4)`);
    }
    for (const x of q.expectations ?? []) {
      const X = `${W} expectation ${x.companion}`;
      for (const m of x.metBy) if (!endings.has(m)) p.push(`${X}: unknown ending ${m}`);
      if (x.metBy.length >= q.endings.length) p.push(`${X}: every ending meets it - no way to let down`);
      text(X, x.letDown, ['line', 'bark']);
      if (!x.consequence.some(isCost)) p.push(`${X}: letting down has no cost`);
      effects(X, x.consequence);
    }
  }

  // ---- discs -------------------------------------------------------------------------------------
  const perCat: Record<string, number> = {};
  const shards = new Set<number>();
  for (const d of b.discs) {
    const D = `disc ${d.id}`;
    perCat[d.category] = (perCat[d.category] ?? 0) + 1;
    text(D, d.title, ['title']);
    text(D, d.chronicle, ['chronicle']);
    if (!isSpeaker(d.recorder)) p.push(`${D}: unknown recorder ${d.recorder}`);
    if (d.lines.length === 0) p.push(`${D}: no lines`);
    for (const l of d.lines) text(D, l, ['disc']);
    for (const t of d.revealsTech ?? []) if (!TECH_BY_ID.has(t)) p.push(`${D}: unknown tech ${t}`);
    if (d.category === 'shard') {
      if (!d.shard || d.shard < 1 || d.shard > 6) p.push(`${D}: shard index 1..6`);
      else if (shards.has(d.shard)) p.push(`${D}: duplicate shard ${d.shard}`);
      else shards.add(d.shard);
    }
    for (const e of [...(d.publish?.effects ?? []), ...(d.publish?.keepEffects ?? [])]) {
      checkEffect(D, e, { p, text, companions, factions, npcIds, buildings, infra, recipes, discIds });
    }
  }
  for (const [cat, n] of Object.entries(perCat)) {
    const quota = DISC_QUOTA[cat as keyof typeof DISC_QUOTA];
    if (n > quota) p.push(`discs: ${n} ${cat} discs exceed the quota ${quota} (01-world.md section 9)`);
  }

  // ---- chronicle -----------------------------------------------------------------------------------
  for (const c of b.chronicle) {
    text(`chronicle ${c.id}`, c.text, ['chronicle']);
    checkCond(`chronicle ${c.id}`, c.when, {
      p, steps: new Map(), areas: new Set(), metrics: new Set(), evidence: new Set(), questIds, companions, factions,
      buildings, infra, recipes, creatures, quests: b.quests, global: true,
    });
  }

  // ---- the persona's voice ----------------------------------------------------------------------------
  dupes('order voice', b.orderVoices.map((v) => v.id), p);
  for (const v of b.orderVoices) {
    if (v.lines.length < 3) p.push(`order voice ${v.id}: fewer than 3 lines (repetition)`);
    for (const l of v.lines) text(`order voice ${v.id}`, l, ['order']);
  }

  // ---- orphans: every text belongs to something ---------------------------------------------------
  for (const id of Object.keys(b.texts)) if (!used.has(id)) p.push(`text ${id}: not referenced by any quest, disc or chronicle`);
  return p;
}

// ---------------------------------------------------------------------------------------------- helpers

function dupes(what: string, ids: readonly string[], p: string[]): void {
  const seen = new Set<string>();
  for (const id of ids) {
    if (seen.has(id)) p.push(`${what}: duplicate id ${id}`);
    seen.add(id);
  }
}

function checkText(id: string, t: TextEntry, p: string[], isSpeaker: (s: string) => boolean): void {
  if (!TEXT_ID_RE.test(id)) p.push(`text ${id}: bad id (dotted snake_case)`);
  if (!t.pl.trim()) p.push(`text ${id}: empty pl`);
  if (SPEAKING_KINDS.has(t.kind) && !t.speaker) p.push(`text ${id}: ${t.kind} needs a speaker`);
  if (t.kind === 'order' && t.speaker !== 'player') p.push(`text ${id}: orders are spoken by the player persona`);
  if (t.speaker && !isSpeaker(t.speaker)) p.push(`text ${id}: unknown speaker ${t.speaker}`);
  if (t.status === 'final' && !t.en) p.push(`text ${id}: final text needs en`);
  if (t.status !== 'stub' && /^TODO/i.test(t.pl)) p.push(`text ${id}: placeholder in a ${t.status} text`);
  for (const m of `${t.pl} ${t.en ?? ''}`.matchAll(/\{([^}]*)\}/g)) {
    const [tok, cas, extra] = m[1]!.split('.');
    if (!TEXT_TOKENS.includes(tok!) || extra !== undefined || (cas !== undefined && !TEXT_CASES.includes(cas))) {
      p.push(`text ${id}: unknown token {${m[1]}}`);
    }
  }
  if (/\[\[|\]\]/.test(t.pl.replace(GENDER_FORM_RE, ''))) p.push(`text ${id}: malformed [[m|f]] form`);
  const lim = TEXT_LIMITS[t.kind];
  if (lim && t.status !== 'stub' && t.pl.length > lim) p.push(`text ${id}: ${t.pl.length} chars > ${lim} for ${t.kind}`);
}

/** All leaf conditions of a condition tree. */
export function walk(c: Cond): Cond[] {
  if (c.t === 'all' || c.t === 'any') return c.of.flatMap(walk);
  if (c.t === 'not') return walk(c.c);
  return [c];
}

interface CondCtx {
  p: string[];
  steps: ReadonlyMap<string, unknown>;
  areas: ReadonlySet<string>;
  metrics: ReadonlySet<string>;
  evidence: ReadonlySet<string>;
  questIds: ReadonlySet<string>;
  companions: ReadonlySet<string>;
  factions: ReadonlySet<string>;
  buildings: ReadonlySet<string>;
  infra: ReadonlySet<string>;
  recipes: ReadonlySet<string>;
  creatures: ReadonlySet<string>;
  quests: readonly Quest[];
  global?: boolean;
}

function checkCond(where: string, root: Cond, x: CondCtx): void {
  const bad = (m: string) => x.p.push(`${where}: ${m}`);
  const area = (a: string | undefined) => { if (a !== undefined && !x.global && !x.areas.has(a)) bad(`unknown area ${a}`); };
  for (const c of walk(root)) {
    switch (c.t) {
      case 'event':
        if (!SIM_EVENTS.has(c.event) && !(c.event in PLANNED_EVENT_FIELDS)) bad(`unknown event ${c.event}`);
        area(c.where);
        if (c.match && c.event in PLANNED_EVENT_FIELDS) {
          const fields = PLANNED_EVENT_FIELDS[c.event as keyof typeof PLANNED_EVENT_FIELDS];
          for (const k of Object.keys(c.match)) if (!fields.includes(k)) bad(`event ${c.event} has no field ${k}`);
        }
        break;
      case 'have': if (!RES.has(c.item)) bad(`unknown resource ${c.item}`); break;
      case 'built': if (!x.buildings.has(c.building)) bad(`unknown building ${c.building}`); area(c.where); break;
      case 'infra': if (!x.infra.has(c.id)) bad(`unknown infrastructure ${c.id}`); area(c.where); break;
      case 'crafted': if (!x.recipes.has(c.recipe)) bad(`unknown recipe ${c.recipe}`); break;
      case 'research': if (!TECH_BY_ID.has(c.tech)) bad(`unknown tech ${c.tech}`); break;
      case 'killed': if (!x.creatures.has(c.creature)) bad(`unknown creature ${c.creature}`); break;
      case 'reach':
        area(c.area);
        if (!['persona', 'party', 'any_dwarf'].includes(c.who) && !x.companions.has(c.who)) bad(`unknown who ${c.who}`);
        break;
      case 'examined': if (!x.global && !x.evidence.has(c.evidence)) bad(`unknown evidence ${c.evidence}`); break;
      case 'step': if (!x.global && !x.steps.has(c.step)) bad(`unknown step ${c.step}`); break;
      case 'quest': {
        if (!x.questIds.has(c.quest)) bad(`unknown quest ${c.quest}`);
        const q = x.quests.find((qq) => qq.id === c.quest);
        if (q && c.ending && !q.endings.some((e) => e.id === c.ending)) bad(`quest ${c.quest} has no ending ${c.ending}`);
        break;
      }
      case 'trust': case 'inParty': if (!x.companions.has(c.companion)) bad(`unknown companion ${c.companion}`); break;
      case 'faction': if (!x.factions.has(c.faction)) bad(`unknown faction ${c.faction}`); break;
      case 'metric': if (!x.global && !x.metrics.has(c.metric)) bad(`unknown metric ${c.metric}`); break;
      case 'elapsed': if (c.sec <= 0) bad('elapsed must be > 0'); break;
      default: break;
    }
  }
}

interface EffectCtx {
  p: string[];
  text: (where: string, id: string | undefined, kinds?: readonly TextKind[]) => void;
  companions: ReadonlySet<string>;
  factions: ReadonlySet<string>;
  npcIds: ReadonlySet<string>;
  buildings: ReadonlySet<string>;
  infra: ReadonlySet<string>;
  recipes: ReadonlySet<string>;
  discIds: ReadonlySet<string>;
}

function checkEffect(where: string, e: Effect, x: EffectCtx): void {
  const bad = (m: string) => x.p.push(`${where}: ${m}`);
  switch (e.t) {
    case 'trust': case 'loyalty': case 'recruit': case 'lose':
      if (!x.companions.has(e.companion)) bad(`unknown companion ${e.companion}`);
      break;
    case 'faction': if (!x.factions.has(e.faction)) bad(`unknown faction ${e.faction}`); break;
    case 'resource': if (!RES.has(e.id)) bad(`unknown resource ${e.id}`); break;
    case 'unlock':
      if (e.building && !x.buildings.has(e.building[0])) bad(`unknown building ${e.building[0]}`);
      if (e.tech && !TECH_BY_ID.has(e.tech)) bad(`unknown tech ${e.tech}`);
      if (e.recipe && !x.recipes.has(e.recipe)) bad(`unknown recipe ${e.recipe}`);
      if (e.infra && !x.infra.has(e.infra)) bad(`unknown infrastructure ${e.infra}`);
      break;
    case 'npc': if (!x.npcIds.has(e.npc)) bad(`unknown npc ${e.npc}`); break;
    case 'chronicle': x.text(where, e.text, ['chronicle']); break;
    case 'disc': if (!x.discIds.has(e.disc)) bad(`unknown disc ${e.disc}`); break;
    case 'delay': if (e.days <= 0) bad('delay must be > 0'); break;
    case 'schedule': if (e.inDays < 0) bad('schedule inDays < 0'); break;
    default: break;
  }
}

/** A step with no requires that is only meant to be entered by a choice / failure jump. */
function isBranchOnly(id: string, q: Quest): boolean {
  return q.choices.some((c) => c.options.some((o) => o.goto === id)) || q.steps.some((s) => s.onFail?.goto === id);
}

function hasCycle(q: Quest): boolean {
  const req = new Map(q.steps.map((s) => [s.id, s.requires]));
  const state = new Map<string, number>();
  const visit = (id: string): boolean => {
    const st = state.get(id);
    if (st === 1) return true;
    if (st === 2) return false;
    state.set(id, 1);
    for (const r of req.get(id) ?? []) if (req.has(r) && visit(r)) return true;
    state.set(id, 2);
    return false;
  };
  return q.steps.some((s) => visit(s.id));
}
