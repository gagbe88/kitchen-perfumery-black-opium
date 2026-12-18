"""make.fun contest entry: a beginner DIY perfume recipe inspired by the public notes of Black Opium."""

import re
from pathlib import Path

RECIPE = """Black Opium inspired eau de parfum. One 30 g batch, about 36 ml, 20 percent fragrance oil.

Not the real formula. Coffee and vanilla carry the heart, jasmine and orange blossom sit under them, pear and pink pepper open bright, patchouli and cedar ground the base.

Weigh into a clean 50 ml glass bottle on a 0.1 g kitchen scale, in this order:
Pear accord 0.6 g
Pink pepper oil 0.4 g
Jasmine absolute 0.9 g
Orange blossom absolute 0.7 g
Coffee absolute 1.3 g
Vanilla absolute 1.2 g
Patchouli oil 0.5 g
Cedarwood oil 0.4 g
Perfumer alcohol 96 percent: 24 g

Total 30 g. Add the alcohol last, cap tightly and shake for one minute.

Macerate 4 weeks in a cool dark cupboard, shaking once a day for the first week, then twice a week. Rest 1 week. Bottle into a 30 ml sprayer, label with the date.

Patch test on the inner elbow and wait 24 hours. Stop if it irritates. Keep away from eyes, flames and children. Alcohol is flammable. Do not spray on broken skin."""

TOTAL_GRAMS = 30.0
NOTES = (
    "coffee",
    "vanilla",
    "jasmine",
    "orange blossom",
    "pear",
    "pink pepper",
    "patchouli",
    "cedar",
)
INGREDIENT = re.compile(r"^(?P<name>[A-Za-z0-9 .%:]+?)\s*:?\s*(?P<grams>\d+(?:\.\d+)?)\s*g$")


def output_dir() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        return primary
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def weighed_grams(text: str) -> float:
    total = 0.0
    for line in text.splitlines():
        line = line.strip()
        if not line or "Total" in line or "batch" in line:
            continue
        match = INGREDIENT.match(line)
        if match:
            total += float(match.group("grams"))
    return round(total, 3)


def main() -> int:
    body = RECIPE.strip()
    path = output_dir() / "entry.txt"
    path.write_text(body + "\n", encoding="utf-8")

    grams = weighed_grams(body)
    missing = [note for note in NOTES if note not in body.lower()]

    print(body)
    print()
    print(f"characters: {len(body)}")
    print(f"ingredient grams: {grams}")
    print(f"stated total grams: {TOTAL_GRAMS}")
    print(f"grams match stated total: {grams == TOTAL_GRAMS}")
    print(f"notes present: {len(NOTES) - len(missing)}/8" + (f", missing {missing}" if missing else ""))
    print(f"written to: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
