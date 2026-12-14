"""Reading crops for the agents from the second scan (colour; config.SCAN2_ZIP): three overlapping parts of each
page at FULL size, as JPEG, in D:\\Claude\\judaica\\openseforim-scans\\kaggle\\hebpass\\vortraege\\crops2\\
pNNNN_0.jpg (top), _1.jpg (middle), _2.jpg (foot). NNNN = the page-file number (the Google image number).

    py -3.13 -I scripts/crops2.py 54-78        (existing files are kept)"""
import io
import sys
import zipfile
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config  # noqa: E402

OUT = Path(r"D:\Claude\judaica\openseforim-scans\kaggle\hebpass\vortraege\crops2")
OUT.mkdir(parents=True, exist_ok=True)
pages = []
for a in sys.argv[1:]:
    lo, _, hi = a.partition("-")
    pages += range(int(lo), int(hi or lo) + 1)
z = zipfile.ZipFile(config.SCAN2_ZIP)
names = {int(n[-8:-4]): n for n in z.namelist() if n.endswith(".jp2")}
for i, p in enumerate(pages, 1):
    if not (OUT / f"p{p:04d}_2.jpg").exists():
        im = Image.open(io.BytesIO(z.read(names[p + config.SCAN2_OFFSET]))).convert("RGB")
        w, h = im.size
        for k, (a, b) in enumerate([(0.02, 0.38), (0.33, 0.69), (0.64, 0.99)]):
            im.crop((0, int(h * a), w, int(h * b))).save(OUT / f"p{p:04d}_{k}.jpg", quality=88)
    if i % 10 == 0 or i == len(pages):
        print(f"{i}/{len(pages)}", flush=True)
