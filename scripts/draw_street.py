"""Draws the street of task 3 and works out the right boxes. Needs Pillow. You only need this if you want to change the picture."""
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

W, H = 1200, 700
ROOT = Path(__file__).parent.parent


def car(d, x, y, s, c):
    d.rounded_rectangle([x, y + 34 * s, x + 210 * s, y + 80 * s], 14 * s, fill=c)
    d.polygon([(x + 40 * s, y + 36 * s), (x + 68 * s, y), (x + 142 * s, y), (x + 176 * s, y + 36 * s)], fill=c)
    d.polygon([(x + 56 * s, y + 34 * s), (x + 75 * s, y + 9 * s), (x + 102 * s, y + 9 * s), (x + 102 * s, y + 34 * s)], fill="#dfe9f2")
    d.polygon([(x + 110 * s, y + 34 * s), (x + 110 * s, y + 9 * s), (x + 137 * s, y + 9 * s), (x + 158 * s, y + 34 * s)], fill="#dfe9f2")
    for cx in (48, 162):
        d.ellipse([x + (cx - 21) * s, y + 59 * s, x + (cx + 21) * s, y + 101 * s], fill="#26262b")
        d.ellipse([x + (cx - 9) * s, y + 71 * s, x + (cx + 9) * s, y + 89 * s], fill="#c9c9d2")


def person(d, x, y, s, c):
    d.ellipse([x + 13 * s, y, x + 43 * s, y + 30 * s], fill="#8a5a3c")
    d.rounded_rectangle([x + 6 * s, y + 33 * s, x + 50 * s, y + 96 * s], 12 * s, fill=c)
    d.rectangle([x + 11 * s, y + 92 * s, x + 25 * s, y + 158 * s], fill="#30303a")
    d.rectangle([x + 31 * s, y + 92 * s, x + 45 * s, y + 158 * s], fill="#30303a")


def bicycle(d, x, y, s, c):
    w = max(int(5 * s), 3)
    for cx in (0, 92):
        d.ellipse([x + cx * s, y + 34 * s, x + (cx + 62) * s, y + 96 * s], outline="#26262b", width=w)
    a, b, e, f = (x + 31 * s, y + 65 * s), (x + 66 * s, y + 65 * s), (x + 54 * s, y + 22 * s), (x + 108 * s, y + 20 * s)
    for p, q in ((a, b), (a, e), (b, e), (b, f), (e, f), (f, (x + 123 * s, y + 65 * s)), (f, (x + 102 * s, y + 3 * s))):
        d.line([p, q], fill=c, width=w)
    d.line([(x + 42 * s, y + 19 * s), (x + 66 * s, y + 19 * s)], fill="#26262b", width=w + 2)
    d.line([(x + 90 * s, y + 3 * s), (x + 112 * s, y + 3 * s)], fill="#26262b", width=w)


def tree(d, x, y, s, c):
    d.rectangle([x + 40 * s, y + 90 * s, x + 62 * s, y + 235 * s], fill="#7a5a41")
    d.ellipse([x, y, x + 102 * s, y + 118 * s], fill=c)


back = Image.new("RGB", (W, H), "#e9edf5")
d = ImageDraw.Draw(back)
for x, w, h, c in ((0, 210, 250, "#d3cde4"), (220, 180, 310, "#c5bfd9"), (410, 330, 215, "#dcd7ea"), (750, 170, 330, "#cac4de"), (930, 270, 260, "#d6d0e6")):
    d.rectangle([x, 400 - h, x + w, 400], fill=c)
    for wx in range(x + 22, x + w - 30, 46):
        for wy in range(400 - h + 24, 330, 52):
            d.rectangle([wx, wy, wx + 22, wy + 28], fill="#f6f4fb")
d.rectangle([0, 400, W, 470], fill="#d9d9de")
d.rectangle([0, 470, W, H], fill="#8f8f9a")
for x in range(20, W, 130):
    d.rectangle([x, 600, x + 70, 607], fill="#f2f2f5")
# A poster with a picture of a car. The rules say that pictures do not count.
d.rectangle([468, 205, 672, 335], fill="#ffffff", outline="#55555f", width=4)
car(d, 498, 240, 0.68, "#e2a93b")

things = [
    (person, (120, 300, 0.95, "#6f62b5"), "person", "on the pavement, left"),
    (person, (838, 292, 1.0, "#c0574f"), "person", "on the pavement, right"),
    (bicycle, (905, 372, 0.85, "#2f7d6b"), "bicycle", "beside the person on the right"),
    (car, (330, 446, 1.15, "#3f6fae"), "car", "in the middle"),
    (tree, (470, 262, 1.15, "#5c8f5a"), None, ""),
    (car, (1045, 486, 1.2, "#b5483f"), "car", "cut off by the right edge"),
    (person, (720, 440, 1.25, "#d08a35"), "person", "on the road"),
    (car, (40, 545, 1.35, "#3a3a44"), "car", "at the front, left"),
    (bicycle, (880, 575, 1.1, "#6f62b5"), "bicycle", "at the front, right"),
]
layers = []
for draw, args, label, where in things:
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw(ImageDraw.Draw(layer), *args)
    layers.append((layer, label, where))
picture = back.convert("RGBA")
for layer, _, _ in layers:
    picture.alpha_composite(layer)
boxes = []
for i, (layer, label, where) in enumerate(layers):
    if not label:
        continue
    seen = layer.getchannel("A")
    for over, _, _ in layers[i + 1:]:
        seen = ImageChops.subtract(seen, over.getchannel("A"))
    left, top, right, bottom = seen.getbbox()
    boxes.append({"label": label, "where": where, "box": [left, top, right - left, bottom - top]})
picture.convert("RGB").save(ROOT / "tasks/3-image/street.png", optimize=True)
(ROOT / "key/3-image.json").write_text(json.dumps(boxes, indent=1) + "\n", encoding="utf-8")
print(len(boxes), "boxes")
