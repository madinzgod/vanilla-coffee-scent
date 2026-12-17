import os

# Luxury Vanilla Coffee Room Scent Recipe, v2
# Twice the craft of v1: a toasted cocoa-cardamom base, vanilla layered
# in late so it stays creamy, a refresh routine and a balance dial.
text = (
    "Velvet Vanilla Coffee Room Scent\n"
    "Dry-toast 12 g coarse coffee, 12 g brown sugar, 1 tsp cocoa powder "
    "and 2 crushed cardamom pods in a small pan 60 seconds, until "
    "caramel-dark. Add 500 ml water; keep steaming, never boiling, "
    "15 minutes. Off the heat stir in 1 tsp (5 ml) vanilla extract, "
    "1 split vanilla pod, a pinch of salt and 2 strips of orange peel; "
    "steep 5 minutes: late vanilla stays creamy, not cooked away. "
    "Strain into a heatproof bowl. Room scent only, "
    "never for skin; keep from pets and flames. Refresh twice: reheat "
    "gently with 100 ml water and 1/2 tsp vanilla. Too bitter, add "
    "1 tsp sugar; too sweet, add 1 tsp coffee. It smells like vanilla "
    "bean cream over espresso, cocoa and warm spice under a whisper of "
    "citrus: plush and balanced, no note shouting, hotel-lobby calm "
    "for about 3 hours."
)

assert 1 <= len(text) <= 800, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
