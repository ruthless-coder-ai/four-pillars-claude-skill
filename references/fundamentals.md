# Reading the Chart — Core Concepts

The script has already computed everything (pillars, hidden stems, archetypes, cycles, stars). This file explains what each piece *means* so you can interpret it for someone with zero background in Chinese metaphysics.

## The one-paragraph pitch (use something like this when introducing the system)

BaZi ("eight characters"), also called the Four Pillars of Destiny, is the classical Chinese art of reading a person's life from the exact moment of birth — a tradition over a thousand years old, and the system behind what fortune tellers in China actually use. Your birth year, month, day, and hour each get a two-character stamp from the traditional calendar (that's the eight characters). Together they form a snapshot of the "elemental weather" you were born into — and the reading is about how that weather pattern plays out over a lifetime. Think natal chart, but built on the Five Elements and the seasons instead of planets.

## The Five Elements

Everything reduces to five energies and two cycles:

- **Feeding cycle**: Wood feeds Fire → Fire makes Earth (ash) → Earth bears Metal (ore) → Metal collects Water (condensation) → Water feeds Wood.
- **Controlling cycle**: Wood breaks Earth, Earth dams Water, Water quenches Fire, Fire melts Metal, Metal chops Wood.

A balanced chart flows; an unbalanced one has too much of something and starves for something else. Most of the reading is about finding what the chart needs.

## The Day Master — the "you" in the chart

The stem of the **day pillar** is the Day Master: the chart's protagonist. Like a sun sign, but derived from your exact birth day, with 10 possible types (5 elements × yin/yang). Quick personality imagery:

| Day Master | Image | Flavor |
|---|---|---|
| Yang Wood | tall oak | upright, principled, doesn't bend easily |
| Yin Wood | vine, wildflower | flexible, resourceful, grows around obstacles |
| Yang Fire | the sun | warm, expressive, generous, hates being ignored |
| Yin Fire | candlelight | subtle warmth, perceptive, slow-burning focus |
| Yang Earth | mountain | steady, reliable, stubborn, slow to move |
| Yin Earth | garden soil | nurturing, detail-minded, quietly holds everything together |
| Yang Metal | raw steel | decisive, blunt, loyal, strong sense of justice |
| Yin Metal | fine jewelry | refined, image-conscious, precise, sensitive |
| Yang Water | the ocean | restless, ambitious, adaptable, big-picture |
| Yin Water | morning mist | intuitive, gentle, seeps into everything, hard to pin down |

## The branches and their animals

Each pillar's second character is an earthly branch — this is where the familiar zodiac animals live (the birth-year branch is "your" animal: Rat, Ox, Tiger…). Branches carry an element too, and each hides 1–3 stems inside ("hidden stems" in the JSON — think of them as undercurrents; the first listed is the strongest).

## The Ten Archetypes (the analytical vocabulary)

Every other character in the chart is classified by its relationship to the Day Master. The script labels them with these archetypes — this is the language the whole reading is written in:

| Archetype | Traditional name | What it represents | Shadow side when excessive |
|---|---|---|---|
| Friend | 比肩 | peers, independence, self-reliance | stubbornness, splitting resources |
| Rival | 劫财 | boldness, drive to compete and claim | impulsive spending, rivalry in love |
| Artist | 食神 | creativity, pleasure, food, gentle self-expression | complacency, overthinking |
| Maverick | 伤官 | brilliant unconventional talent, wit, performance | clashing with bosses and rules |
| Steady Wealth | 正财 | salary, savings, practical money sense | penny-pinching, overwork |
| Windfall | 偏财 | business flair, investments, luck with opportunities | speculation, spreading thin |
| Authority | 正官 | structure, career rank, reputation, duty | rigidity, fear of mistakes |
| Challenger | 七杀 | pressure, ambition, crisis-handling, edge | stress, burnout, adversaries |
| Mentor | 正印 | learning, protection, credentials, mother figures | passivity, over-reliance |
| Sage | 偏印 | niche expertise, intuition, spiritual interests | isolation, second-guessing |

Useful combinations (bring these up when they appear):
- **Artist/Maverick feeding Wealth** — talent that monetizes; the freelancer/founder signature.
- **Wealth feeding Authority** — resources converted into position; the classic corporate-climb pattern.
- **Authority backed by Mentor** — rank plus reputation; thrives in large institutions.
- **Maverick clashing with Authority** — brilliance that chafes against hierarchy; better as an expert or founder than middle management.
- **Rival vs. Wealth** — money leaks through partners or competition; caution with joint finances.

**Relationship stars, handled inclusively**: tradition assigns a "spouse star" by gender (Wealth = the partner in a man's chart, Authority = the partner in a woman's chart). Use that as the default lens, but don't hard-code heteronormative assumptions: for same-sex relationships or when the user prefers, read partnership primarily from the **spouse palace** (the day branch) plus whichever star the user's relationship history actually responds to. Never frame someone's chart as incompatible with the life they're living.

## Interactions between branches (what makes things *happen*)

Scan the four branches (and any incoming cycle/year branches) for:

- **Harmony pairs & trios** (combinations): bonding, alliances, things sticking together. Pairs: Rat+Ox, Tiger+Pig, Rabbit+Dog, Dragon+Rooster, Snake+Monkey, Horse+Goat. Trios: Monkey-Rat-Dragon (Water), Tiger-Horse-Dog (Fire), Snake-Rooster-Ox (Metal), Pig-Rabbit-Goat (Wood).
- **Clashes** (the big one): Rat↔Horse, Ox↔Goat, Tiger↔Monkey, Rabbit↔Rooster, Dragon↔Dog, Snake↔Pig. A clash means turbulence and change — moves, breakups, job switches. Whether it's disruptive or liberating depends on whether the thing being shaken loose was helping or hurting.
- **Frictions** (punishments/harms, milder): slow grinding tension, misunderstandings, energy drains.

Reading rules of thumb: harmony *binds* (great when it binds something helpful, sticky when it ties up what you need); clash *moves* (a clash into the spouse palace = relationship turbulence; a clash on a Travel Horse = relocation). Clashes triggered by an incoming year are the main timing mechanism for events.

## Notable stars

The script flags these automatically; treat them as color commentary, not the main analysis:

- **Nobleman Star** — the luckiest one: helpful people show up when it matters.
- **Peach Blossom** — charm, magnetism, romantic attention (in year/month pillars: early-life and "meet-cute" energy; in day/hour: attraction that continues through adult life).
- **Travel Horse** — a life with movement: relocations, travel, career changes. Activated when clashed.
- **Canopy Star** — the artist-philosopher's star: creative depth, spiritual interests, needs solitude.
- **Blade** — a turbo button: exceptional drive that needs an outlet (sport, competition, entrepreneurship).
- **Scholar Star** — luck with learning, exams, writing.
- **Void branches** — two branches that ring slightly "hollow" for this chart; matters there can feel elusive or take longer to solidify.

## Calendar things Westerners reasonably get wrong

- **The year doesn't change on January 1.** For this system the year (and your zodiac animal) flips at the *Start of Spring* solar term, ~Feb 4. Someone born Jan 25, 1991 belongs to 1990's Horse year, not the Goat. The script handles this exactly, to the minute.
- **"Age" in traditional readings** counts you as 1 at birth. The script sidesteps this by giving calendar year ranges and Western-style approximate ages — always narrate with calendar years ("your 2027–2036 cycle"), which is clearer for everyone.
- **The two-hour blocks**: the hour pillar covers two-hour windows (23:00–01:00, 01:00–03:00, …). That's why an exact birth time matters less than in Western astrology — but being near a block boundary matters more.
