"""Meeting-nap excuse: blurted on waking, breakout-room misdirection, email punchline."""

import os

TEXT = "I wasn't asleep; I was in a breakout room with the agenda, and we both agreed this could've been an email."
# gate: <=160 chars, clean, sounds blurted the second he wakes


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
