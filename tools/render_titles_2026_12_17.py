"""Title strips for the new cards in the Dec 17, 2026 issue.

Same look as the regular strips (see render_titles_2026_12_10.py): New Kansas ExtraSwash Light
Italic, Oak on Natural, 800px wide, 80px tall for one line plus 64px per extra line.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_titles_2026_12_10 as R

R.OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "2026-12-17")
os.makedirs(R.OUT, exist_ok=True)

TITLES = {
    "title-trunkshow.png": "Fine Jewelry Trunk Show",
    "title-headwatersbirds.png": "Headwaters Christmas Bird Count",
    "title-bartram.png": "Third Friday Trail Workday",
    "title-uso.png": "It’s A USO Christmas",
    "title-caroling.png": "Christmas Caroling at Highlander",
    "title-santa.png": "Meet Santa Claus",
    "title-bluechristmas.png": "Christmas Service of Light",
    "title-longestnight.png": "The Longest Night",
    "title-christmaseve.png": "Christmas Eve Service",
    "title-greystone.png": "Holiday Dinners at The Greystone Inn",
    "title-ladensack.png": "Christmas Eve with Lee Ladensack",
    "title-madisons.png": "Christmas Dinner at Madison’s",
    "title-hbxmas.png": "Christmas Day Music at the Hummingbird Lounge",
    "title-grousexmas.png": "Christmas Day at The Ruffed Grouse",
    "title-moondance.png": "New Year’s Eve Champagne Tasting",
    "title-verandah.png": "New Year’s Eve at On the Verandah",
    "title-hbnye.png": "New Year’s Eve at the Hummingbird Lounge",
    "title-grousenye.png": "New Year’s Eve at The Ruffed Grouse",
    "title-paoletti.png": "New Year’s Eve at Ristorante Paoletti",
    "title-stubborn.png": "New Year’s Eve at The Stubborn Bull & Buddha",
    "title-stubbornbull.png": "New Year’s Eve at The Stubborn Bull",
    "title-stubbornbuddha.png": "New Year’s Eve at The Stubborn Buddha",
    "title-trailbornnye.png": "New Year’s Eve at Trailborn",
    "title-oysters.png": "New Year’s Day Oyster Roast",
    "title-soundbath.png": "Restorative Yoga + Sound Bath",
    "title-naturalist.png": "Naturalist Hike",
    "title-lino.png": "Lino Block Printing",
    "title-abstract.png": "In the Abstract: Online Painting with Chris Groves",
    "title-medallions.png": "The Swingin’ Medallions",
    "title-backnblack.png": "Back-N-Black: AC/DC Tribute",
    "title-hmhxmas.png": "Christmas Day at Highlander",
    "title-hmhnye.png": "New Year’s Eve at Highlander",
    "title-watercolor1-v3.png": "Intro to Watercolor: Learning the Strokes",
    "title-watercolor3-v3.png": "Intro to Watercolor: Practicing Skills",
}

if __name__ == "__main__":
    for n, t in TITLES.items():
        print(n, R.render(n, t))
