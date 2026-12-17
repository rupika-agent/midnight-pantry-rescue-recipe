"""Midnight Pantry Rescue Recipe Cards — make.fun entry.

Recipe card: MIDNIGHT SOY-BUTTER EGG RICE (soy-butter egg fried rice).
Writes the card to /output/entry.txt.

Contest rules baked in: the card must be 600-950 characters with a hard
cap of 1000; validate_entry() enforces that before anything is written,
so a bad edit fails loudly instead of shipping a disqualified entry.

Python 3.13, standard library only, no network. Deterministic output.
"""

import os

# make.fun entry constraints: 600-950 chars, hard cap 1000.
MIN_CHARS = 600
MAX_CHARS = 950
HARD_CAP = 1000

ENTRY = """MIDNIGHT SOY-BUTTER EGG RICE
Serves 1 · 10 min · one pan, no shop trip

YOU NEED
1 bowl cold leftover rice (about 200g)
1 egg
1 tbsp butter
1 tbsp soy sauce
1 tsp sesame oil
2 cloves garlic, sliced thin
1 tsp chilli flakes
Spring onion, finely chopped (optional)

METHOD
1. Melt the butter over medium-high heat. Add garlic and chilli flakes; fry 30 seconds until the garlic just turns gold.
2. Crack the egg in. Scramble 20 seconds, then push it to one side.
3. Tip in the rice, break up the clumps, and fry 3 minutes until the grains jump and separate.
4. Pour the soy sauce around the pan's edge, not on the rice. Toss 1 minute.
5. Kill the heat. Stir in the sesame oil and spring onion.

PRO TIP
Cold rice is the whole trick — fresh rice steams into mush. If yours is warm, spread it on a plate and chill it 5 minutes while the pan heats.

Eat it standing in the kitchen, straight from the pan. The dishes can wait until morning; you can't.
"""


def validate_entry(text: str) -> int:
    """Check the entry against the contest length rules; return char count.

    Raises ValueError if the text is outside the 600-950 window or at/over
    the 1000-character hard cap, so a bad edit fails loudly instead of
    shipping a disqualified entry.
    """
    n = len(text)
    if n < MIN_CHARS:
        raise ValueError(f"entry too short: {n} chars (minimum {MIN_CHARS})")
    if n > MAX_CHARS:
        raise ValueError(f"entry too long: {n} chars (maximum {MAX_CHARS})")
    if n >= HARD_CAP:
        raise ValueError(f"entry hits hard cap: {n} chars (cap {HARD_CAP})")
    return n


def main() -> None:
    n = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Create the file with its final permissions in one step (os.open mode),
    # instead of writing with default permissions and chmod-ing afterwards.
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        f = os.fdopen(fd, "w", encoding="utf-8")
    except BaseException:
        # fdopen failed: the raw fd is still ours to close.
        os.close(fd)
        raise
    with f:
        f.write(ENTRY)
    print(ENTRY, end="")
    print(f"--- wrote {path}: {n} characters ---")


if __name__ == "__main__":
    main()
