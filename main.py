#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the Kitchen Perfumery entry text to /output/entry.txt."""

import os

ENTRY = (
    "Kitchen Bleu, inspired by Bleu de Chanel (not the original): an easy "
    "50.0 g spray, 15% oils.\n"
    "Top: lemon 1.2 g, mint 0.5 g. Heart: grapefruit 1.3 g, ginger 0.7 g. "
    "Base: cedarwood 1.7 g, sandalwood 1.4 g, incense (frankincense) 0.7 g. "
    "Oils 7.5 g + perfumer's alcohol 42.5 g = 50.0 g.\n"
    "On a 0.1 g kitchen scale, weigh the base oils into a clean glass bottle, "
    "add heart, then top, pour in the alcohol, cap, shake well, and label "
    "with the date.\n"
    "Macerate 3 weeks in a cool dark cupboard, shaking daily the first week; "
    "strain through a coffee filter if cloudy. Store away from heat and light.\n"
    "Patch test: one dab inside the elbow, wait 24 hours, stop if itching or "
    "redness. Keep off broken skin and eyes, go easy in strong sun after "
    "citrus, and keep from flames.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
