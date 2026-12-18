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
FRAGRANCE_SHARE = 0.20
ALCOHOL = "Perfumer alcohol 96 percent"
MIN_WEIGHT = 0.1
CHAR_GATE = 1000
CHAR_TARGET = (850, 960)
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


def parse_weights(text: str) -> dict[str, float]:
    weights = {}
    for line in text.splitlines():
        line = line.strip()
        if not line or "Total" in line or "batch" in line:
            continue
        match = INGREDIENT.match(line)
        if match:
            weights[match.group("name").strip()] = float(match.group("grams"))
    return weights


def off_scale_step(weights: dict[str, float]) -> list[str]:
    return [f"{name} at {grams:g} g" for name, grams in weights.items() if abs(grams * 10 - round(grams * 10)) > 1e-9]


def main() -> int:
    body = RECIPE.strip()
    payload = body + "\n"
    path = output_dir() / "entry.txt"
    path.write_text(payload, encoding="utf-8")

    weights = parse_weights(body)
    total = round(sum(weights.values()), 3)
    fragrance = round(sum(grams for name, grams in weights.items() if name != ALCOHOL), 3)
    share = fragrance / total if total else 0.0
    missing = [note for note in NOTES if note not in body.lower()]
    smallest = min(weights.values())
    off_grid = off_scale_step(weights)

    checks = [
        ("character gate", 1 <= len(body) <= CHAR_GATE, f"{len(body)} characters, gate 1 to {CHAR_GATE}"),
        ("newline gate", len(payload) <= CHAR_GATE, f"{len(payload)} characters with trailing newline, gate {CHAR_GATE}"),
        (
            "target length",
            CHAR_TARGET[0] <= len(body) <= CHAR_TARGET[1],
            f"{len(body)} characters, target {CHAR_TARGET[0]} to {CHAR_TARGET[1]}",
        ),
        ("ingredient sum", total == TOTAL_GRAMS, f"{total} g weighed against stated total {TOTAL_GRAMS} g"),
        ("minimum weight", smallest >= MIN_WEIGHT, f"smallest line {smallest:g} g, floor {MIN_WEIGHT} g"),
        ("scale step", not off_grid, "every line lands on a 0.1 g step" if not off_grid else "; ".join(off_grid)),
        (
            "fragrance share",
            abs(share - FRAGRANCE_SHARE) < 1e-9,
            f"{fragrance} g of {total} g, {share * 100:.1f} percent, target {FRAGRANCE_SHARE * 100:.0f} percent",
        ),
        (
            "note coverage",
            not missing,
            f"{len(NOTES) - len(missing)}/8 notes" + (f", missing {missing}" if missing else ""),
        ),
    ]

    print(body)
    print()
    for name, grams in weights.items():
        print(f"  {name}: {grams:g} g")
    print()
    for label, ok, detail in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {label}: {detail}")
    print()
    print(f"written to: {path}")
    passed = all(ok for _, ok, _ in checks)
    print("all checks pass" if passed else "checks failed")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
