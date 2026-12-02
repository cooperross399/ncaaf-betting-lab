# Pre-registration: two card trims, tested on the card's own frozen prices (2026-12-02)

Written and committed **before** either test below was run, by the second
FOOTBALL MODEL REVIEW (Cooper, 2026-11-29: "I want this hub to assess the model
and every 72 hours and update/make fixes/changes however necessary to improve
ROI and profits").

## Why these two, and why this data

This lab has never had priced history: every earlier null was measured on free
closing lines. Since 2026-10-01 the card has frozen a priced opinion for every
rung it saw, and those rows are now settled: the forward ledger on `card-feed`
holds 538,894 settled rows over 549 games (2026-10-01 to 2026-11-29), one
snapshot per game. It is the first college sample with real prices on every
rung, and nothing here has been measured on it. Only the row counts above were
read before this file was written; no outcome was looked at.

Two trims, each motivated by evidence that is **not** this sample:

* **H1, the market-disagreement guard.** The NFL card has dropped any game
  question whose largest edge exceeds 15% since 2026-10-11 (NFL #64), on the
  reasoning that a model that far from every book is more likely missing news
  than finding value. The college card has no such guard. College football has
  more missing news than the NFL, not less: there is no free college injury
  feed (`CLAUDE.md`).
* **H2, the road-blowout tail.** On 2023-25 closing lines (about 2,000 games),
  this lab's margin shape put about 10% on the road team covering by 20+
  points past the line against 7.3% realised. That is a statement about the
  shape, measured without prices. If it is real, card picks on the road side of
  far alternate-spread rungs are the ones it overprices.

## The baseline

The card's chain exactly as `reports/gameday_card.select` runs it after
pricing: price -160 to +600, edge at least `MIN_EDGE` (3.5%) against the row's
own price, best price per rung across books, one side per game question, edge
strictly above `CARD_EDGE_FLOOR` (6%), best rung per question, at most
`CARD_PICKS_PER_GAME` (3) per game. Replayed from each ledger row's frozen
`model_probability` and `american_odds`, using the card module's own functions.
Flat stakes of one unit risked per pick, settled by the ledger's own
`profit_units`; pushes return the stake. This is **not** the tracker's staking
and the figures will not match the tracker's.

## H1. Market-disagreement guard (one variant, unfitted)

Before the one-side rule, drop every candidate in a game question (margin:
moneyline, spread, alternate spread; total: total and alternate total) if any
candidate in that question has an edge **above 0.15**. The threshold is the
NFL's, copied, not tuned.

## H2. Road-blowout tail cut (one variant, unfitted)

From the baseline's selected picks, drop every `alternate_spread` pick on the
**away** side whose line is **10 or more points** more demanding than the
game's consensus away spread (the median `spread` line for the away side across
books in the ledger). A game with no featured spread line keeps its picks.
Ten points is chosen now, as the nearest round number short of the 20-point
region where the miss was measured, so that the cut has picks to act on.

*Diagnostic, decides nothing:* on every such road rung (one row per game and
rung, best price), the mean model probability, the mean implied probability of
the median book price, and the realised cover rate, with n.

## The bar, declared now

Both trims only remove picks. Each is judged by the paired per-game difference
in units (variant minus baseline, over every game the baseline bets), with a
95% interval clustered by game. There is one season of priced college data, so
"no worse in every season" reduces to this one:

* A trim **ships** to the live card if its paired difference is **positive**
  in units over the 2026 sample. It is then reported as **betting less, which
  loses less**, unless the trimmed card's own interval excludes zero on the
  winning side.
* If the paired difference is zero or negative, **nothing ships** and the
  report says so in those words.
* Either way the interval is reported, and an interval that includes zero is
  **no demonstrated edge**.

Two hypotheses, recorded in the experiment ledger under
`model-review-2026-12-02`. The script is `scripts/run_card_trims.py`; it reads
a ledger file passed on the command line and writes
`data/outputs/card_trims.md` and `data/outputs/card_trims.json`.
