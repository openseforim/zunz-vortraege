"""Page images for the Scan panel: docs/scans/pNNN.jpg (900 px wide, colour) from the zip of the second scan
(config.SCAN2_ZIP; its image NNN + config.SCAN2_OFFSET is the page of page file pNNN). Owner, 14-Dec-2026: the
colour scan for the site.

    py -3.13 -I scripts/make_scans.py 18-30        (existing files are kept; --force makes them again)"""
import io
import sys
import zipfile
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config  # noqa: E402

OUT = ROOT / "docs" / "scans"
OUT.mkdir(parents=True, exist_ok=True)
pages = []
force = "--force" in sys.argv
for a in [x for x in sys.argv[1:] if x != "--force"]:
    lo, _, hi = a.partition("-")
    pages += range(int(lo), int(hi or lo) + 1)
z = zipfile.ZipFile(config.SCAN2_ZIP)
names = {int(n[-8:-4]): n for n in z.namelist() if n.endswith(".jp2")}
for p in pages:
    out = OUT / f"p{p:03d}.jpg"
    if out.exists() and not force:
        continue
    im = Image.open(io.BytesIO(z.read(names[p + config.SCAN2_OFFSET]))).convert("RGB")
    if im.width > 900:
        im = im.resize((900, round(im.height * 900 / im.width)), Image.LANCZOS)
    im.save(out, quality=62, optimize=True, progressive=True)
    print(out.name, im.size, f"{out.stat().st_size // 1024} KB", flush=True)
