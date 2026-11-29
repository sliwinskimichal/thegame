// W2 round 2: rest joints measured on a drawing (art-gornik path) differ from referenceJoints: other
// limb lengths, a knee and an elbow already bent in the rest pose, a bigger head. The rig derives every
// length from RigInput.rest, so walking, climbing and digging must still hold their criteria.
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { CHARACTER_SCALE, MOTION, PROPORTION_PRESETS, referenceJoints } from '../../../src/render/characters/direction';
import { digClip, SWING } from '../../../src/render/anim/clips/swing';
import { Animator } from '../../../src/render/anim/machine';
import { baseInput, measureSlip } from '../../../src/render/anim/metrics';
import { AnimPose } from '../../../src/render/anim/pose';
import { Rig } from '../../../src/render/anim/rig';
import { BONE, type RigInput } from '../../../src/render/anim/types';
import { makeRig } from './fixture';

const SAVED_SCALE = CHARACTER_SCALE.worldPerModel;
beforeAll(() => {
  CHARACTER_SCALE.worldPerModel = 1;
});
afterAll(() => {
  CHARACTER_SCALE.worldPerModel = SAVED_SCALE;
});

/** A "measured" miner: legs +15%, forearms -10%, knee 2 cm forward and elbow 2 cm back in the rest pose. */
function measuredRig(): RigInput {
  const base = makeRig('hajer', 21);
  const r = referenceJoints(PROPORTION_PRESETS.A);
  const set = (b: number, x: number, y: number) => {
    r[b * 3] = x;
    r[b * 3 + 1] = y;
  };
  // legs: hip stays, the knee and ankle go lower by 15% of the leg, the knee bent forward
  const hipY = r[BONE.THIGH_R * 3 + 1]!;
  for (const [th, sh, ft] of [
    [BONE.THIGH_R, BONE.SHIN_R, BONE.FOOT_R],
    [BONE.THIGH_L, BONE.SHIN_L, BONE.FOOT_L],
  ] as const) {
    const kneeY = r[sh * 3 + 1]!;
    const ankY = r[ft * 3 + 1]!;
    set(sh, 0.02, hipY - (hipY - kneeY) * 1.15);
    set(ft, 0, hipY - (hipY - ankY) * 1.15);
    void th;
  }
  // everything above the hip rises by the extra leg length
  const lift = (hipY - r[BONE.FOOT_R * 3 + 1]!) - (hipY - referenceJoints(PROPORTION_PRESETS.A)[BONE.FOOT_R * 3 + 1]!);
  for (let b = 0; b < r.length / 3; b++) if (![BONE.SHIN_R, BONE.FOOT_R, BONE.SHIN_L, BONE.FOOT_L, BONE.ROOT].includes(b as never)) r[b * 3 + 1] += lift;
  for (const b of [BONE.SHIN_R, BONE.FOOT_R, BONE.SHIN_L, BONE.FOOT_L]) r[b * 3 + 1] += lift;
  // arms: elbow back, forearm shorter
  for (const [fo, ha, tl] of [
    [BONE.FORE_R, BONE.HAND_R, BONE.TOOL_R],
    [BONE.FORE_L, BONE.HAND_L, BONE.TOOL_L],
  ] as const) {
    const ey = r[fo * 3 + 1]!;
    const hy = r[ha * 3 + 1]!;
    r[fo * 3] = -0.02;
    r[ha * 3 + 1] = ey - (ey - hy) * 0.9;
    r[tl * 3 + 1] = r[ha * 3 + 1]! - 0.06;
  }
  return { ...base, rest: r };
}

describe('measured rest joints (drawing proportions)', () => {
  const rig = measuredRig();

  it('FK rest pose reproduces the measured joints; IK still reaches', () => {
    const r = new Rig(rig);
    const p = new AnimPose();
    r.solve(p);
    for (let b = 0; b < 26; b++) for (let k = 0; k < 3; k++) expect(r.W[b * 16 + 12 + k]).toBeCloseTo(rig.rest[b * 3 + k]!, 6);
  });

  it('walks without sliding at the sim walk and the flee speed', () => {
    expect(measureSlip(rig, MOTION.walkTilesPerSecond, { seconds: 3 }).slip).toBeLessThan(0.02);
    expect(measureSlip(rig, MOTION.fleeTilesPerSecond, { seconds: 3 }).slip).toBeLessThan(0.02);
  });

  it('climbs with hands and feet reaching the rungs; digs onto the face', () => {
    const a = new Animator(rig, { viewYawDeg: 20 });
    for (let i = 0; i < 16; i++) {
      a.pose('climb', i / 16, baseInput(0.5, -6));
      for (let e = 0; e < 4; e++) expect(a.rig.ikError[e]).toBeLessThan(2e-3);
    }
    const ctx = { rig, speed: 0, carry: 0, aimX: 1, aimY: 0.5, probe: null, viewYaw: 0.35, danger: 0, time: 0, worldPerModel: 1 };
    const pose = new AnimPose();
    digClip.sample(ctx, SWING.hit, pose);
    const r = new Rig(rig);
    r.solve(pose);
    const s = rig.toolR!.strike;
    const p = new Float64Array(3);
    r.point(BONE.TOOL_R, s[0], s[1], s[2], p, 0);
    const want = new Float64Array(3);
    digClip.strike(ctx, want);
    expect(Math.hypot(p[0]! - want[0]!, p[1]! - want[1]!, p[2]! - want[2]!)).toBeLessThan(5e-3);
  });
});
