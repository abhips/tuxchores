<p align="center">
  <img src="assets/tuxchores.png" width="160" alt="tuxchores logo: a broom sweeping a terminal window inside a shield">
</p>

<h1 align="center">tuxchores</h1>

<p align="center">A safe housekeeping tool for the Linux desktop.</p>

> **Status:** early development. The chores below are planned and being
> built one at a time.

## Why

Every Linux desktop slowly collects clutter. The Downloads folder fills with
installers and PDFs you opened once. The disk is suddenly 95% full and you
can't tell why. Package caches, old kernels and leftover Snap revisions pile
up. Forgotten `node_modules` and virtual environments from old projects eat
gigabytes. Logs grow without limit.

None of these jobs is hard, but each one means remembering the right command,
checking what it will touch, and hoping you don't delete something you need.
So they get put off.

`tuxchores` turns each of these chores into a single, predictable command.

## How it works

Each chore follows the same three steps:

1. **Look.** It inspects your system and reports what it found: which files,
   how much space, what could be cleaned up.
2. **Preview.** It shows exactly what it would change. Nothing is touched.
3. **Apply.** Only when you add `--apply` does it make the changes, and then
   it prints a summary of what it did.

```console
$ tuxchores downloads
Would move 42 files (1.3 GB):
  Documents/   18 files
  Images/      15 files
  Installers/   9 files
Run again with --apply to move them.
```

## Safety first

Housekeeping tools touch your personal files, so `tuxchores` is careful by
design:

- **Preview by default.** Nothing changes until you pass `--apply`.
- **Nothing is deleted outright.** Files go to the desktop Trash or a holding
  folder, so you can always get them back.
- **Nothing is overwritten.** Name clashes become `file (1).pdf`.
- **Everything can be undone.** Moves and renames are logged, and
  `--undo` reverses the last run.
- **No surprise `sudo`.** When a fix needs root, `tuxchores` prints the exact
  command for you to review and run yourself.
- **Stays in its lane.** It only works inside the folders you point it at and
  never follows links out of them.

## Who it's for

- Desktop and laptop Linux users who want a tidy machine without memorising
  a dozen commands.
- Developers whose disks fill up with build output, caches and old project
  environments.
- Anyone who would rather check a preview than trust a cleanup script blindly.

Debian and Ubuntu are supported first, with Fedora and Arch to follow.

## What it isn't

- **Not a system optimiser.** It doesn't tweak kernels, services or
  performance settings.
- **Not a server tool.** It's built for personal desktop and laptop use.
- **Not magic.** Every chore is a small, readable module that does one thing
  you can easily verify.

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

## License

Copyright (C) 2026 Abhilash PS

`tuxchores` is free software: you can redistribute it and/or modify it under
the terms of the GNU General Public License as published by the Free Software
Foundation, either version 3 of the License, or (at your option) any later
version. See [LICENSE](LICENSE) for the full text.

The name "tuxchores" refers to this project. Forks are welcome under the
license, but please give them a different name.
