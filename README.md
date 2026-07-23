# four-pillars — Ancient Chinese Fortune Telling (BaZi) as a Claude Skill

You probably know your Chinese zodiac animal. That animal is one-eighth of a real system: **BaZi / Four Pillars of Destiny** reads all eight characters of your exact birth moment — year, month, day, and hour — and it's what fortune tellers in China actually use. This [Claude Code](https://claude.com/claude-code) skill does the real thing: the calendar math goes to code, the interpretation goes to the model, and everything is written for readers with zero background in Chinese metaphysics.

## What a session looks like (30 seconds)

> **You**: Can you do a Chinese fortune telling reading for me? Born November 3rd 1992, 6:45 am, New York. Female.
>
> **Claude**: runs the chart script (solar terms to the minute, birth time corrected +20 min to true solar time), lays out your four pillars, your element counts, your 10-year cycles — then gives a short portrait and **stops to ask**:
>
> *"Where do you want to go first — career, love, the next few years? Or we can test the lens first: give me two or three big past events with their years, and I'll check whether this method actually fires on your chart."*

From there, ask anything: how's 2027, when do the good decades start, what does my spouse palace say. At the end, you can have the whole reading saved as a markdown file.

## What a reading looks like (real excerpt)

The chart above, actually computed (sample data, not a real person):

**The Chart** (verifiable facts only):

| | Year | Month | Day | Hour |
|---|---|---|---|---|
| Stem | 壬 Water (Rival) | 庚 Metal (Mentor) | **癸 Water (Day Master)** | 丙 Fire (Wealth) |
| Branch | 申 Monkey | 戌 Dog | 未 Goat | 辰 Dragon |

Elements: **Wood 0**, Fire 1, Earth 3, Metal 2, Water 2 · Script note: *corrected birth time is ~5 min from an hour boundary — the hour pillar is borderline, both versions shown.*

**The Reading** (excerpt — notice every claim carries its reasoning and its confidence):

> Your Day Master is Yin Water born in a Dog month — deep autumn, Earth season, so the season doesn't feed you [chart]. But you're not unsupported: Metal sits right beside you in the month stem, and Metal is your Mentor — the element that feeds Water [chart] → the classical read is a chart that runs on credentials, learning, and backing, under real structural pressure — three Earths means Authority and Challenger are never far away [standard read] → so demanding institutions that *credential* you tend to work out better for you than free-floating ventures [inference]. And one thing stands out: your Wood count is zero. Wood is your Artist-Maverick outlet — expression, output, making things. Past this point it's interpretation — my read is that things get *in* easily (study, absorb) and out reluctantly (publish, pitch); test that one against your own history.

The Chart zone can be verified in any BaZi calculator; the Reading zone exposes its chain so you can push back on any specific link. That — plus the script warning you when your own chart is genuinely ambiguous — is the difference between this and a horoscope column.

## What you'll need

- **Birth date** (Gregorian or Chinese lunar)
- **Birth time**, as exact as you can get it — after solar-time correction, half an hour can change the hour pillar
- **Gender** (sets the traditional direction of the 10-year cycles; explained inclusively, both directions available on request)
- **Birth city** (for the solar-time correction; any time zone, DST handled)

Don't know your birth time? It still works — three pillars, with a plain statement of which conclusions lose resolution. It never guesses.

## Install

Prerequisites: [Claude Code](https://claude.com/claude-code) (CLI or desktop) + Python 3.

```bash
git clone https://github.com/ruthless-coder-ai/four-pillars-claude-skill.git ~/.claude/skills/four-pillars
pip install lunar-python
```

Then verify with one command (and see what the raw chart output looks like):

```bash
python3 ~/.claude/skills/four-pillars/scripts/chart.py --date 1992-11-03 --time 06:45 --gender F --longitude -73.9 --utc-offset -5
```

If it prints a JSON chart, you're set. If it says `lunar-python` is missing, your pip and python3 are probably different environments (common with conda) — `python3 -m pip install lunar-python` is the reliable form.

**Privacy**: the chart math runs entirely on your machine; your birth data lives only in your conversation with Claude and is never sent to any other third party.

## Why this one is trustworthy

### The engine (getting the chart right)

**1. The model never does calendar math.** LLMs are notoriously bad at the Chinese sexagenary calendar — one solar-term boundary missed and the whole chart is wrong. Every pillar, hidden stem, luck cycle, and annual/monthly cycle is computed by `scripts/chart.py` (built on [lunar-python](https://github.com/6tail/lunar-python)); the model only interprets.

**2. Solar terms to the minute.** The chart year flips at the *Start of Spring* term (~Feb 4) at its exact minute — not at midnight, not on Jan 1, not on Chinese New Year's Day. Real case: on Feb 4 1990 the term fell at 10:14, so a 9 a.m. birth still belongs to the previous year — day-granularity calculators get this wrong. Cross-validated against an independent implementation (sxtwl).

**3. True solar time, DST included.** The hour pillar follows the sun at the birthplace, not the clock. The script corrects for longitude and the equation of time, and takes the UTC offset *in effect at birth* — a July birth in Los Angeles gets its ~53-minute correction instead of a silently wrong hour pillar.

**4. Borderline charts come with warnings, not false confidence.** Births near a pillar-switching solar term, corrected times near a two-hour-block boundary (as in the sample above), 23:00–01:00 births, midnight crossings — all flagged, with both chart versions offered when it genuinely matters.

**5. Honest degradation.** Time unknown → three pillars, stated plainly. No gender → no cycle direction assumed; both directions on offer. It never guesses.

### The method (saying it honestly)

**6. A real reasoning chain, not vibes.** `references/` encodes the classical Ziping method as executable steps — Day Master strength → chart theme → favorable elements → the four palaces → cycle-and-year timing — plus a per-question playbook.

**7. You always know how sure it is.** Every reading is split in two zones: **The Chart** (script facts you can verify in any calculator) and **The Reading** (interpretation, with every judgment exposing its chain: chart fact → classical read → inference). Confidence comes in three explicit registers — computed fact, standard reading, interpretive judgment — carried inside the sentences. No blanket "for entertainment only" stamped at the bottom to cover everything and own nothing.

**8. Question-first, and it backtests itself.** After the portrait it asks what *you* want to look at instead of unloading a full-life verdict. And it invites calibration: give it a few real past events, and it checks whether its trigger mechanisms actually fired on your chart — reporting hits *and* misses, and adjusting how confident it sounds accordingly. Ambiguous charts (like the borderline hour above) get settled the traditional way: backtest both versions, keep the one that matches your life.

**9. An anti-Barnum rule with teeth.** Every "insightful" sentence must anchor to specific characters in *your* chart and would have to be false on a random stranger's — otherwise it gets deleted. Barnum universals ("you seem strong but long to be understood"), empty uplift, pseudo-profound one-liners, and cheap empathy are all banned by name in `references/voice.md`, with examples.

**10. Hard news follows a restraint procedure — no scaring, no hiding.** Three branches: asked + preparable + strong evidence → said straight; near and well-evidenced → turned into something you can prepare for; distant and weak → not this time (but always answered honestly if you ask directly). Death dates and doom verdicts are banned in every branch.

**11. Two delivery styles.** *Study* (a thoughtful reading partner, default) or *Teahouse* (the old master across the table) — switchable on request. Only the delivery changes: same chart anchors, same confidence, same restraint.

## Written for Western readers, not translated at them

- The "Ten Gods" become relatable archetypes — **Mentor, Maverick, Challenger, Artist, Windfall** — instead of croaky literal translations like "Hurting Officer".
- Branches always carry their zodiac animals (the one piece of this system Westerners already know); clashes read as "Rat ↔ Horse", not cryptic glyphs.
- Timing is narrated in **calendar years and months**, never traditional age counting (which starts at 1 and confuses everyone).
- Common Western misconceptions are handled head-on: the zodiac year changes ~Feb 4, not Jan 1; ambiguous dates like 03/04/1990 get confirmed before anything runs.
- Relationship readings use the traditional spouse-star conventions as a default lens but handle same-sex relationships and diverse life paths without forcing anyone into a template.

## What it will and won't do

Everything a single chart legitimately supports: personality and chart theme, life chapters, love and timing windows, career and money patterns, family, wellness leanings, year-ahead readings down to months. The boundaries, stated openly when asked:

- **Couple compatibility**: with both birth datas, a light two-chart sketch (each person's pattern + day-pillar interactions) — explicitly not a traditional matchmaking verdict, and never "you two are doomed"
- **Auspicious dates, name grading, feng shui**: separate disciplines, not offered — you get what the chart can give (favorable elements, smoother months) and nothing dressed up beyond that
- **Lucky charms and "remedies"**: it will never recommend buying anything; the levers a chart offers are choices, timing, and habits
- **Surveillance via someone's chart, lottery numbers**: declined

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
├── SKILL.md              # entry point: triggers + workflow + boundaries
├── scripts/chart.py      # chart calculator (JSON out)
└── references/
    ├── fundamentals.md   # every chart component in plain English
    ├── analysis.md       # the reasoning chain + two-zone output + calibration
    ├── topics.md         # per-question playbook
    └── voice.md          # verdict→mirror, anti-Barnum rule, hard-news procedure, two registers
```

A Chinese-language sibling of this skill lives at [bazi-claude-skill](https://github.com/ruthless-coder-ai/bazi-claude-skill).

## A note on what this is

BaZi is a thousand-year-old interpretive art and a piece of cultural heritage — wonderful for reflection, not a scientific prediction engine. Readings are for insight and entertainment; they are not medical, legal, or financial advice.

## License

MIT
