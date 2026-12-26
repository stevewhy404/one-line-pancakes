#!/usr/bin/env python3
"""Write the one-line pancake recipe entry to /output/entry.txt.

The recipe packs the essentials into a single sentence: a stated
flour-to-buttermilk ratio, both leaveners (baking powder plus soda
reacting with the acidic buttermilk), a rest, pan heat, the bubble
cue for flipping, and two lifts worth remembering: the whipped egg
white folded in after the rest and a lid-on steam finish.
"""

import os

ENTRY = (
    "Whisk 120g flour:180ml buttermilk (2:3), 5g baking powder, 2g soda, "
    "9g sugar, 3g salt, 1 yolk, 15g melted butter; rest 10 min, fold "
    "whipped white, fry medium-low, flip once when bubbles pop, lid 30s."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
