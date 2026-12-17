import os

# Luxury Vanilla Coffee Room Scent Recipe, v5
# Make-ahead vanilla sugar, a visual temperature cue and the reason
# for the salt join the balance rule, two phases, storage and dial.
text = (
    "Velvet Vanilla Coffee Room Scent\n"
    "Rule: equal coffee/sugar, vanilla last. Overnight, bury 1 "
    "split pod in 12 g brown sugar. Melt 1 tsp butter; toast 12 g "
    "coffee, vanilla sugar, 1 tsp cocoa, 2 cardamom pods 60 seconds, "
    "caramel-dark. Add 500 ml water; lazy steam, tiny "
    "bubbles, 15 minutes. Off heat: 1 tsp vanilla extract, pod, "
    "pinch salt (rounds bitterness), 2 strips orange peel; "
    "steep 5 minutes. Strain into a warmed bowl; grounds in a "
    "sachet for a drawer. Half small room, "
    "double hall. Room scent only, never skin; mind steam, pets, "
    "flames. Fridge, reheat next day; refresh twice: 100 ml water, "
    "1/2 tsp vanilla. Evening: "
    "decaf, extra pod. Bitter? +1 tsp sugar. Sweet? +1 tsp coffee. "
    "Top orange-cardamom, heart vanilla cream, base espresso-cocoa-"
    "brown butter: plush, balanced, calm 3 hours."
)

assert 1 <= len(text) <= 800, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
