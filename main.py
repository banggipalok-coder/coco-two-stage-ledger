#!/usr/bin/env python3
"""28 Drops, 2 Stages, 14 Days to Mature

An original inspired-by home perfume recipe built from the public notes
of Coco Mademoiselle. Stores the recipe as structured data, validates it,
prints it, and writes entry.txt with identical content.
Stdlib only, no network.
"""

import os
from pathlib import Path

TITLE = "28 Drops, 2 Stages, 14 Days to Mature"
DECLARED_TOTAL_DROPS = 28  # checked against the ingredient list: base 12 + heart 9 + top 7
BATCH_ML = 30

# Public notes from the brief: (note name, stage, drops, beginner form)
INGREDIENTS = [
    # Base
    ("Patchouli", "base", 3, "patchouli essential oil"),
    ("Vetiver", "base", 2, "vetiver essential oil"),
    ("Vanilla", "base", 4, "vanilla oleoresin / vanilla absolute, diluted"),
    ("White musk", "base", 3, "white musk fragrance oil (skin-safe, cosmetic grade)"),
    # Heart
    ("May rose", "heart", 4, "rose absolute or rose fragrance oil (cosmetic grade)"),
    ("Jasmine", "heart", 3, "jasmine absolute or jasmine fragrance oil (cosmetic grade)"),
    ("Lychee", "heart", 2, "lychee fragrance oil (cosmetic grade)"),
    # Top
    ("Sicilian orange", "top", 4, "sweet orange essential oil (labelled Sicilian if available)"),
    ("Bergamot", "top", 3, "bergamot FCF essential oil"),
]

REQUIRED_NOTES = {
    "Sicilian orange", "Bergamot",
    "May rose", "Jasmine", "Lychee",
    "Patchouli", "Vetiver", "Vanilla", "White musk",
}

TOOLS = [
    "30 ml dark glass spray bottle with fine-mist sprayer",
    "Small glass mixing beaker or shot glass",
    "Pipettes or the droppers from the oil bottles (one per oil if possible)",
    "Perfumer's alcohol (or high-proof unflavoured ethanol), about 28 ml",
    "Kitchen scale or measuring syringe (optional, for the alcohol)",
    "Label and pen, small funnel",
]

STEPS = [
    "Clean the bottle and beaker with hot soapy water, rinse, and let them dry fully. Label the bottle with the recipe name and today's date before you start.",
    "STAGE 1 - Base first (Day 0, 12 drops): Add to the beaker in this order: Patchouli 3 drops, Vetiver 2 drops, Vanilla 4 drops, White musk 3 drops. Swirl gently for 10 seconds.",
    "STAGE 1 continued - Heart next (9 drops): Add May rose 4 drops, Jasmine 3 drops, Lychee 2 drops to the same beaker. Swirl again for 10 seconds. Do NOT add the citrus yet.",
    "Pour in about 20 ml of the perfumer's alcohol. Stir slowly with a clean pipette for 20 seconds until the oils look evenly dispersed.",
    "Cover the beaker (or transfer to the spray bottle without the sprayer head) and rest it in a dark cupboard for 48 hours. This rest is the heart of the method: the heavy base and floral heart marry first, so they smell rounded instead of competing.",
    "STAGE 2 - Citrus last (Day 2, 7 drops): Add Sicilian orange 4 drops, then Bergamot 3 drops (bergamot FCF). Swirl gently for 10 seconds. Drop ledger check: 12 + 9 + 7 = 28 drops.",
    "Top up with perfumer's alcohol to the 30 ml mark. Fit the sprayer, then shake the closed bottle gently for 10 seconds.",
    "MATURATION Days 3-5: Keep the bottle in a dark, cool cupboard. Shake gently once a day on Days 3, 4 and 5, then leave it alone.",
    "MATURATION Checkpoint Day 7: Spray once on a paper strip and wait 2 minutes. You should smell citrus sparkle on top of a soft rose-jasmine and vanilla body. If it smells harsh or alcoholic, that is normal at this stage - do not add anything.",
    "MATURATION Checkpoint Day 14: Spray on a fresh strip. The opening should be bright, the heart floral, the dry-down clean and musky. If patchouli still shouts over everything, rest 3 more days and test again. After Day 14 the perfume is ready to wear.",
    "To wear: 1-2 sprays on pulse points (inner wrist, side of neck). Let it dry naturally; do not rub your wrists together.",
]

SAFETY = [
    "Patch test first: spray a little on the inner elbow, wait 24 hours, and stop using it if you get redness or itching.",
    "Use bergamot FCF (furanocoumarin-free) only. Regular bergamot can make skin sensitive to sunlight; FCF avoids that phototoxic risk.",
    "Keep the finished perfume in its dark bottle, away from heat and direct sun. Store out of reach of children and pets.",
    "Do not spray on broken skin, near eyes, or on clothes that stain easily (vanilla and patchouli can mark light fabric).",
    "This is an original inspired-by blend from public notes, not the commercial formula. Use only cosmetic-grade, skin-safe oils at these small amounts.",
]


def total_drops() -> int:
    return sum(drops for _, _, drops, _ in INGREDIENTS)


def validate() -> list[str]:
    errors = []
    names = {name for name, _, _, _ in INGREDIENTS}
    missing = REQUIRED_NOTES - names
    if missing:
        errors.append(f"Missing public notes: {sorted(missing)}")
    if len(INGREDIENTS) != 9:
        errors.append(f"Expected 9 notes, found {len(INGREDIENTS)}")
    for name, _, drops, _ in INGREDIENTS:
        if not isinstance(drops, int) or drops <= 0:
            errors.append(f"Non-positive drops for {name}: {drops}")
    actual = total_drops()
    if actual != DECLARED_TOTAL_DROPS:
        errors.append(f"Declared total {DECLARED_TOTAL_DROPS} != actual total {actual}")
    if str(actual) not in TITLE:
        errors.append(f"Title does not contain actual total {actual}")
    # Per-stage subtotals must match the drop ledger: base 12 + heart 9 + top 7 = 28
    for stage, expected in (("base", 12), ("heart", 9), ("top", 7)):
        subtotal = sum(d for _, st, d, _ in INGREDIENTS if st == stage)
        if subtotal != expected:
            errors.append(f"Stage {stage} subtotal {subtotal} != expected {expected}")
    joined_steps = " ".join(STEPS).lower()
    for name, _, drops, _ in INGREDIENTS:
        if f"{name.lower()} {drops} drops" not in joined_steps:
            errors.append(f"Steps do not repeat the drop count for {name}")
    for checkpoint in ("day 7", "day 14"):
        if checkpoint not in joined_steps:
            errors.append(f"Steps missing maturation checkpoint: {checkpoint}")
    if "14" not in joined_steps or "matur" not in joined_steps:
        errors.append("Steps must mention 14-day maturation")
    if "48 hours" not in joined_steps:
        errors.append("Steps must mention the 48-hour Stage 1 rest")
    joined_safety = " ".join(SAFETY).lower()
    for needle in ("patch test", "fcf", "dark"):
        if needle not in joined_safety:
            errors.append(f"Safety notes missing: {needle}")
    if BATCH_ML != 30:
        errors.append("Batch must be 30 ml")
    return errors


def render() -> str:
    lines = []
    lines.append(TITLE)
    lines.append("An original inspired-by home perfume (30 ml) from the public notes of Coco Mademoiselle")
    lines.append("")
    lines.append("WHAT IT SMELLS LIKE")
    lines.append("Bright Sicilian orange and bergamot sparkle first, then a soft rose-jasmine heart with a juicy lychee lift, settling into clean patchouli, vetiver, vanilla and white musk. Elegant and fresh, made in a home kitchen with ordinary tools.")
    lines.append("")
    lines.append("MY OWN IDEA: THE CITRUS-LAST, 48-HOUR REST METHOD")
    lines.append("Most beginner recipes throw everything in at once, and the citrus either vanishes or fights the patchouli. Here the base and heart rest together for 48 hours first, and the citrus goes in last. The heavy notes get time to soften and bind, so the orange and bergamot stay bright instead of turning sharp or disappearing.")
    lines.append("")
    lines.append(f"INGREDIENTS - {total_drops()} drops total, for one 30 ml bottle")
    lines.append("Listed top-to-base, the order you smell them. In the Method you mix them base-to-top (Stage 1, then Stage 2).")
    for stage in ("top", "heart", "base"):
        subtotal = sum(d for _, st, d, _ in INGREDIENTS if st == stage)
        lines.append(f"  {stage.capitalize()} notes ({subtotal} drops):")
        for name, st, drops, form in INGREDIENTS:
            if st == stage:
                lines.append(f"    - {name}: {drops} drops ({form})")
    lines.append("  Drop ledger: base 12 + heart 9 + top 7 = 28 drops")
    lines.append("  Carrier: perfumer's alcohol (or high-proof unflavoured ethanol), to the 30 ml mark (about 28 ml)")
    lines.append("")
    lines.append("TOOLS")
    for tool in TOOLS:
        lines.append(f"  - {tool}")
    lines.append("")
    lines.append("METHOD - 2 stages")
    for i, step in enumerate(STEPS, 1):
        lines.append(f"  {i}. {step}")
    lines.append("")
    lines.append("SAFETY FOR BEGINNERS")
    for item in SAFETY:
        lines.append(f"  - {item}")
    lines.append("")
    lines.append("TIPS")
    lines.append("  - Count drops slowly, one at a time, with the bottle held vertically. If you overshoot the patchouli by a drop, add 1 extra drop of vanilla and 1 of white musk to rebalance rather than starting over.")
    lines.append("  - Smell it on paper strips, not straight from the bottle, when you judge the Day 7 and Day 14 checkpoints.")
    lines.append("  - Write every batch on the label. Small changes are easy to repeat only if you wrote them down.")
    return "\n".join(lines) + "\n"


def main() -> int:
    errors = validate()
    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("VALIDATION: ALL PASS")
    print(f"  notes present: {len(INGREDIENTS)}/9")
    print(f"  total drops: {total_drops()} (declared {DECLARED_TOTAL_DROPS})")
    print(f"  batch: {BATCH_ML} ml, stages: 2, maturation: 14 days")
    text = render()
    # Grader runs from a read-only repo snapshot: entry.txt goes to the
    # grader output directory, never unguarded into the script folder.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        output_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(output_dir, exist_ok=True)
    out = Path(output_dir) / "entry.txt"
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {out} ({len(text)} chars)")
    # Best-effort local copy beside the script (e.g. for local runs);
    # a read-only snapshot must not turn a passing run into exit 1.
    try:
        local = Path(__file__).with_name("entry.txt")
        if local.resolve() != out.resolve():
            local.write_text(text, encoding="utf-8")
    except OSError:
        pass
    print("-" * 60)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
