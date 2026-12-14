#!/usr/bin/env python3
"""P0 regression checks: no auto-dark page; cube diagram follows steps."""
from pathlib import Path
import re, sys
html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
checks = {
 "meta color-scheme only light": '<meta name="color-scheme" content="only light" />' in html,
 "css color-scheme only light": "color-scheme: only light;" in html,
 "light page background pinned": "background: #e7eef5;" in html,
 "animateToken commits move": bool(re.search(r"async function animateToken.*?applyMove\(token\)", html, re.S)),
 "animateQuarter repaints cube": bool(re.search(r"async function animateQuarter.*?applyMove\(token\);.*?renderCube\(\);", html, re.S)),
 "renderCube repaints stickers": bool(re.search(r"function renderCube\(\) \{.*?paintCubie\(node, x, y, z\)", html, re.S)),
 "playback steps through tokens": "animateToken" in html and "playAlg" in html,
}
failed=[k for k,v in checks.items() if not v]
for k,v in checks.items(): print(("PASS " if v else "FAIL ")+k)
sys.exit(1 if failed else 0)
