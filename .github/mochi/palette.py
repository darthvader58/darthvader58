"""Mochi in plum, mint and violet.

Recolors https://github.com/sohamd22/mochi-github (MIT, by Soham Daga) without copying it: the workflow
checks that repository out, this file swaps its colors, and its own card.py does all of the drawing.
"""
import os
import sys

sys.path.insert(0, os.environ.get("MOCHI_SRC", ".mochi"))
import card

MINT, AQUA, SPRING, PINE = "#7fe0c4", "#7fd3ea", "#96efbd", "#4fa892"
LAVENDER, VIOLET, INDIGO = "#bda6ff", "#a78bfa", "#6a6cff"

# the sheet he is painted on, and the words
card.THEMES["dark"].update(bg="#231a45", ink="#f6f2ff", muted="#beb2e4", washes=(0.26, 0.44, 0.36),
                           sheet=0.1, tint=0.05, edge=0.04)

# his color for each mood, and the two washes behind him
for mood, skin, glow in (
    ("napping", PINE, (VIOLET, INDIGO)),
    ("daydreaming", LAVENDER, (MINT, INDIGO)),
    ("curious", AQUA, (VIOLET, INDIGO)),
    ("focused", MINT, (VIOLET, INDIGO)),
    ("thrilled", SPRING, (VIOLET, INDIGO)),
):
    card.MOODS[mood].update(skin=skin, glow=glow)

# what he wears is always in a contrasting color
PALE = dict(BLUSH="#5cc4a5", BLUSH_DEEP="#7fe0c4", LAVENDER="#93ead0", LAVENDER_DEEP="#5cc4a5")
DEEP = dict(BLUSH="#a68cff", BLUSH_DEEP="#8d70f5", LAVENDER="#b19bff", LAVENDER_DEEP="#8d70f5")
card.BLUE = "#7fe0c4"      # the little shapes that pop out when he lands a hop
card.PAPER, card.GREY, card.FRAME = "#fbfaff", "#c3c1da", "#4b4a78"

draw, paints, bubble, mix = card.draw, card.paints, card.bubble, card.mix


def contrasting(s, theme, me, size="wide"):
    vars(card).update(DEEP if s["mood"] in ("napping", "curious", "focused", "thrilled") else PALE)
    return draw(s, theme, me, size)


card.draw = contrasting
# cooler light on him, a lavender speech bubble, and less of the warm gray that dulls his colors
card.paints = lambda t, skin: paints(t, skin).replace("#fff3d6", "#f2fffa")
card.bubble = lambda text, color: bubble(text, "#e4dbff")
card.mix = lambda a, b, t: mix(a, b, 0.04 if b == "#b7a696" else t)

if __name__ == "__main__":
    card.main()
