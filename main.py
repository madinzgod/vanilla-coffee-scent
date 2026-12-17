import os

# Luxury Vanilla Coffee Room Scent Recipe
# A balanced, reproducible kitchen simmer scent: vanilla leads softly,
# coffee grounds it, and neither note is allowed to shout.
text = (
    "Velvet Vanilla Coffee Room Scent\n"
    "Dry-toast 2 tbsp (12 g) coarsely ground coffee with 1 tbsp brown sugar "
    "in a small pan 60 seconds, until it smells like warm caramel. Add "
    "500 ml water, 1 tsp vanilla extract, 1 split vanilla pod if you have "
    "one and a pinch of salt: twice the coffee's weight in sweetness keeps "
    "it plush, not bitter. Warm on the lowest heat until steaming, "
    "never boiling, 20 minutes; top up with 100 ml hot water if it drops. "
    "Pour into a heatproof bowl and set it in the room, away from skin, "
    "pets and flames. Room scent only, never for skin. It smells like warm "
    "vanilla cream folded through fresh espresso: sweet, roasted and calm, "
    "with the coffee deepening the vanilla instead of covering it."
)

assert 1 <= len(text) <= 800, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
