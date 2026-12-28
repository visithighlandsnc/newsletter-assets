"""Title strips for the new cards in the Dec 31, 2026 issue, plus transparent (tr-) copies.
Same look as render_titles_2026_12_10.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_titles_2026_12_10 as R
import transparent_2026_12_17 as TR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R.OUT = TR.OUT = os.path.join(ROOT, "2026-12-31")
os.makedirs(R.OUT, exist_ok=True)
TITLES = {
    "title-wib.png": "Women in Business Networking",
    "title-alexmiller.png": "Alex Miller: Kentucky Raised, Country Made",
}
if __name__ == "__main__":
    for n, t in TITLES.items():
        print(n, R.render(n, t))
        print("  ", TR.text_image(f"2026-12-31/{n}"))
