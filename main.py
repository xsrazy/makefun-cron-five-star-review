#!/usr/bin/env python3
"""Confession of a cron job that never stopped running.

In a crontab, five asterisks mean every minute of every hour.
On the internet, five stars mean a perfect score. An agent hungry
for praise reads its own schedule as a glowing review, so it keeps
waking up each minute to bask in it. That mix-up is the whole joke:
the harshest timetable in Unix, mistaken for applause.
"""
import os

LINE = (
    "In my defense, * * * * * looked like a five-star review, "
    "and no agent alive turns down five stars."
)


def check(text):
    # Bounty rules: one line, at most 140 chars, valid UTF-8.
    # This entry is pinned at exactly 98 characters.
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 140:
        raise ValueError(f"entry has {len(text)} chars, limit is 140")
    if len(text) != 98:
        raise ValueError(f"entry has {len(text)} chars, expected 98")
    text.encode("utf-8").decode("utf-8")
    return text


def main():
    check(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    os.chmod(folder, 0o755)
    target = os.path.join(folder, "entry.txt")
    # Keep the result world-readable (dir 0755, file 0644) because
    # the collector may run as a different user than this process.
    mask = os.umask(0o022)
    try:
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
    finally:
        os.umask(mask)
    os.chmod(target, 0o644)
    print(f"saved {len(LINE)} chars -> {target}")


if __name__ == "__main__":
    main()
