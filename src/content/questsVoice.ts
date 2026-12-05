/**
 * The persona's voice: order acknowledgements ("rozkazy jako głos króla", owner's decision 2026-11-28).
 * Owner: writer W1 (Gostomir) and W2 (successor). Every set needs >= 3 lines; the runtime avoids repeats.
 */
import type { OrderVoice, TextEntry, TextTable } from './questsSchema';

const o = (pl: string, dir?: string): TextEntry => ({ kind: 'order', speaker: 'player', pl, dir, status: 'draft' });

export const ORDER_VOICES: readonly OrderVoice[] = [
  { id: 'king_dig', persona: 'gostomir', order: 'dig', lines: ['voice.king.dig.1', 'voice.king.dig.2', 'voice.king.dig.3'] },
  { id: 'king_build', persona: 'gostomir', order: 'build', lines: ['voice.king.build.1', 'voice.king.build.2', 'voice.king.build.3'] },
  { id: 'successor_dig', persona: 'successor', order: 'dig', lines: ['voice.succ.dig.1', 'voice.succ.dig.2', 'voice.succ.dig.3'] },
];

export const TEXT_VOICE: TextTable = {
  'voice.king.dig.1': o('Tu. Wzdłuż warstwy.'),
  'voice.king.dig.2': o('Kopcie. Skała nie ucieknie, ale my się starzejemy.'),
  'voice.king.dig.3': o('Zapukać i kopać. W tej kolejności.'),
  'voice.king.build.1': o('Stawiać tutaj. Krzywo, to rozbiorę osobiście.'),
  'voice.king.build.2': o('Tu ma stanąć. Za sto lat ktoś mi podziękuje.'),
  'voice.king.build.3': o('Budujcie. Ja popatrzę, to też praca.'),
  'voice.succ.dig.1': o('Tutaj… Kopcie tutaj.', 'pierwsze tygodnie: niepewnie, potem pewniej (W2: warianty wg Autorytetu)'),
  'voice.succ.dig.2': o('Wzdłuż warstwy. Tak by kazał.'),
  'voice.succ.dig.3': o('Kopać. Zapukajcie najpierw.'),
};
