#!/usr/bin/env python3
"""Generate the Make Fun entry as a deterministic UTF-8 text file."""

import os
from pathlib import Path

ENTRY = """Original blend inspired by Libre’s public notes, not its proprietary formula.

Batch 40.00g: 16.00g perfumer’s alcohol (40% dilution) plus 24.00g aromatic blend. Pyramid: top 36%—mandarin 5.00g, lavender 3.00g, petitgrain 0.54g, blackcurrant bud absolute 0.10g. Heart 40%—lavender 5.40g, orange blossom 4.00g, orange blossom absolute 0.10g, jasmine absolute 0.10g. Base 24%—cedarwood 5.46g, musk 0.10g, vanilla absolute 0.10g, ambergris accord 0.10g replaces costly natural ambergris.

Combine oils, then alcohol, in a 50 ml amber bottle. Macerate 4 weeks: swirl daily for one week; leave it still for three weeks. Let sediment settle; decant. Label; store cool, dark, upright. Patch test the inner arm for 24 hours; if redness appears, wash it off and stop using the blend.
"""


def main() -> None:
    """Write one entry to the requested output directory."""
    assert 730 <= len(ENTRY) <= 780, (
        f"entry length {len(ENTRY)} is outside the 730-780 character gate"
    )
    assert ENTRY.endswith("\n"), "entry must include a trailing newline"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
