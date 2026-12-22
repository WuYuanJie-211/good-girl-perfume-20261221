import os

FINAL_TEXT = """Good Girl Inspired: Velvet Floral & Coffee (100 g)
Bright white blooms lead, warmed by coffee and cacao over a sweet base. Use single-note fragrance oils labeled for skin use, not blends.

Heart (10 g): 6 g tuberose, 4 g jasmine sambac
Middle (4 g): 2 g coffee, 2 g cacao
Base (6 g): 1 g almond, 2 g tonka bean, 3 g vanilla
Carrier: 80 g perfumer's alcohol
Check: Base 6 g + Middle 4 g + Heart 10 g = 20 g oils + 80 g alcohol = 100 g (20% oil). Keep almond at 1 g; it is potent.

1. Put a 150 mL glass bottle on a scale and tare to 0 g.
2. Add 6 g base, tare; 4 g middle, tare; 10 g heart, tare.
3. Slowly add 80 g alcohol. Cap tightly, shake for 30 seconds, and label the date.
4. Cure 14 days in a cool, dark spot: shake daily for 7 days, then leave undisturbed. Put a drop on paper and smell it; if it seems sharp, rest 7 more days.

Safety: Patch test 1 drop inside your elbow for 24 hours; do not wear if it itches or reddens. Keep away from open flame, eyes, broken skin, and children."""


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(FINAL_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
