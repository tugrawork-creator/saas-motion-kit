"""Render a 4-cell thumbnail strip for every theme sheet (docs/themes/thumbs/NNN.jpg).

Usage:  python -m http.server 8766 --directory docs   (in another shell)
        python tools/make_thumbs.py --chrome "<path to chrome>" [--only 101 102]
"""
import argparse, glob, json, os, subprocess, tempfile
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument("--chrome", required=True)
ap.add_argument("--base", default="http://127.0.0.1:8766")
ap.add_argument("--only", nargs="+", default=[], metavar="NNN", help="render just these theme ids")
a = ap.parse_args()
root = os.path.join(os.path.dirname(__file__), "..", "docs")
out = os.path.join(root, "themes", "thumbs"); os.makedirs(out, exist_ok=True)
tmp = tempfile.mkdtemp()
for f in sorted(glob.glob(os.path.join(root, "themes", "data", "*.json"))):
    d = json.load(open(f, encoding="utf-8"))
    if a.only and d["id"] not in [x.zfill(3) for x in a.only]:
        continue
    png = os.path.join(tmp, d["id"] + ".png")
    url = f'{a.base}/_thumb.html?f={os.path.basename(d["file"])}'
    subprocess.run([a.chrome, "--headless=new", "--hide-scrollbars", "--window-size=1400,340",
                    "--virtual-time-budget=4000", f"--screenshot={png}", url], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    im = Image.open(png).convert("RGB").resize((840, 204), Image.LANCZOS)
    cell = round((im.width - 3 * 22 * im.width / 1400) / 4)  # four square cells, 22 px gaps on the 1400 px grid
    im = im.crop((0, 0, im.width, min(im.height, cell + 1)))  # the grid sits at y=0 (docs/_thumb.html); no colour trim,
    # which used to cut sheets with a light ground short
    im.save(os.path.join(out, d["id"] + ".jpg"), quality=84)
    print(d["id"], d["name"])
