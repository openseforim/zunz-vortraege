"""Cut a region of a page from one of the two scans of the 1892 edition, at full size, as a PNG.

    py -3.13 -I scripts/crop.py IMAGE x0 y0 x1 y1 OUT.png [--scan 2]

IMAGE: the number of the page file (pNNN = image NNN of the Google scan; printed page = image - 17).
x0 y0 x1 y1: the region as fractions of the page (0-1), left, top, right, bottom.
--scan 1 (default): the Google scan, bub_gb_INgLAAAAYAAJ (greyscale, 2500 px wide).
--scan 2: the second scan, diegottesdienstl0000zunz (colour, 1744 px wide; another copy of the book). Its image
          for the same printed page is IMAGE + 3; the margins differ, so give a region a little larger.
"""
import io
import sys
import zipfile
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
Image.MAX_IMAGE_PIXELS = None
D = Path(r"D:\Claude\judaica\openseforim-scans\scans\zunz-gottesdienstliche-vortraege")
SCANS = {"1": (D / "bub_gb_INgLAAAAYAAJ_jp2.zip", 0), "2": (D / "diegottesdienstl0000zunz_jp2.zip", 3)}
args = [a for a in sys.argv[1:] if a != "--scan"]
scan = "1"
if "--scan" in sys.argv:
    scan = sys.argv[sys.argv.index("--scan") + 1]
    args.remove(scan)
n, x0, y0, x1, y1, out = int(args[0]), *map(float, args[1:5]), args[5]
zp, off = SCANS[scan]
if not zp.exists():
    sys.exit(f"the zip of scan {scan} is not on disk: {zp}")
z = zipfile.ZipFile(zp)
name = [m for m in z.namelist() if m.endswith(f"_{n + off:04d}.jp2")]
im = Image.open(io.BytesIO(z.read(name[0])))
w, h = im.size
im.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1))).save(out)
print(out, im.size, "->", (int(w * (x1 - x0)), int(h * (y1 - y0))))
