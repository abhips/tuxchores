# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Abhilash PS

"""Tests for the tuxchores command-line entry point."""

import pytest

from tuxchores import __version__
from tuxchores.cli import main


def test_version_flag_prints_version(capsys: pytest.CaptureFixture[str]) -> None:
    # Do: call main(["--version"]) inside a block:
    with pytest.raises(SystemExit) as exc_info:
        main(["--version"])

    assert exc_info.value.code == 0
    assert capsys.readouterr().out == f"tuxchores {__version__}\n"


def test_no_chore_prints_help(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    assert "usage: tuxchores" in capsys.readouterr().out
