/**
 * Model of the illustrated cut-out variant `art-gornik` (owner: W1; contract v3.2). Every manifest part becomes a
 * textured card (one quad) rigidly skinned to its bone: rest model space from the manifest (anchor + size), atlas
 * UV from the part rectangle (v up), depth from the layer (-1 / 0 / +1 -> z -0.25 / 0 / +0.25) plus the order
 * inside the layer. Mesh contract: MESH_ATTRIBUTES + `aUv` (+ `aFlow` zero), colour white, aSlot FIXED,
 * `textured: true`, no ink hull (the drawing has its own line). Rest joints are the ones MEASURED ON THE DRAWING
 * (contract exception for this variant, approved by the lead); every role builds the miner (prototype limit).
 */
import * as THREE from 'three';
import { BONE_COUNT, HOLD, type RigInput, type ToolInfo } from '../../anim/types';
import { FIXED_COLORS } from '../direction';
import { SLOT, type DwarfMesh, type DwarfModel, type DwarfSpec, type LodLevel, type PartDef } from '../types';
import { artBone, validateArtManifest, type ArtManifest } from './manifest';

export const ART_VARIANT_ID = 'art-gornik';
/** Depth of the three card layers (same as the papercut technique). */
export const ART_LAYER_Z = { [-1]: -0.25, 0: 0, 1: 0.25 } as const;
/** Depth step between cards of one layer (front faces never z-fight). */
export const ART_ORDER_STEP = 0.004;

export interface ArtBuildOptions {
  /** Atlas URL relative to the page (default `art/gornik/atlas.png`; the file is never in the repo). */
  atlasUrl?: string;
}

function lampColor(): [number, number, number] {
  const c = new THREE.Color(FIXED_COLORS.lampFlame);
  return [c.r, c.g, c.b];
}

function cardGeometry(manifest: ArtManifest): { geometry: THREE.BufferGeometry; parts: PartDef[] } {
  // alternative cards (e.g. the open glove of the side view) stay in the atlas but are not built
  const m: ArtManifest = { ...manifest, parts: manifest.parts.filter((p) => !p.alt) };
  const W = m.atlas.width;
  const H = m.atlas.height;
  const pos: number[] = [];
  const nrm: number[] = [];
  const col: number[] = [];
  const slot: number[] = [];
  const bones: number[] = [];
  const weight: number[] = [];
  const emi: number[] = [];
  const layer: number[] = [];
  const uv: number[] = [];
  const flow: number[] = [];
  const index: number[] = [];
  const parts: PartDef[] = [];
  // draw order: layer, then order, then manifest index (stable)
  const sorted = m.parts.map((p, i) => ({ p, i })).sort((a, b) => a.p.layer - b.p.layer || a.p.order - b.p.order || a.i - b.i);
  const rank = new Map<number, number>();
  for (const layerId of [-1, 0, 1]) sorted.filter((s) => s.p.layer === layerId).forEach((s, r) => rank.set(s.i, r));
  m.parts.forEach((p, i) => {
    const bone = artBone(p.bone);
    const [x0m, y1m] = p.anchorModel;
    const [wm, hm] = p.sizeModel;
    const x1m = x0m + wm;
    const y0m = y1m - hm;
    const z = ART_LAYER_Z[p.layer] + rank.get(i)! * ART_ORDER_STEP;
    const [rx, ry, rw, rh] = p.rect;
    const u0 = rx / W;
    const u1 = (rx + rw) / W;
    const v1 = 1 - ry / H;
    const v0 = 1 - (ry + rh) / H;
    const base = pos.length / 3;
    const corners: [number, number, number, number][] = [
      [x0m, y0m, u0, v0],
      [x1m, y0m, u1, v0],
      [x1m, y1m, u1, v1],
      [x0m, y1m, u0, v1],
    ];
    for (const [x, y, u, v] of corners) {
      pos.push(x, y, z);
      nrm.push(0, 0, 1);
      col.push(1, 1, 1);
      slot.push(SLOT.FIXED);
      bones.push(bone, bone);
      weight.push(1);
      emi.push(0);
      layer.push(p.layer);
      uv.push(u, v);
      const f = p.flow;
      const fl = f ? Math.hypot(f[0], f[1], f[2]) || 1 : 1;
      if (f) flow.push(f[0] / fl, f[1] / fl, f[2] / fl);
      else flow.push(0, 0, 0);
    }
    index.push(base, base + 1, base + 2, base, base + 2, base + 3);
    parts.push({
      name: p.name,
      bone,
      shape: { k: 'outline', pts: [[-wm / 2, -hm / 2], [wm / 2, -hm / 2], [wm / 2, hm / 2], [-wm / 2, hm / 2]], d: 0 },
      t: [(x0m + x1m) / 2, (y0m + y1m) / 2, z],
      slot: SLOT.FIXED,
      layer: p.layer,
      ...(p.ident ? { identity: true, ident: p.ident } : {}),
      ...(p.flow ? { flow: p.flow } : {}),
    });
  });
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('normal', new THREE.Float32BufferAttribute(nrm, 3));
  g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  g.setAttribute('aSlot', new THREE.Float32BufferAttribute(slot, 1));
  g.setAttribute('aBones', new THREE.Float32BufferAttribute(bones, 2));
  g.setAttribute('aWeight', new THREE.Float32BufferAttribute(weight, 1));
  g.setAttribute('aEmissive', new THREE.Float32BufferAttribute(emi, 1));
  g.setAttribute('aLayer', new THREE.Float32BufferAttribute(layer, 1));
  g.setAttribute('aUv', new THREE.Float32BufferAttribute(uv, 2));
  g.setAttribute('aFlow', new THREE.Float32BufferAttribute(flow, 3));
  g.setIndex(new THREE.BufferAttribute(new Uint16Array(index), 1));
  g.computeBoundingBox();
  g.computeBoundingSphere();
  return { geometry: g, parts };
}

/** Rig input of the art model: rest joints measured on the drawing, the drawn pick, the kaganek. */
export function artRig(m: ArtManifest, seed: number): RigInput {
  const rest = new Float32Array(BONE_COUNT * 3);
  m.rest.drawn.forEach((j, b) => {
    rest[b * 3] = j[0];
    rest[b * 3 + 1] = j[1];
    rest[b * 3 + 2] = j[2];
  });
  const toolPart = m.parts.find((p) => !p.alt && p.tool && artBone(p.bone) === artBone('TOOL_R'));
  const toolR: ToolInfo | null = toolPart?.tool
    ? { kind: toolPart.tool.kind, length: toolPart.tool.length, gripL: toolPart.tool.gripL, head: toolPart.tool.head, strike: toolPart.tool.strike }
    : null;
  return {
    rest,
    toolR,
    toolL: null,
    hold: HOLD.TOOL_SHOULDER,
    // the drawn tylnik is a round shield on the back socket: rigid with the chest, no swinging apron
    back: 'none',
    front: 'none',
    lamp: { bone: artBone(m.lamp.bone), offset: m.lamp.offset, color: lampColor(), radius: m.lamp.radius },
    seed,
  };
}

/**
 * Build the illustrated cut-out dwarf from a manifest. Deterministic (pure function of the manifest); every
 * role gives the miner (the owner's card shows one role). LOD0, LOD1 and LOD2 share the same cards.
 */
export function buildArtDwarf(manifest: ArtManifest, spec: DwarfSpec, opts: ArtBuildOptions = {}): DwarfModel {
  validateArtManifest(manifest);
  const { geometry, parts } = cardGeometry(manifest);
  const tris = (geometry.getIndex()!.count / 3) | 0;
  const mesh = (lod: LodLevel): DwarfMesh => ({ lod, mode: 'welded', geometry, hull: null, parts: null, triangles: tris, textured: true });
  return {
    variantId: ART_VARIANT_ID,
    spec,
    rig: artRig(manifest, spec.seed),
    lods: [mesh(0), mesh(1), mesh(2)],
    viewYawDeg: 0,
    parts,
    atlas: { url: opts.atlasUrl ?? 'art/gornik/atlas.png', width: manifest.atlas.width, height: manifest.atlas.height },
  };
}
