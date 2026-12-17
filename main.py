import os

# Luxury Vanilla Coffee Room Scent Recipe, v4
# The 1:1 coffee-to-sugar ratio is the balance rule; v4 adds placement
# for airflow, fridge storage and reuse, an evening decaf variant and
# steam safety on top of the two-phase v3.
text = (
    "Velvet Vanilla Coffee Room Scent\n"
    "Rule: equal coffee/sugar, vanilla last. Melt 1 tsp butter; "
    "toast 12 g coffee, 12 g brown sugar, 1 tsp cocoa, 2 crushed "
    "cardamom pods 60 seconds, caramel-dark. Add 500 ml "
    "water; steam, never boil, 15 minutes. Off heat: 1 tsp (5 ml) "
    "vanilla extract, 1 split pod, pinch salt, 2 strips orange peel; "
    "steep 5 minutes. Strain into a heatproof bowl where air moves "
    "gently; grounds in a cloth sachet for a drawer. Half for a "
    "small room, double for a hall. Room scent only, never skin; "
    "mind steam, pets, flames. Fridge, reheat next day; refresh "
    "twice: 100 ml water, 1/2 tsp vanilla. "
    "Evening: decaf, extra pod. Too bitter, "
    "+1 tsp sugar; too sweet, +1 tsp coffee. Top orange-cardamom, "
    "heart vanilla bean cream, base espresso-cocoa-brown butter: "
    "plush, balanced, calm 3 hours."
)

assert 1 <= len(text) <= 800, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
