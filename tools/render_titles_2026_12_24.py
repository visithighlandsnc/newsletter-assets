"""Title strips for the new cards in the Dec 24, 2026 issue, plus their transparent (tr-) copies.

Same look as the regular strips (see render_titles_2026_12_10.py): New Kansas ExtraSwash Light
Italic, Oak on Natural, 800px wide, 80px tall for one line plus 64px per extra line.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_titles_2026_12_10 as R
import transparent_2026_12_17 as TR

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R.OUT = TR.OUT = os.path.join(ROOT, "2026-12-24")
os.makedirs(R.OUT, exist_ok=True)

TITLES = {
    "title-botanical.png": "Botanical Drawing with Dayna Walton",
    "title-bellamy.png": "The Bellamy Brothers: The Love Still Flows",
    "title-watson.png": "Gene Watson: Country Legend Weekend",
    "title-wildnew.png": "Wild New Beginnings",
    "title-oysters.png": "New Year’s Day Oyster Roast & Bluegrass",
    # Madison, Dec 22: use the full name, not just "Highlander"
    "title-hmhxmas.png": "Christmas Day at\nHighlander Mountain House",
    "title-hmhnye.png": "New Year’s Eve at\nHighlander Mountain House",
}

if __name__ == "__main__":
    for n, t in TITLES.items():
        print(n, R.render(n, t))
        print("  ", TR.text_image(f"2026-12-24/{n}"))
