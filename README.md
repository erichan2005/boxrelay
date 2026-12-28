# boxrelay

A reliable, cost-controlled event and webhook delivery platform. Work in progress.

The engine is generic. The demo workload is a simulated Pokémon PC / HOME box-transfer
feed (`scripts/sim_pc.py`) delivered to a small chaos receiver that can be told to fail.

## Development

```
uv sync
uv run pytest
uv run ruff check
```

## Disclaimer

This is an unofficial fan simulation built for learning. It is not affiliated with,
endorsed by, or connected to Nintendo, Game Freak, Creatures Inc. or The Pokémon Company.
It uses no official assets, APIs or game data, and does not interact with any real
Pokémon service.
