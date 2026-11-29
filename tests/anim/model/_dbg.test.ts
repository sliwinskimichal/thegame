import { it } from 'vitest';
import { PROPORTION_PRESETS } from '../../../src/render/characters/direction';
import { makeSpec } from '../../../src/render/characters/model/spec';
import { assemble } from '../../../src/render/characters/model/build';
import { atLod, drawnAt } from '../../../src/render/characters/model/part';
import { mergeGroups, partProfile } from '../../../src/render/characters/model/techniques/common';
it('dbg', () => {
  const a = assemble(makeSpec(7, 3, 0, PROPORTION_PRESETS.A_PLUS), 2);
  const body = a.parts.filter((p) => drawnAt(p, 1) && p.fromLod !== 2).map((p) => atLod(p, 1));
  const prof = body.map((p) => partProfile(p));
  const g = mergeGroups(body, prof);
  console.log('parts', body.length, 'groups', g.length);
  console.log(g.map((x) => x.map((i) => body[i]!.name).join('+')).join(' | '));
});
