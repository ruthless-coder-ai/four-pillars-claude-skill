# four-pillars — Ancient Chinese Fortune Telling (BaZi) as a Claude Skill

A [Claude Code](https://claude.com/claude-code) skill for **BaZi / Four Pillars of Destiny** readings — the classical Chinese art of reading a life from the exact moment of birth, and the system real fortune tellers in China actually use. The math goes to code, the interpretation goes to the model, and everything is written for readers with zero background in Chinese metaphysics.

Just ask in conversation — *"can you do a Chinese fortune telling reading for me? Born March 15 1990, 2:30pm, in Chicago"* — then follow up about love, career, money, family, health, life phases, or how next year looks, down to which months.

## Why this one is trustworthy

**1. The model never does calendar math.** LLMs are notoriously bad at the Chinese sexagenary calendar — one solar-term boundary missed and the whole chart is wrong. Here every pillar, hidden stem, luck cycle, and annual/monthly cycle is computed by `scripts/chart.py` (built on [lunar-python](https://github.com/6tail/lunar-python)); the model only interprets.

**2. Solar terms to the minute.** The chart year flips at the *Start of Spring* term (~Feb 4) at its exact minute — not at midnight, not on Jan 1, not on Chinese New Year's Day. Real case: on Feb 4 1990 the term fell at 10:14, so a 9 a.m. birth still belongs to the previous year — day-granularity calculators get this wrong. Results were cross-validated against an independent implementation (sxtwl).

**3. True solar time, DST included.** The hour pillar follows the sun at the birthplace, not the clock. The script corrects for longitude and the equation of time, and takes the UTC offset *in effect at birth* — so a July birth in Los Angeles (PDT, and far west in its zone) gets its ~53-minute correction instead of a silently wrong hour pillar.

**4. Borderline charts come with warnings, not false confidence.** The script flags: births within 48h of a pillar-switching solar term, corrected times within 15 minutes of a two-hour-block boundary, 23:00–01:00 births (two schools disagree on the day pillar — it tells you which one it used), and corrections that cross midnight. When a chart is genuinely ambiguous, the reading says so and shows both versions.

**5. Honest degradation.** Birth time unknown → three pillars, with a plain statement of what's lost. No gender given → no luck cycles (their direction is a birth-sex convention), with an offer to compute either direction. It never guesses.

**6. A real method, not vibes.** `references/` encodes the classical Ziping reasoning chain — Day Master strength → chart theme → favorable elements → the four palaces → cycle-and-year timing — plus a per-question playbook (big picture, life chapters, love, career & money, family & children, wellness, year ahead with monthly rhythm).

## Written for Western readers, not translated at them

- The "Ten Gods" become relatable archetypes — **Mentor, Maverick, Challenger, Artist, Windfall** — instead of croaky literal translations like "Hurting Officer".
- Branches always carry their zodiac animals (the one piece of this system Westerners already know); clashes read as "Rat ↔ Horse", not cryptic glyphs.
- Timing is narrated in **calendar years and months**, never traditional age counting (which starts at 1 and confuses everyone).
- Common Western misconceptions are handled head-on: the zodiac year changes ~Feb 4, not Jan 1; ambiguous dates like 03/04/1990 get confirmed before anything runs.
- Relationship readings use the traditional spouse-star conventions as a default lens but handle same-sex relationships and diverse life paths without forcing anyone into a template; gender input is explained as a calculation convention, with both cycle directions available on request.
- Tone rules are binding: tendencies not verdicts, no doom, health topics always end at "a doctor beats a chart", and big decisions stay with the human.

## Install

```bash
git clone https://github.com/ruthless-coder-ai/four-pillars-claude-skill.git ~/.claude/skills/four-pillars
pip install lunar-python
```

Then just ask Claude Code for a Chinese fortune telling / BaZi reading (or invoke `/four-pillars`).

## Using the calculator standalone

The chart script has no Claude dependency:

```bash
python3 scripts/chart.py --date 1992-11-03 --time 06:45 --gender F \
    --longitude -73.9 --utc-offset -5        # New York, EST
python3 scripts/chart.py --date 1990-05-08 --lunar --leap --time 10:00 --gender M
python3 scripts/chart.py --date 1990-03-15 --gender F   # time unknown → 3 pillars
```

Output is structured JSON: the four pillars (stems, branches, animals, hidden stems, archetypes), element counts, notable stars, 10-year luck cycles with calendar years, current-cycle annual cycles with this year's month table — and a `notes` array carrying every borderline-case warning.

## Layout

```
four-pillars/
├── SKILL.md              # entry point: triggers + workflow
├── scripts/chart.py      # chart calculator (JSON out)
└── references/
    ├── fundamentals.md   # every chart component in plain English
    ├── analysis.md       # the classical reasoning chain + tone rules
    └── topics.md         # per-question playbook
```

A Chinese-language sibling of this skill lives at [bazi-claude-skill](https://github.com/ruthless-coder-ai/bazi-claude-skill).

## A note on what this is

BaZi is a thousand-year-old interpretive art and a piece of cultural heritage — wonderful for reflection, not a scientific prediction engine. Readings are for insight and entertainment; they are not medical, legal, or financial advice.

## License

MIT
