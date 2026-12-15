# art/ — how the picture was made

`render_image.py` (Pillow, build time only) draws the cartoon at 3072 px and
reduces it with `Image.BOX` — an integer-factor area average, so there is no
ringing or halo at the line work, and the file stays small.

`entry.png` is the committed output. The entry program `main.py` never imports
Pillow: it copies these bytes to `/output/entry.png` after re-checking the
scorer's gate (whole PNG, 1024x1024, <= 1 MiB). The drawing code is kept here as
the record of how the image was produced, not as something the grader runs.

## Palette (8 colours, black line work)

| role | value |
| --- | --- |
| wall / wall stripe | `#35707A` / `#2F6770` |
| floor / shadow | `#D97E33` / `#BA6726` |
| sofa / sofa dark / torn cavity | `#B03A4B` / `#8C2B39` / `#3A1418` |
| fluff | `#FAF6EC` |
| fur / fur dark / chest / muzzle | `#E3A63F` / `#C6812A` / `#F2CD8A` / `#F7E2B4` |
| line work + caption | `#23150F` |

## Checks run before shipping

- `verify.py` — 21 landmark assertions (eyes, lids, brows, nose, muzzle, ears,
  chest, both paws, head tuft, tears, fluff either side, caption ink) in the
  final 1024 px composite, so a misplaced layer or a clipped head fails loudly.
- `measure.py` — palette map plus shares, to confirm the staging reads as a
  thumbnail: dog centred, fluff around and above him, tear exposed either side.
- `main.py` twice into two directories, then `cmp` both against `entry.png`.
