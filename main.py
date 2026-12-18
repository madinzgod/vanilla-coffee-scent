import os

# Luxury Vanilla Coffee Room Scent Recipe, v7
# v6 kept (equal coffee/sugar, vanilla last, bloom, two phases,
# balance dial), doubled: scale ratio, 3 intensity tiers, scent
# timeline, express guest version, troubleshooting dial.
text = (
    "Velvet Vanilla Coffee Room Scent\n"
    "Ratio/500 ml: 12 g coffee = 12 g brown sugar, 1 tsp cocoa, "
    "2 cardamom, cinnamon quill, 1 tsp butter. Bury split vanilla "
    "pod in sugar overnight. Toast all but pod 60 sec, caramel-"
    "dark; splash 50 ml hot water, bloom 30 sec, add 450 ml, lazy "
    "steam 15 min. Off heat: 1 tsp vanilla, pod, pinch salt, 2 "
    "orange-peel strips; steep 5. Strain into bowl, pod atop; "
    "grounds=sachet. Intensity: half small room, base living "
    "room, double hall. Timeline: orange-cardamom first, vanilla-"
    "cream heart 20 min, espresso-cocoa base 3 hrs; refresh "
    "twice +100 ml water, 1/2 tsp vanilla. Guests soon? Skip "
    "overnight, double vanilla. Sweet +1 tsp coffee, bitter +1 "
    "tsp sugar, weak re-toast grounds 30 sec. Fridge 2 days; "
    "evening decaf. Room scent only, never skin; mind steam, "
    "pets, flames."
)

assert 1 <= len(text) <= 800, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
