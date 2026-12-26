"""Your Alarm Clock Writes Your Excuse Note.

Prints one funny line: the excuse note an alarm clock hands over
on its owner's behalf.
"""

LINE = (
    "Please excuse my human: I rang at 7:00 sharp, Snooze offered nine "
    "more minutes, they signed instantly, and I was too smug to intervene."
)


def main() -> None:
    assert "\n" not in LINE, "LINE must be a single line"
    assert len(LINE) <= 180, f"LINE is {len(LINE)} chars, over 180"
    print(LINE)


if __name__ == "__main__":
    main()
