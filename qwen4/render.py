#!/usr/bin/env python3
"""Render the adventurer walk cycle from sprites.py.

Outputs:
  sheet.png  horizontal sprite sheet, native 32x32 frames, transparent bg
  walk.gif   looping preview, 8x nearest-neighbour (256x256), transparent

Usage: python3 render.py
"""

from PIL import Image

import sprites

W = H = 32          # native frame size
SCALE = 8           # GIF upscale factor (nearest neighbour)
FRAME_MS = 120      # per-frame duration (GIF stores centiseconds) -> ~8 fps


def render_frame(grid):
    """Turn one character grid into a 32x32 RGBA image.

    Composite back-to-front over sprites.LAYERS (far limbs, body, near limbs).
    Each layer gets a dark outline (8-neighbourhood) drawn over whatever is
    already there, then its own pixels -- so limbs read as separate parts.
    """
    assert len(grid) == H and all(len(row) == W for row in grid), "frame must be 32x32"
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = img.load()
    for layer in sprites.LAYERS:
        in_layer = [[ch in layer for ch in row] for row in grid]
        # Outline pass: transparent-or-other pixels touching this layer.
        for y in range(H):
            for x in range(W):
                if in_layer[y][x]:
                    continue
                if any(
                    0 <= x + dx < W and 0 <= y + dy < H and in_layer[y + dy][x + dx]
                    for dx in (-1, 0, 1)
                    for dy in (-1, 0, 1)
                ):
                    px[x, y] = sprites.OUTLINE
        # Fill pass.
        for y in range(H):
            for x in range(W):
                if in_layer[y][x]:
                    px[x, y] = sprites.PALETTE[grid[y][x]]
    return img


def to_gif_frame(img):
    """Indexed-P copy of a frame so GIF saves cleanly with one transparent index."""
    colors, index_of = [], {}
    for grid in sprites.FRAMES:  # build a stable global palette once
        for row in grid:
            for ch in row:
                if ch != ".":
                    c = sprites.PALETTE[ch]
                    index_of.setdefault(c, len(colors))
                    if c not in colors:
                        colors.append(c)
    if sprites.OUTLINE not in index_of:
        index_of[sprites.OUTLINE] = len(colors)
        colors.append(sprites.OUTLINE)
    trans = len(colors)  # reserved transparent index

    p = Image.new("P", (W, H))
    pp = p.load()
    fp = img.load()
    for y in range(H):
        for x in range(W):
            c = fp[x, y]
            pp[x, y] = index_of[c] if c[3] else trans
    pal = [v for c in colors for v in c[:3]]
    pal += [0] * (768 - len(pal))
    p.putpalette(pal)
    return p, trans


def main():
    frames = [render_frame(g) for g in sprites.FRAMES]

    sheet = Image.new("RGBA", (W * len(frames), H), (0, 0, 0, 0))
    for i, f in enumerate(frames):
        sheet.paste(f, (i * W, 0))
    sheet.save("sheet.png")

    gif_frames, trans = [], None
    for f in frames:
        p, trans = to_gif_frame(f)
        gif_frames.append(p.resize((W * SCALE, H * SCALE), Image.Resampling.NEAREST))
    gif_frames[0].save(
        "walk.gif",
        save_all=True,
        append_images=gif_frames[1:],
        duration=FRAME_MS,
        loop=0,
        transparency=trans,
        disposal=2,
    )

    print(f"sheet.png  {sheet.width}x{sheet.height} ({len(frames)} frames @ {W}x{H})")
    print(f"walk.gif   {gif_frames[0].width}x{gif_frames[0].height}, "
          f"{len(gif_frames)} frames @ {FRAME_MS} ms, loop=0, transparent")


if __name__ == "__main__":
    main()