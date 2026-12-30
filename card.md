# NCAAF card — 2026-12-30

**10 market(s) are allowlisted**: `alternate_spread`, `alternate_team_total`, `alternate_total_points`, `moneyline`, `moneyline_h1`, `spread`, `spread_h1`, `team_total`, `total_points`, `total_points_h1`. The approval records an owner's decision, not a measurement.

Shapes fitted on 3,944 finished FBS-vs-FBS games, 2021-2025: 9 of 10 spread buckets and 6 of 6 total buckets carry enough games. Below the floor, so fixtures there get no opinion: spread -60 to -24 (56 games).

## Slate (3 game(s) staged)

Louisville Cardinals @ Auburn Tigers, Miami Hurricanes @ Utah Utes, Penn State Nittany Lions @ Kentucky Wildcats

## Selections

**None.** Markets are allowlisted, but nothing cleared every bar today. That is a genuine judgement about markets that were priced and modelled.

**One side per game.** 3 selection(s) also cleared the bars on the other side of 1 game(s) (Penn State Nittany Lions @ Kentucky Wildcats) and were dropped. The side kept is the one whose best price sits furthest from the model, which is not a forecast of who wins: the model's centre is the market's own line.

**Edge floor.** 5 selection(s) on the kept side cleared 3.5% but not 6%, and were not selected: the card selects only edges strictly above 6%.

## The accounting identity

`priced 4,804 = no_opinion 1,164 + unrated_opponent 0 + kickoff_tbd 0 + unresolved 0 + unparseable 0 + opinions 3,640 — reconciles.`

- 958 x `alternate_team_total`: a team total needs the joint distribution of margin and total, which this lab has not measured
- 72 x `team_total`: a team total needs the joint distribution of margin and total, which this lab has not measured
- 48 x `spread_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 48 x `total_points_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)
- 38 x `moneyline_h1`: first-half markets have no model, and no in-season half-time score source exists to settle them (`docs/build_order.md`, 1.2)

## Forward evidence

3,640 opinion(s) frozen for 2026-12-30; 588,250 row(s) in the settled ledger. Frozen before kickoff, settled after, never repriced.

> Settled 1 snapshot day(s) into the ledger.

## Form and quarterbacks — context, not an opinion

Refitted this run from every finished FBS-vs-FBS game, recent games weighing most. **These numbers do not move any probability above**: measured on 2022-2025 they added nothing to the closing or opening line (`data/outputs/nightly_form.md`), so they are a description of how teams are playing, not an edge.

Form rating fitted on 4,749 games through 2026-12-30 15:15 UTC; home field +3.2 points.
Quarterback reads come from cfbfastR's play-level file, which runs through 2026-12-30. **No free source names the coming game's starter**, and no league-wide college injury feed exists; a change flag means a different quarterback took most of the dropbacks last time out.

| Game | Market home margin | Form home margin | Form − market | Home QB | Away QB |
|:---|---:|---:|---:|:---|:---|
| Louisville @ Auburn | +14.5 | -3.9 | -18.4 | same (Byrum Brown) | same (Lincoln Kienholz) |
| Miami @ Utah | -0.0 | +1.6 | +1.6 | same (Devon Dampier) | same (Darian Mensah) |
| Penn State @ Kentucky | +1.5 | -3.0 | -4.5 | same (Kenny Minchey) | same (Rocco Becht) |
