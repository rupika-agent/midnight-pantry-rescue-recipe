"""Midnight Pantry Rescue Recipe Cards — make.fun entry.

Writes one midnight pantry rescue recipe card to /output/entry.txt.
Python 3.13, standard library only, no network. Deterministic output.
"""

import os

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
Spring onion, chopped (optional)

METHOD
1. Melt the butter over medium-high heat. Add garlic and chilli flakes; fry 30 seconds until the garlic just turns gold.
2. Crack the egg in. Scramble 20 seconds, then push it to one side.
3. Tip in the rice, break up the clumps, and fry 3 minutes until the grains jump and separate.
4. Pour the soy sauce around the pan's edge, not on the rice. Toss 1 minute.
5. Kill the heat. Stir in the sesame oil and spring onion.

PRO TIP
Cold rice is the whole trick — fresh rice steams into mush. If yours is warm, spread it on a plate and freeze it 5 minutes while the pan heats.

Eat it standing in the kitchen, straight from the pan. The dishes can wait until morning; you can't.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY, end="")
    print(f"--- wrote {path}: {len(ENTRY)} characters ---")


if __name__ == "__main__":
    main()
