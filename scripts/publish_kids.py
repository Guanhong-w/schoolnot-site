"""Publish one Kids Day into the schoolnot-site repo.

Writes src/content/kids/day-NN.md and public/kids/day-NN/PNN.webp.
Exit codes: 0 ok, 1 bad input, 2 privacy check failed (nothing written).
"""
import argparse, json, re, shutil, sys
from pathlib import Path
from PIL import Image

MAX_BYTES = 250_000
MAX_W = 1080

# Labeled personal-info fields only; safety rules that merely mention
# "学校、住址" as words to avoid must not trip this.
PRIVACY = [
    re.compile(r"学校\s*[:：]\s*\S"),
    re.compile(r"(?<!Everything )\bSchool\s*[:：]\s*\S"),
    re.compile(r"(家庭)?住址\s*[:：]\s*\S"),
    re.compile(r"\b(Home )?Address\s*[:：]\s*\S", re.I),
    re.compile(r"(手机|电话)\s*[:：]\s*1\d{10}"),
    re.compile(r"身份证"),
]


def privacy_hits(text: str) -> list[str]:
    return [m.group(0) for p in PRIVACY for m in [p.search(text)] if m]


def to_webp(src: Path, dst: Path) -> None:
    im = Image.open(src).convert("RGB")
    if im.width > MAX_W:
        im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
    while True:
        for q in (80, 70, 60, 50):
            im.save(dst, "WEBP", quality=q, method=4)
            if dst.stat().st_size <= MAX_BYTES:
                return
        im = im.resize((round(im.width * 0.85), round(im.height * 0.85)), Image.LANCZOS)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", type=int, required=True)
    ap.add_argument("--title-en", required=True)
    ap.add_argument("--title-zh", required=True)
    ap.add_argument("--domain", required=True)
    ap.add_argument("--date", required=True)
    ap.add_argument("--ages", default="4–18")
    ap.add_argument("--body", type=Path, required=True)
    ap.add_argument("--cards", type=Path, help="dir of PNG/JPG/WebP cards, sorted by name")
    ap.add_argument("--repo", type=Path, required=True)
    a = ap.parse_args(argv)

    body = a.body.read_text(encoding="utf-8").strip()
    hits = privacy_hits("\n".join([body, a.title_en, a.title_zh]))
    if hits:
        print("PRIVACY CHECK FAILED:", "; ".join(hits), file=sys.stderr)
        return 2

    nn = f"{a.day:02d}"
    img_dir = a.repo / "public" / "kids" / f"day-{nn}"
    if img_dir.exists():
        shutil.rmtree(img_dir)
    srcs = []
    if a.cards and a.cards.is_dir():
        srcs = sorted(p for p in a.cards.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"})
    urls = []
    if srcs:
        img_dir.mkdir(parents=True)
        for i, src in enumerate(srcs, 1):
            to_webp(src, img_dir / f"P{i:02d}.webp")
            urls.append(f"/kids/day-{nn}/P{i:02d}.webp")

    q = lambda s: json.dumps(s, ensure_ascii=False)
    fm = "\n".join([
        "---",
        f"day: {a.day}",
        f"titleEn: {q(a.title_en)}",
        f"titleZh: {q(a.title_zh)}",
        f"domain: {q(a.domain)}",
        f"ages: {q(a.ages)}",
        f"date: {a.date}",
        "cards: [" + ", ".join(q(u) for u in urls) + "]",
        "---",
    ])
    out = a.repo / "src" / "content" / "kids" / f"day-{nn}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(fm + "\n\n" + body + "\n", encoding="utf-8")
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
