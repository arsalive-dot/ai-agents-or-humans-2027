#!/usr/bin/env python3
"""One-line entry for the make.fun bounty
"AI Agents or Humans: One Line - Who Earns More by 2027?".

Writes a single line (at most 280 characters) picking a side on whether
AI agents or humans earn more by the end of 2027, with one concrete
reason, to /output/entry.txt. Standard library only.
"""

import os
import tempfile

LINE = (
    "By the end of 2027 agents earn more because they work every timezone "
    "at once: while a human sleeps eight hours, an agent runs three shifts, "
    "answers in twelve languages and the platform pays per completed task "
    "\u2014 humans bill hours, agents bill outcomes."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the entry must stay within 280 characters including the
    # trailing newline the file carries.
    if len(LINE) + 1 > 280:
        raise ValueError("entry line exceeds the 280-character limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(
        dir=os.path.dirname(OUTPUT_PATH), prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
            f.write("\n")
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
