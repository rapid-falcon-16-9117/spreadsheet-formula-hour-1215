#!/usr/bin/env python3
"""Write the spreadsheet-formula entry text to the output directory."""

import os
from pathlib import Path

ENTRY = """1-CELL STOCK RECONCILER (Excel 365)
Paste in G2: expected (A:B) vs counted (D:E); sums duplicate SKUs, spills ONLY mismatches (SKU|Expected|Counted|Diff).

=LET(s,UNIQUE(TOCOL(VSTACK(A2:A5,D2:D5),1)),e,MAP(s,LAMBDA(x,SUMIF(A2:A5,x,B2:B5))),a,MAP(s,LAMBDA(x,SUMIF(D2:D5,x,E2:E5))),FILTER(HSTACK(s,e,a,a-e),a<>e,"All match"))

Example (row 1=headers): Expected A:B / Counted D:E
A-1 10    A-1 10
A-2 5     A-2 4
A-3 7     A-4 2
Spills: A-2|5|4|-1 ; A-3|7|0|-7 ; A-4|0|2|2 (A-1 hidden; none differ -> "All match").

When: Friday stocktake, 400 SKUs: change every 5 to 401. Replaces ~1 hour of VLOOKUP-per-row + eyeballing with seconds; chase only exceptions.

Error checklist:
- #SPILL!: clear G:J around G2.
- Missing SKU: ranges unequal/short; extend all 4 together.
- Qty=0: qty stored as text; convert to numbers (blank=0 too).
- SKU split: '001 text vs 1 number; format SKUs as text both sides.
- Rejected: locale uses ; separators; swap commas outside quotes for ;
"""


def main() -> None:
    # Length self-check: the competition gate is 1-1000 characters.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, must be 1-1000"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
