"""The crafting knowledge base stays consistent: links resolve, named tools and recipes exist."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from mcp import Client

from poe_craft_mcp.config import Config
from poe_craft_mcp.server import build_server

ROOT = Path(__file__).resolve().parents[1]
KNOWLEDGE = ROOT / "knowledge"
PAGES = sorted(KNOWLEDGE.rglob("*.md")) + [ROOT / "CLAUDE.md"]
LINK = re.compile(r"\]\(([^)\s]+)\)")
TOOL_CALL = re.compile(r"`([a-z_]+)\(")
TOOL_NAME = re.compile(r"`((?:get|list|price|mod|evaluate|rank|cluster)_[a-z_]+)`")
RECIPE_ID = re.compile(r"`([a-z0-9]+(?:-[a-z0-9]+){2,})`")


def _local_links(page: Path) -> list[str]:
    links = LINK.findall(page.read_text(encoding="utf-8"))
    return [link for link in links if not link.startswith(("http://", "https://", "#"))]


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.relative_to(ROOT).as_posix())
def test_local_links_resolve(page: Path) -> None:
    for link in _local_links(page):
        target = (page.parent / link.split("#", 1)[0]).resolve()
        assert target.exists(), f"{page.name}: broken link {link}"


def test_every_page_is_indexed() -> None:
    index = (KNOWLEDGE / "README.md").read_text(encoding="utf-8")
    for page in KNOWLEDGE.rglob("*.md"):
        if page.name != "README.md":
            assert page.relative_to(KNOWLEDGE).as_posix() in index, f"{page} missing from index"


async def test_named_tools_exist(config: Config) -> None:
    async with Client(build_server(config)) as client:
        registered = {tool.name for tool in (await client.list_tools()).tools}
    named: set[str] = set()
    for page in PAGES:
        text = page.read_text(encoding="utf-8")
        named |= set(TOOL_CALL.findall(text)) | set(TOOL_NAME.findall(text))
    assert {"rank_crafts", "price_trade_query", "mod_odds", "get_prices"} <= named
    unknown = named - registered
    assert not unknown, f"knowledge base names tools that don't exist: {unknown}"


def test_named_recipes_exist() -> None:
    recipe_ids = {p.stem for p in (ROOT / "recipes").glob("*.yaml")}
    text = (KNOWLEDGE / "strategies" / "profit-crafts.md").read_text(encoding="utf-8")
    named = set(RECIPE_ID.findall(text))
    assert named, "the catalogue should name the shipped recipes"
    assert named <= recipe_ids, f"unknown recipes: {named - recipe_ids}"
