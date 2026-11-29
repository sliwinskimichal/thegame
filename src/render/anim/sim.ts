/**
 * Simulation -> animation adapter (owner: W2, round 2). READ-ONLY on the simulation: it never calls
 * a mutating method and never writes sim arrays. Every render frame it turns the colony state into
 * one `AnimInput` + `AnimEvent[]` per dwarf and drives that dwarf's animator.
 *
 *   ColonySim (20 Hz ticks)                       SimAnimBridge (render frames)
 *   Dwarves.state / job / carryN / pickSpeed  ->  AnimInput.sim, work, workX/Y, carry
 *   NavAgent.path.cells/moves/links, step,    ->  AnimInput.edge {move, from/to feet, t, durationMs,
 *     progress, speed; NavGrid.edgeCost               rows} with t extrapolated by `alpha`
 *   StructureSystem.dangerAt                  ->  AnimInput.danger
 *   SimEvents dig* / dwarfFell / dwarfBuried  ->  AnimEvent digStart / digCrack / digDone / digBlocked /
 *     / dwarfRescued / caveInWarning                 fell / buried / rescued / caveInWarning
 *   carryN 0 -> >0 / >0 -> 0                  ->  pickUp / putDown (covers hauls, build deliveries, drops)
 *
 * Coordinates: feet of a dwarf in nav cell (cx, cy) are at world X = cx + 0.5, Y = -(cy + 1)
 * (anim/types.ts conventions); a worked tile (tx, ty) has its centre at (tx + 0.5, -(ty + 0.5)).
 *
 * Dig sync (brief R2): while a dwarf digs, the time left until `digDone` is known from the dig system
 * ((required - progress) / (pickSpeed · workMul), rounded up to whole ticks). The adapter picks the
 * number of strikes still to come and sets the animator's playback rate within ±15% so the LAST
 * DIG_HIT lands in the frame of digDone (animators without `setTimeScale` simply play at rate 1).
 *
 * Frames vs ticks: call `afterTick()` once after every `ColonySim.step()` and `update(dt, alpha)` every
 * render frame, `alpha` in [0, 1) = time since the last tick / tick length.
 */
import { CONFIG, TICK_DT } from '../../config';
import { DWARF_STATS } from '../../content/dwarves';
import type { ColonySim } from '../../sim/colony';
import { JT } from '../../sim/jobs/types';
import { AGENT } from '../../sim/nav/follow';
import { SWING } from './clips/swing';
import { AS, CARRY, MV, SIM, WORK, type AnimEdge, type AnimEvent, type AnimInput, type DwarfAnimator } from './types';

export interface SimAnimOptions {
  /** CARRY.* used while dwarf d carries something (porters: CARRY.BACK). Default CARRY.HANSIM. */
  carryStyle?: (d: number) => number;
  /** Dwarves within this many tiles of a failing roof span get `caveInWarning` (default 3). */
  warnRadius?: number;
  /** Dig-cycle stretch allowed for the hit sync (default 0.15 = ±15%). */
  stretch?: number;
}

/** What the adapter reads from an animator besides the contract (our Animator has both). */
interface Steerable {
  setTimeScale?(r: number): void;
  readonly phase?: number;
}

const TICK_MS = 1000 / CONFIG.tickRate;

export class SimAnimBridge {
  readonly inputs: AnimInput[] = [];
  readonly events: AnimEvent[][] = [];
  /** Predicted seconds until digDone per dwarf (NaN when not digging) — tests and the report. */
  readonly digLeft: number[] = [];
  private readonly facing: (1 | -1)[] = [];
  private readonly prevCarry: number[] = [];
  private readonly edges: AnimEdge[] = [];
  private readonly offs: (() => void)[] = [];
  private readonly warnRadius: number;
  private readonly stretch: number;
  private readonly carryStyle: (d: number) => number;

  constructor(
    readonly colony: ColonySim,
    /** One animator per dwarf index (created lazily for dwarves spawned later). */
    private readonly make: (d: number) => DwarfAnimator,
    opts: SimAnimOptions = {},
    readonly animators: DwarfAnimator[] = [],
  ) {
    this.warnRadius = opts.warnRadius ?? 3;
    this.stretch = opts.stretch ?? 0.15;
    this.carryStyle = opts.carryStyle ?? (() => CARRY.HANDS);
    const bus = colony.bus;
    const q = (d: number, e: AnimEvent) => {
      this.ensure(d);
      this.events[d]!.push(e);
    };
    this.offs.push(
      bus.on('digStarted', (e) => q(e.worker, { type: 'digStart', x: e.x + 0.5, y: -(e.y + 0.5) })),
      bus.on('digCrack', (e) => q(e.worker, { type: 'digCrack', stage: e.stage })),
      bus.on('digDone', (e) => q(e.worker, { type: 'digDone' })),
      bus.on('digBlocked', (e) => q(e.worker, { type: 'digBlocked', reason: e.reason })),
      bus.on('dwarfFell', (e) => q(e.dwarf, { type: 'fell', rows: e.rows, damage: e.damage })),
      bus.on('dwarfBuried', (e) => q(e.dwarf, { type: 'buried' })),
      bus.on('dwarfRescued', (e) => q(e.dwarf, { type: 'rescued' })),
      bus.on('caveInWarning', (e) => {
        const dw = this.colony.dwarves;
        const w = this.colony.world.w;
        const seconds = e.ticksLeft / CONFIG.tickRate;
        for (let d = 0; d < dw.n; d++) {
          const st = dw.state[d];
          if (st === SIM.DEAD || st === SIM.BURIED) continue;
          const c = dw.agents[d]!.cell;
          const cx = c % w;
          const cy = (c - cx) / w;
          // under or next to the failing span: up to warnRadius tiles aside, a few rows below it
          if (cx < e.x0 - this.warnRadius || cx > e.x1 + this.warnRadius || cy < e.row || cy > e.row + 6) continue;
          q(d, { type: 'caveInWarning', x: (e.x0 + e.x1) * 0.5 + 0.5, y: -(e.row + 0.5), seconds });
        }
      }),
    );
  }

  /** Stop listening to the colony's events. */
  dispose(): void {
    for (const off of this.offs) off();
    this.offs.length = 0;
  }

  private ensure(d: number): void {
    while (this.inputs.length <= d) {
      const i = this.inputs.length;
      this.inputs.push({ sim: SIM.IDLE, x: 0, y: 0, facing: 1, edge: null, work: WORK.NONE, workX: Number.NaN, workY: Number.NaN, carry: CARRY.NONE, danger: 0 });
      this.events.push([]);
      this.digLeft.push(Number.NaN);
      this.facing.push(1);
      this.prevCarry.push(0);
      this.edges.push({ move: 0, fromX: 0, fromY: 0, toX: 0, toY: 0, t: 0, durationMs: 0, rows: 0 });
      if (!this.animators[i]) this.animators[i] = this.make(i);
    }
  }

  /** Call once after every ColonySim.step(): turns load changes into pick-up / put-down events. */
  afterTick(): void {
    const dw = this.colony.dwarves;
    for (let d = 0; d < dw.n; d++) {
      this.ensure(d);
      const c = dw.carryN[d]!;
      const p = this.prevCarry[d]!;
      if (p <= 0 && c > 0) this.events[d]!.push({ type: 'pickUp' });
      else if (p > 0 && c <= 0) this.events[d]!.push({ type: 'putDown' });
      this.prevCarry[d] = c;
    }
  }

  /** Build the inputs for this frame (alpha = time since the last tick in ticks, 0..1). */
  build(alpha: number): void {
    const col = this.colony;
    const dw = col.dwarves;
    const g = col.grid;
    const w = col.world.w;
    const b = col.board;
    const dig = col.sim.dig;
    for (let d = 0; d < dw.n; d++) {
      this.ensure(d);
      const inp = this.inputs[d]!;
      const st = dw.state[d]!;
      const a = dw.agents[d]!;
      const cell = a.cell;
      const cx = cell % w;
      const cy = (cell - cx) / w;
      inp.sim = st;
      inp.x = cx + 0.5;
      inp.y = -(cy + 1);
      inp.edge = null;
      // the edge being walked (moving dwarves only; t extrapolated within the tick)
      if ((st === SIM.GOTO || st === SIM.FLEE) && a.state === AGENT.MOVING && a.step + 1 < a.path.length) {
        const from = a.path.cells[a.step]!;
        const to = a.path.cells[a.step + 1]!;
        const mv = a.path.moves[a.step + 1]!;
        const link = a.path.links[a.step + 1]!;
        const cost = g.edgeCost(dw.p, from, to, mv, link);
        const speed = a.speed > 0 ? a.speed : 1;
        if (cost > 0 && Number.isFinite(cost)) {
          const e = this.edges[d]!;
          const fx = from % w;
          const fy = (from - fx) / w;
          const tx = to % w;
          const ty = (to - tx) / w;
          e.move = mv;
          e.fromX = fx + 0.5;
          e.fromY = -(fy + 1);
          e.toX = tx + 0.5;
          e.toY = -(ty + 1);
          const prog = a.progress + alpha * TICK_MS * speed;
          e.t = prog <= 0 ? 0 : prog >= cost ? 1 : prog / cost;
          e.durationMs = cost / speed;
          e.rows = mv === MV.DROP_L || mv === MV.DROP_R || mv === MV.FALL ? Math.max(1, ty - fy) : 0;
          inp.edge = e;
          if (tx !== fx) this.facing[d] = tx > fx ? 1 : -1;
        }
      }
      // work: the job's target tile while working (dig / build), haul and craft otherwise
      inp.work = WORK.NONE;
      inp.workX = Number.NaN;
      inp.workY = Number.NaN;
      this.digLeft[d] = Number.NaN;
      const s = dw.job[d] ? b.slot(dw.job[d]!) : -1;
      if (s >= 0) {
        const ti = b.target[s]!;
        const tx = ti % w;
        const ty = (ti - tx) / w;
        if (st === SIM.WORK) {
          const t = b.type[s];
          inp.work = t === JT.DIG ? WORK.DIG : t === JT.BUILD ? WORK.BUILD : WORK.HAUL;
          inp.workX = tx + 0.5;
          inp.workY = -(ty + 0.5);
          if (tx !== cx) this.facing[d] = tx > cx ? 1 : -1;
          if (t === JT.DIG) {
            const rate = dw.pickSpeed[d]! * DWARF_STATS.workMul;
            const left = dig.required(ti) - dig.progress[ti]!;
            if (rate > 0 && Number.isFinite(left)) {
              const ticks = Math.max(0, Math.ceil(left / (rate * TICK_DT) - 1e-9));
              this.digLeft[d] = Math.max(0, (ticks - alpha) * TICK_DT);
            }
          }
        }
      }
      inp.facing = this.facing[d]!;
      inp.carry = dw.carryN[d]! > 0 ? this.carryStyle(d) : CARRY.NONE;
      inp.danger = st === SIM.DEAD || st === SIM.BURIED ? 0 : col.sim.structure.dangerAt(cx, cy) ? 1 : 0;
    }
  }

  /** Build the inputs and advance every animator by dt seconds (events since the last frame). */
  update(dt: number, alpha: number): void {
    this.build(alpha);
    const n = this.colony.dwarves.n;
    for (let d = 0; d < n; d++) {
      const an = this.animators[d]!;
      const ev = this.events[d]!;
      this.steerDig(d, an as DwarfAnimator & Steerable);
      an.update(this.inputs[d]!, dt, ev.length ? ev : undefined);
      ev.length = 0;
    }
  }

  /**
   * Playback rate for the dig cycle: with `left` seconds until digDone, choose how many strikes are
   * still to come so that the rate stays within ±stretch, then land the last one on digDone.
   */
  private steerDig(d: number, an: DwarfAnimator & Steerable): void {
    if (!an.setTimeScale) return;
    const left = this.digLeft[d]!;
    if (!(left > 0) || an.state !== AS.DIG || an.phase === undefined) {
      an.setTimeScale(1);
      return;
    }
    const S = SWING.seconds;
    const p = an.phase;
    // nominal seconds until the next hit from the current phase
    let toHit = (SWING.hit - p) * S;
    if (toHit <= 1e-6) toHit += S;
    // the most strikes that can still land by digDone at a rate <= 1 + stretch; the rate then makes
    // the last one land on digDone (or as close as the -stretch bound allows, never after it)
    const lo = 1 - this.stretch;
    const hi = 1 + this.stretch;
    let k = Math.max(1, Math.floor((left * hi - toHit) / S) + 1);
    if (toHit + (k - 1) * S > left * hi) k = 1;
    const r = (toHit + (k - 1) * S) / left;
    an.setTimeScale(r < lo ? lo : r > hi ? hi : r);
  }
}

/** Map of sim states to animation states the adapter produces without edges (report table). */
export const SIM_TO_ANIM: Readonly<Record<number, string>> = {
  [SIM.IDLE]: 'IDLE (carry layer with a load)',
  [SIM.GOTO]: 'by edge move: WALK / LEDGE / DROP->LAND / CLIMB / STAIRS / RIDE; IDLE while waiting',
  [SIM.WORK]: 'DIG (dig job), BUILD (build job), IDLE (haul at the pile)',
  [SIM.FLEE]: 'FLEE (jog + shield on edges, cower on the spot)',
  [SIM.STUNNED]: 'STUNNED',
  [SIM.BURIED]: 'HIDDEN',
  [SIM.DEAD]: 'HIDDEN',
};
