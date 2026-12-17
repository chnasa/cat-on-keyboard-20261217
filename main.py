#!/usr/bin/env python3
"""Deny Everything: The Cat on the Keyboard — one-frame comedy picture.

Draws a close-up scene with Pillow only: a cat sitting on a keyboard,
caught in the act, one paw still planted on the red ENTER key, the other
paw raised in denial, wearing an innocent side-eye expression while the
monitor glows with the gibberish it just typed — already sent.

Writes a 1024x1024 PNG to /output/entry.png (override: argv[2] or
OUTPUT_PATH). Variant for local comparison: argv[1] or VARIANT env var;
the default variant is the tournament champion that gets submitted.
Fully deterministic: no clock, no randomness, no network, no input files.
"""

import os
import sys

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor, downscaled at the end for smooth edges
W = H = 1024

FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]
MONO_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
]


def font(size, mono=False):
    for path in MONO_PATHS if mono else FONT_PATHS:
        if os.path.exists(path):
            return ImageFont.truetype(path, size * S)
    return ImageFont.load_default(size=size * S)


# variant: cat colour, belly, stripe, expression, screen twist, bubble, palette
VARIANTS = {
    "v01": dict(cat=(245, 150, 60), belly=(255, 226, 190), stripe=(205, 105, 35),
                expr="sideeye", twist="coworkers", bubble="WASN'T ME.",
                bg=(16, 24, 48), accent=(255, 84, 84)),
    "v02": dict(cat=(245, 150, 60), belly=(255, 226, 190), stripe=(205, 105, 35),
                expr="halo", twist="coworkers", bubble="WASN'T ME.",
                bg=(16, 24, 48), accent=(255, 84, 84)),
    "v03": dict(cat=(120, 130, 150), belly=(225, 232, 245), stripe=(85, 95, 115),
                expr="sideeye", twist="boss", bubble="WHO, ME?",
                bg=(14, 34, 40), accent=(255, 84, 84)),
    "v04": dict(cat=(45, 45, 58), belly=(200, 205, 220), stripe=(25, 25, 35),
                expr="sweat", twist="replyall", bubble="I DID NOTHING.",
                bg=(24, 18, 44), accent=(255, 190, 60)),
    "v05": dict(cat=(245, 150, 60), belly=(255, 226, 190), stripe=(205, 105, 35),
                expr="shrug", twist="pizza", bubble="WASN'T ME.",
                bg=(16, 24, 48), accent=(255, 84, 84)),
    "v06": dict(cat=(250, 244, 235), belly=(255, 255, 255), stripe=(215, 200, 180),
                expr="sideeye", twist="coworkers", bubble="NOT MY PAW.",
                bg=(18, 30, 54), accent=(255, 84, 84)),
    "v07": dict(cat=(245, 150, 60), belly=(255, 226, 190), stripe=(205, 105, 35),
                expr="sideeye", twist="boss", bubble="WASN'T ME.",
                bg=(10, 20, 36), accent=(80, 220, 200)),
    "v08": dict(cat=(200, 110, 70), belly=(250, 220, 195), stripe=(160, 80, 45),
                expr="halo", twist="replyall", bubble="WHO, ME?",
                bg=(28, 20, 40), accent=(255, 84, 84)),
    "v09": dict(cat=(245, 150, 60), belly=(255, 226, 190), stripe=(205, 105, 35),
                expr="sweat", twist="coworkers", bubble="WASN'T ME.",
                bg=(16, 24, 48), accent=(255, 84, 84)),
    "v10": dict(cat=(120, 130, 150), belly=(225, 232, 245), stripe=(85, 95, 115),
                expr="shrug", twist="coworkers", bubble="I DID NOTHING.",
                bg=(14, 34, 40), accent=(255, 190, 60)),
    "v11": dict(cat=(245, 150, 60), belly=(255, 226, 190), stripe=(205, 105, 35),
                expr="sideeye", twist="pizza", bubble="WASN'T ME.",
                bg=(16, 24, 48), accent=(255, 84, 84)),
    "v12": dict(cat=(60, 60, 75), belly=(215, 220, 235), stripe=(35, 35, 48),
                expr="halo", twist="boss", bubble="NOT MY PAW.",
                bg=(12, 26, 46), accent=(80, 220, 200)),
}
DEFAULT_VARIANT = "v12"  # pairwise vision tournament champion (12 variants)

TWISTS = {
    "coworkers": ("SENT → 47 PEOPLE", (255, 84, 84)),
    "boss": ("SENT → THE BOSS", (255, 84, 84)),
    "replyall": ("REPLY-ALL: SENT", (255, 84, 84)),
    "pizza": ("12 PIZZAS ORDERED", (255, 170, 60)),
}


def rr(d, box, r, **kw):
    d.rounded_rectangle([c * S for c in box], radius=r * S, **kw)


def ell(d, box, **kw):
    d.ellipse([c * S for c in box], **kw)


def line(d, pts, **kw):
    if "width" in kw:
        kw["width"] = kw["width"] * S
    d.line([(x * S, y * S) for x, y in pts], **kw)


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def text(d, xy, s, size, fill, mono=False, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=font(size, mono), fill=fill, anchor=anchor)


def draw(v):
    img = Image.new("RGB", (W * S, H * S), v["bg"])
    d = ImageDraw.Draw(img, "RGBA")
    # wall glow behind monitor
    for r in range(520, 120, -40):
        ell(d, (700 - r, 270 - r, 700 + r, 270 + r), fill=(60, 140, 170, 14))
    # desk
    d.rectangle([0, 640 * S, W * S, H * S], fill=(38, 30, 52))
    d.rectangle([0, 640 * S, W * S, 652 * S], fill=(70, 56, 92))

    # ---- monitor (top right) ----
    rr(d, (452, 62, 976, 478), 26, fill=(22, 26, 40), outline=(90, 200, 220), width=4)
    rr(d, (472, 82, 956, 442), 14, fill=(16, 52, 66))
    text(d, (606, 100), "asdfghjkl;lkjh", 30, (150, 240, 220), mono=True)
    text(d, (606, 146), "qwertyuiop[]as", 30, (110, 205, 195), mono=True)
    text(d, (606, 192), "zxcvbnm,./;lkj", 30, (150, 240, 220), mono=True)
    text(d, (606, 238), "asdfasdfasdf|", 30, (110, 205, 195), mono=True)
    label, col = TWISTS[v["twist"]]
    # chat-app toast notification (not a text block): pill + check badge
    rr(d, (588, 302, 944, 380), 39, fill=col)
    ell(d, (606, 318, 654, 366), fill=(255, 255, 255))
    line(d, [(618, 342), (628, 352), (644, 330)], fill=col, width=7)
    text(d, (792, 341), label, 30, (255, 255, 255), anchor="mm")
    text(d, (606, 402), "just now", 24, (140, 200, 210), mono=True)
    # monitor stand
    poly(d, [(660, 478), (768, 478), (800, 640), (628, 640)], fill=(22, 26, 40))

    # ---- keyboard foreground ----
    poly(d, [(40, 726), (984, 726), (1010, 1000), (14, 1000)], fill=(30, 34, 52),
         outline=(90, 100, 140))
    key_rows = [(748, 792), (800, 844), (852, 896)]
    labels = ["QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
    for ri, (y0, y1) in enumerate(key_rows):
        for ci in range(10):
            x0 = 66 + ci * 76 + ri * 18
            rr(d, (x0, y0, x0 + 64, y1), 10, fill=(58, 66, 96), outline=(20, 24, 40), width=2)
            text(d, (x0 + 32, (y0 + y1) // 2), labels[ri][ci], 26, (190, 205, 235), anchor="mm")
    # space bar + red ENTER key (right, where the paw lands)
    rr(d, (240, 908, 600, 962), 12, fill=(58, 66, 96), outline=(20, 24, 40), width=2)
    rr(d, (792, 852, 962, 962), 14, fill=v["accent"], outline=(255, 255, 255), width=4)
    text(d, (877, 938), "ENTER", 30, (255, 255, 255), anchor="mm")

    cat, belly, stripe = v["cat"], v["belly"], v["stripe"]
    # ---- tail curling onto the keys (left) ----
    for i in range(9):
        t = i / 8
        x = 120 + 150 * t
        y = 800 - 90 * (t * t) + 30 * t
        ell(d, (x - 34, y - 34, x + 34, y + 34), fill=cat)
    for i in range(3):
        x = 150 + i * 52
        line(d, [(x, 742 + i * 6), (x + 8, 792 + i * 4)], fill=stripe, width=14)

    # ---- body sitting on keyboard ----
    ell(d, (150, 520, 600, 880), fill=cat)
    ell(d, (245, 610, 505, 880), fill=belly)
    # haunch + back paw on keys
    ell(d, (130, 740, 330, 880), fill=cat)
    ell(d, (150, 830, 320, 892), fill=belly)
    for i in range(3):
        line(d, [(205 + i * 42, 842), (205 + i * 42, 876)], fill=stripe, width=6)

    # ---- extended arm to ENTER key (drawn before head so head overlaps) ----
    line(d, [(520, 640), (700, 790), (845, 862)], fill=cat, width=86)
    ell(d, (786, 806, 924, 900), fill=cat)          # paw planted on ENTER
    ell(d, (806, 844, 904, 900), fill=belly)
    for i in range(3):                                # toe lines
        line(d, [(832 + i * 32, 854), (832 + i * 32, 886)], fill=stripe, width=7)
    # motion ticks: the key is being pressed NOW
    for dx, dy in [(-70, -60), (0, -84), (74, -58)]:
        line(d, [(877 + dx, 838 + dy), (877 + dx * 1.25, 806 + dy)], fill=(255, 220, 90), width=10)

    # ---- raised denial paw (left of face) ----
    line(d, [(240, 620), (150, 470)], fill=cat, width=78)
    ell(d, (86, 380, 216, 520), fill=cat)
    ell(d, (112, 420, 192, 505), fill=(255, 170, 180))   # paw pad
    for i, dx in enumerate([-38, 0, 38]):                 # toe beans
        ell(d, (128 + dx, 392, 160 + dx, 428), fill=(255, 170, 180))

    # ---- head (huge, close-up) ----
    poly(d, [(205, 330), (245, 150), (370, 268)], fill=cat)   # left ear
    poly(d, [(545, 330), (505, 150), (380, 268)], fill=cat)   # right ear
    poly(d, [(232, 312), (256, 196), (338, 272)], fill=(255, 170, 180))
    poly(d, [(518, 312), (494, 196), (412, 272)], fill=(255, 170, 180))
    ell(d, (165, 225, 585, 645), fill=cat)
    ell(d, (255, 440, 495, 635), fill=belly)                  # muzzle
    for i, dx in enumerate([-70, 0, 70]):                     # forehead stripes
        line(d, [(375 + dx, 248), (375 + dx, 312)], fill=stripe, width=20)
    # eyes: big innocent, pupils glancing sideways at the viewer
    for cx in (295, 455):
        ell(d, (cx - 52, 368, cx + 52, 472), fill=(255, 255, 255))
        ell(d, (cx - 26 + 18, 392, cx + 26 + 18, 452), fill=(30, 30, 40))
        ell(d, (cx + 2, 402, cx + 22, 424), fill=(255, 255, 255))
    # raised innocent brows
    line(d, [(238, 348), (348, 330)], fill=stripe, width=13)
    line(d, [(402, 330), (512, 348)], fill=stripe, width=13)
    # nose + flat denying mouth
    poly(d, [(352, 492), (398, 492), (375, 518)], fill=(240, 110, 130))
    line(d, [(375, 518), (375, 538)], fill=(90, 60, 60), width=7)
    line(d, [(330, 552), (420, 552)], fill=(90, 60, 60), width=9)
    # whiskers
    for dy in (-18, 8, 34):
        line(d, [(255, 510 + dy), (120, 492 + dy * 2)], fill=(255, 255, 255), width=6)
        line(d, [(495, 510 + dy), (630, 492 + dy * 2)], fill=(255, 255, 255), width=6)
    # blush
    ell(d, (205, 478, 285, 522), fill=(255, 150, 150, 110))
    ell(d, (465, 478, 545, 522), fill=(255, 150, 150, 110))

    if v["expr"] == "halo":
        d.ellipse([255 * S, 128 * S, 495 * S, 196 * S], outline=(255, 220, 90), width=16 * S)
    elif v["expr"] == "sweat":
        poly(d, [(592, 300), (556, 372), (628, 372)], fill=(120, 210, 255))
        ell(d, (556, 348, 628, 420), fill=(120, 210, 255))
        poly(d, [(150, 250), (122, 308), (178, 308)], fill=(120, 210, 255))
        ell(d, (122, 288, 178, 346), fill=(120, 210, 255))
    elif v["expr"] == "shrug":
        ell(d, (598, 512, 678, 592), fill=(255, 255, 255))
        text(d, (638, 552), "?", 56, (24, 28, 48), anchor="mm")

    # ---- speech bubble ----
    rr(d, (30, 32, 512, 148), 34, fill=(255, 255, 255))
    poly(d, [(210, 146), (300, 146), (330, 216)], fill=(255, 255, 255))
    text(d, (271, 90), v["bubble"], 54 if len(v["bubble"]) <= 10 else 46,
         (24, 28, 48), anchor="mm")

    return img.resize((W, H), Image.LANCZOS)


def main():
    variant = (sys.argv[1] if len(sys.argv) > 1 else
               os.environ.get("VARIANT", DEFAULT_VARIANT))
    out = (sys.argv[2] if len(sys.argv) > 2 else
           os.environ.get("OUTPUT_PATH", "/output/entry.png"))
    img = draw(VARIANTS[variant])
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} variant={variant} size={os.path.getsize(out)}")


if __name__ == "__main__":
    main()
