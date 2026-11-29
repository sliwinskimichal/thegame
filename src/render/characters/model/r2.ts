/**
 * Round-2 detail layer (owner: W1; brief BRIEFS-R2.md §W1, contract v3). Round-1 variants stay frozen: this
 * module transforms the round-1 part list (anatomy + role gear) into the round-2 dwarf used by the `r2-*`
 * variants — a face that reads (nose with nostril wings, brow eaves, almond eyes with whites and a glint,
 * cheekbones, ears, forehead lines), the beard as ONE hair mass (front outline with curls, wedge in profile)
 * with shallow strands as Wd lines, guild braids with fittings, headgear lifted above the brows, a smith's flat
 * felt cap with a wide neck flap (a contour unlike the miner's dome), a shorter drooping carpenter's hood,
 * costume detail (seams, patches, rivets, studs, lacing, toe caps) and tools with material (grain, worn grip,
 * leather wrap, forged facets). Outline weights per part: `ink` 1 (W1), 0.31 (Wd), 0 (eyes, flame).
 */
import { BONE } from '../../anim/types';
import { FIXED_COLORS } from '../direction';
import { ROLE, SLOT } from '../types';
import { beardFrame, J, MODEL_COLORS, TORSO_DEPTH, torsoFront, type Frame } from './anatomy';
import { CAP_BOTTOM, type ModelPart } from './part';
import { decimate, type P2 } from './shapes';

/** Wd line weight (1.25 px of 4 px). */
export const WD = 0.31;

/** Extra fixed colours of round 2 (muted). */
export const R2_COLORS = {
  eyeWhite: 0xc9bea8,
  glint: 0xeee6d6,
  pupil: 0x1a120e,
  basketDark: 0x5e4630,
  woodDark: 0x5a3e26,
  patch: 0x564838,
  rivet: 0x8a8580,
  lace: 0x2e2018,
} as const;

const HALF_PI = Math.PI / 2;
type V3 = [number, number, number];

function drop(parts: ModelPart[], re: RegExp): ModelPart[] {
  return parts.filter((p) => !re.test(p.name));
}

/** Small round detail on a surface (rivet, stud, bead). */
function stud(name: string, bone: number, t: V3, r: number, color: number, minLod: 0 | 1 = 0): ModelPart {
  return { name, bone: bone as ModelPart['bone'], shape: { k: 'ellipsoid', rx: r, ry: r, rz: r }, t, slot: SLOT.FIXED, color, minLod, seg: 6, rings: 3, ink: WD };
}

// ------------------------------------------------------------------------------------------------ face
function face(f: Frame): ModelPart[] {
  const { k, hx, hy, hrx, p } = f;
  const hH = p.headH;
  const chin = f.chinY;
  const out: ModelPart[] = [];
  const add = (q: ModelPart) => out.push(q);
  // nose: bulb, bridge and nostril wings (Wd lines around the wings)
  const nb: V3 = [hx + hrx * 0.97, chin + 0.4 * hH, 0];
  const ns = 1 + (f.spec.beardShape - 0.5) * 0.12; // hero models only (crowds share one canonical geometry)
  add({ name: 'nose', bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.058 * k * ns, ry: 0.063 * k * ns, rz: 0.053 * k * ns }, t: nb, r: [0, 0, -0.25], slot: SLOT.SKIN, minLod: 1, lod1: { seg: 5, rings: 2 } });
  add({ name: 'nose.bridge', bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.03 * k, ry: 0.06 * k, rz: 0.032 * k }, t: [hx + hrx * 0.93, chin + 0.5 * hH, 0], r: [0, 0, -0.32], slot: SLOT.SKIN, minLod: 0, ink: WD });
  for (const [i, s] of [1, -1].entries()) {
    add({ name: `nose.wing${i}`, bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.028 * k, ry: 0.022 * k, rz: 0.022 * k }, t: [nb[0] - 0.014 * k, nb[1] - 0.03 * k, s * 0.034 * k], slot: SLOT.SKIN, minLod: 0, ink: WD });
  }
  // brow ridge (bone) and two bushy brow eaves in the beard colour, projecting over the eyes
  add({ name: 'brow.ridge', bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.045 * k, ry: 0.03 * k, rz: 0.11 * k }, t: [hx + hrx * 0.84, chin + 0.61 * hH, 0], slot: SLOT.SKIN, minLod: 0, ink: WD });
  const eyeY = chin + 0.5 * hH;
  for (const [i, s] of [1, -1].entries()) {
    const ez = s * 0.058 * k;
    const ex = hx + hrx * 0.9;
    add({
      name: `brow.eave${i}`,
      bone: BONE.HEAD,
      shape: { k: 'ellipsoid', rx: 0.046 * k, ry: 0.022 * k, rz: 0.06 * k },
      t: [ex + 0.012 * k, eyeY + 0.04 * k, ez * 1.05],
      r: [s * 0.28, 0, -0.22],
      slot: SLOT.BEARD,
      minLod: 0,
      ink: 0.5,
      flow: [0.35, -0.2, s],
    });
    add({ name: `eye.white${i}`, bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.012 * k, ry: 0.016 * k, rz: 0.027 * k }, t: [ex - 0.002, eyeY, ez], r: [0, s * 0.25, 0], slot: SLOT.FIXED, color: R2_COLORS.eyeWhite, minLod: 0, ink: 0.4, seg: 8, rings: 4 });
    // crow's feet at the outer corner and the nasolabial fold (Wd lines on the skin)
    for (const [j, a] of [-0.45, 0.1, 0.6].entries()) {
      add({ name: `crow${i}${j}`, bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.004, ry: 0.0035, rz: 0.018 * k }, t: [ex - 0.016 * k, eyeY - 0.004 + j * 0.01 * k, ez + s * 0.045 * k], r: [s * a, -s * 0.5, 0], slot: SLOT.SKIN, minLod: 0, ink: WD, seg: 6, rings: 3 });
    }
    add({ name: `fold.nose${i}`, bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.006, ry: 0.034 * k, rz: 0.006 }, t: [nb[0] - 0.03 * k, nb[1] - 0.045 * k, s * 0.062 * k], r: [s * 0.35, 0, 0.2], slot: SLOT.SKIN, minLod: 0, ink: WD, seg: 6, rings: 3 });
    add({
      name: `eye.${i === 0 ? 'R' : 'L'}`,
      bone: BONE.HEAD,
      shape: { k: 'ellipsoid', rx: 0.011 * k, ry: 0.014 * k, rz: 0.014 * k },
      t: [ex + 0.006, eyeY - 0.001, ez + s * 0.004],
      slot: SLOT.FIXED,
      color: R2_COLORS.pupil,
      minLod: 1,
      ink: 0,
      seg: 6,
      rings: 3,
      lod1: { seg: 4, rings: 2, shape: { k: 'ellipsoid', rx: 0.014 * k, ry: 0.018 * k, rz: 0.018 * k } },
    });
    add({ name: `eye.glint${i}`, bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.004, ry: 0.005, rz: 0.005 }, t: [ex + 0.016, eyeY + 0.005, ez + s * 0.006], slot: SLOT.FIXED, color: R2_COLORS.glint, minLod: 0, ink: 0, seg: 4, rings: 2 });
    add({ name: `cheek${i}`, bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.055 * k, ry: 0.045 * k, rz: 0.05 * k }, t: [hx + 0.095 * k, chin + 0.36 * hH, s * 0.085 * k], slot: SLOT.SKIN, minLod: 0, ink: WD });
    add({
      name: `ear.${i === 0 ? 'R' : 'L'}`,
      bone: BONE.HEAD,
      shape: { k: 'ellipsoid', rx: 0.036 * k, ry: 0.062 * k, rz: 0.022 * k },
      t: [hx - 0.02 * k, chin + 0.45 * hH, s * (f.hrz + 0.004)],
      r: [0, 0, 0.15],
      slot: SLOT.SKIN,
      minLod: 0,
      layer: 0,
      ink: 0.6,
    });
    add({
      name: `mous.${i === 0 ? 'R' : 'L'}`,
      bone: BONE.HEAD,
      shape: { k: 'ellipsoid', rx: 0.058 * k, ry: 0.036 * k, rz: 0.092 * k },
      t: [hx + hrx * 0.93, chin + 0.26 * hH, s * 0.052 * k],
      r: [s * -0.5, 0, -0.18],
      slot: SLOT.BEARD,
      minLod: 0,
      ink: 0.6,
      flow: [0.2, -0.55, s],
    });
  }
  // LOD1 (95 px): one brow eave, one moustache block
  add({ name: 'brow', bone: BONE.HEAD, shape: { k: 'box', w: 0.2 * k, h: 0.045 * k, d: 0.075 * k }, t: [hx + hrx * 0.86, eyeY + 0.038 * k, 0], r: [0, 0, -0.18], slot: SLOT.BEARD, fromLod: 1, minLod: 1 });
  add({ name: 'mous', bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.055 * k, ry: 0.035 * k, rz: 0.13 * k }, t: [hx + hrx * 0.92, chin + 0.27 * hH, 0], r: [0, 0, -0.18], slot: SLOT.BEARD, fromLod: 1, minLod: 1, seg: 5, rings: 2, flow: [0.2, -0.6, 0] });
  // forehead lines (Wd)
  for (let i = 0; i < 2; i++) {
    const y = chin + (0.66 + i * 0.07) * hH;
    const dy = (y - hy) / f.hry;
    const fx = hx + hrx * Math.sqrt(Math.max(0, 1 - dy * dy)) - 0.004;
    add({ name: `forehead${i}`, bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.008, ry: 0.0055, rz: 0.075 * k }, t: [fx, y, 0], slot: SLOT.SKIN, minLod: 0, ink: WD, seg: 8, rings: 3 });
  }
  return out;
}

// ------------------------------------------------------------------------------------------------ beard as one hair mass
/** Front outline of the beard mass (local x = width, y from 0 down to -1 × length); curls / fork from the knob. */
export function beardOutline(w0: number, w1: number, len: number, shape: number): P2[] {
  const fork = shape < 0.35;
  const c = 0.75 + 0.5 * shape; // curl depth varies with the hero knob
  const half = (y: number) => {
    // width grows from w0 at the top to w1 at 72% of the length
    const u = Math.min(1, -y / (0.72 * len));
    return (w0 + (w1 - w0) * Math.sqrt(u)) / 2;
  };
  const right: P2[] = [];
  for (const u of [0, 0.25, 0.5, 0.72]) right.push([half(-u * len), -u * len]);
  const W = w1;
  // bottom edge, right half (x from +W/2 to 0): curls of different length
  const bottom: P2[] = fork
    ? [
        [0.46 * W, -(0.72 + 0.12 * c) * len],
        [0.34 * W, -(0.72 + 0.08 * c) * len],
        [0.26 * W, -(0.72 + 0.25 * c) * len],
        [0.16 * W, -(0.72 + 0.28 * c) * len],
        [0.07 * W, -(0.72 + 0.18 * c) * len],
        [0, -(0.72 + 0.12 * c) * len],
      ]
    : [
        [0.44 * W, -(0.72 + 0.14 * c) * len],
        [0.32 * W, -(0.72 + 0.11 * c) * len],
        [0.22 * W, -(0.72 + 0.23 * c) * len],
        [0.12 * W, -(0.72 + 0.19 * c) * len],
        [0.05 * W, -(0.72 + 0.30 * c) * len],
        [0, -(0.72 + 0.32 * c) * len],
      ];
  const rightSide = [...right, ...bottom];
  const leftSide = rightSide
    .slice()
    .reverse()
    .filter((q) => q[0] > 1e-9)
    .map(([x, y]) => [-x, y] as P2);
  // CCW order: top-left -> down the left side -> bottom -> up the right side
  const ring = [...leftSide.slice().reverse(), ...rightSide.slice().reverse()];
  return ring.filter((q, i) => i === 0 || Math.hypot(q[0] - ring[i - 1]![0], q[1] - ring[i - 1]![1]) > 1e-6);
}

function beard(f: Frame): ModelPart[] {
  const { k, p, spec } = f;
  const bf = beardFrame(f);
  const out: ModelPart[] = [];
  const top = bf.topY + 0.005;
  const len = top - bf.botY + 0.02;
  const dTop = 0.125;
  const dBot = 0.032;
  const xTop = torsoFront(f, top) + dTop / 2 - 0.014;
  const xBot = torsoFront(f, top - len) + dBot / 2 - 0.004;
  const tilt = Math.atan2(xBot - xTop, len);
  const L = len / Math.cos(tilt);
  const w0 = 0.27 * k;
  const w1 = p.beardW;
  const poly = beardOutline(w0, w1, L, spec.beardShape);
  const taper = { y0: 0, y1: -L, s0: 1, s1: dBot / dTop };
  out.push({
    name: 'beard.mass',
    bone: BONE.BEARD,
    shape: { k: 'outline', pts: poly, d: dTop },
    t: [xTop, top, 0],
    r: [0, HALF_PI, tilt],
    taper,
    slot: SLOT.BEARD,
    minLod: 1,
    round: 1,
    flow: [Math.sin(tilt), -Math.cos(tilt), 0],
    lod1: { shape: { k: 'outline', pts: decimate(poly, 10), d: dTop } },
  });
  // shallow strands on the front of the mass: Wd lines, tips at the curls
  const fronts = [-0.3, -0.15, 0, 0.15, 0.3];
  fronts.forEach((z, i) => {
    const u1 = 0.88 - Math.abs(z) * 0.4 + (i % 2 ? 0.05 : 0);
    const y0 = top - 0.06 * L;
    const y1 = top - u1 * L;
    const d0 = dTop * (1 - (0.06 * (1 - dBot / dTop)));
    const d1 = dTop + (dBot - dTop) * u1;
    const x0 = xTop + (xBot - xTop) * 0.06 + d0 / 2 - 0.012;
    const x1 = xTop + (xBot - xTop) * u1 + d1 / 2 - 0.006;
    const zz = z * (w0 + (w1 - w0) * Math.min(1, u1)) ;
    const dx = x1 - x0, dy = y1 - y0, dz = zz * 0.25;
    const l = Math.hypot(dx, dy, dz);
    out.push({
      name: `beard.strand${i}`,
      bone: BONE.BEARD,
      shape: { k: 'frustum', r0: 0.012, r1: 0.022, h: l },
      t: [(x0 + x1) / 2, (y0 + y1) / 2, zz * 0.9],
      r: [Math.asin(-dz / l), 0, Math.atan2(dx, -dy)],
      s: [0.5, 1, 1.4],
      slot: SLOT.BEARD,
      minLod: 0,
      ink: WD,
      seg: 6,
      flow: [dx, dy, dz],
    });
  });
  // guild braids with beads and a metal fitting (1 miner, 2 craftsmen), hanging on BEARD2
  const braidZ = spec.braids <= 1 ? [0.05] : [-0.08, 0.08];
  braidZ.forEach((z, i) => {
    const y = top - 0.8 * L;
    const x = xTop + (xBot - xTop) * 0.8 + 0.02;
    const zz = z * k;
    out.push(
      { name: `braid${i}`, bone: BONE.BEARD2, shape: { k: 'capsule', r: 0.019, len: 0.2 }, t: [x, y - 0.08, zz], r: [0, 0, 0.08], slot: SLOT.BEARD, minLod: 1, ink: 0.6, flow: [0.08, -1, 0], lod1: { shape: { k: 'frustum', r0: 0, r1: 0.024, h: 0.2 }, seg: 3 } },
      { name: `braid${i}.ring`, bone: BONE.BEARD2, shape: { k: 'frustum', r0: 0.024, r1: 0.024, h: 0.018 }, t: [x - 0.004, y - 0.03, zz], slot: SLOT.FIXED, color: FIXED_COLORS.iron, minLod: 0, cap: 0, seg: 8, ink: WD },
      stud(`bead${i}a`, BONE.BEARD2, [x - 0.012, y - 0.165, zz], 0.024, MODEL_COLORS.brass),
      stud(`bead${i}b`, BONE.BEARD2, [x - 0.016, y - 0.2, zz], 0.019, MODEL_COLORS.brass),
    );
  });
  return out;
}

// ------------------------------------------------------------------------------------------------ costume detail
function costume(f: Frame): ModelPart[] {
  const { p } = f;
  const out: ModelPart[] = [];
  const bY = f.beltY;
  const hY = f.hipY;
  const beltR = p.bellyR + 0.02;
  const beltSx = TORSO_DEPTH + 0.03;
  // tunic seams (Wd): side seam on the camera side, shoulder seams around the sleeves
  out.push({ name: 'seam.side', bone: BONE.SPINE, shape: { k: 'box', w: 0.008, h: f.shoulderY - bY - 0.12, d: 0.008 }, t: [0, (f.shoulderY + bY) / 2 - 0.04, p.chestR * 0.99], slot: SLOT.TUNIC, minLod: 0, ink: WD });
  for (const [bone, side] of [
    [BONE.ARM_R, 'R'],
    [BONE.ARM_L, 'L'],
  ] as const) {
    const A = J(f, bone);
    out.push({ name: `seam.sh.${side}`, bone, shape: { k: 'frustum', r0: 0.071, r1: 0.071, h: 0.012 }, t: [A[0], A[1] - 0.045, A[2]], slot: SLOT.TUNIC, minLod: 0, cap: 0, seg: 10, ink: WD });
  }
  // skirt patch (darker garment) and an elbow patch (leather)
  const sk = (theta: number, y: number): { t: V3; ry: number } => {
    const rx = (p.bellyR + 0.03) * (TORSO_DEPTH + 0.05);
    const rz = p.bellyR + 0.03;
    const x = rx * Math.cos(theta);
    const z = rz * Math.sin(theta);
    const nx = x / (rx * rx), nz = z / (rz * rz);
    return { t: [x, y, z], ry: Math.atan2(-nz, nx) };
  };
  const pa = sk(0.9, hY + 0.09);
  out.push({ name: 'patch.skirt', bone: BONE.PELVIS, shape: { k: 'box', w: 0.1, h: 0.085, d: 0.012 }, t: pa.t, r: [0, pa.ry, 0.05], slot: SLOT.TUNIC2, minLod: 0, ink: WD });
  for (const [i, dy] of [-0.03, 0.03].entries()) {
    for (const [j, dz] of [-0.04, 0.04].entries()) out.push(stud(`patch.stitch${i}${j}`, BONE.PELVIS, [pa.t[0] + 0.006, pa.t[1] + dy, pa.t[2] + dz * 0.9], 0.006, R2_COLORS.lace));
  }
  const E = J(f, BONE.FORE_R);
  out.push({ name: 'patch.elbow', bone: BONE.FORE_R, shape: { k: 'ellipsoid', rx: 0.03, ry: 0.045, rz: 0.04 }, t: [E[0] - 0.05, E[1] - 0.02, E[2] + 0.012], slot: SLOT.FIXED, color: FIXED_COLORS.leather, minLod: 0, ink: WD });
  // folds (Wd ridges): skirt pleats on the camera side, cloth bunched above the belt, knees and elbows
  for (const [i, th] of [0.15, 0.55, 0.95, 1.35].entries()) {
    const q = sk(th, hY + 0.07);
    out.push({ name: `fold.skirt${i}`, bone: BONE.PELVIS, shape: { k: 'ellipsoid', rx: 0.009, ry: 0.075 - (i % 2) * 0.02, rz: 0.012 }, t: [q.t[0] * 1.02, q.t[1] - (i % 2) * 0.012, q.t[2] * 1.02], r: [0, q.ry, i % 2 ? 0.08 : -0.06], slot: SLOT.TUNIC, minLod: 0, ink: WD, seg: 6, rings: 4 });
  }
  for (const [i, th] of [0.35, 0.8, 1.2].entries()) {
    const rx = (p.bellyR + 0.014) * TORSO_DEPTH;
    const rz = p.bellyR + 0.014;
    const x = rx * Math.cos(th), z = rz * Math.sin(th);
    out.push({ name: `fold.belly${i}`, bone: BONE.SPINE, shape: { k: 'ellipsoid', rx: 0.008, ry: 0.05, rz: 0.01 }, t: [x * 1.02, bY + 0.075, z * 1.02], r: [0, Math.atan2(-z / (rz * rz), x / (rx * rx)), i % 2 ? 0.3 : -0.25], slot: SLOT.TUNIC, minLod: 0, ink: WD, seg: 6, rings: 4 });
  }
  for (const [sh, side, s] of [
    [BONE.SHIN_R, 'R', 1],
    [BONE.SHIN_L, 'L', -1],
  ] as const) {
    const K = J(f, sh);
    for (let i = 0; i < 2; i++) out.push({ name: `fold.knee${i}.${side}`, bone: sh, shape: { k: 'ellipsoid', rx: 0.006, ry: 0.006, rz: 0.045 }, t: [K[0] + 0.05, K[1] + 0.02 + i * 0.03, K[2] + s * 0.02], r: [s * (0.3 + i * 0.2), 0, 0.2], slot: SLOT.TUNIC2, minLod: 0, ink: WD, seg: 6, rings: 3 });
  }
  for (const [fo, side, s] of [
    [BONE.FORE_R, 'R', 1],
    [BONE.FORE_L, 'L', -1],
  ] as const) {
    const Fo = J(f, fo);
    for (let i = 0; i < 2; i++) out.push({ name: `fold.elbow${i}.${side}`, bone: fo, shape: { k: 'ellipsoid', rx: 0.006, ry: 0.006, rz: 0.04 }, t: [Fo[0] + 0.045, Fo[1] - 0.01 - i * 0.03, Fo[2] + s * 0.03], r: [s * (0.4 - i * 0.3), 0, 0], slot: SLOT.TUNIC2, minLod: 0, ink: WD, seg: 6, rings: 3 });
  }
  // belt studs, keeper and a pouch button
  for (const [i, a] of [0.55, 1.0, -0.55].entries()) {
    out.push(stud(`belt.stud${i}`, BONE.PELVIS, [beltR * beltSx * Math.cos(a) + 0.004, bY, beltR * Math.sin(a)], 0.011, FIXED_COLORS.ironEdge));
  }
  out.push({ name: 'belt.keeper', bone: BONE.PELVIS, shape: { k: 'box', w: 0.02, h: 0.075, d: 0.012 }, t: [beltR * beltSx + 0.012, bY, 0.055], slot: SLOT.FIXED, color: FIXED_COLORS.leatherDark, minLod: 0, ink: WD });
  out.push(stud('pouch.button', BONE.PELVIS, [-0.075, bY - 0.045, beltR * 0.96 + 0.05], 0.011, MODEL_COLORS.brass));
  // boots: lacing (Wd) and iron toe caps
  for (const [ft, side] of [
    [BONE.FOOT_R, 'R'],
    [BONE.FOOT_L, 'L'],
  ] as const) {
    const A = J(f, ft);
    for (let i = 0; i < 3; i++) {
      out.push({ name: `lace${i}.${side}`, bone: ft, shape: { k: 'box', w: 0.1, h: 0.008, d: 0.01 }, t: [A[0] + 0.07, 0.1 + i * 0.032, A[2]], r: [i % 2 ? 0.35 : -0.35, 0, -0.25], slot: SLOT.FIXED, color: R2_COLORS.lace, minLod: 0, ink: WD });
    }
    out.push({ name: `boot.cuff.${side}`, bone: ft, shape: { k: 'frustum', r0: 0.08, r1: 0.083, h: 0.024 }, t: [A[0] - 0.005, 0.165, A[2]], slot: SLOT.FIXED, color: FIXED_COLORS.leatherDark, minLod: 0, cap: 0, seg: 10, ink: WD });
    out.push({ name: `toecap.${side}`, bone: ft, shape: { k: 'ellipsoid', rx: 0.04, ry: 0.05, rz: 0.066 }, t: [A[0] + 0.148, 0.052, A[2]], slot: SLOT.FIXED, color: FIXED_COLORS.iron, minLod: 0, ink: WD });
  }
  return out;
}

// ------------------------------------------------------------------------------------------------ tools with material
/** Grain strips, worn grip and a leather wrap along a handle that runs along +Y from the fist (TOOL socket). */
function handleDetail(prefix: string, bone: number, F: V3, y0: number, y1: number, r: number): ModelPart[] {
  const out: ModelPart[] = [];
  const len = y1 - y0;
  for (const [i, a] of [0.6, -0.9].entries()) {
    out.push({
      name: `${prefix}.grain${i}`,
      bone: bone as ModelPart['bone'],
      shape: { k: 'box', w: 0.006, h: len * 0.55, d: 0.006 },
      t: [F[0] + Math.cos(a) * r, F[1] + y0 + len * (0.45 + i * 0.12), F[2] + Math.sin(a) * r],
      slot: SLOT.FIXED,
      color: FIXED_COLORS.woodWorn,
      minLod: 0,
      ink: WD,
    });
  }
  for (let i = 0; i < 3; i++) {
    out.push({
      name: `${prefix}.wrap${i}`,
      bone: bone as ModelPart['bone'],
      shape: { k: 'frustum', r0: r * 1.25, r1: r * 1.2, h: 0.022 },
      t: [F[0], F[1] + 0.07 + i * 0.026, F[2]],
      r: [0, 0, i % 2 ? 0.12 : -0.12],
      slot: SLOT.FIXED,
      color: FIXED_COLORS.leatherDark,
      minLod: 0,
      cap: 0,
      seg: 8,
      ink: WD,
    });
  }
  return out;
}

// ------------------------------------------------------------------------------------------------ role transforms
function headgearLift(f: Frame): number {
  // lift so the brim ends above the brow eaves (brow top ~ eyeY + 0.062 * k)
  return 0.045 * f.k;
}

function miner(f: Frame, parts: ModelPart[]): ModelPart[] {
  const lift = headgearLift(f);
  const top = f.crownY + f.p.hatH;
  const out = parts.map((q) => {
    if (q.bone !== BONE.HEAD || !/^(helmet|lamp|tok\.helmet|tok\.lamp)/.test(q.name)) return q;
    const moved: ModelPart = { ...q, t: [q.t[0], q.t[1] + lift, q.t[2]] };
    // the dome keeps its top height: shrink it by the lift
    if ((q.name === 'helmet' || q.name === 'helmet.rib') && q.shape.k === 'dome') moved.shape = { ...q.shape, ry: Math.max(0.12, top + (q.name === 'helmet.rib' ? 0.006 : 0) - (q.t[1] + lift)) };
    if (q.name === 'tok.helmet' && q.shape.k === 'dome') moved.shape = { ...q.shape, ry: Math.max(0.12, top + 0.012 - (q.t[1] + lift)) };
    return moved;
  });
  // leather shoulder pads with rivets, rivets on the tylnik
  const add: ModelPart[] = [];
  for (const [bone, side, s] of [
    [BONE.ARM_R, 'R', 1],
    [BONE.ARM_L, 'L', -1],
  ] as const) {
    const A = J(f, bone);
    add.push({ name: `pad.${side}`, bone, shape: { k: 'dome', r: 0.085, ry: 0.055 }, t: [A[0], A[1] - 0.01, A[2] + s * 0.012], r: [s * -0.5, 0, 0], s: [1.1, 1, 1], slot: SLOT.FIXED, color: FIXED_COLORS.leather, minLod: 0, ink: WD });
    for (const [i, a] of [-0.5, 0.5].entries()) add.push(stud(`pad.rivet${i}.${side}`, bone, [A[0] + Math.sin(a) * 0.06, A[1] + 0.02, A[2] + s * 0.06], 0.009, R2_COLORS.rivet));
  }
  const ty = parts.find((q) => q.name === 'tylnik');
  if (ty) {
    for (const [i, [dx, dy, dz]] of [
      [0, -0.04, 0.11],
      [0, -0.04, -0.11],
      [-0.02, -0.3, 0.13],
      [-0.02, -0.3, -0.13],
    ].entries()) add.push(stud(`tylnik.rivet${i}`, BONE.APRON_B, [ty.t[0] - 0.02 + dx, ty.t[1] + dy, dz!], 0.011, R2_COLORS.rivet));
  }
  const F = J(f, BONE.TOOL_R);
  add.push(...handleDetail('pick', BONE.TOOL_R, F, -0.05, 0.62, 0.021));
  return [...out, ...add];
}

function carpenter(f: Frame, parts: ModelPart[]): ModelPart[] {
  const { k, hx } = f;
  // hood pushed back so the face from the brows down stays free; short drooping point; no garden-gnome cone
  const keep = drop(parts, /^(hood|hood\.rim|hood\.spike1|hood\.spike2|tassel|tok\.hood|tok\.spike)$/);
  const hood: V3 = [hx - 0.085 * k, f.hy + 0.035 * k, 0];
  const out: ModelPart[] = [
    { name: 'hood', bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.18 * k, ry: 0.205 * k, rz: 0.19 * k }, t: hood, slot: SLOT.CLOTH, minLod: 1, identity: true, ident: 'headgear', lod1: { seg: 6, rings: 3 } },
    { name: 'hood.rim', bone: BONE.HEAD, shape: { k: 'frustum', r0: 0.165 * k, r1: 0.15 * k, h: 0.04 }, t: [hx + 0.06 * k, f.hy + 0.01, 0], r: [0, 0, -HALF_PI], s: [1, 1.15, 1], slot: SLOT.CLOTH, minLod: 0, cap: 0, identity: true, ident: 'headgear', ink: 0.6 },
  ];
  const b1: V3 = [hood[0] - 0.13 * k, hood[1] + 0.1 * k, 0];
  const a1 = 2.0;
  const l1 = 0.13 * k;
  const d1: [number, number] = [-Math.sin(a1), Math.cos(a1)];
  const b2: V3 = [b1[0] + d1[0] * l1, b1[1] + d1[1] * l1, 0];
  const a2 = 2.75;
  const l2 = 0.11 * k;
  const d2: [number, number] = [-Math.sin(a2), Math.cos(a2)];
  const tip: V3 = [b2[0] + d2[0] * l2, b2[1] + d2[1] * l2, 0];
  out.push(
    { name: 'hood.spike1', bone: BONE.HEAD, shape: { k: 'frustum', r0: 0.075 * k, r1: 0.048 * k, h: l1 + 0.02 }, t: [b1[0] + (d1[0] * l1) / 2, b1[1] + (d1[1] * l1) / 2, 0], r: [0, 0, a1], s: [1, 1, 0.9], slot: SLOT.CLOTH, minLod: 1, identity: true, ident: 'headgear', lod1: { seg: 4, cap: CAP_BOTTOM } },
    { name: 'hood.spike2', bone: BONE.HEAD, shape: { k: 'frustum', r0: 0.05 * k, r1: 0.016, h: l2 + 0.015 }, t: [b2[0] + (d2[0] * l2) / 2, b2[1] + (d2[1] * l2) / 2, 0], r: [0, 0, a2], s: [1, 1, 0.9], slot: SLOT.CLOTH, minLod: 1, identity: true, ident: 'headgear', lod1: { seg: 4, cap: 0 } },
    { name: 'tassel', bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.034, ry: 0.048, rz: 0.034 }, t: [tip[0], tip[1] - 0.03, 0], slot: SLOT.ACCENT, minLod: 1, lod1: { seg: 3, rings: 2 }, flow: [0, -1, 0] },
    { name: 'tok.hood', bone: BONE.HEAD, shape: { k: 'dome', r: 0.21 * k, ry: 0.25 * k }, t: [hx - 0.06 * k, f.hy - 0.02, 0], slot: SLOT.CLOTH, fromLod: 2, minLod: 2, seg: 4, rings: 1, phase: Math.PI / 4, identity: true, ident: 'headgear' },
    { name: 'tok.spike', bone: BONE.HEAD, shape: { k: 'frustum', r0: 0.06 * k, r1: 0, h: 0.26 * k }, t: [(b1[0] + tip[0]) / 2, (b1[1] + tip[1]) / 2, 0], r: [0, 0, 2.3], slot: SLOT.CLOTH, fromLod: 2, minLod: 2, seg: 3, identity: true, ident: 'headgear' },
  );
  const F = J(f, BONE.TOOL_R);
  out.push(...handleDetail('axe', BONE.TOOL_R, F, -0.04, 0.46, 0.019));
  // stud nails on the beam end and a rope binding are in round 1; add a carpenter's pencil behind the ear (Wd)
  out.push({ name: 'pencil', bone: BONE.HEAD, shape: { k: 'capsule', r: 0.008, len: 0.09 }, t: [hx - 0.01 * k, f.chinY + 0.5 * f.p.headH, (f.hrz + 0.02)], r: [0, 0, 0.9], slot: SLOT.FIXED, color: FIXED_COLORS.woodWorn, minLod: 0, ink: WD });
  return [...keep, ...out];
}

function porter(f: Frame, parts: ModelPart[]): ModelPart[] {
  const lift = headgearLift(f) * 0.6;
  // darker frame and basket (at the light edge the basket must not be lighter than the background)
  return parts.map((q) => {
    let r: ModelPart = q;
    if (q.bone === BONE.HEAD && /^(band|knot)/.test(q.name)) r = { ...r, t: [q.t[0], q.t[1] + lift, q.t[2]] };
    if (/^(basket|tok\.basket)/.test(q.name) && q.color === FIXED_COLORS.basket) r = { ...r, color: R2_COLORS.basketDark };
    if (/^(frame|tok\.frame)/.test(q.name) && (q.color === FIXED_COLORS.wood || q.color === FIXED_COLORS.woodWorn)) r = { ...r, color: R2_COLORS.woodDark };
    if (/^(basket\.weave)/.test(q.name)) r = { ...r, ink: WD };
    return r;
  });
}

function smith(f: Frame, parts: ModelPart[]): ModelPart[] {
  const { k, hx } = f;
  // flat felt cap with a wide neck flap down to the shoulders, goggles above the forehead: a contour unlike the dome
  const keep = drop(parts, /^(cap|cap\.band|cap\.flap|goggle0|goggle1|goggle\.rim0|goggle\.rim1|goggle\.bridge|feather|tok\.cap)$/);
  const base = f.hy + 0.075 * k;
  const h = Math.min(0.15, f.crownY + f.p.hatH - 0.03 - base);
  const cc: V3 = [hx - 0.012, base, 0];
  const out: ModelPart[] = [
    {
      name: 'cap',
      bone: BONE.HEAD,
      shape: {
        k: 'lathe',
        profile: [
          [0.176 * k, 0],
          [0.185 * k, h * 0.4],
          [0.19 * k, h * 0.75],
          [0.18 * k, h * 0.92],
          [0.14 * k, h],
          [0, h + 0.004],
        ],
      },
      t: cc,
      s: [1.04, 1, 1.06],
      slot: SLOT.CLOTH,
      minLod: 1,
      identity: true,
      ident: 'headgear',
      lod1: { seg: 6 },
      flow: [1, 0.15, 0.3],
    },
    { name: 'cap.band', bone: BONE.HEAD, shape: { k: 'frustum', r0: 0.181 * k, r1: 0.18 * k, h: 0.03 * k }, t: [cc[0], base + 0.014, 0], s: [1.04, 1, 1.06], slot: SLOT.FIXED, color: FIXED_COLORS.leatherDark, minLod: 0, cap: 0, ink: WD, identity: true, ident: 'headgear' },
    {
      name: 'cap.flap',
      bone: BONE.HEAD,
      shape: { k: 'wedge', w0: 0.34 * k, w1: 0.5, h: base + 0.03 - (f.shoulderY + 0.03), d: 0.035 },
      t: [hx - 0.165 * k, base + 0.03, 0],
      r: [0, 0, -0.3],
      slot: SLOT.CLOTH,
      minLod: 1,
      round: 0.6,
      identity: true,
      ident: 'headgear',
      flow: [-0.3, -1, 0],
    },
  ];
  for (const [i, s] of [1, -1].entries()) {
    out.push({ name: `cap.ear${i}`, bone: BONE.HEAD, shape: { k: 'wedge', w0: 0.035, w1: 0.04, h: 0.12, d: 0.13 * k }, t: [hx - 0.06 * k, base + 0.01, s * 0.185 * k], r: [0, 0, -0.1], slot: SLOT.CLOTH, minLod: 0, ink: 0.6 });
    const g: V3 = [hx + 0.168 * k, base + 0.045 * k, s * 0.056 * k];
    out.push(
      { name: `goggle${i}`, bone: BONE.HEAD, shape: { k: 'frustum', r0: 0.036 * k, r1: 0.033 * k, h: 0.028 }, t: g, r: [0, 0, -HALF_PI + 0.35], slot: SLOT.FIXED, color: FIXED_COLORS.mica, minLod: i === 0 ? 1 : 0, seg: 10, lod1: { seg: 4 }, identity: true, ident: 'headgear' },
      { name: `goggle.rim${i}`, bone: BONE.HEAD, shape: { k: 'frustum', r0: 0.043 * k, r1: 0.041 * k, h: 0.02 }, t: [g[0] - 0.004, g[1], g[2]], r: [0, 0, -HALF_PI + 0.35], slot: SLOT.FIXED, color: FIXED_COLORS.iron, minLod: 0, cap: 0, seg: 10, ink: WD },
    );
  }
  out.push(
    { name: 'goggle.bridge', bone: BONE.HEAD, shape: { k: 'box', w: 0.04 * k, h: 0.014, d: 0.016 }, t: [hx + 0.172 * k, base + 0.045 * k, 0], slot: SLOT.FIXED, color: FIXED_COLORS.iron, minLod: 0, ink: WD },
    { name: 'feather', bone: BONE.HEAD, shape: { k: 'ellipsoid', rx: 0.05, ry: 0.014, rz: 0.009 }, t: [hx - 0.15 * k, base + h * 0.75, 0.18 * k], r: [-0.15, 0, -0.35], slot: SLOT.ACCENT, minLod: 1, lod1: { seg: 3, rings: 2 }, flow: [-0.94, 0.34, 0] },
    { name: 'tok.cap', bone: BONE.HEAD, shape: { k: 'frustum', r0: 0.2 * k, r1: 0.205 * k, h: h + 0.02 }, t: [cc[0] - 0.02, base + h / 2 - 0.005, 0], s: [1.1, 1, 1], slot: SLOT.CLOTH, fromLod: 2, minLod: 2, seg: 3, identity: true, ident: 'headgear' },
  );
  // apron rivets, tool material
  const ap = parts.find((q) => q.name === 'apron.skirt');
  if (ap)
    for (const [i, dz] of [-0.15, 0.15].entries()) out.push(stud(`apron.rivet${i}`, BONE.APRON_F, [ap.t[0] + 0.016, ap.t[1] - 0.03, dz], 0.012, R2_COLORS.rivet));
  const F = J(f, BONE.TOOL_R);
  out.push(...handleDetail('hammer', BONE.TOOL_R, F, -0.04, 0.32, 0.02));
  return [...keep, ...out];
}

// ------------------------------------------------------------------------------------------------ entry
/** Round-2 body + gear from the round-1 lists (pure: the inputs are not modified). */
/** Hair direction of round-1 parts kept in round 2 (beard jaw, nape hair, porter's hair, plume, knot). */
const KEEP_FLOW: Record<string, readonly [number, number, number]> = {
  'beard.jaw': [0.25, -1, 0],
  'hair.nape': [-0.35, -1, 0],
  'hair.top': [-1, -0.35, 0],
  'hair.back': [-0.4, -1, 0],
  plume: [-0.35, 1, 0],
  'plume.tuft0': [-0.5, 1, 0.3],
  'plume.tuft1': [-0.5, 1, -0.3],
  knot: [-1, -0.3, 0],
  'knot.end0': [-0.4, -1, 0],
  'knot.end1': [-0.4, -1, 0],
};

export function round2Parts(f: Frame, body: ModelPart[], gear: ModelPart[]): ModelPart[] {
  // replace the round-1 face and beard; keep the jaw mass and the LOD2 token
  const b = drop(body, /^(nose|brow|eye\.[RL]|ear\.[RL]|mous\.[RL]|beard\.(s\d[ul]|fork\d|lock\d)|braid\d|bead\d)$/).map((q) =>
    KEEP_FLOW[q.name] ? { ...q, flow: KEEP_FLOW[q.name] } : q,
  );
  let g: ModelPart[];
  switch (f.role) {
    case ROLE.MINER:
      g = miner(f, gear);
      break;
    case ROLE.CARPENTER:
      g = carpenter(f, gear);
      break;
    case ROLE.PORTER:
      g = porter(f, gear);
      break;
    default:
      g = smith(f, gear);
  }
  g = g.map((q) => (KEEP_FLOW[q.name] && !q.flow ? { ...q, flow: KEEP_FLOW[q.name] } : q));
  return [...b, ...face(f), ...beard(f), ...costume(f), ...g];
}
