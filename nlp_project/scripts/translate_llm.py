"""Translate the test split with a general-purpose LLM.

Status: stub. Nothing is implemented yet.

Input:  nlp_project/data/ test file, English side only
Output: nlp_project/outputs/ LLM translations (git-ignored)

To decide before implementing (see nlp_project/README.md):
- which LLM
- the prompt
"""

import sys


def main() -> int:
    print("translate_llm.py is a stub: the LLM and prompt are not decided yet.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
