# poe-craft-mcp

## Crafting and profit questions

When the user asks about Path of Exile crafting (what to craft, how, odds, profit, prices,
cheap materials, what sells), use the knowledge base in [knowledge/](knowledge/README.md):

1. Follow [knowledge/playbook.md](knowledge/playbook.md) for any profit or "what should I
   craft" question. Every price comes from the `poe-craft` MCP tools in this conversation;
   never quote a remembered price.
2. Explain mechanics and odds from the pages it links. Check
   [knowledge/patch-3.30.md](knowledge/patch-3.30.md) before recommending a method.
3. Recommend only **ranked** crafts (entries `rank_crafts` returns). Crafts documented in the
   knowledge base without a recipe are **candidates**: recipe drafts, listed separately and
   never ranked alongside. Relay the tools' warnings.

## Development

See the README's Development section: `uv run pytest -q`, `uv run ruff check .`,
`uv run ruff format --check .`. Decisions that bind later work are in
[docs/decisions.md](docs/decisions.md).
