/**
 * Memory Discs (Krążki Pamięci) and their texts. Owner: writer W3 "Krążki i Kronika" (texts), quest-designer
 * (placement, effects). Quotas: DISC_QUOTA in questsSchema.ts (01-world.md section 9 + 6 shards).
 * Shard 1 stays in the Hammer of Memory (tutorial); shards 2-6 are placed by the quests of Acts I-IV.
 */
import type { MemoryDisc, TextEntry, TextTable } from './questsSchema';

const d = (kind: TextEntry['kind'], pl: string, speaker?: string, dir?: string): TextEntry =>
  ({ kind, pl, speaker, dir, status: 'draft' });

export const DISCS: readonly MemoryDisc[] = [
  {
    id: 'disc_shard_1',
    category: 'shard',
    shard: 1,
    title: 'disc.shard_1.title',
    recorder: 'gostomir',
    year: 0,
    biome: 'limestone',
    placePl: 'w obuchu Młota Pamięci (jedyny odłamek, który został); odtwarzany w KM1 Pieśnią Odczytu brata Cichosława',
    visionPl: 'ostatnie sekundy króla z jego oczu: rozeta niszy, pył w pierścieniach Pieśni, ciepło na plecach, kątem oka szara wąska dłoń na stemplu nr 4; obraz urywa się z Pieśnią',
    lines: ['disc.shard_1.l1', 'disc.shard_1.l2'],
    chronicle: 'disc.shard_1.chr',
  },
];

export const TEXT_DISCS: TextTable = {
  'disc.shard_1.title': d('title', 'Odłamek pierwszy: Ostatnia zwrotka'),
  'disc.shard_1.l1': d('disc', 'Ciepło… skąd tu ciepło? Nikt nie palił.', 'gostomir', 'szept między wersami Kołysanki'),
  'disc.shard_1.l2': d('disc', 'Ty… ja cię znam. Znam ten kolor skóry.', 'gostomir', 'urwane; obraz pęka w pół słowa'),
  'disc.shard_1.chr': d('chronicle', 'Odłamek Krążka Gostomira pokazał w chwili zawału szarą dłoń na czwartym stemplu.'),
};
