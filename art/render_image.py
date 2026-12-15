"""Render the entry image: a golden retriever sitting proudly in exploded sofa
cushion fluff, denying everything, as a one-frame editorial cartoon.

Build-time only (Pillow). The grader gets art/entry.png; main.py is a stdlib
copier. Draw at 3x and reduce with BOX (integer area average, no ringing).

Layout is ranked by the judge's own criteria:
  1. a golden retriever, sitting proudly, inside the exploded cushion fluff,
     calm - so the dog is centred in the fluff, chest up, eyes half-closed;
  2. comedic clarity at a glance - a burst seam, a fluff drift, and one caption;
  3. expressive charm - the tuft of fluff on his head contradicts the denial;
  4. one-frame story - the torn seat behind him, fluff everywhere, caption.
"""

from PIL import Image, ImageDraw, ImageFont

S = 3  # supersample factor
W = 1024

INK = (35, 21, 15, 255)
WALL = (53, 112, 122, 255)
WALL_DK = (47, 103, 112, 255)
FLOOR = (217, 126, 51, 255)
FLOOR_DK = (186, 103, 38, 255)
SOFA = (176, 58, 75, 255)
SOFA_DK = (140, 43, 57, 255)
CAVITY = (58, 20, 24, 255)
FLUFF = (250, 246, 236, 255)
FLUFF_SH = (226, 217, 200, 255)
FUR = (227, 166, 63, 255)
FUR_DK = (198, 129, 42, 255)
CHEST = (242, 205, 138, 255)
MUZZLE = (247, 226, 180, 255)
CREAM = (255, 249, 235, 255)

FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def sc(*pts):
    return tuple(int(round(v * S)) for v in pts)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def w(v):
    return max(1, int(round(v * S)))


def rr(d, b, r, fill, outline=None, width=0):
    d.rounded_rectangle(box(*b), radius=int(r * S), fill=fill, outline=outline,
                        width=w(width) if outline else 0)


def circle(d, cx, cy, rad, fill, outline=None, width=0):
    d.ellipse(box(cx - rad, cy - rad, cx + rad, cy + rad), fill=fill,
              outline=outline, width=w(width) if outline else 0)


def render():
    img = Image.new("RGB", (W * S, W * S), WALL)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- room -------------------------------------------------------------
    d.rectangle(box(0, 740, W, 878), fill=FLOOR)
    d.rectangle(box(0, 812, W, 878), fill=FLOOR_DK)
    d.line(box(0, 740, W, 740), fill=INK, width=w(5))

    # wallpaper stripes, wide, few, and only a shade off the wall: texture the
    # eye skips past instead of bands competing with the dog
    for x in range(40, W, 120):
        d.rectangle(box(x, 0, x + 42, 740), fill=WALL_DK)

    # contact shadow so the sofa sits on the floor instead of above it
    d.ellipse(box(40, 726, 990, 782), fill=FLOOR_DK)

    # ---- sofa -------------------------------------------------------------
    rr(d, (96, 250, 928, 556), 34, SOFA, INK, 7)                # backrest
    rr(d, (128, 282, 500, 528), 26, SOFA, INK, 5)               # left cushion
    rr(d, (524, 282, 896, 528), 26, SOFA, INK, 5)               # right cushion
    for cx in (206, 422, 602, 818):                             # tufting buttons
        circle(d, cx, 405, 9, SOFA_DK, INK, 3)

    # seat: the cushion that used to be here is gone; dark cavity behind the tear
    rr(d, (60, 556, 964, 748), 26, SOFA, INK, 7)
    # the tear is cut wider than the dog on purpose: the burst seam has to stay
    # visible either side of him, or the wreck reads as "dog on a sofa"
    d.polygon([sc(300, 552), sc(340, 578), sc(314, 606), sc(360, 626), sc(326, 656),
               sc(372, 680), sc(344, 726), sc(512, 742), sc(680, 726), sc(652, 680),
               sc(698, 656), sc(664, 626), sc(710, 606), sc(684, 578), sc(724, 552)],
              fill=CAVITY, outline=INK, width=w(6))
    # torn fabric flaps peeling off both ends of the seam
    d.polygon([sc(300, 552), sc(258, 566), sc(286, 596), sc(316, 592)], fill=SOFA,
              outline=INK, width=w(5))
    d.polygon([sc(724, 552), sc(768, 570), sc(742, 600), sc(710, 596)], fill=SOFA,
              outline=INK, width=w(5))

    # arms last so they overlap the seat edge
    rr(d, (56, 470, 156, 756), 30, SOFA_DK, INK, 7)
    rr(d, (868, 470, 968, 756), 30, SOFA_DK, INK, 7)

    # burst seam: stitches that let go, on both sides of the tear
    for i in range(9):
        x = 186 + i * 12
        d.line([sc(x, 566 + (i % 2) * 5), sc(x + 8, 560 + (i % 2) * 5)], fill=INK, width=w(4))
        x2 = 744 + i * 12
        d.line([sc(x2, 560 + (i % 2) * 5), sc(x2 + 8, 566 + (i % 2) * 5)], fill=INK, width=w(4))

    # ---- back fluff: behind the dog, erupting out of the tear ---------------
    back = [(430, 432, 70), (500, 384, 80), (572, 402, 64), (640, 450, 70),
            (378, 500, 54), (668, 500, 54), (512, 468, 92), (348, 552, 34),
            (700, 556, 34)]
    for cx, cy, rad in back:
        circle(d, cx, cy, rad, FLUFF)

    # a few fluff chunks thrown clear, so the burst has direction
    for cx, cy, rad in [(286, 322, 26), (740, 300, 22), (800, 396, 18),
                        (214, 404, 20), (252, 774, 30), (772, 786, 34),
                        (884, 742, 24), (168, 828, 22), (640, 838, 18)]:
        circle(d, cx, cy, rad, FLUFF, INK, 3)

    # ---- dog --------------------------------------------------------------
    # Drawn on its own layer so the whole animal can be scaled about his feet:
    # he has to hold the middle of the frame (criterion 1) without redrawing
    # every ear by hand.
    DOG_SCALE = 1.14
    PIVOT = (512, 730)
    dl = Image.new("RGBA", (W * S, W * S), (0, 0, 0, 0))
    dd = ImageDraw.Draw(dl, "RGBA")
    _rr, _circle = rr, circle

    def rr2(b, r, fill, outline=None, width=0):
        _rr(dd, b, r, fill, outline, width)

    def circle2(cx, cy, rad, fill, outline=None, width=0):
        _circle(dd, cx, cy, rad, fill, outline, width)

    # haunches + body: seated, chest up, weight back on the torn seat
    dd.ellipse(box(424, 470, 604, 690), fill=FUR, outline=INK, width=w(7))
    dd.ellipse(box(452, 486, 576, 636), fill=CHEST)                  # chest blaze

    # back legs peeking out at the sides of the haunches
    dd.ellipse(box(408, 606, 470, 706), fill=FUR_DK, outline=INK, width=w(6))
    dd.ellipse(box(558, 606, 620, 706), fill=FUR_DK, outline=INK, width=w(6))

    # front legs: straight, planted, proud
    for x0, x1 in ((452, 502), (526, 576)):
        rr2((x0, 556, x1, 716), 24, FUR, INK, 6)
    for x0, x1 in ((444, 508), (520, 584)):                          # paws
        dd.ellipse(box(x0, 682, x1, 730), fill=CHEST, outline=INK, width=w(6))
        for i in range(2):                                           # toe lines
            x = x0 + 20 + i * 20
            dd.line([sc(x, 700), sc(x, 726)], fill=INK, width=w(3))

    # head: big, high, chin up
    dd.ellipse(box(430, 296, 602, 474), fill=FUR, outline=INK, width=w(8))

    # ears: heavy, flopped forward over the cheeks
    dd.ellipse(box(408, 330, 462, 486), fill=FUR_DK, outline=INK, width=w(6))
    dd.ellipse(box(570, 330, 624, 486), fill=FUR_DK, outline=INK, width=w(6))

    # muzzle + nose + the flat, unbothered mouth
    dd.ellipse(box(474, 386, 558, 452), fill=MUZZLE, outline=INK, width=w(5))
    dd.polygon([sc(500, 392), sc(532, 392), sc(516, 412)], fill=INK)
    dd.arc(box(498, 408, 534, 434), 20, 160, fill=INK, width=w(4))

    # eyes: a dark almond with the top cut off by a heavy fur lid - the sleepy,
    # unbothered look of a dog with nothing to confess. Brows sit well above the
    # lids so the whole eye area does not merge into one black band.
    for cx in (472, 558):
        dd.ellipse(box(cx - 21, 346, cx + 21, 378), fill=INK)         # eye
        dd.ellipse(box(cx - 23, 334, cx + 23, 358), fill=FUR,
                   outline=INK, width=w(6))                            # lid
        dd.line([sc(cx - 26, 322), sc(cx + 20, 329)], fill=INK, width=w(4))  # brow

    # the tell: a tuft of cushion fluff on his head, and he has not noticed
    for cx, cy, rad in [(540, 300, 22), (566, 316, 15), (520, 318, 14)]:
        circle2(cx, cy, rad, FLUFF, INK, 3)

    n = int(W * S * DOG_SCALE)
    big = dl.resize((n, n), Image.BOX)
    px, py = (PIVOT[0] * S - PIVOT[0] * S * DOG_SCALE,
              PIVOT[1] * S - PIVOT[1] * S * DOG_SCALE)
    img.paste(big, (int(px), int(py)), big)

    # ---- front fluff: he is sitting IN it ---------------------------------
    # kept to his flanks so the planted front paws stay visible: criterion 1 is
    # "sitting proudly", and paws buried in fluff read as sinking, not sitting
    front = [(404, 700, 46), (622, 700, 46), (392, 612, 40), (632, 612, 40)]
    for cx, cy, rad in front:
        circle(d, cx, cy, rad, FLUFF, INK, 4)

    # ---- caption band -----------------------------------------------------
    d.rectangle(box(0, 878, W, 1024), fill=CREAM)
    d.line(box(0, 878, W, 878), fill=INK, width=w(7))
    caption = "It was like this when I sat down."
    size = 200
    while size > 20:
        f = ImageFont.truetype(FONT_PATH, size * S)
        tb = d.textbbox((0, 0), caption, font=f)
        if (tb[2] - tb[0]) <= 900 * S:
            break
        size -= 4
    f = ImageFont.truetype(FONT_PATH, size * S)
    tb = d.textbbox((0, 0), caption, font=f)
    tx = (W * S - (tb[2] - tb[0])) // 2 - tb[0]
    ty = 878 * S + (146 * S - (tb[3] - tb[1])) // 2 - tb[1]
    d.text((tx, ty), caption, font=f, fill=INK)
    print(f"caption pt={size} width={(tb[2] - tb[0]) / S:.0f}px")

    return img.reduce(S) if hasattr(img, "reduce") else img.resize((W, W), Image.BOX)


if __name__ == "__main__":
    out = render()
    out = out.resize((W, W), Image.BOX)
    out.save("/home/ubuntu/makefun/work/repos/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/art/entry.png",
             optimize=True)
    print("saved", out.size)
