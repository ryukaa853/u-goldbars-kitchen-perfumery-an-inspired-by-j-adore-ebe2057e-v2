#!/usr/bin/env python3
"""Sunlit Pear & Jasmine: a beginner DIY perfume recipe inspired by
J'adore's public notes (an original inspired-by blend, not the
proprietary formula), written for make.fun's Kitchen Perfumery bounty.

Deterministic: prints the same recipe on every run, to /output/entry.txt
by default or to the path given as the first argument.
"""
import os
import sys

# Fragrance-oil drops per layer, for one 30 ml bottle (60 drops total).
# Split 15 base / 27 heart / 18 top (25/45/30) so the white-floral
# heart leads, the fruity top sparkles, and the musk-vanilla base lasts.
BASE = [("musk", 6), ("vanilla", 4), ("cedar", 3), ("blackberry", 2)]
HEART = [("jasmine", 6), ("lily-of-the-valley", 4), ("tuberose", 4),
         ("freesia", 3), ("rose", 4), ("orchid", 2), ("plum", 2),
         ("violet", 2)]
TOP = [("pear", 3), ("melon", 2), ("magnolia", 3), ("peach", 3),
       ("mandarin", 4), ("bergamot", 3)]

# Every note named in the bounty, in its correct layer.
EXPECTED = {
    "base": {"musk", "vanilla", "cedar", "blackberry"},
    "heart": {"jasmine", "lily-of-the-valley", "tuberose", "freesia",
              "rose", "orchid", "plum", "violet"},
    "top": {"pear", "melon", "magnolia", "peach", "mandarin", "bergamot"},
}


def layer_line(label, notes):
    parts = ["%s %d drops" % (notes[0][0], notes[0][1])]
    parts += ["%s %d" % (name, drops) for name, drops in notes[1:]]
    return "%s: %s." % (label, ", ".join(parts))


def recipe():
    for label, notes in (("base", BASE), ("heart", HEART), ("top", TOP)):
        assert {name for name, _ in notes} == EXPECTED[label], label
        assert all(drops > 0 for _, drops in notes), label
    # Layer totals pin the 25/45/30 balance: a typo in any single drop
    # count fails here instead of silently unbalancing the blend.
    layer_totals = tuple(sum(d for _, d in notes)
                         for notes in (BASE, HEART, TOP))
    assert layer_totals == (15, 27, 18), layer_totals
    total = sum(layer_totals)
    assert total == 60, total
    lines = [
        "Sunlit Pear & Jasmine — an original inspired-by blend (not "
        "J'adore's proprietary formula), one 30 ml bottle.",
        "Plus 27 ml (about 22 g) perfumer's alcohol in a clean 30 ml "
        "spray bottle; fragrance oils total 60 drops.",
        layer_line("Base", BASE),
        layer_line("Heart", HEART),
        layer_line("Top", TOP),
        "Mixing: Pour in the alcohol, add the base drops and swirl, "
        "then add the heart drops and swirl again. Finish with the top "
        "drops, cap tightly, label the date and roll the bottle in your "
        "palms for 30 seconds.",
        "Macerate 2 weeks in a dark cupboard, shaking daily: juicy "
        "fruit sparkles, white flowers bloom, then vanilla, cedar and "
        "musk linger.",
        "Safety: patch-test one spray on your inner elbow, wait 24 "
        "hours, and skip it if skin itches or reddens.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = recipe()
    assert 1 <= len(text) <= 900, len(text)  # judged-artifact gate
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
