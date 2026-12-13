# 28 Drops, 2 Stages, 14 Days to Mature

[![make.fun bounty](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/banggipalok-coder/coco-two-stage-ledger/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/banggipalok-coder/coco-two-stage-ledger/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

An original inspired-by home perfume recipe for one 30 ml bottle, built only from the public notes of Coco Mademoiselle. The judged text is [`entry.txt`](entry.txt), generated and validated by [`main.py`](main.py).

## Recipe summary

28 drops total, counted in a simple ledger so a beginner can check their work at every stage:

- **Base (12 drops):** Patchouli 3, Vetiver 2, Vanilla 4, White musk 3
- **Heart (9 drops):** May rose 4, Jasmine 3, Lychee 2
- **Top (7 drops):** Sicilian orange 4, Bergamot (FCF) 3
- **Carrier:** perfumer's alcohol to the 30 ml mark (about 28 ml)

## Why it stays faithful to the notes — and where the own idea is

All 9 public notes are present in their correct families: Sicilian orange + bergamot on top; May rose, jasmine and lychee in the heart; patchouli, vetiver, vanilla and white musk in the base. Proportions keep the bright citrus opening, the soft floral heart with a juicy lychee lift, and the clean musky-vanilla dry-down that define the profile.

The own idea is the **Citrus-Last, 48-Hour Rest Method**: instead of mixing everything at once, the base and heart rest together for 48 hours first, and the citrus is added last on Day 2. Heavy notes get time to soften and bind, so the orange and bergamot stay bright instead of turning sharp or disappearing. A 14-day maturation schedule follows, with concrete Day 7 and Day 14 checkpoints on paper strips and a clear fix if patchouli still dominates.

Beginner safety is built in: a 24-hour patch test, bergamot FCF only (to avoid phototoxicity), dark-bottle storage, and a reminder that this is an original inspired-by blend from public notes, not the commercial formula.

## Run it

```bash
python3 main.py
```

The program (Python stdlib only, no network) stores the recipe as structured data, validates it — all 9 public notes present, per-stage subtotals 12 + 9 + 7 = 28 drops, every drop count repeated in the method steps, maturation checkpoints and safety notes present — then prints the recipe and writes `entry.txt` with identical content. Expected output starts with `VALIDATION: ALL PASS`.

## License

MIT — see [LICENSE](LICENSE).
