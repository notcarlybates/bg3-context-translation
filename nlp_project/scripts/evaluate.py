"""Score each system's translations against the official Korean reference.

Status: stub. Nothing is implemented yet.

Input:  nlp_project/data/ test file (reference) and one translation file per system
Output: nlp_project/outputs/ metric scores

Current direction: BLEU and a BERT-based metric. The final set of metrics
is not decided yet (see nlp_project/README.md).
"""

import sys


def main() -> int:
    print("evaluate.py is a stub: the metrics are not final yet.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
