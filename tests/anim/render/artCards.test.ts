// Illustrated cut-out cards (contract v3.2, owner's art prototype): the station's manifest reader (owner: W3).
// Synthetic manifest only — the owner's atlas and manifest never enter the repository.
import { describe, expect, it } from 'vitest';
import { BONE, BONE_COUNT } from '../../../src/render/anim/types';
import { PROPORTIONS_A } from '../../../src/render/characters/direction';
import { artCardsGeometry, buildArtCards, type ArtManifest } from '../../../src/render/characters/render/artCards';
import { SLOT } from '../../../src/render/characters/types';

const manifest: ArtManifest = {
  format: 'underhearth-art-cutout/1',
  atlas: { file: 'atlas.png', width: 512, height: 1024 },
  units: { modelPerPx: 0.004, heightModel: 1.294 },
  bones: [],
  rest: { drawn: Array.from({ length: BONE_COUNT }, (_, b) => [0, b * 0.05, 0] as [number, number, number]) },
  lamp: { bone: 'HEAD', offset: [0.05, 1.4, 0], radius: 2 },
  parts: [
    { name: 'arm.R', bone: 'ARM_R', boneId: BONE.ARM_R, layer: 1, order: 2, rect: [10, 20, 40, 80], pivotPx: [5, 5], anchorModel: [0.1, 0.8], sizeModel: [0.16, 0.32], modelPerPx: 0.004 },
    { name: 'torso', bone: 'SPINE', boneId: BONE.SPINE, layer: 0, order: 1, rect: [100, 0, 200, 300], pivotPx: [0, 0], anchorModel: [-0.3, 0.9], sizeModel: [0.8, 1.2], modelPerPx: 0.004 },
    { name: 'arm.L', bone: 'ARM_L', boneId: BONE.ARM_L, layer: -1, order: 0, rect: [10, 120, 40, 80], pivotPx: [5, 5], anchorModel: [0.0, 0.8], sizeModel: [0.16, 0.32], modelPerPx: 0.004 },
  ],
};

describe('illustrated cut-out cards (v3.2)', () => {
  it('one quad per part, drawn far -> body -> near, UV from the atlas rect with v up', () => {
    const g = artCardsGeometry(manifest);
    expect(g.getAttribute('position')!.count).toBe(12);
    expect(g.index!.count).toBe(18);
    const bones = g.getAttribute('aBones')!;
    // draw order: layer -1 (arm.L), 0 (torso), +1 (arm.R)
    expect([bones.getX(0), bones.getX(4), bones.getX(8)]).toEqual([BONE.ARM_L, BONE.SPINE, BONE.ARM_R]);
    const uv = g.getAttribute('aUv')!;
    // torso: rect x 100..300 of 512, y 0..300 of 1024 (top-left), v up
    expect(uv.getX(4)).toBeCloseTo(100 / 512, 6);
    expect(uv.getY(4)).toBeCloseTo(1, 6);
    expect(uv.getY(6)).toBeCloseTo(1 - 300 / 1024, 6);
    const pos = g.getAttribute('position')!;
    expect(pos.getX(4)).toBeCloseTo(-0.3, 6); // anchor = top-left corner
    expect(pos.getY(6)).toBeCloseTo(0.9 - 1.2, 6);
    for (let i = 0; i < 12; i++) {
      expect(g.getAttribute('aSlot')!.getX(i)).toBe(SLOT.FIXED);
      expect(g.getAttribute('aWeight')!.getX(i)).toBe(1);
    }
  });
  it('model: textured welded meshes without hull, drawn rest joints, atlas url, lamp on the head', () => {
    const m = buildArtCards(manifest, { seed: 3, role: 0, social: 0, proportions: PROPORTIONS_A, palette: {} as never, braids: 1, beardShape: 0.5 }, 'art/gornik/atlas.png');
    for (const l of m.lods) {
      expect(l.textured).toBe(true);
      expect(l.hull).toBeNull();
      expect(l.mode).toBe('welded');
      expect(l.triangles).toBe(6);
    }
    expect(m.atlas).toEqual({ url: 'art/gornik/atlas.png', width: 512, height: 1024 });
    expect(m.rig.rest[BONE.HEAD * 3 + 1]).toBeCloseTo(BONE.HEAD * 0.05, 6);
    expect(m.rig.lamp.bone).toBe(BONE.HEAD);
    expect(m.viewYawDeg).toBe(0);
  });
});
