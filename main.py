import os

# Luxury Vanilla Coffee Room Scent Recipe, v3
# Two phases from one pan: a warm simmer bowl now, a dry sachet of the
# strained grounds for tomorrow; brown butter for creaminess, room
# scaling, and a top/heart/base scent read.
text = (
    "Velvet Vanilla Coffee Room Scent\n"
    "Melt 1 tsp butter; toast 12 g coarse coffee, 12 g brown sugar, "
    "1 tsp cocoa, 2 crushed cardamom pods 60 seconds, caramel-dark. "
    "Add 500 ml water; keep steaming, never "
    "boiling, 15 minutes. Off heat stir in 1 tsp (5 ml) vanilla "
    "extract, 1 split vanilla pod, a pinch of salt, 2 strips orange "
    "peel; steep 5 minutes: late vanilla stays creamy. Strain into a "
    "heatproof bowl; grounds go in a cloth sachet for a drawer "
    "tomorrow. Half for a small room, double for a hall. Room scent "
    "only, never skin; keep from pets "
    "and flames. Refresh twice with 100 ml water and 1/2 tsp vanilla. "
    "Too bitter, +1 tsp sugar; too sweet, +1 tsp coffee. Top: orange "
    "and cardamom. Heart: vanilla bean cream. Base: espresso, cocoa, "
    "brown butter. Plush, balanced, calm for "
    "about 3 hours."
)

assert 1 <= len(text) <= 800, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
