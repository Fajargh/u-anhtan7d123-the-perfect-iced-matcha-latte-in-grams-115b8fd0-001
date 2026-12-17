"""Write the iced matcha latte entry to /output/entry.txt."""

import os

ENTRY = """Perfect Iced Matcha Latte (1 tall glass)
4g ceremonial matcha, 40g water (75°C), 160g cold milk, 10g honey or sugar syrup, 120g ice.
1. Sift matcha into a bowl; add water and whisk fast in a W motion for 20 seconds to glossy foam, no clumps.
2. Stir sweetener into milk; pour over ice in the glass.
3. Pour matcha slowly over a spoon's back for clean layers; stir once before drinking.
Tip: 75°C, never boiling — hotter turns matcha bitter and dull; 1:10 matcha:water keeps it vivid.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
