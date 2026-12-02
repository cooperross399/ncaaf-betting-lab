# Card trims on the card's own frozen prices (model-review-2026-12-02)

Pre-registered in `docs/preregistered_card_trims.md` before this ran. 538,894 settled forward-ledger rows over 549 games, kickoffs 2026-10-02 to 2026-11-29. One unit risked per pick, best price per rung, intervals clustered by game. No credits spent.

| | Bets | Games | Units | ROI | 95% (by game) |
|:--|--:|--:|--:|--:|:--|
| Baseline card | 16 | 16 | +14.31 | +89.4% | -31.9% to +210.8% |
| H1 guard (drop question above 15% edge) | 16 | 16 | +14.31 | +89.4% | -31.9% to +210.8% |
| Dropped by H1 | 0 | 0 | +0.00 | +0.0% | +0.0% to +0.0% |
| H2 road tail cut (away alt spread 10+ past consensus) | 11 | 11 | +8.11 | +73.7% | -62.6% to +210.0% |
| Dropped by H2 | 5 | 5 | +6.20 | +124.0% | -146.0% to +394.0% |

**H1:** paired difference +0.00 units over 16 games, +0.000 to +0.000 per game. Does not clear the pre-registered bar. Nothing ships.

**H2:** paired difference -6.20 units over 16 games, -1.219 to +0.444 per game. Does not clear the pre-registered bar. Nothing ships.

Diagnostic (decides nothing): road alternate-spread rungs 10+ points past the consensus, 15,052 rungs over 542 games: model 0.135, median book implied 0.152, realised 0.130.

Every interval that includes zero is **no demonstrated edge**.
