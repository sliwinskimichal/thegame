import { it } from 'vitest';
import { ColonySim } from '../../../src/sim/colony';
import { resourceIndex } from '../../../src/sim/items';
import { M } from '../../../src/world/materials';
import { Animator } from '../../../src/render/anim/machine';
import { footPoints, pinnedIsToe } from '../../../src/render/anim/metrics';
import { SimAnimBridge } from '../../../src/render/anim/sim';
import { AS, MV } from '../../../src/render/anim/types';
import { carve, slab } from '../../sim/helpers';
import { makeRig, ROLES } from './fixture';
it('slip probe', () => {
  const w = slab(64, 40, M.LIMESTONE, 8);
  for (let y = 24; y < 40; y++) for (let x = 0; x < 64; x++) w.mat[y * 64 + x] = w.bg[y * 64 + x] = M.GRANITE;
  carve(w, 2, 8, 9, 8);
  const c = new ColonySim(w, { seed: 7 });
  for (let k = 0; k < 8; k++) c.dwarves.spawn(12 + k * 2, 7);
  c.items.drop(3, 8, resourceIndex('wood'), 30);
  c.orderStockpile(4, 8, 9, 8);
  c.orderDig(20, 8, 29, 10); c.orderDig(34, 8, 35, 14);
  const bridge = new SimAnimBridge(c, (d) => new Animator(makeRig(ROLES[d % 4]!, 100 + d), { viewYawDeg: 40, worldPerModel: 1 }));
  const heel = new Float64Array(3), toe = new Float64Array(3);
  const prev: (number[] | null)[] = []; const last: number[] = []; const lastCh: number[] = [];
  let f = 0; let shown = 0;
  for (let t = 0; t < 600; t++) { c.step(); bridge.afterTick(); for (let sub = 0; sub < 3; sub++) { bridge.update(1 / 60, sub / 3); f++;
    for (let d = 0; d < c.dwarves.n; d++) { const an = bridge.animators[d] as Animator; const inp = bridge.inputs[d]!; const e = inp.edge;
      if (an.state !== last[d]) { last[d] = an.state; lastCh[d] = f; prev[d*2] = prev[d*2+1] = null; }
      if (an.state === AS.WALK && e && (e.move === MV.WALK_L || e.move === MV.WALK_R) && f - lastCh[d]! > 18) {
        for (let s = 0; s < 2; s++) { const key = d*2+s; if (an.out.contact[s] !== 1) { prev[key] = null; continue; }
          footPoints(an, s, heel, toe); const toeNow = pinnedIsToe(an, s); const p = prev[key];
          if (p) { const v = Math.abs((toeNow ? toe[0]! - p[1]! : heel[0]! - p[0]!) * 60) / (1000 / e.durationMs);
            if (v > 0.02 && shown++ < 12) console.log(`f${f} d${d} s${s} slip ${v.toFixed(3)} move ${e.move} t ${e.t.toFixed(3)} dur ${e.durationMs.toFixed(0)} facing ${inp.facing} carry ${inp.carry} phase ${an.phase.toFixed(3)} toe ${toeNow} sx ${an.placement[0]!.toFixed(3)} x ${an.placement[12]!.toFixed(3)}`); }
          prev[key] = [heel[0]!, toe[0]!]; } }
    } } }
});
