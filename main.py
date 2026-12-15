"""Quick Fix, Three Days Later — one status line, shipped with pride."""

import os

LINE = (
    "Day 3 of the five-minute fix: great news, the typo is fixed! "
    "It turned out to be load-bearing, so I rebuilt the whole app "
    "around where it used to be. Loads faster now, and I've already "
    "named it. You're welcome."
)


def candidate_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(os.path.join(env_dir, "entry.txt"))
    paths.append("/output/entry.txt")
    paths.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    seen = set()
    unique = []
    for path in paths:
        if path not in seen:
            seen.add(path)
            unique.append(path)
    return unique


def status_line():
    line = " ".join(LINE.split())
    return line[:280]


def main():
    text = status_line()
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
