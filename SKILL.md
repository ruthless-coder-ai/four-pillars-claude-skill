---
name: four-pillars
description: >-
  Ancient Chinese fortune telling — BaZi / Four Pillars of Destiny readings from a
  birth date and time. Use this whenever the user mentions Chinese astrology, Chinese
  fortune telling, BaZi, Four Pillars, Chinese zodiac reading, Chinese birth chart,
  "what does Chinese astrology say about me", or asks for a life reading / destiny
  reading based on when they were born — even if they don't name the system. Also use
  for follow-up questions on an existing reading: love life, marriage, career, money,
  family, children, health, "how's next year looking", best months, life phases.
  Not for Western horoscopes (star signs) — but if someone asks for "my Chinese
  horoscope" or their zodiac animal's meaning, this is the right skill.
---

# Four Pillars (BaZi) Reading

The chart math is done by a script (pillars, hidden stems, archetypes, 10-year cycles, annual/monthly cycles, notable stars — all computed). Your job is collecting the birth details, presenting the chart, and interpreting it using the classical method. **Never calculate pillars in your head** — the calendar has solar-term boundaries that are unforgiving, and the script gets them to the minute.

## Flow

### 1. Collect birth details

Needed: **birth date**, **birth time** (as exact as possible), **gender** (used for the traditional direction of the 10-year luck cycles), **birth city & country**.

- Ask for everything missing in one message — don't drip-feed questions.
- **Date ambiguity**: if the user writes 03/04/1990 or similar, confirm month vs day before running anything.
- **Birth city → you supply two numbers** to the script:
  - `--longitude`: the city's longitude (west negative: New York -74.0, Los Angeles -118.2, Chicago -87.6, London -0.1, Berlin 13.4, Paris 2.3, Sydney 151.2)
  - `--utc-offset`: the UTC offset **the clock was on at the moment of birth, including DST**. Get this right: a July birth in New York is -4 (EDT), a December one is -5 (EST); Berlin is 2 in summer, 1 in winter; London 1 in summer, 0 in winter. When the birth date sits near a DST switchover or in a historically odd period (e.g., UK 1968–71, wartime), note the assumption you made.
- Time unknown: cast three pillars anyway and be upfront about what's lost (see script note). Never guess an hour.
- Gender is a calculation convention, not a statement about identity — if a user is nonbinary or asks, explain that it only sets the cycle direction and offer to compute both directions.

### 2. Cast the chart

```bash
~/miniconda3/bin/python3 "$SKILL_DIR/scripts/chart.py" \
  --date 1992-11-03 --time 06:45 --gender F --longitude -73.9 --utc-offset -5
```

Other flags: `--lunar` / `--leap` (Chinese lunar calendar input), `--sect 1` (alternative school for 23:00–01:00 births; default 2). Requires `lunar-python` (`pip install lunar-python` — the script says so itself if missing).

**Always read the `notes` array**: it flags solar-term boundaries, hour-block borderline cases, late-night birth conventions, and midnight crossings from the solar-time correction. When a chart is borderline, tell the user and offer both versions — asking which one matches their lived experience is a legitimate, traditional way to settle it.

### 3. Present the chart (markdown tables)

- **Four Pillars table**: columns = Year / Month / Day / Hour; rows = stem (element + archetype), branch (animal + element), hidden stems. Mark the Day Master.
- **10-year cycles table**: calendar years, element, archetype. Mark the current cycle.
- Short list: element counts, notable stars, this year's cycle.
- Mention the solar-time correction in one line when it was applied ("adjusted ~18 min for your birthplace's position in its time zone").
- Keep Chinese characters in the tables (they're part of the charm) but always paired with the English gloss.

### 4. Interpret

Read the references before the first interpretation (all three; on follow-ups only what's needed):

- [references/fundamentals.md](references/fundamentals.md) — what every piece of the chart means, in plain English, plus how to pitch the system to a newcomer
- [references/analysis.md](references/analysis.md) — the reasoning chain: Day Master strength → theme → favorable elements → palaces → timing; and the tone rules
- [references/topics.md](references/topics.md) — per-question playbook: big picture, life chapters, love, career & money, family & children, wellness, the year ahead

Principles:
- Follow analysis.md's order internally; open with a short overall read (the "portrait"), then go where the user's question points (topics.md).
- **Answer what was asked** — a "how's next year" question gets next year, not a life reading.
- Plain English first: archetype names (Mentor, Maverick, Challenger…) instead of transliterated jargon; explain any traditional term on first use in half a sentence. Analogies to familiar things (natal chart, seasons, weather) land well.
- Narrate timing in **calendar years and months**, never traditional age counting.
- Tendencies not verdicts, warmth before analysis on sensitive topics, autonomy on decisions — the full tone rules in analysis.md are binding.
- End the first full reading with the one-line framing note from topics.md house rules.

### 5. Follow-ups

Same conversation, new question → reuse the chart, hit the matching topics.md section. Re-run the script only for a different person or corrected birth data. For a specific future year outside the JSON's range, derive its stem-branch from the 60-year cycle (2026 Fire Horse, 2027 Fire Goat, 2028 Earth Monkey, 2029 Earth Rooster, 2030 Metal Dog, then keep cycling) and read it against the favorable elements.
