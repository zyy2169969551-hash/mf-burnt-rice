"""Save the burnt rice: exactly three steps."""

ENTRY = """1. Kill the heat and do not stir—scoop only the pale top layer into a clean bowl, leaving every scorched grain behind.
2. Drape a damp towel over the bowl for 5 minutes; the steam loosens the texture without turning it mushy.
3. Fold in a teaspoon of butter or a squeeze of lemon, fluff with a fork, and serve—the burnt smell stays in the pot, not the rice."""


def validate(entry: str) -> str:
    lines = [line for line in entry.splitlines() if line.strip()]
    if len(lines) != 3:
        raise SystemExit(f"exactly three steps required, got {len(lines)}")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
