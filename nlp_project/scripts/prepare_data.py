"""Select rows from the raw sheet and split them into train/dev/test.

Status: stub. Nothing is implemented yet.

Input:  data/raw/BG3_EN-KO_Bilingual.xlsx (through common.load_raw)
Output: nlp_project/data/ train, dev and test files (git-ignored)

To decide before implementing (see nlp_project/README.md):
- which rows to use (dialogue only, or UI and tooltip text as well)
- what to do with inline tags and placeholders
- how to split, given that the same English string appears on several rows
"""

import sys


def main() -> int:
    print("prepare_data.py is a stub: row selection and split are not decided yet.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
