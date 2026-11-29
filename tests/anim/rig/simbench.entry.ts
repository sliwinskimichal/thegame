// Benchmark entry (W2 round 2): 200 dwarves of a REAL colony driven through SimAnimBridge; times the
// adapter + animators per render frame (the sim tick itself is excluded). Prints one JSON line.
import { ColonySim } from '../../../src/sim/colony';
import { resourceIndex } from '../../../src/sim/items';
import { M } from '../../../src/world/materials';
import { Animator } from '../../../src/render/anim/machine';
import { SimAnimBridge } from '../../../src/render/anim/sim';
import { carve, slab } from '../../sim/helpers';
import { makeRig, ROLES } from './fixture';

const W = 240;
const w = slab(W, 48, M.LIMESTONE, 8);
for (let y = 30; y < 48; y++) for (let x = 0; x < W; x++) w.mat[y * W + x] = w.bg[y * W + x] = M.GRANITE;
carve(w, 2, 8, 12, 8);
const c = new ColonySim(w, { seed: 3 });
for (let k = 0; k < 200; k++) c.dwarves.spawn(14 + (k % 100) * 2, 7);
c.items.drop(3, 8, resourceIndex('wood'), 60);
c.orderStockpile(4, 8, 12, 8);
for (let x = 20; x < W - 20; x += 24) c.orderDig(x, 8, x + 8, 12);
const bridge = new SimAnimBridge(c, (d) => new Animator(makeRig(ROLES[d % 4]!, d + 1), { viewYawDeg: 40, worldPerModel: 1.4 }));
const frameTimes: number[] = [];
const states = new Map<number, number>();
for (let t = 0; t < 900; t++) {
  c.step();
  bridge.afterTick();
  for (let sub = 0; sub < 3; sub++) {
    const t0 = performance.now();
    bridge.update(1 / 60, sub / 3);
    const ms = performance.now() - t0;
    if (t >= 300) frameTimes.push(ms);
  }
  if (t === 899) for (const a of bridge.animators) states.set(a.state, (states.get(a.state) ?? 0) + 1);
}
frameTimes.sort((a, b) => a - b);
console.log(JSON.stringify({ median: frameTimes[frameTimes.length >> 1], p95: frameTimes[Math.floor(frameTimes.length * 0.95)], states: Object.fromEntries(states), jobs: c.dwarves.stats.jobs, dug: c.sim.dig.stats.done }));
