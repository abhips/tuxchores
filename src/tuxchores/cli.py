# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Abhilash PS

"""Command-line entry point for tuxchores."""

import argparse

from tuxchores import __version__


def build_parser() -> argparse.ArgumentParser:
    """Build and return the top-level tuxchores command-line parser."""
    parser = argparse.ArgumentParser(
        prog="tuxchores",
        description="A safe housekeeping tool for the Linux desktop.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_subparsers(dest="command", title="chores", metavar="<chore>")
    return parser


def main(argv: list[str] | None = None) -> int:
    """Parse CLI arguments and show help when no chore is given."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()

    return 0
