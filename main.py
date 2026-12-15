"""make.fun entry: One Spreadsheet Formula That Saves an Hour.

Writes one reusable Google Sheets formula guide (formula, tiny example
table, when-to-use line, error checklist) to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output). Standard library only,
deterministic: the same bytes on every run.
"""

import os

TEXT = """Google Sheets: every row's group total, the whole column filled by ONE formula. Paste in C2:
=ARRAYFORMULA(IF(A2:A="","",SUMIF(A2:A,A2:A,B2:B)))
Example (A=Rep, B=Sale, C=the formula):
Ana | 120 | 150
Ben | 80 | 80
Ana | 30 | 150
Each row shows that rep's grand total; add rows and C keeps up by itself.
When to use: any long log (sales, hours, expenses) you keep re-totaling by person, category or SKU by hand. One paste replaces sorting, a unique list, one SUMIF per name and the lookup back.
Checklist:
- A total looks wrong: an amount is text ("120"), or a totals row sits inside the ranges. Retype it as a number; start both ranges at row 2, same length.
- Blank rows show 0: the IF guard was deleted. Keep IF(A2:A="","",...) so empty rows stay empty.
- #REF! or #ERROR! after pasting: your locale uses ; as the separator. Swap the commas inside IF for semicolons.
- Excel 365 instead? Drop ARRAYFORMULA; the same formula spills by itself."""


def validate(text: str) -> None:
    """Gate self-check: 1..1000 chars of non-blank UTF-8 text."""
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars"
    assert text.strip(), "entry is blank"


def main() -> None:
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
