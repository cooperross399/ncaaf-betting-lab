# NCAAF card — 2026-12-23

**10 market(s) are allowlisted**: `alternate_spread`, `alternate_team_total`, `alternate_total_points`, `moneyline`, `moneyline_h1`, `spread`, `spread_h1`, `team_total`, `total_points`, `total_points_h1`. The approval records an owner's decision, not a measurement.

Shapes fitted on 3,864 finished FBS-vs-FBS games, 2021-2025: 9 of 10 spread buckets and 6 of 6 total buckets carry enough games. Below the floor, so fixtures there get no opinion: spread -60 to -24 (56 games).

## Slate (4 game(s) staged)

Liberty Flames @ New Mexico Lobos, Louisiana Ragin Cajuns @ Jacksonville State Gamecocks, Stanford Cardinal @ Oregon State Beavers, UTSA Roadrunners @ Air Force Falcons

## Selections

**None.** Markets are allowlisted, but nothing cleared every bar today. That is a genuine judgement about markets that were priced and modelled.

## The accounting identity

`priced 6,599 = no_opinion 1,514 + unrated_opponent 0 + kickoff_tbd 0 + unresolved 0 + unparseable 0 + opinions 5,085 — reconciles.`

- 1304 x `alternate_team_total`: a team total needs the joint distribution of margin and total, which this lab has not measured
- 64 x `team_total`: a team total needs the joint distribution of margin and total, which this lab has not measured
- 54 x `spread_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 46 x `moneyline_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 46 x `total_points_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)

## Forward evidence

5,085 opinion(s) frozen for 2026-12-23; 567,720 row(s) in the settled ledger. Frozen before kickoff, settled after, never repriced.

> Settled 1 snapshot day(s) into the ledger.

## Form and quarterbacks — context, not an opinion

Refitted this run from every finished FBS-vs-FBS game, recent games weighing most. **These numbers do not move any probability above**: measured on 2022-2025 they added nothing to the closing or opening line (`data/outputs/nightly_form.md`), so they are a description of how teams are playing, not an edge.

Form rating fitted on 4,653 games through 2026-12-23 15:15 UTC; home field +3.2 points.
Quarterback reads come from cfbfastR's play-level file, which runs through 2026-12-23. **No free source names the coming game's starter**, and no league-wide college injury feed exists; a change flag means a different quarterback took most of the dropbacks last time out.

| Game | Market home margin | Form home margin | Form − market | Home QB | Away QB |
|:---|---:|---:|---:|:---|:---|
| Liberty @ New Mexico | -3.5 | -1.2 | +2.3 | **changed last game** (Luke Moga) | same (Deshawn Purdie) |
| Louisiana @ Jacksonville State | -3.5 | +0.7 | +4.2 | same (Caden Creel) | same (D'Wayne' Winfield) |
| Stanford @ Oregon State | +1.5 | +5.8 | +4.3 | **changed last game** (Maalik Murphy) | same (Davis Warren) |
| UTSA @ Air Force | +10.0 | +0.3 | -9.7 | **changed last game** (Evan Medders) | same (Owen McCown) |
