/**
 * Manifest of the illustrated cut-out path (owner: W1; format written by scripts/art-slice.py, documented in
 * docs/team/dwarf-team/ART-MANIFEST.md). The manifest and its atlas are DERIVED FROM THE OWNER'S LOCAL ART
 * (.reference/owner-art/, git-ignored): they are loaded at run time by the stand (fetch) and never committed.
 * Units: model units (contract v2); atlas pixels with the origin at the top-left.
 */
import { BONE, BONE_COUNT, type BoneId } from '../../anim/types';

export type ArtBoneName = keyof typeof BONE;

export interface ArtToolInfo {
  kind: 'pick' | 'axe' | 'hammer' | 'tongs' | 'staff' | 'none';
  length: number;
  head: number;
  gripL: number;
  strike: [number, number, number];
}

export interface ArtPart {
  name: string;
  bone: ArtBoneName;
  boneId: number;
  /** -1 far side, 0 body, +1 near side. */
  layer: -1 | 0 | 1;
  /** Draw order inside the layer (higher = nearer the camera). */
  order: number;
  /** Atlas rectangle [x, y, w, h] in px, origin top-left. */
  rect: [number, number, number, number];
  /** The bone joint inside the part image (px from the image's top-left). */
  pivotPx: [number, number];
  /** Rest model space position of the image's TOP-LEFT corner. */
  anchorModel: [number, number];
  /** Width and height of the card in model units. */
  sizeModel: [number, number];
  modelPerPx: number;
  ident?: 'headgear' | 'tool' | 'load' | 'back' | 'apron' | 'lamp';
  flow?: [number, number, number];
  ink?: number;
  tool?: ArtToolInfo;
  synthetic?: string;
  copyOf?: string;
  inpaintedPx?: number;
  note?: string;
  /** Alternative card (e.g. the open hanging glove of the side view): kept in the atlas, not built by default. */
  alt?: boolean;
}

export interface ArtManifest {
  format: 'underhearth-art-cutout/1';
  comment?: string;
  source: { file: string; view: string; mirrored: boolean };
  /** alpha 'premultiplied' (rgb × a where a > 0; the edge colour bled `bleedPx` px under alpha 0 for alpha-tested
   *  sampling and mipmaps) or 'straight' (round-1 atlases). */
  atlas: { file: string; width: number; height: number; alpha?: 'straight' | 'premultiplied'; colourBleed?: boolean; bleedPx?: number; edges?: Record<string, unknown> };
  units: { modelPerPx: number; heightModel: number; note?: string };
  /** Bone names in BONE order (upper case, as the keys of BONE). */
  bones: ArtBoneName[];
  /** Rest joints per bone (model units): measured on the drawing, and referenceJoints(A) for comparison. */
  rest: { drawn: [number, number, number][]; reference: [number, number, number][]; note?: string };
  lamp: { bone: ArtBoneName; offset: [number, number, number]; radius: number };
  layers?: Record<string, string>;
  parts: ArtPart[];
  notes?: string[];
  /** Edge check of the slicer at the Izba and Gród heights (light pixels on the silhouette rim). */
  edgeCheck?: Record<string, { bandPx: number; brightPx: number; ringPx?: number; lightRingPx?: number; lightRingShare?: number }>;
}

/** Bone id of a manifest bone name (throws on an unknown name: no bone outside BONE). */
export function artBone(name: string): BoneId {
  const id = (BONE as Record<string, number>)[name];
  if (id === undefined) throw new Error(`art manifest: unknown bone "${name}"`);
  return id as BoneId;
}

/** Structural check of a manifest (throws with a readable message). */
export function validateArtManifest(m: ArtManifest): void {
  if (m.format !== 'underhearth-art-cutout/1') throw new Error(`art manifest: unsupported format "${m.format}"`);
  if (m.bones.length !== BONE_COUNT) throw new Error(`art manifest: ${m.bones.length} bones, expected ${BONE_COUNT}`);
  m.bones.forEach((b, i) => {
    if (artBone(b) !== i) throw new Error(`art manifest: bone ${b} at index ${i}`);
  });
  if (m.rest.drawn.length !== BONE_COUNT) throw new Error('art manifest: rest.drawn must list every bone');
  if (!(m.atlas.width > 0 && m.atlas.height > 0)) throw new Error('art manifest: atlas size');
  for (const p of m.parts) {
    if (artBone(p.bone) !== p.boneId) throw new Error(`art manifest: part ${p.name} bone id mismatch`);
    const [x, y, w, h] = p.rect;
    if (x < 0 || y < 0 || w <= 0 || h <= 0 || x + w > m.atlas.width || y + h > m.atlas.height) throw new Error(`art manifest: part ${p.name} rect outside the atlas`);
    if (![-1, 0, 1].includes(p.layer)) throw new Error(`art manifest: part ${p.name} layer ${p.layer}`);
    if (!(p.sizeModel[0] > 0 && p.sizeModel[1] > 0)) throw new Error(`art manifest: part ${p.name} size`);
  }
}
