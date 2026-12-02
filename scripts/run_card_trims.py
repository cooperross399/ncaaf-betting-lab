#!/usr/bin/env python3
"""H1 and H2 in docs/preregistered_card_trims.md, on the card's frozen prices.

    PYTHONPATH=src python scripts/run_card_trims.py --ledger <forward_evidence.csv.gz>

Spends no credits. Replays the card chain from each settled ledger row's frozen
model probability and price, with the card module's own selection functions,
and compares two trims with the baseline, paired by game.

Writes `data/outputs/card_trims.md` and `data/outputs/card_trims.json`.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from ncaaf_betting_lab.config import (
    MAX_DEFAULT_JUICE,
    MAX_DEFAULT_PRICE,
    MIN_EDGE,
    OUTPUTS_DIR,
)
from ncaaf_betting_lab.forward_evidence import american_to_implied
from ncaaf_betting_lab.reports.gameday_card import (
    SIDE_FAMILIES,
    above_floor,
    best_rung_per_question,
    cap_per_game,
    one_side_per_game,
)

GUARD_EDGE = 0.15
TAIL_POINTS = 10.0
MARGIN_TOTAL = {"margin", "total"}


def candidates(ledger: pd.DataFrame) -> list[dict]:
    """Every rung clearing the price and edge bars, best price per rung."""
    frame = ledger[
        (ledger["american_odds"] >= MAX_DEFAULT_JUICE)
        & (ledger["american_odds"] <= MAX_DEFAULT_PRICE)
        & ledger["model_probability"].notna()
    ].copy()
    frame["implied"] = frame["american_odds"].map(american_to_implied)
    frame["edge"] = frame["model_probability"] - frame["implied"]
    frame = frame[frame["edge"] >= MIN_EDGE]
    frame = frame.sort_values("american_odds", ascending=False)
    frame = frame.drop_duplicates(["game_id", "market", "selection", "line"])
    picks = []
    for row in frame.itertuples():
        line = None if pd.isna(row.line) else float(row.line)
        picks.append({
            "game": f"{row.away_team} @ {row.home_team}",
            "game_id": row.game_id,
            "market": row.market,
            "selection": str(row.selection).lower(),
            "line": line,
            "odds": int(row.american_odds),
            "edge": float(row.edge),
            "model_probability": float(row.model_probability),
            "profit": float(row.profit_units),
            "outcome": row.outcome,
        })
    return sorted(picks, key=lambda p: -p["edge"])


def chain(picks: list[dict]) -> list[dict]:
    kept, _ = one_side_per_game(picks)
    floored, _ = above_floor(kept)
    rungs, _ = best_rung_per_question(floored)
    selected, _ = cap_per_game(rungs)
    return selected


def guard(picks: list[dict]) -> list[dict]:
    """H1: drop a whole game question when any of its candidates' edges exceed 0.15."""
    flagged = {
        (p["game_id"], SIDE_FAMILIES.get(p["market"]))
        for p in picks
        if p["edge"] > GUARD_EDGE and SIDE_FAMILIES.get(p["market"]) in MARGIN_TOTAL
    }
    return [p for p in picks if (p["game_id"], SIDE_FAMILIES.get(p["market"])) not in flagged]


def consensus_away_lines(ledger: pd.DataFrame) -> dict:
    spread = ledger[(ledger["market"] == "spread") & (ledger["selection"].str.lower() == "away")]
    return spread.groupby("game_id")["line"].median().to_dict()


def is_road_tail(pick: dict, consensus: dict) -> bool:
    if pick["market"] != "alternate_spread" or pick["selection"] != "away":
        return False
    base = consensus.get(pick["game_id"])
    if base is None or pick["line"] is None or np.isnan(base):
        return False
    return pick["line"] <= base - TAIL_POINTS


def summary(picks: list[dict]) -> dict:
    if not picks:
        return {"bets": 0, "games": 0, "units": 0.0, "roi": 0.0, "low": 0.0, "high": 0.0}
    frame = pd.DataFrame(picks)
    per_game = frame.groupby("game_id").agg(units=("profit", "sum"), bets=("profit", "size"))
    units, bets = per_game["units"].sum(), per_game["bets"].sum()
    roi = units / bets
    g = len(per_game)
    resid = per_game["units"] - roi * per_game["bets"]
    se = np.sqrt(g / max(g - 1, 1) * (resid ** 2).sum()) / bets
    return {"bets": int(bets), "games": int(g), "units": float(units), "roi": float(roi),
            "low": float(roi - 1.96 * se), "high": float(roi + 1.96 * se)}


def paired(variant: list[dict], baseline: list[dict]) -> dict:
    games = sorted({p["game_id"] for p in baseline})
    def units(picks):
        s = pd.DataFrame(picks).groupby("game_id")["profit"].sum() if picks else pd.Series(dtype=float)
        return s.reindex(games, fill_value=0.0)
    diff = units(variant) - units(baseline)
    g = len(diff)
    se = diff.std(ddof=1) / np.sqrt(g) if g > 1 else 0.0
    return {"games": g, "units": float(diff.sum()), "per_game": float(diff.mean()),
            "low": float(diff.mean() - 1.96 * se), "high": float(diff.mean() + 1.96 * se)}


def fmt(s: dict) -> str:
    return (f"| {s['bets']:,} | {s['games']:,} | {s['units']:+.2f} | {s['roi']:+.1%} | "
            f"{s['low']:+.1%} to {s['high']:+.1%} |")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", type=Path, required=True)
    args = parser.parse_args(argv)

    ledger = pd.read_csv(args.ledger)
    ledger = ledger[ledger["outcome"].isin(["won", "lost", "push"])]
    if ledger.empty:
        print("No settled rows.")
        return 2

    every = candidates(ledger)
    baseline = chain(every)
    guarded = chain(guard(every))
    consensus = consensus_away_lines(ledger)
    tail_cut = [p for p in baseline if not is_road_tail(p, consensus)]

    # Diagnostic: every road tail rung, one row per game and rung, best price.
    rungs = ledger[(ledger["market"] == "alternate_spread")
                   & (ledger["selection"].str.lower() == "away")].copy()
    rungs["base"] = rungs["game_id"].map(consensus)
    rungs = rungs[rungs["base"].notna() & (rungs["line"] <= rungs["base"] - TAIL_POINTS)]
    rungs["implied"] = rungs["american_odds"].map(american_to_implied)
    per_rung = rungs.groupby(["game_id", "line"]).agg(
        model=("model_probability", "first"), implied=("implied", "median"),
        won=("outcome", lambda s: float((s == "won").iloc[0])))
    diagnostic = {"rungs": int(len(per_rung)), "games": int(per_rung.index.get_level_values(0).nunique()),
                  "model": float(per_rung["model"].mean()) if len(per_rung) else None,
                  "implied": float(per_rung["implied"].mean()) if len(per_rung) else None,
                  "realised": float(per_rung["won"].mean()) if len(per_rung) else None}

    results = {
        "ledger_rows": int(len(ledger)),
        "games": int(ledger["game_id"].nunique()),
        "first_kickoff": str(ledger["commence_time"].min())[:10],
        "last_kickoff": str(ledger["commence_time"].max())[:10],
        "baseline": summary(baseline),
        "h1_guard": summary(guarded),
        "h1_dropped": summary([p for p in baseline if p not in guarded]),
        "h1_paired": paired(guarded, baseline),
        "h2_tail_cut": summary(tail_cut),
        "h2_dropped": summary([p for p in baseline if is_road_tail(p, consensus)]),
        "h2_paired": paired(tail_cut, baseline),
        "h2_diagnostic": diagnostic,
    }
    results["h1_ships"] = results["h1_paired"]["units"] > 0
    results["h2_ships"] = results["h2_paired"]["units"] > 0

    def verdict(key):
        p = results[f"{key}_paired"]
        body = (f"paired difference {p['units']:+.2f} units over {p['games']} games, "
                f"{p['low']:+.3f} to {p['high']:+.3f} per game. ")
        if results[f"{key}_ships"]:
            return body + "Clears the pre-registered bar; it removes picks, so this is betting less, which loses less, unless the trimmed card's own interval excludes zero on the winning side."
        return body + "Does not clear the pre-registered bar. Nothing ships."

    d = diagnostic
    lines = [
        "# Card trims on the card's own frozen prices (model-review-2026-12-02)",
        "",
        "Pre-registered in `docs/preregistered_card_trims.md` before this ran. "
        f"{results['ledger_rows']:,} settled forward-ledger rows over {results['games']:,} games, "
        f"kickoffs {results['first_kickoff']} to {results['last_kickoff']}. One unit risked per pick, "
        "best price per rung, intervals clustered by game. No credits spent.",
        "",
        "| | Bets | Games | Units | ROI | 95% (by game) |",
        "|:--|--:|--:|--:|--:|:--|",
        "| Baseline card " + fmt(results["baseline"]),
        "| H1 guard (drop question above 15% edge) " + fmt(results["h1_guard"]),
        "| Dropped by H1 " + fmt(results["h1_dropped"]),
        "| H2 road tail cut (away alt spread 10+ past consensus) " + fmt(results["h2_tail_cut"]),
        "| Dropped by H2 " + fmt(results["h2_dropped"]),
        "",
        f"**H1:** {verdict('h1')}",
        "",
        f"**H2:** {verdict('h2')}",
        "",
        "Diagnostic (decides nothing): road alternate-spread rungs 10+ points past the consensus, "
        f"{d['rungs']:,} rungs over {d['games']:,} games"
        + (f": model {d['model']:.3f}, median book implied {d['implied']:.3f}, realised {d['realised']:.3f}."
           if d["rungs"] else "."),
        "",
        "Every interval that includes zero is **no demonstrated edge**.",
    ]
    text = "\n".join(lines) + "\n"
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUTS_DIR / "card_trims.md").write_text(text)
    (OUTPUTS_DIR / "card_trims.json").write_text(json.dumps(results, indent=2, default=float) + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
