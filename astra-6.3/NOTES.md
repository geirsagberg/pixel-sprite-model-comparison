# Feathercap

Eight 32×32 frames run left to right in `sheet.png`. Each step goes through contact, down, passing, and up.
The palette has 16 colors plus transparency. In `pixels.txt`, `.` is transparent and `#` is the dark outline.
`walk.gif` loops every 800 ms at 100 ms per frame, scaled 8× with nearest-neighbor sampling.

Run `node render.mjs` from this folder with Node.js and ImageMagick 7 installed to rebuild both files.
