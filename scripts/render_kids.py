"""Kids bilingual Xiaohongshu cards, 1080x1440. Usage: python render_kids.py spec.json outdir"""
import json, sys, html, pathlib
from playwright.sync_api import sync_playwright

BITSY = """<svg class="bitsy" viewBox="0 0 120 140" xmlns="http://www.w3.org/2000/svg">
<line x1="60" y1="8" x2="60" y2="26" stroke="#22223B" stroke-width="5" stroke-linecap="round"/>
<circle cx="60" cy="8" r="8" fill="#FF6B6B"/>
<rect x="14" y="26" width="92" height="70" rx="26" fill="#4D96FF" stroke="#22223B" stroke-width="5"/>
<rect x="28" y="40" width="64" height="40" rx="16" fill="#fff"/>
<circle cx="46" cy="60" r="7" fill="#22223B"/><circle cx="74" cy="60" r="7" fill="#22223B"/>
<path d="M50 72 Q60 80 70 72" stroke="#22223B" stroke-width="4" fill="none" stroke-linecap="round"/>
<circle cx="34" cy="74" r="5" fill="#FFB4B4"/><circle cx="86" cy="74" r="5" fill="#FFB4B4"/>
<rect x="34" y="100" width="52" height="34" rx="14" fill="#FFC93C" stroke="#22223B" stroke-width="5"/>
<circle cx="60" cy="117" r="6" fill="#FF6B6B"/>
</svg>"""

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1440px;font-family:'Andika','Noto Sans CJK SC',sans-serif;color:#22223B;overflow:hidden;
 background:#FFF9EF;background-image:radial-gradient(#FFD9A8 3px,transparent 3.5px),radial-gradient(#BFE3FF 3px,transparent 3.5px);background-size:90px 90px,90px 90px;background-position:0 0,45px 45px}
.card{position:relative;width:1080px;height:1440px;padding:70px 76px 0}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:40px}
.day{background:#22223B;color:#fff;font-family:'Montserrat Alternates';font-weight:900;font-size:32px;padding:12px 28px;border-radius:999px}
.pg{font-family:'Montserrat Alternates';font-weight:800;font-size:30px;color:#9A8F80}
.en{font-family:'Montserrat Alternates';font-weight:900;font-size:92px;line-height:1.08;letter-spacing:-1px}
.en.m{font-size:78px}
.cn{font-family:'Noto Sans CJK SC';font-weight:900;font-size:44px;margin-top:18px;color:#FF6B6B}
.tag{display:inline-block;font-family:'Montserrat Alternates';font-weight:900;font-size:32px;color:#fff;padding:10px 24px;border-radius:999px;margin-bottom:26px}
.c1{background:#FF6B6B}.c2{background:#4D96FF}.c3{background:#2EC4B6}.c4{background:#FFC93C;color:#22223B}.c5{background:#9B5DE5}
.t1{color:#FF6B6B}.t2{color:#4D96FF}.t3{color:#2EC4B6}.t4{color:#E0A100}.t5{color:#9B5DE5}
.hl{background:linear-gradient(transparent 60%,#FFC93C 60%);padding:0 6px}
.chips{display:flex;gap:18px;margin-top:34px}
.chip{flex:1;border:5px solid #22223B;border-radius:28px;padding:18px 10px;text-align:center;background:#fff;box-shadow:0 8px 0 #22223B}
.chip b{display:block;font-family:'Montserrat Alternates';font-weight:900;font-size:42px}
.chip span{display:block;font-size:26px;margin-top:4px}
.chip small{display:block;font-family:'Noto Sans CJK SC';font-size:24px;color:#6B6458;margin-top:2px}
.book{display:flex;margin-top:40px;border:5px solid #22223B;border-radius:26px;overflow:hidden;box-shadow:0 12px 0 #22223B;background:#fff}
.book>div{flex:1;padding:30px;min-height:330px}
.book .art{background:#BFE3FF;display:flex;align-items:center;justify-content:center;font-size:150px;border-right:4px dashed #22223B}
.book .txt{display:flex;flex-direction:column;justify-content:center}
.book .txt p{font-size:40px;line-height:1.35}
.book .txt p.zh{font-family:'Noto Sans CJK SC';font-size:30px;color:#6B6458;margin-top:14px}
.panel{background:#fff;border:5px solid #22223B;border-radius:32px;padding:34px 38px;margin-top:38px;box-shadow:0 10px 0 #22223B}
.rows{list-style:none;margin-top:36px}
.rows li{display:flex;align-items:center;gap:26px;background:#fff;border:5px solid #22223B;border-radius:30px;padding:22px 28px;margin-bottom:22px;box-shadow:0 8px 0 #22223B}
.rows .ic{flex:none;width:96px;height:96px;border-radius:24px;display:flex;align-items:center;justify-content:center;font-size:56px}
.rows b{display:block;font-size:42px;line-height:1.2}
.rows span{display:block;font-family:'Noto Sans CJK SC';font-size:30px;color:#6B6458;margin-top:6px}
.map{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:36px}
.map>div{border:5px solid #22223B;border-radius:28px;padding:26px;background:#fff;box-shadow:0 8px 0 #22223B}
.map b{display:block;font-family:'Montserrat Alternates';font-weight:900;font-size:44px}
.map span{display:block;font-family:'Noto Sans CJK SC';font-size:30px;color:#6B6458;margin-top:6px}
.map i{display:block;font-style:normal;font-size:30px;margin-top:10px}
.prompt{background:#22223B;color:#fff;border-radius:32px;padding:38px 40px;margin-top:36px;font-size:36px;line-height:1.55}
.prompt .k{color:#FFC93C;font-weight:700}
.note{display:inline-block;margin-top:34px;background:#FFC93C;border:5px solid #22223B;border-radius:22px;padding:16px 26px;font-size:34px;font-weight:700}
.note .zh{font-family:'Noto Sans CJK SC';font-weight:700}
.words{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:34px}
.words>div{border:5px solid #22223B;border-radius:26px;padding:20px 26px;background:#fff;box-shadow:0 7px 0 #22223B}
.words b{display:block;font-family:'Montserrat Alternates';font-weight:900;font-size:44px}
.words span{display:block;font-family:'Noto Sans CJK SC';font-size:30px;color:#6B6458}
.frame{margin-top:30px;background:#E9F5FF;border:5px dashed #4D96FF;border-radius:26px;padding:24px 30px;font-size:36px;line-height:1.5}
.tracks{display:flex;flex-direction:column;gap:22px;margin-top:34px}
.tracks>div{display:flex;gap:24px;align-items:center;border:5px solid #22223B;border-radius:30px;padding:24px 28px;background:#fff;box-shadow:0 8px 0 #22223B}
.tracks .age{flex:none;width:170px;height:120px;border-radius:24px;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:'Montserrat Alternates';font-weight:900;font-size:44px}
.tracks .age small{font-size:22px;font-weight:800}
.tracks b{display:block;font-size:38px}
.tracks span{display:block;font-family:'Noto Sans CJK SC';font-size:28px;color:#6B6458;margin-top:4px}
.bye{margin-top:34px;background:#FF6B6B;color:#fff;border:5px solid #22223B;border-radius:32px;padding:30px;text-align:center;box-shadow:0 10px 0 #22223B}
.bye b{display:block;font-family:'Montserrat Alternates';font-weight:900;font-size:56px}
.bye span{display:block;font-family:'Noto Sans CJK SC';font-size:32px;margin-top:6px}
.bitsy{position:absolute;width:150px;height:175px;right:70px;bottom:120px}
.bubble{position:absolute;right:230px;bottom:250px;background:#fff;border:5px solid #22223B;border-radius:28px;padding:14px 24px;font-size:32px;font-weight:700;max-width:520px}
.foot{position:absolute;left:76px;right:76px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-family:'Montserrat Alternates';font-weight:800;font-size:28px;color:#9A8F80}
.steps{display:flex;gap:10px;margin-bottom:28px}
.steps i{width:64px;height:14px;border-radius:7px;background:#E8DCC8}
.steps i.on{background:#FF6B6B}
"""

def page(c, i, n, meta):
    bar = ""
    if c.get("step"):
        s, tot = c["step"]
        bar = '<div class="steps">' + "".join(f'<i class="{"on" if k < s else ""}"></i>' for k in range(tot)) + "</div>"
    mascot = ""
    if c.get("bitsy"):
        say = c["bitsy"] if isinstance(c["bitsy"], str) else ""
        mascot = BITSY + (f'<div class="bubble">{say}</div>' if say else "")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="card"><div class="top"><div class="day">{html.escape(meta['day'])}</div><div class="pg">{i}/{n}</div></div>
{bar}{c['html']}{mascot}
<div class="foot"><span>{html.escape(meta['brand'])}</span><span>{html.escape(meta['footer'])}</span></div></div></body></html>"""

def main(spec_path, out):
    spec = json.loads(pathlib.Path(spec_path).read_text())
    outd = pathlib.Path(out); outd.mkdir(parents=True, exist_ok=True)
    cards = spec["cards"]
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1440})
        for i, c in enumerate(cards, 1):
            pg.set_content(page(c, i, len(cards), spec["meta"]))
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(200)
            f = outd / f"P{i:02d}.png"
            pg.screenshot(path=str(f), clip={"x": 0, "y": 0, "width": 1080, "height": 1440})
            print(f)
        b.close()

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
