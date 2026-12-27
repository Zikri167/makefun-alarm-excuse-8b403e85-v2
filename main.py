"""Your Alarm Clock Writes Your Excuse Note.

The joke: instead of claiming it malfunctioned, the alarm confesses
like a member of a heist crew. Its job in the crew was holding the
flashlight while its owner cracked the safe labeled "just five more
minutes" — and it happily did that job seven times. The alarm is not
a broken gadget pleading innocence; it is a bad influence that
enabled every snooze and now proudly signs the excuse note. The
flat little count — "Seven times." — reads like a rap sheet, which
is what makes the confession funny instead of merely cute.
"""

ENTRY = (
    'I held the flashlight while he cracked the safe marked '
    '"just five more minutes." Seven times. I am an alarm clock '
    "and a terrible influence. He's late because of me."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
