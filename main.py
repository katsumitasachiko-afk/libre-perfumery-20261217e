"""Builds entry.txt for the Kitchen Perfumery Inspired-by Libre competition.

The deliverable is the fixed ENTRY text below. Stdlib only, no network, no
randomness: every run emits byte-identical output. The entry length is
checked against the competition gate (GATE_MIN-GATE_MAX chars) before any
file is written, and reported after, so a gate violation can never produce
an invalid or partial entry.txt. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output); the directory is created if missing, and a relative
MAKEFUN_OUTPUT_DIR resolves against main.py's own directory, not the cwd.
"""

import os

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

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

def resolve_out_dir() -> str:
    """Return the output directory, resolving a relative MAKEFUN_OUTPUT_DIR
    against the script's own location instead of the caller's working
    directory, so the run behaves identically from any cwd."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isabs(raw):
        raw = os.path.join(SCRIPT_DIR, raw)
    return os.path.normpath(raw)


def main() -> None:
    n = len(ENTRY)
    assert GATE_MIN <= n <= GATE_MAX, f"gate violation before write: {n} chars"
    out_dir = resolve_out_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {path}: {n} chars (gate {GATE_MIN}-{GATE_MAX})")

if __name__ == "__main__":
    main()
