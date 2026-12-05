// W1: the illustrated cut-out model (`art-gornik`, contract v3.2) built from a manifest. The fixture below is a
// synthetic manifest (numbers only) — the owner's art and its derived atlas never enter the repository.
import * as THREE from 'three';
import { describe, expect, it } from 'vitest';
import { BONE, BONE_COUNT, BONE_NAMES } from '../../../src/render/anim/types';
import { PROPORTION_PRESETS, referenceJoints } from '../../../src/render/characters/direction';
import { ART_LAYER_Z, buildArtDwarf, makeSpec, validateArtManifest, type ArtManifest } from '../../../src/render/characters/model/index';
import { MESH_ATTRIBUTES, SLOT } from '../../../src/render/characters/types';

const NAMES = Object.keys(BONE) as (keyof typeof BONE)[];

function fixture(): ArtManifest {
  const ref = referenceJoints(PROPORTION_PRESETS.A);
  const drawn = NAMES.map((_, b) => [ref[b * 3]! * 0.95, ref[b * 3 + 1]! * 0.92, ref[b * 3 + 2]!] as [number, number, number]);
  const part = (name: string, bone: keyof typeof BONE, layer: -1 | 0 | 1, order: number, rect: [number, number, number, number], anchor: [number, number]) => ({
    name,
    bone,
    boneId: BONE[bone],
    layer,
    order,
    rect,
    pivotPx: [rect[2] / 2, rect[3] / 2] as [number, number],
    anchorModel: anchor,
    sizeModel: [rect[2] * 0.004, rect[3] * 0.004] as [number, number],
    modelPerPx: 0.004,
  });
  return {
    format: 'underhearth-art-cutout/1',
    source: { file: 'fixture.png', view: 'BOK', mirrored: true },
    atlas: { file: 'atlas.png', width: 256, height: 512 },
    units: { modelPerPx: 0.004, heightModel: 1.294 },
    bones: NAMES,
    rest: { drawn, reference: NAMES.map((_, b) => [ref[b * 3]!, ref[b * 3 + 1]!, ref[b * 3 + 2]!] as [number, number, number]) },
    lamp: { bone: 'HEAD', offset: [0.05, 1.4, 0], radius: 2 },
    parts: [
      part('arm.L', 'ARM_L', -1, 4, [0, 0, 40, 60], [-0.2, 0.8]),
      part('torso', 'SPINE', 0, 3, [40, 0, 120, 110], [-0.25, 0.8]),
      { ...part('head', 'HEAD', 0, 7, [0, 120, 190, 220], [-0.36, 1.6]), ident: 'headgear' as const },
      { ...part('beard.top', 'BEARD', 0, 6, [160, 0, 90, 60], [0.03, 0.82]), flow: [0.15, -1, 0] as [number, number, number] },
      { ...part('pick', 'TOOL_R', 1, 3, [0, 350, 240, 150], [-0.57, 1.35]), ident: 'tool' as const, tool: { kind: 'pick' as const, length: 1.09, head: 0.84, gripL: 0.28, strike: [0.39, 0.75, 0] as [number, number, number] } },
      part('arm.R', 'ARM_R', 1, 4, [200, 120, 40, 60], [-0.17, 0.79]),
    ],
  };
}

describe('art-gornik: textured cut-out cards from a manifest (contract v3.2)', () => {
  const spec = makeSpec(5, 0, 0, PROPORTION_PRESETS.A);

  it('validates the manifest and rejects broken ones', () => {
    const m = fixture();
    expect(() => validateArtManifest(m)).not.toThrow();
    expect(() => validateArtManifest({ ...m, parts: [{ ...m.parts[0]!, rect: [250, 0, 40, 10] }] })).toThrow(/outside/);
    expect(() => validateArtManifest({ ...m, parts: [{ ...m.parts[0]!, bone: 'TAIL' as never }] })).toThrow(/unknown bone/);
    expect(BONE_NAMES.length).toBe(BONE_COUNT);
  });

  it('builds one quad per part with the contract attributes, aUv inside the atlas rect, white FIXED, textured, no hull', () => {
    const m = fixture();
    const model = buildArtDwarf(m, spec);
    expect(model.variantId).toBe('art-gornik');
    expect(model.viewYawDeg).toBe(0);
    expect(model.atlas).toEqual({ url: 'art/gornik/atlas.png', width: 256, height: 512 });
    for (const lod of model.lods) {
      expect(lod.textured).toBe(true);
      expect(lod.hull).toBeNull();
      expect(lod.mode).toBe('welded');
      expect(lod.triangles).toBe(m.parts.length * 2);
      const g = lod.geometry!;
      for (const a of [...MESH_ATTRIBUTES, 'aUv', 'aFlow']) expect(g.getAttribute(a), a).toBeDefined();
      expect(g.getAttribute('position').count).toBe(m.parts.length * 4);
    }
    const g = model.lods[0].geometry!;
    const pos = g.getAttribute('position') as THREE.BufferAttribute;
    const uv = g.getAttribute('aUv') as THREE.BufferAttribute;
    const col = g.getAttribute('color') as THREE.BufferAttribute;
    const slot = g.getAttribute('aSlot') as THREE.BufferAttribute;
    const bones = g.getAttribute('aBones') as THREE.BufferAttribute;
    const lay = g.getAttribute('aLayer') as THREE.BufferAttribute;
    m.parts.forEach((p, i) => {
      const [rx, ry, rw, rh] = p.rect;
      for (let k = 0; k < 4; k++) {
        const v = i * 4 + k;
        expect(col.getX(v)).toBe(1);
        expect(slot.getX(v)).toBe(SLOT.FIXED);
        expect(bones.getX(v)).toBe(p.boneId);
        expect(lay.getX(v)).toBe(p.layer);
        const u = uv.getX(v) * 256;
        const w = (1 - uv.getY(v)) * 512;
        expect(u === rx || Math.abs(u - (rx + rw)) < 1e-3).toBe(true);
        expect(Math.abs(w - ry) < 1e-3 || Math.abs(w - (ry + rh)) < 1e-3).toBe(true);
        // card corners at anchor / anchor + size; depth from the layer
        expect(pos.getX(v) >= p.anchorModel[0] - 1e-6 && pos.getX(v) <= p.anchorModel[0] + p.sizeModel[0] + 1e-6).toBe(true);
        expect(pos.getY(v) <= p.anchorModel[1] + 1e-6 && pos.getY(v) >= p.anchorModel[1] - p.sizeModel[1] - 1e-6).toBe(true);
        expect(Math.abs(pos.getZ(v) - ART_LAYER_Z[p.layer])).toBeLessThan(0.05);
      }
    });
    // nearer layers are in front; inside a layer a higher order is in front
    const zOf = (name: string) => pos.getZ(m.parts.findIndex((p) => p.name === name) * 4);
    expect(zOf('arm.R')).toBeGreaterThan(zOf('head'));
    expect(zOf('head')).toBeGreaterThan(zOf('beard.top'));
    expect(zOf('beard.top')).toBeGreaterThan(zOf('torso'));
    expect(zOf('torso')).toBeGreaterThan(zOf('arm.L'));
  });

  it('rigs with the joints measured on the drawing, the drawn pick and the kaganek', () => {
    const m = fixture();
    const model = buildArtDwarf(m, spec);
    m.rest.drawn.forEach((j, b) => {
      for (let k = 0; k < 3; k++) expect(model.rig.rest[b * 3 + k]).toBeCloseTo(j[k]!, 6);
    });
    expect(model.rig.toolR!.kind).toBe('pick');
    expect(model.rig.toolR!.length).toBeCloseTo(1.09);
    expect(model.rig.lamp.bone).toBe(BONE.HEAD);
    expect(model.rig.lamp.radius).toBe(2);
    expect(model.parts.filter((p) => p.identity).map((p) => p.ident).sort()).toEqual(['headgear', 'tool']);
  });

  it('skips alternative cards (kept in the atlas for other poses)', () => {
    const m = fixture();
    const withAlt = { ...m, parts: [...m.parts, { ...m.parts[5]!, name: 'hand.R.open', alt: true }] };
    expect(buildArtDwarf(withAlt, spec).lods[0].triangles).toBe(m.parts.length * 2);
  });

  it('is deterministic and builds the miner for every role (prototype limit)', () => {
    const m = fixture();
    const a = buildArtDwarf(m, spec).lods[0].geometry!;
    const b = buildArtDwarf(m, makeSpec(99, 3, 2, PROPORTION_PRESETS.A)).lods[0].geometry!;
    for (const name of ['position', 'aUv', 'aBones', 'aLayer']) expect(Array.from((b.getAttribute(name) as THREE.BufferAttribute).array)).toEqual(Array.from((a.getAttribute(name) as THREE.BufferAttribute).array));
  });
});
