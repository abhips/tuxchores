# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Abhilash PS

"""Allow running tuxchores with ``python -m tuxchores``."""

from tuxchores.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
