# Transparent GIF capture from HTML

The page draws one frame at a time, the browser captures each frame, and Pillow joins them into a GIF.

```
python scripts/html_to_gif.py rig.html out.gif --frames 16 --size 170x120
```

It also writes `out-sheet.png`, a contact sheet of every frame on a checkerboard.

## The page

- It reads the animation phase from `?p=<0..1>` and draws that exact state in JavaScript.
- Do not rely on paused CSS animations. They often come out blank in headless capture.
- Draw textured art with Canvas 2D. SVG filters are unreliable in headless browsers.
- Seed any random jitter, so the texture stays still between frames.
- Use an opaque white background. The script turns white into transparency.
- White works better than a bright key colour, which leaves a coloured fringe on dark lines.

## The GIF

- All frames share one palette taken from the frame with the most ink. A palette per frame causes flicker.
- Pillow merges identical frames, so the final count can be lower than the number requested.
- For a clean loop, let the drawing empty fully before it restarts.

## Checks

- Look at the contact sheet, not a single frame.
- The corners are transparent in every frame.
- The amount of ink grows, holds and shrinks without jumps.
- View the GIF on both a light and a dark background.
