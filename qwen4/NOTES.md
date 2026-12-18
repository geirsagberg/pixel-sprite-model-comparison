# Adventurer walk cycle — notes

- **Frames:** 6 per cycle, side view facing right, each exactly 32x32.
  Order: contact A → mid A → passing A → contact B → mid B → passing B
  (a classic two-leg walk cycle: legs and arms swap fore/aft each half).
  The two passing frames sit 1 px higher for a subtle body bob.
- **Palette:** 11 filled colours + a dark outline + transparency
  (tunic green, its shadow, skin, eye/outline, leather, leather shadow,
  pants, pants shadow, boots, boots shadow). Far-side limbs use the darker
  members of each pair so the swing reads against the near-side limbs.
- **Timing:** `walk.gif` runs at 120 ms/frame (~8 fps), 0.72 s per loop,
  infinite loop. It is the sheet scaled 8x with nearest-neighbour (256x256),
  transparent background preserved (GIF transparency index 12).
- **Authoring:** every frame is literal pixel data — a grid of 32 strings of
  32 characters (`sprites.py`); `.` is transparent. No image models involved.
- **Rendering:** `render.py` (Pillow) composites each frame in three layers —
  far leg, body (head, torso, both arms), near leg — drawing a dark
  8-neighbour outline around each layer so limbs stay separate, then writes
  `sheet.png` (native 192x32) and `walk.gif`. Re-render with:
  `python3 render.py`