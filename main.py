"""Builds entry.txt for the Kitchen Perfumery Inspired-by Libre competition.

Stdlib only. Deterministic: identical bytes on every run.
Writes to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), creating the directory.
"""

import os

GATE_MIN = 1
GATE_MAX = 800

ENTRY = (
    "Libre-inspired kitchen blend, public notes only, one 40.0g bottle. "
    "Gear: 0.1g kitchen scale, small glass bottle, funnel, coffee filter. "
    "Weigh oils base first: musk 0.9g, vanilla 0.8g, cedar 0.7g, ambergris 0.3g. "
    "Heart leads: lavender 1.2g (lifts into the top too), orange blossom 1.1g, jasmine 0.8g. "
    "Top: mandarin 0.7g, blackcurrant 0.3g, petitgrain 0.2g. "
    "Oils 7.0g + perfumer's alcohol 33.0g = 40.0g, 17.5% strength. "
    "The scent: bright mandarin-lavender open, white-floral heart, warm vanilla-musk drydown. "
    "Swirl till clear, cap, keep cool and dark. "
    "Macerate 3-4 weeks, shaking daily the first week. "
    "Rest 2 days, decant through the filter. "
    "Patch test on your inner elbow for 24h before wearing. "
    "Tweak once: too sharp? add 0.2g mandarin; too lean? add 0.2g vanilla."
)

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    n = len(ENTRY)
    print(f"wrote {path}: {n} chars (gate {GATE_MIN}-{GATE_MAX})")
    if not GATE_MIN <= n <= GATE_MAX:
        raise SystemExit(f"gate violation: {n} chars")

if __name__ == "__main__":
    main()
