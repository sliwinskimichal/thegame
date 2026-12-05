# Szablon promptu: karta części do wycinanki (górnik)

Cel: źródło do animacji wycinankowej (części postaci osobno, każda kompletna, także w miejscach zwykle zasłoniętych),
żeby w grze nie brakowało elementów ciała i nie zostawała jasna obwódka z tła papieru.

**Jak użyć (Gemini):** dołącz jako obraz wzorcowy dotychczasową kartę postaci górnika, wklej prompt poniżej,
wygeneruj 2–3 wersje i wybierz tę, w której części są kompletne i rozdzielone. Prompt jest po angielsku, bo
generatory obrazów trzymają się wtedy instrukcji dokładniej.

```
Using the attached dwarf miner as the exact character reference (same face, helmet with oil lamp and tuft,
beard, ragged tunic, belt, gloves, boots, round back shield and pickaxe, same hand-inked illustration style
and colours), create a 2D CUT-OUT ANIMATION PART SHEET (puppet rig parts) for this character.

Layout: every body part drawn SEPARATELY, side view facing RIGHT, with clear empty space between parts.
Background: solid flat magenta (#FF00FF), no texture, no paper, no shadows on the background.
Lighting: flat and even, no cast shadows, no rim light; keep the black ink outline and inner ink lines.
Each part must be COMPLETE, including areas normally hidden behind other parts, and must extend slightly
past the joint with a rounded end (overlap margin about 10%) so it can rotate without gaps.

Parts:
1. head with helmet, oil lamp and tuft — WITHOUT the beard
2. beard alone (front layer)
3. torso with tunic top and belt — WITHOUT arms and WITHOUT beard (show the full chest)
4. lower tunic / skirt alone
5. upper arm (near side)
6. forearm with glove cuff (near side)
7. hand open (glove)
8. hand gripping a handle (fist with a hole for the shaft)
9. thigh
10. shin
11. boot
12. round back shield alone
13. pickaxe alone, straight horizontal
14. lamp flame alone

High resolution (2048 px wide or more), crisp edges, no text, no labels, no numbers, no guide lines, no grid.
```

**Dla kolejnych ról** (cieśla, tragarz, kowal) ta sama struktura: podmienić opis postaci i listę narzędzi.
Uwaga: obrazy z generatora trzymamy lokalnie w `.reference/owner-art/` (git-ignored), dopóki właściciel nie
zdecyduje o ich użyciu w grze (`docs/team/DECISIONS.md`, 2026-11-29).
