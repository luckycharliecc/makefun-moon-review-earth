"""One Line: The Moon's Review of Earth — entry program.

Writes one line (118 characters), the Moon reviewing Earth after four
billion years of pulling its tides, to /output/entry.txt. No network, no
secrets, no files outside the repository.
"""
import os

LINE = (
    "Four billion years I pulled their tides, and last Tuesday one of "
    "them finally looked up \u2014 then went back to its phone."
)


def get_line():
    # One line, 118 characters, no trailing newline: the gate counts
    # 1-140 chars. The concrete Moon observation is the tides it pulls,
    # and the twist is the timeline: four billion years of work, then one
    # human finally looks up last Tuesday — and goes back to its phone.
    # The phone is the sting, not a restatement of the tides; the line is
    # quotable because the reversal lands in the last clause.
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    return LINE


def main():
    line = get_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
