"""Builds week-05 ... week-21 HTML pages (with 7-day plan) + one JSON with all content."""
import base64, io, json, pathlib
from PIL import Image
from weeks_content import WEEKS
from weeks_content2 import WEEKS2
from weeks_content3 import WEEKS3

HERE = pathlib.Path(__file__).parent
SCR = pathlib.Path("/tmp/claude-0/-home-claude/5fc088d4-24c0-5918-ad82-2745dd16aa4b/scratchpad")
OUT = HERE.parent / "output" / "husband-harmony"
(OUT / "images").mkdir(parents=True, exist_ok=True)
tpl = (HERE / "template.html").read_text(encoding="utf-8")

def photo(name, week):
    folder, name = name.split(":") if ":" in name else ("pdf", name)
    im = Image.open(SCR / folder / "ex" / f"{name}.png").convert("RGB")
    base, num = name.rsplit("-", 1)                 # the soft-mask is saved as the next number
    mask = SCR / folder / "ex" / f"{base}-{int(num) + 1:03d}.png"
    if mask.exists() and Image.open(mask).mode == "L" and Image.open(mask).size == im.size:
        box = Image.open(mask).point(lambda v: 255 if v > 128 else 0).getbbox()
        if box: im = im.crop(box)
    w, h = im.size
    m = int(min(w, h) * 0.05)                      # trim rounded corners + white frame
    im = im.crop((m, m, w - m, h - m))
    im.thumbnail((960, 960))
    im.save(OUT / "images" / f"week-{week:02d}.jpg", quality=80, optimize=True)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=78, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

app_json = []
for wk in sorted(WEEKS + WEEKS2 + WEEKS3, key=lambda w: w["week"]):
    page = {k: v for k, v in wk.items() if k != "img"}
    page["image"] = photo(wk["img"], wk["week"])
    page["checklist"] = []
    page["days"] = [{k: v for k, v in x.items() if k in ("text", "tip")} for x in page["days"]]
    data = json.dumps(page, ensure_ascii=False, indent=1).replace("</", "<\\/")
    (OUT / f"week-{wk['week']:02d}.html").write_text(tpl.replace("/*PAGE_JSON*/{}", data), encoding="utf-8")
    app_json.append({**{k: v for k, v in page.items() if k != "image"}, "image": f"images/week-{wk['week']:02d}.jpg"})
    print("wrote", f"week-{wk['week']:02d}.html", round(len(data) / 1024), "KB data")

(OUT / "weeks-content.json").write_text(json.dumps(app_json, ensure_ascii=False, indent=2), encoding="utf-8")
