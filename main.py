"""Donut Duel entry: writes one complete 1 kg high-protein donut recipe
to /output/entry.txt (MAKEFUN_OUTPUT_DIR). Pure constant output: fully
deterministic, no network, no randomness, no clock."""

import os
import sys

RECIPE = """1 KG HIGH-PROTEIN DONUTS - makes 24
Dough: 1000 g high-protein flour, 12 g instant yeast, 120 g sugar, 15 g salt, 2 eggs (100 g), 480 ml warm milk, 80 g soft butter.
1. Mix flour, yeast, sugar and salt. Add eggs and milk (35 C). Knead 8 min until smooth.
2. Knead in butter 7 min until it passes the windowpane test. Rest 15 min - strong flour needs this rest to relax the gluten.
3. Proof 60 min at 28 C until doubled. Roll 1.5 cm thick; cut 8 cm rings with a 3 cm hole.
4. Proof 30 min until puffy. Fry at 175 C, 60-75 sec a side, until deep golden.
5. Drain 2 min on a wire rack.
Toppings: (a) Vanilla glaze - 150 g icing sugar, 3 tbsp milk, 1 tsp vanilla. (b) Cinnamon sugar - 100 g sugar, 2 tsp cinnamon; toss while warm.
Tips: 1. Keep oil at 175 C: cooler oil soaks in grease, hotter oil browns a raw middle. 2. Poke test - a dent that springs back slowly means ready; fast means under-proofed. 3. Fry 3-4 at a time so the oil stays hot, and glaze while warm so donuts stay soft."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Gate mirror: the sealed scorer only accepts UTF-8 text of 1-1000 chars,
# not only whitespace. Required content: all seven ingredients, two
# toppings and three tips. Fail loudly instead of writing a bad entry.
REQUIRED_WORDS = (
    "flour", "yeast", "sugar", "eggs", "milk", "butter", "salt",
    "glaze", "cinnamon",
)


def validate(text: str) -> None:
    if not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} chars, gate allows 1-1000")
    lowered = text.lower()
    missing = [w for w in REQUIRED_WORDS if w not in lowered]
    if missing:
        raise SystemExit(f"entry missing required words: {missing}")
    if lowered.count("tips:") < 1 or "1." not in text or "2." not in text:
        raise SystemExit("entry must carry numbered steps and tips")


def main() -> int:
    text = RECIPE.strip() + "\n"
    validate(text)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
