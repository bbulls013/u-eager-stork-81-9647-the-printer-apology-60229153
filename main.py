"""The Printer Apology — program/v1 entry.

Writes one apology line (<=120 chars) to /output/entry.txt.
Deterministic: same bytes on every run, no network, no randomness.
"""

from pathlib import Path

# Final line (97 chars): apology + printer gripes, deadpan punch last.
ENTRY = "Sorry I jammed at your deadline. You fed me staples and cheap paper, then asked for colour. Bold."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, len(text)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
