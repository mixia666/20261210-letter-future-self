#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

One short letter, in a single line: a real moment (selling at the
bottom at 3 a.m.), what it cost ($400 and a week's sleep), and the
lesson to hold on to — never decide with your heart racing; write the
plan down, close the app, and let morning you vote. It reads as a
letter to the future self, not an essay or a list of advice.
"""

import os

GREETING = "Dear future me: "
MOMENT = (
    "remember the night you sold at the bottom because the chart screamed "
    "and your thumb obeyed — you lost $400 and a week's sleep, and the coin "
    "doubled by spring. "
)
LESSON = (
    "The lesson isn't 'never sell'; it's 'never decide at 3 a.m. with your "
    "heart racing.' Next time, write the plan down, close the app, and let "
    "morning you vote. "
)
SIGNOFF = "— Past you, still learning."

LETTER = GREETING + MOMENT + LESSON + SIGNOFF

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = LETTER.strip()
    assert 1 <= len(line) <= 500, f"letter must be 1-500 chars, got {len(line)}"
    assert line and not line.isspace(), "letter must not be blank"
    assert "\n" not in line and "\r" not in line, "letter must be one line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
