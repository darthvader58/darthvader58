"""Mochi in lavender and green.

Recolors https://github.com/sohamd22/mochi-github (MIT, by Soham Daga) without copying it: the workflow
checks that repository out, this file swaps its colors, and its own card.py does all of the drawing.
"""
import os
import sys

sys.path.insert(0, os.environ.get("MOCHI_SRC", ".mochi"))
import card

LAVENDER, VIOLET, DUSK = "#a78bfa", "#b18aff", "#7d6fc4"
GREEN, SAGE = "#4fbf95", "#7fcf9f"

# the sheet he is painted on, and the words
card.THEMES["dark"].update(bg="#141424", ink="#eeecfb", muted="#a3a1c4", washes=(0.24, 0.2, 0.17))

# his color for each mood, and the two washes behind him
for mood, skin, glow in (
    ("napping", DUSK, (LAVENDER, SAGE)),
    ("daydreaming", LAVENDER, (SAGE, GREEN)),
    ("curious", SAGE, (LAVENDER, GREEN)),
    ("focused", GREEN, (LAVENDER, SAGE)),
    ("thrilled", VIOLET, (GREEN, SAGE)),
):
    card.MOODS[mood].update(skin=skin, glow=glow)

# what he wears
card.BLUSH, card.BLUSH_DEEP = "#d9cffc", "#c3b3fa"
card.LAVENDER, card.LAVENDER_DEEP = "#c9bcfb", "#a692f0"
card.PAPER, card.GREY, card.FRAME = "#f8f7ff", "#c3c1da", "#5b5880"

if __name__ == "__main__":
    card.main()
