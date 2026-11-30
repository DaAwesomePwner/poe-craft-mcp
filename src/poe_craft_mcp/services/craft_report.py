"""JSON views of an `Evaluation`: chaos values with divine equivalents for display only."""

from __future__ import annotations

import dataclasses
from typing import Any

from poe_craft_mcp.engine.profit import expected_attempts, to_divine
from poe_craft_mcp.engine.types import Source
from poe_craft_mcp.envelope import source
from poe_craft_mcp.services.evaluate import Evaluation

MONEY = ("c_base", "c", "c90", "v", "profit", "profit_per_hour")
KB_SOURCE = source("recipe knowledge base")


def divines(values: dict[str, Any], chaos_per_divine: float | None) -> dict[str, Any] | None:
    if not chaos_per_divine:
        return None
    return {k: to_divine(values.get(k), chaos_per_divine) for k in MONEY if k in values}


def summary(ev: Evaluation, chaos_per_divine: float | None) -> dict[str, Any]:
    """Headline numbers (chaos), their divine equivalents and the completeness flag."""
    b = ev.breakdown
    money: dict[str, Any] = {k: getattr(b, k) if b else None for k in MONEY}
    return {
        "id": ev.recipe.id,
        "name": ev.recipe.name,
        "status": ev.recipe.status,
        "evaluable": b is not None,
        "complete": bool(b and b.complete),
        "incomplete_reasons": ev.incomplete_reasons(),
        "rankable": not ev.rank_blockers(),
        "not_rankable_reasons": ev.rank_blockers(),
        "minutes": ev.recipe.minutes,
        **money,
        "roi": b.roi if b else None,
        "p_fail": b.p_fail if b else None,
        "divine": divines(money, chaos_per_divine),
    }


def breakdown_view(ev: Evaluation) -> dict[str, Any] | None:
    """Engine lines: base, steps (attempts, n90, costs), materials (qty, expected qty and
    cost), outcomes (value and contribution) and salvage."""
    b = ev.breakdown
    if b is None:
        return None
    return {
        "base": dataclasses.asdict(b.base) if b.base else None,
        "steps": [dataclasses.asdict(s) for s in b.steps],
        "materials": [dataclasses.asdict(m) for m in b.materials],
        "outcomes": [dataclasses.asdict(o) for o in b.outcomes],
        "salvage": dataclasses.asdict(b.salvage) if b.salvage else None,
    }


def full_report(ev: Evaluation, chaos_per_divine: float | None) -> dict[str, Any]:
    """Summary plus the engine breakdown, every priced input, the step odds and warnings."""
    return {
        **summary(ev, chaos_per_divine),
        "chaos_per_divine": chaos_per_divine,
        "undercut": ev.breakdown.undercut if ev.breakdown else None,
        "breakdown": breakdown_view(ev),
        "inputs": [i.report() for i in ev.inputs],
        "odds": [c.report() for c in ev.chances],
        "warnings": ev.warnings,
    }


RANK_DETAIL = (
    "Compact view: call evaluate_recipe(id) for the full breakdown, every input with its "
    "source URL and age, and the step odds with their weights and assumptions."
)


def compact_inputs(ev: Evaluation) -> list[dict[str, Any]]:
    """Each priced input without URLs or search ids: name, kind, chaos, status, source age."""
    return [
        {
            "name": i.name,
            "kind": i.kind,
            "chaos": i.chaos,
            "status": i.status,
            "source": {
                "name": i.source["name"],
                "age_seconds": None if i.age_seconds is None else round(i.age_seconds, 1),
                "stale": i.stale,
            },
        }
        for i in ev.inputs
    ]


def compact_odds(ev: Evaluation) -> list[dict[str, Any]]:
    """Per repeated step: success chance, where it comes from and the expected attempts."""
    out: list[dict[str, Any]] = []
    for c in ev.chances:
        row: dict[str, Any] = {"step": c.step, "p_success": c.p, "p_source": c.source["name"]}
        if c.details and c.details.get("method"):
            row["method"] = c.details["method"]
        if c.p is not None:
            row["expected_attempts"] = expected_attempts(c.p)
        if c.error:
            row["error"] = c.error
        out.append(row)
    return out


def compact_report(ev: Evaluation, chaos_per_divine: float | None) -> dict[str, Any]:
    """`full_report` without the breakdown, URLs and weight tables, for rankings."""
    b = ev.breakdown
    return {
        **summary(ev, chaos_per_divine),
        "chaos_per_divine": chaos_per_divine,
        "undercut": b.undercut if b else None,
        "inputs": compact_inputs(ev),
        "odds": compact_odds(ev),
        "warnings": ev.warnings,
        "detail": RANK_DETAIL,
    }


def _candidates(evaluations: list[Evaluation], extra: tuple[Source, ...]) -> list[Source]:
    candidates: list[Source] = [KB_SOURCE, *extra]
    for ev in evaluations:
        for i in ev.inputs:
            candidates += i.sources or ([i.source] if i.status == "ok" else [])
        candidates += [c.source for c in ev.chances if c.p is not None]
    return candidates


def collect_sources(
    evaluations: list[Evaluation], *extra: Source, by_url: bool = False
) -> list[Source]:
    """Envelope sources of every input, deduplicated by (name, url); with `by_url`, by url
    alone (sources without one by name), keeping the freshest age, marked stale when any
    duplicate was. Use `oldest_age` for the age of the data actually used."""
    seen: dict[tuple[str, str | None], Source] = {}
    for s in _candidates(evaluations, extra):
        url = s.get("url")
        key = (url, None) if by_url and url else (s["name"], url)
        kept = seen.get(key)
        if kept is None:
            seen[key] = s
        elif by_url:
            freshest = s if _fresher(s, kept) else kept
            seen[key] = {**freshest, "stale": bool(s.get("stale") or kept.get("stale"))}
    return list(seen.values())


def oldest_age(evaluations: list[Evaluation], *extra: Source) -> float | None:
    """Age in seconds of the oldest source behind `evaluations` (None when none has an age)."""
    ages = [
        s["age_seconds"]
        for s in _candidates(evaluations, extra)
        if s.get("age_seconds") is not None
    ]
    return max(ages) if ages else None


def _fresher(a: Source, b: Source) -> bool:
    return a.get("age_seconds") is not None and (
        b.get("age_seconds") is None or a["age_seconds"] < b["age_seconds"]
    )
