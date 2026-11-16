"""Print a profile of the raw EN-KO sheet.

The numbers in the data section of nlp_project/README.md come from this script.

Usage:
    python nlp_project/scripts/inspect_data.py [path/to/raw.xlsx or .csv]
"""

from __future__ import annotations

import re
import sys

from common import DEFAULT_RAW, STATUS_NO_KOREAN, STATUS_TRANSLATED, load_raw


def pct(n: int, total: int) -> str:
    return f"{n:>8,}  ({n / total * 100:4.1f}%)"


def main() -> int:
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_RAW
    df = load_raw(path)
    total = len(df)

    print(f"file: {path}")
    print(f"rows: {total:,}")
    print(f"handles unique: {df['handle'].is_unique} | sorted by handle: {df['handle'].is_monotonic_increasing}")

    print("\n[status]")
    for status, n in df["status"].value_counts().items():
        print(f"  {status:<8} {pct(n, total)}")

    no_ko = df.loc[df["status"] == STATUS_NO_KOREAN, "en"]
    print(f"\n[{STATUS_NO_KOREAN}] {len(no_ko):,} rows")
    piped = no_ko.str.match(r"^\s*\|.*\|\s*$", flags=re.S).sum()
    print(f"  wrapped in |...| (dev strings): {piped:,}")

    tr = df[df["status"] == STATUS_TRANSLATED]
    n = len(tr)
    en = tr["en"]
    print(f"\n[{STATUS_TRANSLATED}] {n:,} rows")

    print("\n  duplicates")
    print(f"    distinct English strings:           {en.nunique():>8,}")
    print(f"    distinct (English, Korean) pairs:   {len(tr.drop_duplicates(['en', 'ko'])):>8,}")
    print(f"    rows whose English appears again:   {en.duplicated(keep=False).sum():>8,}")
    ko_per_en = tr.groupby("en")["ko"].nunique()
    print(f"    English strings with >1 Korean:     {(ko_per_en > 1).sum():>8,}  (max {ko_per_en.max()})")

    words = en.str.split().str.len()
    q = words.quantile([0.25, 0.5, 0.75, 0.95, 0.99])
    print("\n  English length (words)")
    print(f"    p25 {q[0.25]:.0f} | median {q[0.5]:.0f} | p75 {q[0.75]:.0f} | p95 {q[0.95]:.0f} | p99 {q[0.99]:.0f} | max {words.max():,}")
    print(f"    total words: {int(words.sum()):,}")

    has_tag = en.str.contains(r"<[A-Za-z/][^>]*>")
    has_slot = en.str.contains(r"\[\d+\]")
    narration = en.str.match(r"^\s*\*.*\*\s*$", flags=re.S)
    print("\n  markup")
    print(f"    inline tag (<i>, <b>, <br>, <LSTag>): {pct(has_tag.sum(), n)}")
    print(f"      of which <LSTag>:                   {pct(en.str.contains('<LSTag', regex=False).sum(), n)}")
    print(f"    [1]-style placeholder:                {pct(has_slot.sum(), n)}")
    print(f"    whole line is *narration*:            {pct(narration.sum(), n)}")

    # Rough, mutually exclusive buckets. Heuristic only: there is no text-type column.
    tagged = has_tag | has_slot
    narr = narration & ~tagged
    short = (words <= 3) & ~tagged & ~narr
    rest = ~tagged & ~narr & ~short
    print("\n  rough buckets (heuristic)")
    print(f"    tag or placeholder:                   {pct(tagged.sum(), n)}")
    print(f"    narration:                            {pct(narr.sum(), n)}")
    print(f"    short, 3 words or fewer:              {pct(short.sum(), n)}")
    print(f"    remaining sentence-like lines:        {pct(rest.sum(), n)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
