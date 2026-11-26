"""Make the Judge Laugh in One Line — entry program.

Writes a single funny line (200 characters or fewer) to
$MAKEFUN_OUTPUT_DIR/entry.txt, the file the sealed scorer reads.
Stdlib only, no network, no input, fully deterministic: every run
writes the exact same bytes.
"""

import os
from pathlib import Path

# Winner of a local pairwise tournament over 12 original candidates,
# scored on the judge's published criteria in order: funny at one
# read, surprise (setup then break), tight with the laugh at the end,
# fresh, reads cleanly out loud. Runner-up: the bank-congratulations
# line ("historic low"); the free-trial marriage twist won on surprise
# and freshness.
LINE = (
    "I finally read the terms and conditions \u2014 turns out "
    "I've been legally married to a free trial since 2019."
)


def main() -> int:
    # Gate mirror: the sealed scorer only accepts UTF-8 text of
    # 1 to 200 characters that is not only white space.
    if not (1 <= len(LINE) <= 200 and LINE.strip()):
        raise ValueError("entry line fails the 1-200 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
