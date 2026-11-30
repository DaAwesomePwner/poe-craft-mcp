"""Evaluate one recipe file with live prices, without restarting the MCP server.

Never run by CI or the test suite. It needs the explicit `--live` flag.

Usage:
    uv run python scripts/eval_recipe.py --live recipes/<id>.yaml
    uv run python scripts/eval_recipe.py --live recipes/<id>.yaml --data-dir <dir> --full

Loads the file directly (a draft need not be in the server's recipe folder), prices it like
the `evaluate_recipe` tool and prints the report as JSON: compact by default (money figures,
divine equivalents, per-input chaos/status/age, odds, warnings), `--full` for everything.
`--data-dir` points at a data folder holding `gamedata/` and the cache (default: the config's
`data_dir`), so a worktree without its own export can use another checkout's. Exits 1 when the
file is invalid or the evaluation is incomplete.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from pathlib import Path
from typing import Any

from poe_craft_mcp.clients.ninja import get_ninja
from poe_craft_mcp.clients.ninja_models import NinjaError, divine_chaos
from poe_craft_mcp.config import ConfigError, load_config
from poe_craft_mcp.context import AppContext
from poe_craft_mcp.http.fetch import FetchError
from poe_craft_mcp.recipes.loader import parse_recipe_file
from poe_craft_mcp.services.craft_report import compact_odds, full_report
from poe_craft_mcp.services.evaluate import Evaluation, evaluate_recipe
from poe_craft_mcp.services.recipe_inputs import Pricer

COMPACT_KEYS = (
    "id", "complete", "incomplete_reasons", "rankable", "not_rankable_reasons", "minutes",
    "c_base", "c", "c90", "v", "profit", "profit_per_hour", "roi", "divine", "warnings",
)  # fmt: skip
INPUT_KEYS = ("name", "kind", "chaos", "status", "age_seconds", "listing_count", "error")


def compact(report: dict[str, Any], ev: Evaluation) -> dict[str, Any]:
    out = {k: report[k] for k in COMPACT_KEYS if k in report}
    out["inputs"] = [
        {k: i[k] for k in INPUT_KEYS if i.get(k) is not None} for i in report.get("inputs", [])
    ]
    out["odds"] = compact_odds(ev)
    return out


async def run(path: Path, data_dir: Path | None, config_path: Path | None, full: bool) -> int:
    config = load_config(config_path)
    if data_dir is not None:
        config = config.model_copy(update={"data_dir": data_dir})
    recipe = parse_recipe_file(path)
    print(f"data_dir: {config.data_dir}", file=sys.stderr)
    ctx = AppContext.create(config)
    try:
        ev = await evaluate_recipe(ctx, recipe, Pricer(ctx, {}), config.undercut_pct / 100)
        per_divine: float | None = None
        try:  # degrade like the evaluate_recipe tool: no divine equivalents, a warning
            currency = await get_ninja(ctx).dataset("Currency")
            per_divine = divine_chaos(currency.rows)
        except (FetchError, NinjaError) as exc:
            ev.warnings.append(f"divine equivalents unavailable: {exc}")
        report = full_report(ev, per_divine)
    finally:
        await ctx.aclose()
    print(json.dumps(report if full else compact(report, ev), indent=1, default=str))
    return 0 if report.get("complete") else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("recipe", type=Path, help="recipe YAML file")
    parser.add_argument("--live", action="store_true", help="required: confirm real requests")
    parser.add_argument("--data-dir", type=Path, help="data folder with gamedata/ and the cache")
    parser.add_argument("--config", type=Path, help="config.toml to read")
    parser.add_argument("--full", action="store_true", help="print the full report")
    args = parser.parse_args()
    if not args.live:
        print("eval_recipe.py makes real requests; re-run with --live.", file=sys.stderr)
        return 2
    try:
        return asyncio.run(run(args.recipe, args.data_dir, args.config, args.full))
    except (ConfigError, ValueError) as exc:
        print(f"eval_recipe: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
