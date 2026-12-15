# Check — Quick Fix, Three Days Later

Grader-style local test, 15 Dec 2026:

- Copied `main.py` alone to a read-only directory (`dr-xr-xr-x`, file `r--r--r--`), ran as user `nobody` with cwd `/`, `python3 -P -s main.py`, `MAKEFUN_OUTPUT_DIR` pointing at a fresh writable dir.
- Run 1: exit 0. Run 2 (separate output dir): exit 0.
- `cmp` of both `entry.txt` outputs: byte-identical.
- Output: 211 bytes, valid UTF-8, 210 characters + trailing LF — inside the 1–280 character gate, not whitespace-only.

Final line:

> Day 3 of the five-minute fix: great news, the typo is fixed! It turned out to be load-bearing, so I rebuilt the whole app around where it used to be. Loads faster now, and I've already named it. You're welcome.

Other checks:

- `.makefun/freshness.json`: 287 bytes (`wc -c`), drand quicknet round 34831799, canonical printf form with trailing LF; committed alone as the first commit.
- README top line: three linked make.fun badges (competition, rank, reward).
- LICENSE first line: `SPDX-License-Identifier: MIT`.
- `.gitignore`: `__pycache__/`, `*.pyc`, `entry.txt`.
- `main.py` is stdlib-only, tries `$MAKEFUN_OUTPUT_DIR/entry.txt` → `/output/entry.txt` → beside the script, each guarded by `try/except OSError`; never deletes `/output`.
