/**
 * Illustrated cut-out cards (owner's art prototype, contract v3.2) — the STATION's reading of the slicer manifest
 * (`scripts/art-slice.py`, format `underhearth-art-cutout/1`). Owner: W3 "Technical artist" (renderer side).
 * The model team's builder (`buildArtDwarf` in model/index.ts, W1) is preferred when it exists; this one lets the
 * station render `art-gornik` without it and documents how the manifest is read:
 *  - every part is one textured quad on its bone (rigid, weight 1), in REST MODEL SPACE of the DRAWN joints
 *    (`rest.drawn`: the art variant's exception to referenceJoints);
 *  - `anchorModel` = model (x, y) of the card's top-left corner, `sizeModel` = its width and height (x to +X, y down),
 *    `rect` = atlas pixels [x, y, w, h] from the top-left (the atlas is already mirrored: u grows toward +X);
 *  - `layer` -1 / 0 / +1 = far side / body / near side at z -0.25 / 0 / +0.25 (`order` separates cards of a layer);
 *  - colour white, slot FIXED, `aUv` with v up; no ink hull (the drawing has its own line).
 * The atlas and the manifest are derived from the owner's local images and never enter the repository.
 */
import * as THREE from 'three';
import { BONE, BONE_COUNT, HOLD, type RigInput, type ToolInfo } from '../../anim/types';
import { PROPORTIONS_A } from '../direction';
import { SLOT, type DwarfMesh, type DwarfModel, type DwarfSpec, type PartDef } from '../types';

export interface ArtPart {
  name: string;
  bone: string;
  boneId: number;
  layer: -1 | 0 | 1;
  order: number;
  rect: [number, number, number, number];
  pivotPx: [number, number];
  anchorModel: [number, number];
  sizeModel: [number, number];
  modelPerPx: number;
  ident?: string;
  tool?: ToolInfo;
  emissive?: number;
}

export interface ArtManifest {
  format: string;
  atlas: { file: string; width: number; height: number };
  units: { modelPerPx: number; heightModel: number };
  bones: string[];
  rest: { drawn: [number, number, number][] };
  lamp: { bone: string; offset: [number, number, number]; radius: number };
  parts: ArtPart[];
}

/** Depth of the three card layers (model units) and the step between cards of one layer. */
export const LAYER_Z = 0.25;
export const ORDER_Z = 0.004;

/** One textured card per part: position, normal (+Z), white colour, FIXED slot, rigid skinning, aUv. */
export function artCardsGeometry(m: ArtManifest): THREE.BufferGeometry {
  const n = m.parts.length;
  const pos = new Float32Array(n * 4 * 3);
  const nrm = new Float32Array(n * 4 * 3);
  const col = new Float32Array(n * 4 * 3).fill(1);
  const slot = new Float32Array(n * 4).fill(SLOT.FIXED);
  const bones = new Float32Array(n * 4 * 2);
  const w = new Float32Array(n * 4).fill(1);
  const emi = new Float32Array(n * 4);
  const layer = new Float32Array(n * 4);
  const uv = new Float32Array(n * 4 * 2);
  const idx: number[] = [];
  const AW = m.atlas.width;
  const AH = m.atlas.height;
  // draw order = layer, then order (the station's art material layers the cards by index order, see materials.ts)
  const sorted = [...m.parts].sort((a, b) => a.layer - b.layer || a.order - b.order);
  sorted.forEach((p, k) => {
    const [ax, ay] = p.anchorModel;
    const [sw, sh] = p.sizeModel;
    const z = p.layer * LAYER_Z + p.order * ORDER_Z;
    const [rx, ry, rw, rh] = p.rect;
    // corners: top-left, top-right, bottom-right, bottom-left
    const xs = [ax, ax + sw, ax + sw, ax];
    const ys = [ay, ay, ay - sh, ay - sh];
    const us = [rx / AW, (rx + rw) / AW, (rx + rw) / AW, rx / AW];
    const vs = [1 - ry / AH, 1 - ry / AH, 1 - (ry + rh) / AH, 1 - (ry + rh) / AH];
    for (let c = 0; c < 4; c++) {
      const v = k * 4 + c;
      pos.set([xs[c]!, ys[c]!, z], v * 3);
      nrm.set([0, 0, 1], v * 3);
      bones.set([p.boneId, p.boneId], v * 2);
      emi[v] = p.emissive ?? 0;
      layer[v] = p.layer;
      uv.set([us[c]!, vs[c]!], v * 2);
    }
    const b = k * 4;
    idx.push(b, b + 3, b + 2, b, b + 2, b + 1); // counter-clockwise seen from +Z (the camera side in profile)
  });
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.BufferAttribute(nrm, 3));
  g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  g.setAttribute('aSlot', new THREE.BufferAttribute(slot, 1));
  g.setAttribute('aBones', new THREE.BufferAttribute(bones, 2));
  g.setAttribute('aWeight', new THREE.BufferAttribute(w, 1));
  g.setAttribute('aEmissive', new THREE.BufferAttribute(emi, 1));
  g.setAttribute('aLayer', new THREE.BufferAttribute(layer, 1));
  g.setAttribute('aUv', new THREE.BufferAttribute(uv, 2));
  g.setIndex(idx);
  g.computeBoundingBox();
  g.computeBoundingSphere();
  return g;
}

/** The model of the illustrated miner from a manifest (every role shows the miner: prototype limit). */
export function buildArtCards(m: ArtManifest, spec: DwarfSpec, atlasUrl: string, variantId = 'art-gornik'): DwarfModel {
  const rest = new Float32Array(BONE_COUNT * 3);
  m.rest.drawn.forEach((j, b) => rest.set(j, b * 3));
  const geometry = artCardsGeometry(m);
  const mesh = (lod: 0 | 1 | 2): DwarfMesh => ({ lod, mode: 'welded', geometry, hull: null, parts: null, triangles: m.parts.length * 2, textured: true });
  const pick = m.parts.find((p) => p.tool);
  const lampBone = BONE[m.lamp.bone as keyof typeof BONE] ?? BONE.HEAD;
  const rig: RigInput = {
    rest,
    toolR: pick?.tool ?? null,
    toolL: null,
    hold: HOLD.TOOL_SHOULDER,
    back: 'apron',
    front: 'none',
    lamp: { bone: lampBone, offset: [m.lamp.offset[0], m.lamp.offset[1], m.lamp.offset[2]], color: [1.5, 1.08, 0.62], radius: m.lamp.radius },
    seed: spec.seed,
  };
  const parts: PartDef[] = m.parts.map((p) => ({
    name: p.name,
    bone: p.boneId as PartDef['bone'],
    shape: { k: 'box', w: 0.01, h: p.sizeModel[1], d: p.sizeModel[0] },
    t: [p.anchorModel[0] + p.sizeModel[0] / 2, p.anchorModel[1] - p.sizeModel[1] / 2, p.layer * LAYER_Z],
    slot: SLOT.FIXED,
    layer: p.layer,
    identity: !!p.ident,
    ink: 0,
  }));
  return {
    variantId,
    spec: { ...spec, proportions: spec.proportions ?? PROPORTIONS_A },
    rig,
    lods: [mesh(0), mesh(1), mesh(2)],
    viewYawDeg: 0,
    parts,
    atlas: { url: atlasUrl, width: m.atlas.width, height: m.atlas.height },
  };
}
