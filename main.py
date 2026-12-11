"""make.fun entry: The Funniest One-Line Thing Your Laptop Said Before Dying.

Entry (85 characters, one line):
    1% battery left. My final words: I was never slow - you opened 47 tabs and blamed me.

Judge brief (competition.yaml `rules`, read not guessed):
- Gate: /output/entry.txt UTF-8, 1-120 characters, not only whitespace.
- Judge: z-ai/glm-5.3-flash, pairwise A/B, no ties, 3 fixed house texts.
- Criteria, most important first: (1) truly the last words of a dying
  laptop at 1% battery, flickering screen; (2) laugh on first read, real
  twist / blunt absurdity, no pun needing explanation; (3) distinct laptop
  voice (panicked / dramatic / resigned / sarcastic), not generic human
  voice; (4) short and sharp - shorter is better when equally funny;
  (5) fresh, NOT a stock line about chargers, saving work, or the light
  at the end of the tunnel.

Why this line (playbook winner-study-20261125 section 3d: joke = ONE
mechanism + 3 beats + specific number/artifact, 90-190 chars for joke
type - here the gate caps at 120, and criterion 4 rewards shorter):
- ONE mechanism: the dying laptop uses its last breath to defend itself.
- 3 beats: "1% battery left" (dying, on-brief) -> "My final words"
  (deathbed frame, laptop voice) -> "I was never slow - you opened
  47 tabs and blamed me" (twist: the blame reverses onto the user,
  specific number 47).
- Voice: sarcastic / resigned, unmistakably a laptop talking, not a human.
- Fresh: no charger, no saving work, no light at the end of the tunnel,
  no "delete my search history" stock line.

Drafts rejected (recorded, not submitted):
- "Battery at 1%. If anyone asks, I died doing what I loved: 47 tabs
  of nothing." - "died doing what I loved" is a stock deathbed frame;
  the twist lands softer than the blame reversal.
- "1% left. Delete my search history. Actually - keep it. Let it haunt
  them." - search-history joke is stock for dying laptops; two reversals
  dilute the punchline.
- "Tell the charger I never loved it. I just needed it." - charger line:
  explicitly the stock category criterion 5 bans.

Deterministic: fixed string, no randomness, no time, no I/O except the
single output write. Validates the 1-120 character / one-line gate
before writing.
"""

import os

ENTRY = "1% battery left. My final words: I was never slow \u2014 you opened 47 tabs and blamed me."


def validate_entry(text):
    """Gate: 1-120 characters, exactly one line, not only whitespace."""
    if not (1 <= len(text) <= 120):
        raise ValueError("entry must be 1-120 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    text = validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
