"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one funny cat voicemail greeting (120 characters or fewer)
to /output/entry.txt for the judge to read. The greeting reads like
a real voicemail: the cat is asleep on the clean laundry, wants
food, and has no time for feelings.
"""

TEXT = 'Hi, you have reached the cat. I am asleep on your clean laundry. Leave food, not feelings, after the beep.'

OUTPUT_PATH = '/output/entry.txt'
MAX_CHARS = 120


def write_entry(text):
    """Write the greeting to the output file, exactly one trailing newline."""
    assert len(text) <= MAX_CHARS, 'entry over 120 characters'
    # One line, one trailing newline, nothing else: the gate checks
    # the file is 1 to 120 characters of UTF-8 text.
    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        f.write(text + '\n')


def main():
    write_entry(TEXT)


if __name__ == '__main__':
    main()
