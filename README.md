# tuxchores

Small, safe scripts for the everyday chores of running a Linux machine:
a messy `~/Downloads`, a disk that filled up without explanation,
package-manager leftovers, forgotten `node_modules`, and similar.

## Principles

- **One script, one problem.**
- **Preview first:** every script reports or dry-runs by default. Nothing
  changes until you pass `--apply`.
- **Nothing is lost:** files go to the Trash or a holding folder, never
  overwritten, and moves and renames are logged so you can undo them.
- **No surprise `sudo`:** if a fix needs root, the script tells you the
  exact command instead of running it.

## Scripts

| Problem | Command | Status |
|---|---|---|
| Messy `~/Downloads` | `downloads-cleaner` | planned |
| Where did my disk go? | `disk-report` | planned |
| Package-manager leftovers | TBD | planned |
| Stale project junk (`node_modules`, `.venv`, …) | TBD | planned |
| Machine health check | TBD | planned |

The full backlog is in [TODO.md](TODO.md).

## Requirements

- Linux (Debian/Ubuntu first; Fedora and Arch planned)
- Python 3.11+
- [uv](https://docs.astral.sh/uv/) for development

## Development

```bash
uv run --with pytest pytest -q   # run tests
ruff format && ruff check --fix  # format and lint
```
