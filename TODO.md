# TODO

**Scope:** a personal toolkit of small scripts, each fixing one everyday
annoyance that Linux/Unix users run into (e.g. a messy `~/Downloads`).

## Rules for every script

- **One script, one problem.** No merged CLI or framework until there are several scripts.
- **Safe by default:** report / dry-run first, `--apply` to act.
- **Never delete outright:** move to Trash (`gio trash` / `~/.local/share/Trash`) or a holding folder; never overwrite.
- **Readable output:** a short summary of what was found and what changed.
- **Debian/Ubuntu first**, then Fedora and Arch where package managers differ.
- **Each script ships with** a `pyproject.toml` console command (or a plain shell script), tests, and a README line.

## Setup

- [ ] `pyproject.toml` with `uv`, `ruff` and `pytest` configured
- [ ] One command that runs lint and tests
- [ ] Extract the shared safety code (dry-run, collision-safe move, trash, undo log) once the third script needs it

## First five (start here)

- [ ] **1. Messy `~/Downloads`**: `downloads-cleaner` (port from `/work/Work/Tools/Scripts/automation/`)
  - [ ] Config file for buckets (`~/.config/downloads-cleaner.toml`)
  - [ ] `--older-than 30d`
  - [ ] Undo log
- [ ] **2. Where did my disk go?**: biggest folders + usual suspects (`~/.cache`, old logs, Trash, Docker), with the space each would free
- [ ] **3. Package leftovers**: unused packages, old kernels, apt/dnf/pacman cache, old Snap and Flatpak revisions
- [ ] **5. Stale project junk**: `node_modules`, `.venv`, `__pycache__`, build dirs in projects untouched for N months
- [ ] **8. Health check**: disk nearly full, failed systemd units, pending updates, SMART warnings, in one readable report

## Backlog

### Disk and clutter
- [ ] 4. Duplicate files across folders (hash, then review list, then move duplicates to Trash)
- [ ] 6. Journal and log files growing without limit (`journalctl --vacuum-*`, rotated logs)
- [ ] 7. Cluttered `~/`: stray dotfiles, screenshots, temp files

### System health
- [ ] 9. What's hogging CPU / RAM, as a readable summary
- [ ] 10. Why is boot slow (`systemd-analyze blame` / `critical-chain` summary)
- [ ] 11. Zombie processes and leftover background jobs

### Setup and config
- [ ] 12. Back up dotfiles and restore them on a new machine
- [ ] 13. Save and reinstall the package list after a fresh install
- [ ] 14. Find and fix broken symlinks
- [ ] 15. Fix files owned by root inside `$HOME`
- [ ] 16. Clean `$PATH`: duplicates and folders that no longer exist

### Daily friction
- [ ] 17. Batch rename files (start from `book-renamer` in `/work/Work/Tools/Scripts/`)
  - [ ] Generalise: spaces, odd characters and case for any files
  - [ ] Read title, author and year from PDF/EPUB metadata
  - [ ] Drop duplicate tags that differ only in case (`[Ml, ML]`)
- [ ] 18. Clean old screenshots and screen recordings
- [ ] 19. Prune shell history (duplicates, accidentally typed secrets)
- [ ] 20. What's listening on my ports
- [ ] 21. Wi-Fi / DNS stopped working: diagnose and suggest the fix
- [ ] 22. Scheduled backup that verifies itself

### Developer machines
- [ ] 23. Stale git branches; repos with unpushed or uncommitted changes
- [ ] 24. Docker disk usage (dangling images, volumes, build cache)
- [ ] 25. Scattered Python / Node versions and virtualenvs
