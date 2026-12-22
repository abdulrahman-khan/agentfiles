---
name: html-screenshot-verification
description: Screenshots a local HTML file or dev-server page with a headless browser and checks that it really renders. Use after producing an HTML report, mockup or demo, when image proof is needed, or to turn an HTML animation into a transparent GIF.
---

# HTML screenshot verification

Uses the Chromium-based browser already installed on the machine, so there is nothing to download.

```
python scripts/shot.py page.html out.png --size 1440x1100
python scripts/shot.py http://localhost:3000 out.png
```

The script finds Chrome, Edge or Chromium. Set `BROWSER_BIN` to use a specific one.
Open the PNG and look at it before saying anything about how the page renders.

## Check the page, not only the picture

- **Dev servers can serve stale CSS.** Fetch the page's stylesheet links and confirm each returns 200 with content. If not, restart the server before judging the layout.
- **One capture is one viewport.** If content reaches the bottom edge of the image, the page was cut off. Capture again with a taller size.
- **Ask targeted questions.** "Is any text overlapping?" finds defects that "describe this image" misses.
- **Shrink very tall captures** before reading them.
- **Measure alignment with pixels.** Compare element edges with Pillow or `getBoundingClientRect()`, not by eye.
- **Tabbed pages need every tab clicked.** A missing closing tag can hide all later tabs while the first one looks fine. Assert that exactly one tab panel is visible after each click.
- **Generic class names collide** in single-file pages. If an element has a strange size or position, look for another rule with the same class.

## Headless browser traps

- Use a separate `--user-data-dir`. With the normal profile, the running browser takes over and nothing is written.
- On Windows, pass native absolute paths for the output and profile.
- `--virtual-time-budget` gives scripts and iframes time to paint.
- Some headless builds reserve part of the window height, so small captures lose their bottom edge. Capture taller and crop.
- To capture the end of a CSS animation, use `--force-prefers-reduced-motion` with a matching rule in the page.
- When a script reports results through the DOM, write them to the page title. Searching the whole DOM also matches the script's own source.

## Animated GIFs

Use `scripts/html_to_gif.py`. The method and its checks are in [references/gif-capture.md](references/gif-capture.md).
