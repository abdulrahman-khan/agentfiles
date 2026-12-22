"""Turn an HTML page that draws one animation phase (?p=0..1) into a transparent looping GIF. Needs Pillow."""
import argparse
import tempfile
from pathlib import Path

from PIL import Image

from shot import capture, find_browser, parse_size, to_url

EXTRA_HEIGHT = 100  # some headless builds reserve window height


def white_to_alpha(png, size):
    im = Image.open(png).convert("RGB").crop((0, 0, *size))
    out = Image.new("RGBA", size)
    src, dst = im.load(), out.load()
    for y in range(size[1]):
        for x in range(size[0]):
            r, g, b = src[x, y]
            dst[x, y] = (0, 0, 0, 0) if min(r, g, b) > 242 else (r, g, b, 255)
    return out


def ink(im):
    return sum(a > 127 for a in im.getchannel("A").tobytes())


def save_gif(frames, path, duration):
    fullest = max(frames, key=ink)
    base = fullest.convert("RGB").quantize(colors=255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    palette = (base.getpalette() + [0] * 768)[:765] + [0, 0, 0]  # index 255 = transparent
    out = []
    for im in frames:
        pixels = bytearray(im.convert("RGB").quantize(palette=base, dither=Image.Dither.NONE).tobytes())
        for i, a in enumerate(im.getchannel("A").tobytes()):
            if a < 128:
                pixels[i] = 255
        frame = Image.frombytes("P", im.size, bytes(pixels))
        frame.putpalette(palette)
        out.append(frame)
    out[0].save(path, save_all=True, append_images=out[1:], duration=duration, loop=0,
                transparency=255, disposal=2, optimize=False)


def save_sheet(frames, path, cols=8):
    w, h = frames[0].size
    sheet = Image.new("RGB", (w * cols, h * -(-len(frames) // cols)), "white")
    tile = Image.new("RGB", (w, h))
    tile.putdata([(210,) * 3 if (x // 10 + y // 10) % 2 else (240,) * 3 for y in range(h) for x in range(w)])
    for i, im in enumerate(frames):
        cell = tile.copy()
        cell.paste(im, mask=im.getchannel("A"))
        sheet.paste(cell, (i % cols * w, i // cols * h))
    sheet.save(path)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("page", help="HTML file or URL")
    ap.add_argument("out", type=Path, help="GIF to write")
    ap.add_argument("--frames", type=int, default=16)
    ap.add_argument("--size", type=parse_size, default=(170, 120), help="WIDTHxHEIGHT")
    ap.add_argument("--duration", type=int, default=160, help="ms per frame")
    args = ap.parse_args()

    browser, url = find_browser(), to_url(args.page)
    join = "&" if "?" in url else "?"
    frames = []
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(args.frames):
            png = capture(f"{url}{join}p={i / args.frames}", Path(tmp) / f"{i}.png",
                          (args.size[0], args.size[1] + EXTRA_HEIGHT), browser, 2500)
            frames.append(white_to_alpha(png, args.size))
    save_gif(frames, args.out, args.duration)
    sheet = args.out.with_name(args.out.stem + "-sheet.png")
    save_sheet(frames, sheet)
    print("ink per frame:", [ink(f) for f in frames])
    print(args.out, sheet)
