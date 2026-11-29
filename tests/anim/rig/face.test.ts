// W2 round 2: the face reads in motion (head turned toward the camera over the torso), the climb
// glances back every second cycle, and the papercut option keeps body cards from turning edge-on.
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { CHARACTER_SCALE } from '../../../src/render/characters/direction';
import { Animator } from '../../../src/render/anim/machine';
import { baseInput } from '../../../src/render/anim/metrics';
import { BONE, CARRY, CLIP_IDS } from '../../../src/render/anim/types';
import { makeRig, ROLES } from './fixture';

const SAVED_SCALE = CHARACTER_SCALE.worldPerModel;
beforeAll(() => {
  CHARACTER_SCALE.worldPerModel = 1;
});
afterAll(() => {
  CHARACTER_SCALE.worldPerModel = SAVED_SCALE;
});

/** World z of a bone's forward axis (+X model): > 0 = turned toward the camera (+Z). */
function towardCamera(a: Animator, b: number): number {
  const m = a.placement;
  const B = a.bones;
  const x = B[b * 16]!;
  const y = B[b * 16 + 1]!;
  const z = B[b * 16 + 2]!;
  const wx = m[0]! * x + m[4]! * y + m[8]! * z;
  const wz = m[2]! * x + m[6]! * y + m[10]! * z;
  return Math.atan2(wz, Math.abs(wx));
}

describe('face in motion: the head turns 10–15° further toward the camera than the chest', () => {
  for (const clip of ['walk', 'carry', 'dig', 'build', 'jog'] as const) {
    it(clip, () => {
      for (const role of ROLES) {
        const a = new Animator(makeRig(role, 5), { viewYawDeg: 40 });
        const inp = baseInput();
        if (clip === 'carry') inp.carry = role === 'tragarz' ? CARRY.BACK : CARRY.HANDS;
        let sum = 0;
        const N = 16;
        for (let i = 0; i < N; i++) {
          a.pose(clip, i / N, inp);
          sum += towardCamera(a, BONE.HEAD) - towardCamera(a, BONE.CHEST);
        }
        const deg = (sum / N) * (180 / Math.PI);
        expect(deg, `${role} ${clip}`).toBeGreaterThan(9);
        expect(deg, `${role} ${clip}`).toBeLessThan(25);
      }
    });
  }

  it('climb: a glance back over the shoulder every second cycle', () => {
    const a = new Animator(makeRig('hajer'), { viewYawDeg: 40 });
    const turns: number[] = [];
    for (const y of [-6, -5.5]) {
      a.pose('climb', 0.5, baseInput(0.5, y));
      turns.push(towardCamera(a, BONE.HEAD) - towardCamera(a, BONE.CHEST));
    }
    // one cycle glances (head toward the camera), the next does not
    expect(Math.abs(turns[0]! - turns[1]!)).toBeGreaterThan(0.6);
  });
});

describe('papercut: body cards never turn edge-on (maxTwistDeg)', () => {
  it('with maxTwistDeg 60 every body bone keeps its card normal within 60° of the camera', () => {
    const opts = { viewYawDeg: 18, maxTwistDeg: 60 } as unknown as { viewYawDeg: number };
    const cosLim = Math.cos((60.5 * Math.PI) / 180);
    for (const role of ROLES) {
      const a = new Animator(makeRig(role, 2), opts);
      for (const clip of CLIP_IDS) {
        for (let i = 0; i < 8; i++) {
          a.pose(clip, i / 8, baseInput(0.5, -4));
          for (const b of [BONE.PELVIS, BONE.SPINE, BONE.CHEST, BONE.HEAD]) {
            // card normal = model +Z axis of the bone in world: its z component vs the camera
            const m = a.placement;
            const B = a.bones;
            const nx = B[b * 16 + 8]!;
            const ny = B[b * 16 + 9]!;
            const nz = B[b * 16 + 10]!;
            const wx = m[0]! * nx + m[4]! * ny + m[8]! * nz;
            const wz = m[2]! * nx + m[6]! * ny + m[10]! * nz;
            const c = wz / Math.hypot(wx, wz);
            expect(c, `${role} ${clip} ${i}/8 bone ${b}`).toBeGreaterThan(cosLim);
          }
        }
      }
    }
  });
});
