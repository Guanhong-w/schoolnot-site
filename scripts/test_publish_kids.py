import shutil, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw

SCRIPT = Path(__file__).with_name("publish_kids.py")

def run(tmp, day=5, body="## Step 1\nHello 你好", n_cards=3, extra=()):
    repo = tmp / "repo"; repo.mkdir(exist_ok=True)
    cards = tmp / f"cards{day}"; shutil.rmtree(cards, ignore_errors=True); cards.mkdir()
    for i in range(1, n_cards + 1):
        im = Image.new("RGB", (1080, 1440), "#FFF9EF"); d = ImageDraw.Draw(im)
        for y in range(80, 1400, 90):
            d.rounded_rectangle((60, y, 1020, y + 70), 20, fill=("#FF6B6B", "#4D96FF", "#2EC4B6")[y % 3], outline="#22223B", width=5)
            d.text((90, y + 20), f"Step {y} card {i} hello world", fill="#22223B")
        im.save(cards / f"P{i:02d}.png")
    b = tmp / "body.md"; b.write_text(body, encoding="utf-8")
    args = [sys.executable, str(SCRIPT), "--day", str(day), "--title-en", "My Toy-Spotting AI",
            "--title-zh", "教电脑认出我的玩具", "--domain", "Models", "--date", "2026-11-29",
            "--body", str(b), "--cards", str(cards), "--repo", str(repo), *extra]
    return subprocess.run(args, capture_output=True, text=True), repo

def test_writes_frontmatter_and_webp(tmp_path):
    r, repo = run(tmp_path)
    assert r.returncode == 0, r.stderr
    md = (repo / "src/content/kids/day-05.md").read_text(encoding="utf-8")
    assert "day: 5" in md and 'titleEn: "My Toy-Spotting AI"' in md
    assert '"/kids/day-05/P03.webp"' in md and "Hello 你好" in md
    webps = sorted((repo / "public/kids/day-05").glob("*.webp"))
    assert [w.name for w in webps] == ["P01.webp", "P02.webp", "P03.webp"]
    assert all(w.stat().st_size <= 250_000 for w in webps)

def test_rerun_overwrites_same_day(tmp_path):
    run(tmp_path, n_cards=3)
    r, repo = run(tmp_path, n_cards=2)
    assert r.returncode == 0
    assert len(list((repo / "src/content/kids").glob("day-05*.md"))) == 1
    assert len(list((repo / "public/kids/day-05").glob("*.webp"))) == 2

def test_privacy_check_blocks(tmp_path):
    for bad in ["我的学校：北京市第一实验小学", "School: Springfield Elementary", "住址：某某路 1 号"]:
        r, repo = run(tmp_path, body=bad)
        assert r.returncode == 2, bad
        assert not (repo / "src/content/kids/day-05.md").exists()

def test_no_cards_is_ok(tmp_path):
    r, repo = run(tmp_path, n_cards=0)
    assert r.returncode == 0
    assert "cards: []" in (repo / "src/content/kids/day-05.md").read_text(encoding="utf-8")

def test_safety_rule_text_is_not_flagged(tmp_path):
    r, _ = run(tmp_path, body="永远不上传孩子的正脸照片、全名、学校、住址。AI for Everything School: welcome!")
    assert r.returncode == 0, r.stderr

def test_noisy_photo_still_fits(tmp_path):
    from publish_kids import to_webp
    src = tmp_path / "n.png"; Image.effect_noise((1080, 1440), 80).convert("RGB").save(src)
    dst = tmp_path / "n.webp"; to_webp(src, dst)
    assert dst.stat().st_size <= 250_000

def test_privacy_catches_phone_variants():
    from publish_kids import privacy_hits
    for bad in ["手机号：13812345678", "电话：138-1234-5678", "school: Springfield", "我的School：Oak Elementary"]:
        assert privacy_hits(bad), bad

def test_privacy_ignores_safety_and_templates():
    from publish_kids import privacy_hits
    for ok in ["永远不上传身份证照片", "Web address: https://claude.ai", "Email address: ask a grown-up",
               "学校：____", "School: ________", "住址：\\_\\_\\_"]:
        assert not privacy_hits(ok), ok

def test_failed_convert_keeps_old_images(tmp_path):
    r, repo = run(tmp_path, n_cards=2)
    assert r.returncode == 0
    bad = tmp_path / "bad"; bad.mkdir(); (bad / "P01.png").write_bytes(b"not a png")
    import subprocess, sys
    r2 = subprocess.run([sys.executable, str(SCRIPT), "--day", "5", "--title-en", "x", "--title-zh", "y", "--domain", "d",
        "--date", "2026-11-29", "--body", str(tmp_path / "body.md"), "--cards", str(bad), "--repo", str(repo)], capture_output=True)
    assert r2.returncode != 0
    assert len(list((repo / "public/kids/day-05").glob("*.webp"))) == 2
