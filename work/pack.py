from pathlib import Path
import gzip,base64,sys

work = Path(__file__).resolve().parent
outputs = work.parent / "outputs"
preview = "--preview" in sys.argv
model = work / "fpsx_v3.glb" if preview else outputs / "Luotian_v4.glb"
surface = work / "fpsxnav.bin" if preview else work / "nav.bin"
target = work / "fpsx_local.html" if preview else outputs / "Luotian_FPS_v4.html"

def encode(source, level):
    return base64.b64encode(gzip.compress(source.read_bytes(), compresslevel=level, mtime=0)).decode("ascii")

if surface.stat().st_size != 3050 * 2700 * 2:
    raise ValueError("导航文件不完整")
html = (work / "walk.html").read_text(encoding="utf-8-sig")
html = html.replace("LIBRARY", (work / "js").read_text(encoding="utf8"))
html = html.replace("BINARY", encode(model, 4)).replace("NAVDATA", encode(surface, 6))
target.write_text(html + "<!--" + (work / "license").read_text(encoding="utf8") + "-->", encoding="utf8")
print(target, target.stat().st_size)

