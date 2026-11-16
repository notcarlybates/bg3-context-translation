"""Fine-tune an existing MT model on the BG3 EN-KO training split.

Status: stub. Nothing is implemented yet.

Input:  nlp_project/data/ train and dev files
Output: nlp_project/outputs/ checkpoint and test-set translations (git-ignored)

To decide before implementing (see nlp_project/README.md):
- which pretrained MT model to start from
- where training runs and how long it may take
"""

import sys


def main() -> int:
    print("finetune_mt.py is a stub: the MT model is not decided yet.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
