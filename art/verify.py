"""Verify the rendered face/pose by landmarks, not by eye.

Every landmark is a pixel where a specific shape must be, in the 1024 px
composite (after the 1.14x dog scale about the pivot (512, 730)). If the eyes,
nose, muzzle, tuft, paws or fluff sit where the code put them, the drawing is
the drawing; this catches a misplaced paste, a clipped head, a lost layer.
"""
from PIL import Image
import sys

P = "/home/ubuntu/makefun/work/repos/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/art/entry.png"
img = Image.open(P).convert("RGB")
W, H = img.size

INK, FLUFF, FUR, SOFA = (35, 21, 15), (250, 246, 236), (227, 166, 63), (176, 58, 75)


def near(px, ref, tol=26):
    return all(abs(a - b) <= tol for a, b in zip(px, ref))


def dogy(y):  # undo the dog layer scale about the pivot
    return int(round(730 - (730 - y) * 1.14))


def dogx(x):
    return int(round(512 + (x - 512) * 1.14))


checks = []


def need(name, xy, ref, tol=26):
    px = img.getpixel(xy)
    ok = near(px, ref, tol)
    checks.append((name, ok, xy, px, ref))


# --- face (dog layer coordinates, mapped through the 1.14x paste) ----------
need("eye-left is ink", (dogx(472), dogy(366)), INK, 40)
need("eye-right is ink", (dogx(558), dogy(366)), INK, 40)
need("lid over left eye is fur", (dogx(472), dogy(347)), FUR, 30)
need("brow above lid", (dogx(470), dogy(325)), INK, 45)
need("nose is ink", (dogx(516), dogy(398)), INK, 45)
need("muzzle is light", (dogx(486), dogy(430)), (247, 226, 180), 26)
need("head crown is fur", (480, 262), FUR, 30)
need("ear-left is dark fur", (dogx(432), dogy(410)), (198, 129, 42), 40)
need("ear-right is dark fur", (dogx(600), dogy(410)), (198, 129, 42), 40)
need("chest blaze is light", (dogx(512), dogy(600)), (242, 205, 138), 22)
need("paw-left planted", (dogx(476), dogy(706)), (242, 205, 138), 26)
need("paw-right planted", (dogx(552), dogy(706)), (242, 205, 138), 26)

# --- the tell: fluff on his head ------------------------------------------
need("fluff tuft on head", (dogx(540), dogy(296)), FLUFF, 22)

# --- staging ---------------------------------------------------------------
need("sofa backrest", (150, 300), SOFA, 30)
need("sofa arm left", (100, 600), (140, 43, 57), 30)
# the tear's middle is behind the dog (he sits in front of the hole), so count
# exposed cavity instead of probing a single point that he covers
cav = sum(1 for y in range(540, 750, 2) for x in range(300, 730, 2)
          if near(img.getpixel((x, y)), (58, 20, 24), 14))
checks.append((f"torn cavity exposed ({cav} px)", cav > 1500, "tear bbox", cav, ">1500"))
need("fluff left of dog", (330, 560), FLUFF, 22)
need("fluff right of dog", (694, 560), FLUFF, 22)
need("fluff thrown to the floor", (252, 774), FLUFF, 22)
need("caption band paper", (60, 950), (255, 249, 235), 12)
need("caption ink", (512, 950), INK, 60)

bad = [c for c in checks if not c[1]]
for name, ok, xy, px, ref in checks:
    print(f"{'OK ' if ok else 'BAD'} {name:26s} at {xy} got {px} want~{ref}")
print(f"\n{len(checks) - len(bad)}/{len(checks)} landmarks")
sys.exit(1 if bad else 0)
