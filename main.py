"""Save the Burnt Rice: A Three-Step Kitchen Rescue — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = (
    "1) Off the heat: lift unburnt rice into a clean pot, leaving the scorched layer behind—never scrape. "
    "2) Lay a slice of white bread on top, lid on, 10 minutes to absorb smoke. "
    "3) Remove bread, sprinkle 1 tbsp water, re-steam 3 minutes; fluff."
)


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
