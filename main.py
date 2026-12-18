"""Cat's Out-of-Office entry, revised after team review.

Gemini sharpened the draft: the sunbeam trope was common, so the cat
now answers urgent mail with keyboard gibberish, which only a cat
sitting on the keys could send.
"""

import os

LINE = (
    "Out of office: my human is on holiday, I have taken the keyboard, "
    "and urgent emails will be answered 'mnhbvgfccvbnm'."
)


def main() -> None:
    # Guard edit in the submit session: the gibberish must stay quoted
    # and the line must remain a single line inside the cap.
    assert LINE == LINE.strip() and "'mnhbvgfccvbnm'" in LINE
    assert "\n" not in LINE and len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
