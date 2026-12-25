"""Mochi in lavender and blue.

Recolors https://github.com/sohamd22/mochi-github (MIT, by Soham Daga) without copying it: the workflow
checks that repository out, this file swaps its colors, and its own card.py does all of the drawing.
"""
import os
import sys

sys.path.insert(0, os.environ.get("MOCHI_SRC", ".mochi"))
import card

LAVENDER, VIOLET, INDIGO = "#a78bfa", "#b18aff", "#6a6fd0"
PERIWINKLE, SKY = "#6c8cff", "#5cacff"

# the sheet he is painted on, and the words
card.THEMES["dark"].update(bg="#141424", ink="#eeecfb", muted="#a3a1c4", washes=(0.24, 0.2, 0.17))

# his color for each mood, and the two washes behind him
for mood, skin, glow in (
    ("napping", INDIGO, (LAVENDER, SKY)),
    ("daydreaming", LAVENDER, (SKY, PERIWINKLE)),
    ("curious", SKY, (LAVENDER, PERIWINKLE)),
    ("focused", PERIWINKLE, (LAVENDER, SKY)),
    ("thrilled", VIOLET, (PERIWINKLE, SKY)),
):
    card.MOODS[mood].update(skin=skin, glow=glow)

# what he wears
card.BLUSH, card.BLUSH_DEEP = "#e6e0ff", "#d5cafd"
card.LAVENDER, card.LAVENDER_DEEP = "#c9bcfb", "#a692f0"
card.PAPER, card.GREY, card.FRAME = "#f8f7ff", "#c3c1da", "#5b5880"

# the light on him: pale lavender instead of cream
paints = card.paints
card.paints = lambda t, skin: paints(t, skin).replace("#fff3d6", "#efeaff")

if __name__ == "__main__":
    card.main()
