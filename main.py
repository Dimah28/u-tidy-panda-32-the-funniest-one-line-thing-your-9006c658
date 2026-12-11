"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Entry (85 characters, one line): a laptop at 1% battery uses its last
breath to defend itself -- sarcastic, resigned, clearly the laptop's voice.

Rejected drafts:
- "died doing what I loved: 47 tabs of nothing" (stock deathbed frame)
- "Delete my search history... keep it, haunt them" (stock search-history
  joke, two reversals)
- "Tell the charger I never loved it" (stock category the judge brief bans)

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic, standard library only.
Verified: entry.txt sha256 a964cf408f228ac1d3570e7bcc0c585127201fadbe11ac898247640476b42eb5 (85 chars).
"""

import os
import sys

ENTRY = "1% battery left. My final words: I was never slow \u2014 you opened 47 tabs and blamed me."


def validate_entry(text):
    """Gate: UTF-8, 1-120 characters, exactly one line, not whitespace-only."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if text.strip() == "":
        raise ValueError("entry must not be whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
