// W2 round 2: the simulation -> animation adapter on a REAL small colony (ColonySim with dig, haul,
// build, failing roofs) for ~30 s of game time at 60 render frames per second (3 per 20 Hz tick).
import { execFileSync } from 'node:child_process';
import { mkdtempSync } from 'node:fs';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { CHARACTER_SCALE } from '../../../src/render/characters/direction';
import { ColonySim } from '../../../src/sim/colony';
import { DS } from '../../../src/sim/dwarves';
import { resourceIndex } from '../../../src/sim/items';
import { M } from '../../../src/world/materials';
import { Animator } from '../../../src/render/anim/machine';
import { footPoints, pinnedIsToe } from '../../../src/render/anim/metrics';
import { SimAnimBridge } from '../../../src/render/anim/sim';
import { AS, BONE, MV, NOTIFY, type AnimNotify } from '../../../src/render/anim/types';
import { carve, slab } from '../../sim/helpers';
import { makeRig, ROLES } from './fixture';

const SAVED_SCALE = CHARACTER_SCALE.worldPerModel;
beforeAll(() => {
  CHARACTER_SCALE.worldPerModel = 1;
});
afterAll(() => {
  CHARACTER_SCALE.worldPerModel = SAVED_SCALE;
});

/** A hill with a terrace stockpile, wood, 8 dwarves; a pit, a shaft, a drift and a hall that fails. */
function colony() {
  const w = slab(64, 40, M.LIMESTONE, 8);
  for (let y = 24; y < 40; y++) for (let x = 0; x < 64; x++) w.mat[y * 64 + x] = w.bg[y * 64 + x] = M.GRANITE;
  carve(w, 2, 8, 9, 8);
  const c = new ColonySim(w, { seed: 7 });
  for (let k = 0; k < 8; k++) c.dwarves.spawn(12 + k * 2, 7);
  c.items.drop(3, 8, resourceIndex('wood'), 30);
  c.orderStockpile(4, 8, 9, 8);
  c.orderDig(20, 8, 29, 10);
  c.orderDig(34, 8, 35, 14);
  return c;
}

interface Run {
  c: ColonySim;
  bridge: SimAnimBridge;
  frames: number;
  mismatches: string[];
  nan: number;
  maxSlip: number;
  slipFrames: number;
  hits: { d: number; f: number; x: number; y: number }[];
  dones: { d: number; f: number; x: number; y: number }[];
  states: Set<number>;
  final: number[];
  /** Beard tip relative to the head: largest per-frame step and largest change of step (smoothness). */
  beardStep: number;
  beardJerk: number;
}

/** Animation states a sim state may show (plus the transient ones: landing, finishing a strike). */
function allowed(simState: number, move: number | null): number[] {
  const transient = [AS.LAND, AS.DIG, AS.BUILD, AS.STUNNED];
  if (simState === DS.BURIED || simState === DS.DEAD) return [AS.HIDDEN];
  if (simState === DS.STUNNED) return [AS.STUNNED];
  if (move !== null) {
    const byMove: Record<number, number> = {
      [MV.WALK_L]: AS.WALK,
      [MV.WALK_R]: AS.WALK,
      [MV.STEP_UL]: AS.LEDGE,
      [MV.STEP_UR]: AS.LEDGE,
      [MV.DROP_L]: AS.DROP,
      [MV.DROP_R]: AS.DROP,
      [MV.FALL]: AS.DROP,
      [MV.UP]: AS.CLIMB,
      [MV.DOWN]: AS.CLIMB,
      [MV.STAIR_UL]: AS.STAIRS,
      [MV.STAIR_UR]: AS.STAIRS,
      [MV.STAIR_DL]: AS.STAIRS,
      [MV.STAIR_DR]: AS.STAIRS,
      [MV.LINK]: AS.RIDE,
    };
    const s = byMove[move] ?? AS.WALK;
    return simState === DS.FLEE && s === AS.WALK ? [AS.FLEE] : [s, AS.LAND];
  }
  if (simState === DS.FLEE) return [AS.FLEE, AS.LAND];
  if (simState === DS.WORK) return [AS.DIG, AS.BUILD, AS.IDLE, ...transient];
  return [AS.IDLE, ...transient];
}

function run(seconds: number, k = 1): Run {
  const c = colony();
  const bridge = new SimAnimBridge(c, (d) => new Animator(makeRig(ROLES[d % 4]!, 100 + d), { viewYawDeg: 40, worldPerModel: k }));
  const r: Run = { c, bridge, frames: 0, mismatches: [], nan: 0, maxSlip: 0, slipFrames: 0, hits: [], dones: [], states: new Set(), final: [], beardStep: 0, beardJerk: 0 };
  const beardPrev: (number[] | null)[] = [];
  const beardVel: (number[] | null)[] = [];
  c.bus.on('digDone', (e) => r.dones.push({ d: e.worker, f: r.frames, x: e.x, y: e.y }));
  const notes: AnimNotify[] = [];
  const dt = 1 / 60;
  const heel = new Float64Array(3);
  const toe = new Float64Array(3);
  // per dwarf: last frame the anim state changed (blends settle in ~0.25 s), last pinned point, last edge speed
  const lastChange: number[] = [];
  const lastState: number[] = [];
  const prevPin: (number[] | null)[] = [];
  const ticks = Math.round(seconds * 20);
  for (let t = 0; t < ticks; t++) {
    c.step();
    bridge.afterTick();
    for (let sub = 0; sub < 3; sub++) {
      bridge.update(dt, sub / 3);
      r.frames++;
      for (let d = 0; d < c.dwarves.n; d++) {
        const an = bridge.animators[d] as Animator;
        const inp = bridge.inputs[d]!;
        if (!an.bones.every(Number.isFinite) || !an.placement.every(Number.isFinite)) r.nan++;
        // beard smoothness (R2.1: strands drawn along the hair must not jerk)
        if (an.state === AS.HIDDEN) beardPrev[d] = beardVel[d] = null;
        else {
          const b = an.bones;
          const rel = [0, 1, 2].map((k) => b[BONE.BEARD2 * 16 + 12 + k]! - b[BONE.HEAD * 16 + 12 + k]!);
          const p = beardPrev[d];
          if (p) {
            const v = rel.map((x, k) => x - p[k]!);
            r.beardStep = Math.max(r.beardStep, Math.hypot(...v));
            const pv = beardVel[d];
            if (pv) r.beardJerk = Math.max(r.beardJerk, Math.hypot(...v.map((x, k) => x - pv[k]!)));
            beardVel[d] = v;
          }
          beardPrev[d] = rel;
        }
        r.states.add(an.state);
        if (an.state !== lastState[d]) {
          lastState[d] = an.state;
          lastChange[d] = r.frames;
          prevPin[d] = null;
        }
        const ok = allowed(inp.sim, inp.edge ? inp.edge.move : null);
        if (!ok.includes(an.state) && r.mismatches.length < 20) r.mismatches.push(`f${r.frames} d${d} sim ${inp.sim} move ${inp.edge?.move ?? '-'} anim ${an.state}`);
        const n = an.drainNotifies(notes);
        for (let i = 0; i < n; i++) if (notes[i]!.kind === NOTIFY.DIG_HIT) r.hits.push({ d, f: r.frames, x: notes[i]!.x, y: notes[i]!.y });
        // planted feet on real walking paths (after the blend into the walk has settled)
        const e = inp.edge;
        if (an.state === AS.WALK && e && (e.move === MV.WALK_L || e.move === MV.WALK_R) && r.frames - (lastChange[d] ?? 0) > 18) {
          for (let s = 0; s < 2; s++) {
            const key = d * 2 + s;
            if (an.out.contact[s] !== 1) {
              prevPin[key] = null;
              continue;
            }
            footPoints(an, s, heel, toe);
            const toeNow = pinnedIsToe(an, s);
            const p = prevPin[key];
            if (p) {
              const speed = 1000 / e.durationMs; // tiles/s along the edge
              const v = Math.abs((toeNow ? toe[0]! - p[1]! : heel[0]! - p[0]!) / dt);
              r.maxSlip = Math.max(r.maxSlip, v / speed);
              r.slipFrames++;
            }
            prevPin[key] = [heel[0]!, toe[0]!];
          }
        } else {
          prevPin[d * 2] = prevPin[d * 2 + 1] = null;
        }
      }
    }
  }
  for (let d = 0; d < c.dwarves.n; d++) r.final.push(...Array.from((bridge.animators[d] as Animator).bones));
  return r;
}

describe('sim adapter on a real colony (~30 s of game time)', () => {
  const r = run(30);

  it('the colony really works and every dwarf is animated (no NaN)', () => {
    expect(r.c.sim.dig.stats.done).toBeGreaterThan(8);
    expect(r.c.dwarves.stats.jobs).toBeGreaterThan(10);
    expect(r.nan).toBe(0);
    expect(r.states.has(AS.WALK)).toBe(true);
    expect(r.states.has(AS.DIG)).toBe(true);
    expect(r.states.has(AS.IDLE)).toBe(true);
  });

  it('animation states follow the simulation states (table sim -> anim)', () => {
    expect(r.mismatches).toEqual([]);
  });

  it('planted feet stay put on real paths (slip < 2% of the edge speed)', () => {
    expect(r.slipFrames).toBeGreaterThan(200);
    expect(r.maxSlip).toBeLessThan(0.02);
  });

  it('a DIG_HIT lands on every dug tile before (or in the frame of) its digDone; the last hit is synced', () => {
    let missing = 0;
    const lags: number[] = [];
    for (const done of r.dones) {
      const onTile = r.hits.filter((h) => h.d === done.d && h.f <= done.f && h.x > done.x - 0.06 && h.x < done.x + 1.06 && h.y > -(done.y + 1) - 0.06 && h.y < -done.y + 0.06);
      if (!onTile.length) {
        missing++;
        continue;
      }
      lags.push((done.f - onTile[onTile.length - 1]!.f) / 60);
    }
    expect(r.dones.length).toBeGreaterThan(8);
    expect(missing).toBe(0);
    // the last strike falls within ~2 ticks of digDone
    lags.sort((a, b) => a - b);
    expect(lags[Math.floor(lags.length / 2)]!).toBeLessThan(0.12);
  });

  it('the beard moves smoothly (no jumps: per-frame step <= 0.05, change of step <= 0.06 model units)', () => {
    expect(r.beardStep).toBeLessThan(0.05);
    expect(r.beardJerk).toBeLessThan(0.06);
  });

  it('deterministic: the same colony and frames give bitwise the same bones', () => {
    const again = run(6);
    const first = run(6);
    expect(again.final).toEqual(first.final);
  });

  it('character scale 1.4: same colony, no NaN, no foot sliding', () => {
    const big = run(12, 1.4);
    expect(big.nan).toBe(0);
    expect(big.mismatches).toEqual([]);
    expect(big.maxSlip).toBeLessThan(0.02);
  });
});

describe('sim adapter: burial and rescue', () => {
  it('a buried dwarf is HIDDEN (no lamp) until rescued', () => {
    const c = colony();
    const bridge = new SimAnimBridge(c, (d) => new Animator(makeRig('hajer', d), { viewYawDeg: 40, worldPerModel: 1 }));
    for (let t = 0; t < 20; t++) {
      c.step();
      bridge.afterTick();
      bridge.update(1 / 20, 0);
    }
    // the test (not the adapter) plays the simulation's part: rubble over dwarf 0
    c.dwarves.state[0] = DS.BURIED;
    c.bus.emit('dwarfBuried', { dwarf: 0, x: 0, y: 0 });
    bridge.update(1 / 60, 0);
    expect(bridge.animators[0]!.state).toBe(AS.HIDDEN);
    expect(bridge.animators[0]!.lampWorld(new Float32Array(3), 0)).toBe(false);
    c.dwarves.state[0] = DS.IDLE;
    c.bus.emit('dwarfRescued', { dwarf: 0, x: 0, y: 0 });
    bridge.update(1 / 60, 0);
    expect(bridge.animators[0]!.state).toBe(AS.STUNNED);
    bridge.dispose();
  });
});

// Opt-in: ANIM_BENCH=1 npx vitest run tests/anim/rig/sim.test.ts -t benchmark --silent=false
describe.runIf(!!process.env.ANIM_BENCH)('benchmark on a real colony', () => {
  it('adapter + 200 animators per render frame (bundled, clean Node process)', () => {
    const require = createRequire(import.meta.url);
    const dir = mkdtempSync(join(tmpdir(), 'w2-simbench-'));
    const out = join(dir, 'simbench.mjs');
    const entry = fileURLToPath(new URL('./simbench.entry.ts', import.meta.url));
    execFileSync(process.execPath, [join(dirname(require.resolve('rolldown/package.json')), 'bin', 'cli.mjs'), entry, '--file', out, '--format', 'esm', '--platform', 'node'], { stdio: 'pipe' });
    const res = JSON.parse(execFileSync(process.execPath, [out], { encoding: 'utf8' }).trim().split('\n').pop()!) as { median: number; p95: number };
    console.log(`[bench] real colony, 200 dwarves: median ${res.median.toFixed(3)} ms, p95 ${res.p95.toFixed(3)} ms per frame`);
    expect(res.median).toBeLessThan(3);
  }, 120000);
});
