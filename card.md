# NCAAF card — 2026-12-04

**10 market(s) are allowlisted**: `alternate_spread`, `alternate_team_total`, `alternate_total_points`, `moneyline`, `moneyline_h1`, `spread`, `spread_h1`, `team_total`, `total_points`, `total_points_h1`. The approval records an owner's decision, not a measurement.

Shapes fitted on 3,864 finished FBS-vs-FBS games, 2021-2025: 9 of 10 spread buckets and 6 of 6 total buckets carry enough games. Below the floor, so fixtures there get no opinion: spread -60 to -24 (56 games).

## Slate (5 game(s) staged)

Jacksonville State Gamecocks @ Liberty Flames, Louisiana Tech Bulldogs @ Georgia Southern Eagles, North Dakota State Bison @ New Mexico Lobos, San Diego State Aztecs @ Boise State Broncos, Texas Tech Red Raiders @ Utah Utes

## Selections

**None.** Markets are allowlisted, but nothing cleared every bar today. That is a genuine judgement about markets that were priced and modelled.

## The accounting identity

`priced 7,050 = no_opinion 1,906 + unrated_opponent 0 + kickoff_tbd 0 + unresolved 0 + unparseable 0 + opinions 5,144 — reconciles.`

- 1594 x `alternate_team_total`: a team total needs the joint distribution of margin and total, which this lab has not measured
- 84 x `spread_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 80 x `team_total`: a team total needs the joint distribution of margin and total, which this lab has not measured
- 74 x `moneyline_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 74 x `total_points_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)

## Forward evidence

5,144 opinion(s) frozen for 2026-12-04; 538,894 row(s) in the settled ledger. Frozen before kickoff, settled after, never repriced.

## Form and quarterbacks — context, not an opinion

Refitted this run from every finished FBS-vs-FBS game, recent games weighing most. **These numbers do not move any probability above**: measured on 2022-2025 they added nothing to the closing or opening line (`data/outputs/nightly_form.md`), so they are a description of how teams are playing, not an edge.

Form rating fitted on 4,628 games through 2026-12-04 10:34 UTC; home field +3.1 points.
Quarterback reads come from cfbfastR's play-level file, which runs through 2026-11-29. **No free source names the coming game's starter**, and no league-wide college injury feed exists; a change flag means a different quarterback took most of the dropbacks last time out.

| Game | Market home margin | Form home margin | Form − market | Home QB | Away QB |
|:---|---:|---:|---:|:---|:---|
| Jacksonville State @ Liberty | +12.5 | +10.8 | -1.7 | same (Deshawn Purdie) | same (Caden Creel) |
| Louisiana Tech @ Georgia Southern | +3.0 | +6.3 | +3.3 | same (Max Johnson) | same (Blake Baker) |
| North Dakota State @ New Mexico | +9.5 | +6.3 | -3.2 | **changed last game** (Luke Moga) | **changed last game** (Preston Brown) |
| San Diego State @ Boise State | +17.5 | +11.3 | -6.2 | same (Maddux Madsen) | **changed last game** (Stone Saunders) |
| Texas Tech @ Utah | +2.5 | +1.6 | -0.9 | same (Devon Dampier) | **changed last game** (Thomas Castellanos) |
