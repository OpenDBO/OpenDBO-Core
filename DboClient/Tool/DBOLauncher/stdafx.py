# -*- coding: utf-8 -*-
"""
DboClient/Tool/DBOLauncher/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/DBOLauncher/stdafx.cpp` (8 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# DBOLauncher.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)
