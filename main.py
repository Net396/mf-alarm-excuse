"""Entry: the alarm clock's own excuse, at most 200 characters.

Voice: the clock itself, deadpan, listing the evidence —
snoozes and being thrown — before delivering the verdict.
"""
import os

TEXT = (
    "I rang at seven, you snoozed me nine times and threw me "
    "at the wall — even an alarm clock takes the hint eventually."
)


def main():
    # One line, English, under the 200-character cap.
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
