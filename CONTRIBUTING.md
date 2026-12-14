# Contributing

```bash
pip install -r requirements-dev.txt
ruff check . && ruff format --check dsa tests benchmarks
python -m pytest -q --cov=dsa       # gate 85% (measured ~97%)
python benchmarks/bench.py
python -m build && twine check dist/*
```

Conventions: every new algorithm ships with docstring complexity, edge-case
and oracle/property tests, and a BDD scenario when user-visible via CLI/UI.
Inputs are never mutated unless documented. No new runtime dependencies
without justification (stdlib-first is a design goal). GPL-3.0.
