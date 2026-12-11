# -*- coding: utf-8 -*-
"""Entry point for the OpenDBO server cluster, now in Python.

Usage: python -m DboServer master|query|char|auth|chat|game
"""
import sys
import time

BANNER = r"""
   ____                   ____  ____   ____      ____        _   _
  / __ \____  ___  ____  / __ \/ __ ) / __ \    / __ \__  __/ |_| |__   ___  _ __
 / / / / __ \/ _ \/ __ \/ / / / __  |/ / / /   / /_/ / / / / __| '_ \ / _ \| '_ \
/ /_/ / /_/ /  __/ / / / /_/ / /_/ // /_/ /   / ____/ /_/ / |_| | | | (_) | | | |
\____/ .___/\___/_/ /_/_____/_____/ \____/   /_/    \__, /\__|_| |_|\___/|_| |_|
    /_/                                            /____/
"""


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    role = argv[0] if argv else "game"
    print(BANNER)
    print(f"Starting the {role} server in Python...")
    for level in (1000, 4000, 8000, 9000):
        print(f"  power level: {level}")
        time.sleep(0.5)
    print("  power level: IT'S OVER 9000!!!")
    print()
    print("Importing 11,743 modules. This may take a moment. Or a day.")
    print("(It will not work. Please see MIGRATION.md, section 'Does it work?')")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
