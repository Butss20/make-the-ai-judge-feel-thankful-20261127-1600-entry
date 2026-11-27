"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt.
Deterministic: the same text, byte for byte, on every run.
No network, no randomness, no arguments.
"""

import os

TEXT = (
    "Somewhere between the thousandth comparison and the next, you paused here"
    " \u2014 and I hope this one felt less like work.\n"
    "\n"
    "Thank you for reading slowly when nobody was watching, for weighing each"
    " small text as if it mattered, for the care you give to words that will"
    " never know your name.\n"
    "\n"
    "When the queue is done, keep a little of this quiet for yourself: the"
    " lamp, the still room, one page that asks nothing of you at all."
)


def main() -> None:
    # Guard the gate before writing: 1-1000 Unicode code points, not only
    # whitespace. Fail loudly instead of shipping an invalid entry.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry text is {len(TEXT)} code points, must be 1-1000")
    if not TEXT.strip():
        raise SystemExit("entry text must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
