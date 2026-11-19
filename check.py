"""Checks index.html before it is shown or published. Run: python3 check.py

It fails when a translation is missing, when the example sum is wrong,
when a placeholder was left in, or when the page contains something from
your private list (see check-private.txt below).
"""
import re
import sys
from pathlib import Path

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
problems = []

# 1. Every text on the page has a Norwegian and a Serbian version, and nothing is left over.
english = dict(re.findall(r'data-i18n="([^"]+)"[^>]*>([^<]*)<', html))
page_keys = set(english)
script = html[html.index("const T = {"):html.index("const EN = ")]
texts = {"en": english}
for lang in ("no", "sr"):
    start = script.index(f"\n  {lang}: {{")
    end = script.index("\n  }", start)
    found = dict(re.findall(r'(?:^|[\s,{])([a-z0-9_]+):"((?:[^"\\]|\\.)*)"', script[start:end]))
    texts[lang] = found
    keys = set(found)
    for key in sorted(page_keys - keys):
        problems.append(f"{lang}: no translation for '{key}'")
    for key in sorted(keys - page_keys - {"title"}):
        problems.append(f"{lang}: translation '{key}' is not used on the page")
    for key in sorted(k for k, v in found.items() if not v.strip()):
        problems.append(f"{lang}: translation '{key}' is empty")
    for key in sorted(k for k in keys & page_keys if found[k] == english[k]):
        problems.append(f"{lang}: '{key}' is still the English text")
    if "title" not in keys:
        problems.append(f"{lang}: no page title")

# 2. The example in the price comparison adds up, in the cells where it is shown.
pairs, today, new = 6000, 38.00, 31.50
kr = lambda n: f"{int(n):,} kr".replace(",", " ")
sheet = html[html.index('<aside class="sheet"'):html.index("</aside>")]
cells = re.findall(r"<td[^>]*>([^<]*kr)</td>", sheet)
want = ["38,00 kr", "31,50 kr", kr(pairs * today), kr(pairs * new)]
if cells != want:
    problems.append(f"example sheet: cells are {cells}, expected {want}")
if f"<b>{kr(pairs * (today - new))}</b>" not in sheet:
    problems.append(f"example sheet: the saving should be {kr(pairs * (today - new))}")
for lang, found in texts.items():
    if "6 000" not in found.get("sheet_item", ""):
        problems.append(f"{lang}: the example line should say 6 000 pairs")

# 3. Things that must not be on the page.
banned = {
    r"your@email\.com": "placeholder email",
    r"lorem": "filler text",
    r"\[company": "placeholder left in",
}
# Your own list: put a file called check-private.txt next to this one, with one line per
# thing that must never appear on the page, written as:  pattern => reason
# Keep that file out of a public repository if the words themselves are private.
private = Path(__file__).with_name("check-private.txt")
if private.exists():
    for line in private.read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#"):
            pattern, _, why = line.partition("=>")
            banned[pattern.strip()] = why.strip() or "on your private list"
# The two "e.g." notes beside EMAIL and LINKEDIN show example formats and are not page text.
visible = re.sub(r';\s*//[^\n]*e\.g\.[^\n]*', ";", html)
if "example.com" in visible:
    problems.append("found 'example.com' (placeholder left in)")
for pattern, why in banned.items():
    hit = re.search(pattern, visible, re.I)
    if hit:
        problems.append(f"found '{hit.group(0)}' ({why})")

# 4. Links inside the page point at sections that exist.
ids = set(re.findall(r'id="([^"]+)"', html))
for target in re.findall(r'href="#([^"]+)"', html):
    if target not in ids:
        problems.append(f"link to #{target}, but no section has that id")

if problems:
    print("FAIL")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print(f"OK: {len(page_keys)} texts in 3 languages, example adds up, nothing banned, links resolve")
