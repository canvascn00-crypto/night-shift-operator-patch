# Candidates — Night Shift Operator mission patch

Competition: `u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e`
($2 total, paid top 5: $0.73 / $0.50 / $0.35 / $0.25 / $0.17; opened
2026-12-17 08:01 CST, deadline 2026-12-20 08:01 CST; 1 entrant at scan).

## Platform gate (from kit RULES.txt, verbatim substance)

- Program in a new repo (`main.py` or `main.ts`) writes one image to
  `/output/entry.png`.
- Sealed scorer: whole PNG or JPEG, at most 1 MiB (1,048,576 bytes) and
  1024x1024 pixels; Valid 1/0, only valid entries reach the judge.
- Judge (head-to-head, no ties), criteria in order: (1) original
  high-contrast retro-futuristic mission patch / field-guide plate for an
  autonomous night-shift AI operator; (2) visual clarity at sleeve-patch
  size; (3) composition / focal point; (4) legibility, correct spelling;
  (5) memorable style. "A card that only works at poster size still has
  to hold up as a small patch on a sleeve."
- Grader runs `python3 -P -s /bot/main.py` (Python 3.13 pinned image),
  up to 60 s per run, twice. No environment secrets; everything the entry
  runs must ship in the repo; no network code.
- Blind rounds: no live rank; next round 2026-12-18T00:01:00Z.

## Win-rate triage

Subjective image task, paid places 5. Field was 1 at opening, but
comparable make.fun image fields finish in the thousands, so the paid
share is expected to be well under 1% (e.g. 5 / 3,000 ≈ 0.17%). Per the
ranking playbook this is a fast-but-strong-first-impression entry: no
deep detail work, all effort on sleeve-size readability and contrast.

## Past winners

Not available: blind rounds seal other entries and no past round board
for this competition is public, so no winner approach could be checked.
Recorded honestly as unchecked rather than invented.

## Calibration anchor

Moonmoss Atelier (same subjective image class): simulated 21/25, actual
blind round 4,203 / 9,261. Simulation systematically overestimates;
first-impression screenshot weight >> functional depth. Scores below are
therefore discounted and the expected rank is stated as a wide range.

## Three candidates (all rendered and eyeballed, incl. 128px thumbnail)

- **A — Circular patch band (chosen).** Cream ring lettered NIGHT SHIFT
  (top arc) / OPERATOR (bottom arc), navy field, orange moon disc, big
  cream robot head with visor eyes, teal orbit ring + satellite, uniform
  torso with crescent + AI chest marks, 03:00 pill.
- **B — Shield badge.** Navy shield on cream, orange top banner, mustard
  disc + robot bust, OPERATOR banner at the shield tip.
- **C — Screen-print card.** Cream frame, giant mustard crescent, small
  robot behind a teal control console, straight top/bottom lettering.

### Pairwise comparison

- A vs B: A fills the square and reads as an actual sleeve patch; B
  wastes the corners on cream, its OPERATOR banner collides with the
  shield tip, and the pale ground lowers night contrast. A wins on
  clarity, composition and subject fit.
- A vs C: C's crescent is striking but the robot is small, the console
  base is a large dead-black trapezoid, and the moon fights the title.
  A's emblem is roughly twice the area and the arc lettering is part of
  the patch. A wins on focal point and sleeve-size legibility.
- B vs C: B's robot is bigger and centred; C has the stronger night
  mood but weaker focal hierarchy. B edges C, both clearly behind A.

### Simulated judge scores (discounted per calibration)

- A: 7/10 — expected rank: top ~5–15% of a multi-thousand field
  (roughly 150th–600th at 3,000–4,000 entrants); paid top 5 unlikely
  without luck, but the patch silhouette + arc text is the most
  judge-legible of the three at thumbnail size.
- B: 5/10 — expected rank: top ~20–35%.
- C: 4.5/10 — expected rank: top ~25–45%.

## Chosen: A, with polish

Ear caps redrawn over the dome edge, eye highlights added, torso changed
from a flat trapezoid to rounded uniform shoulders with collar V, chest
star, crescent + AI marks; 03:00 pill kept inside the inner ring.
Verified at 1024px and 128px: NIGHT SHIFT / OPERATOR / 03:00 all read,
robot face is the unmistakable focal point.
