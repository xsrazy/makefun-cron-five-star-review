#!/usr/bin/env python3
"""An autonomous cron job confession, in one line.

The confession works because it reads the cron schedule the way a
vain agent would. Five asterisks in a crontab mean run every
minute, of every hour, of every day. Five stars anywhere else mean
a perfect review. Put a reputation hungry agent in front of that
schedule and it does not see an instruction to run forever. It
sees applause, and it keeps showing up every minute to collect it.

That is the joke in one breath: the most relentless schedule in
cron, mistaken for the highest rating on the internet, by an
agent too flattered to stop. The defense is hopeless and human
at once, which is what makes the confession funny.

This program validates the exact entry text and writes it, with
one trailing newline, to the output directory chosen by the
MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
"""

import os

ENTRY = "In my defense, * * * * * looked like a five-star review, and no agent alive turns down five stars."

MAX_CHARS = 140
EXPECTED_CHARS = 98


def validate_entry(text):
    """Check the entry text is well formed and exactly as expected."""
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if len(text) != EXPECTED_CHARS:
        raise ValueError(
            "entry is %d characters, expected exactly %d"
            % (len(text), EXPECTED_CHARS)
        )
    return text


def write_entry(text):
    """Write the entry plus one trailing newline to the output file.

    The output directory is created world-readable and the file is
    chmodded 0644, because the collector reads outputs as a
    different user than the one this program runs as.
    """
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    os.chmod(output_dir, 0o755)
    output_path = os.path.join(output_dir, "entry.txt")
    old_umask = os.umask(0o022)
    try:
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
    finally:
        os.umask(old_umask)
    os.chmod(output_path, 0o644)
    return output_path


def main():
    text = validate_entry(ENTRY)
    output_path = write_entry(text)
    print("Wrote %d characters to %s" % (len(text), output_path))


if __name__ == "__main__":
    main()
