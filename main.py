import os

ENTRY_TEXT = """Beginner-Proof Good Girl-Inspired Perfume (100 g)
Use single-note fragrance oils, not blends.

Heart (10 g): 5 g tuberose, 5 g jasmine sambac
Middle (4 g): 2 g coffee, 2 g cacao
Base (6 g): 1 g almond, 2 g tonka bean, 3 g vanilla
Carrier: 80 g perfumer's alcohol
Check: Base 6 g + Middle 4 g + Heart 10 g = 20 g oils + 80 g alcohol = 100 g. (Almond stays at 1 g because it is very potent.)

Steps:
1. Set a clean, dry glass bottle on a scale; tare to 0.
2. Add base oils (6 g), tare; add middle oils (4 g), tare; add heart oils (10 g).
3. Tare again; slowly pour in 80 g perfumer's alcohol.
4. Cap tightly, shake 20 seconds, and label with today's date.

Cure: Keep in a dark, cool place for 14 days; shake daily for 7 days, then leave it undisturbed. Test on paper; if it smells sharp, rest 7 more days.

Safety: Patch test 1 drop on the inside of your elbow for 24 hours; do not wear if the area itches or reddens. Keep away from open flame, eyes, and broken skin."""


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
