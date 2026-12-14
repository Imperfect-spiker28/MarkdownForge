# MarkdownForge Architecture

## Source Modules

- `src/markdownforge/__init__.py`
- `src/markdownforge/cli.py`
- `src/markdownforge/engine.py`

## Design Principles
- Zero external runtime dependencies (Python standard library only where applicable).
- Deterministic exit codes (`0` pass, non-zero fail) for CI/CD integration.
- Machine-readable JSON output alongside human-readable terminal summaries.
