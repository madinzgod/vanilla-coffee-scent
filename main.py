import os

# Luxury Vanilla Coffee Room Scent Recipe, v6
# Bloom the coffee first like a pour-over, add a cinnamon quill for
# warmth, and finish with a vanilla-bean garnish: every v5 system
# (balance rule, make-ahead sugar, two phases, dial) kept and deepened.
text = (
    "Velvet Vanilla Coffee Room Scent\n"
    "Rule: equal coffee/sugar, vanilla last. Overnight bury 1 split "
    "pod in 12 g brown sugar. Melt 1 tsp butter; toast 12 g coffee, "
    "vanilla sugar, 1 tsp cocoa, 2 cardamom, 1 cinnamon quill 60 "
    "seconds, caramel-dark. Splash 50 ml hot water, bloom 30 "
    "seconds, then 450 ml more; lazy steam, 15 minutes. Off heat: "
    "1 tsp vanilla extract, pod, pinch salt, 2 strips orange peel; "
    "steep 5 minutes. Strain into a warmed bowl, pod on top; "
    "grounds in a drawer sachet. Half small room, double hall. "
    "Room scent only, never skin; mind steam, pets, flames. "
    "Fridge, reheat next day; refresh twice: 100 ml water, 1/2 tsp "
    "vanilla. Evening decaf. Bitter +1 tsp sugar, sweet "
    "+1 tsp coffee. Top "
    "orange-cardamom, heart vanilla cream, base espresso-cocoa-"
    "cinnamon butter: plush, balanced, 3 hours."
)

assert 1 <= len(text) <= 800, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
