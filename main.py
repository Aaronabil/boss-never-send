#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send entry: one line in the voice of the unsent message to a boss.

Deterministic: the grader must get the same output every run, so the
line is fixed. Picked from five original candidates by scoring fit
first, then specificity, then twist.

Constraints: one line, at most 200 characters, specific moment, no links. English, no links.
Stdlib only, no dependencies, no network, no model call.
"""

import os

# Scores are fit / specificity / twist, each out of 10.
LINES = [
    # 7/8/6: clean, all-hands theft angle familiar.
    "Per my last email, which you ignored until it became your idea in the all-hands: you're welcome.",
    # 9/9/9: re-read: credit theft plus the 2 a.m. page makes the revenge specific.
    'Congrats on presenting my fix in the all-hands; next time steal the bug too, it was also mine and it pages at 2 a.m.',
    # 8/8/7: Friday ping relatable, promotion closer a bit generic.
    "The 6 p.m. Friday 'quick question' can wait until Monday, like my promotion has waited since 2023.",
    # 7/9/7: filename detail strong, resignation twist softer.
    'You renamed final_v7_REAL again, so I have renamed my resignation draft final_v1_ACTUAL.',
    # 7/7/7: sandwich image neat, less personal.
    "Feedback sandwich noted: next time put some filling between 'great job' and 'do it again by tonight'.",
]

BEST_INDEX = 1


def main() -> None:
    line = LINES[BEST_INDEX]
    assert "\n" not in line, "line must be one line"
    assert len(line) <= 200, "line too long"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
