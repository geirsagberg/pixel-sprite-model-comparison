# Pixel sprite model comparison

Six models got the same task: draw a 32×32 adventurer walk cycle by writing the pixels themselves, with no image generation. Each one wrote the frames as pixel data plus a short script that renders them.

| GPT-6.2 Astra | GPT-6.2 Sol | Claude Opus 5.5 | Claude Fable 5.2 | Qwen4 35B-A3B | GPT-6.3 Astra |
|---|---|---|---|---|---|
| ![](astra/walk.gif) | ![](sol/walk.gif) | ![](opus/walk.gif) | ![](fable/walk.gif) | ![](qwen4/walk.gif) | ![](astra-6.3/walk.gif) |
| 8 frames | 6 frames | 6 frames | 8 frames | 6 frames | 8 frames |
| [folder](astra) | [folder](sol) | [folder](opus) | [folder](fable) | [folder](qwen4) | [folder](astra-6.3) |

Each folder has `sheet.png` (frames at 32×32), `walk.gif` (8× preview), the pixel data, a render script and `NOTES.md`.

## Task

> Make a pixel-art sprite animation of a simple adventurer walking (side view, facing right). Each frame is exactly 32x32 pixels.
>
> - No image generation models. Author the pixels yourself: define each frame as explicit pixel data (for example a character grid plus a small palette) and render it with a short script.
> - Use a limited palette (about 8–16 colors) with transparent background and a dark outline.
> - Make a proper walk cycle (4–8 frames) with readable leg/arm motion and a slight body bob.
>
> Deliver `sheet.png`, `walk.gif` (8x, nearest-neighbor), the source pixel data and render script, and `NOTES.md`.

## Time and tokens

The hosted models used high reasoning effort. Qwen4 ran locally through Ollama (`qwen4:35b-a3b-nvfp4`).

| Model | Wall time | Input tokens | Output tokens | Tool calls |
|---|---|---|---|---|
| GPT-6.2 Astra | 1m 21s | 142k | 2.6k | 5 |
| GPT-6.2 Sol | 2m 19s | 259k | 5.4k | 9 |
| Claude Opus 5.5 | 9m 06s | 1.62M | 44k | 21 |
| Claude Fable 5.2 | 12m 52s | 1.18M | 74k | 23 |
| Qwen4 35B-A3B | 28m 36s | — | — | 35 |
| GPT-6.3 Astra | 4m 47s | 567k | 8.6k | 18 |

Input tokens are mostly cache reads, summed over turns. The two providers count them differently, so compare within a provider. Token counts for the local Qwen4 run were not recorded.

## Notes

- Astra 6.2 composes its frames from shared parts (body, legs, arms, pack) in code. The others write each frame as a full grid.
- Pillow was not installed. Astra and Sol call FFmpeg to encode the images. Opus and Fable wrote small PNG and GIF encoders using only the Python standard library. Qwen4 installed Pillow with pip. Astra 6.3 calls ImageMagick from a Node script.
- Qwen4 renders each frame in three layers (far leg, body, near leg) and draws the outline in code around each layer. The others draw the outline in the pixel data.
- The Claude models thought for 4 to 7 minutes before their first tool call. That accounts for most of the time gap.
- Qwen4 and Astra 6.3 were told they could look at the earlier results in this repo, so their runs are not blind.
- Sol's time is from its second run. The first run was blocked because its output folder did not exist yet.
