# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/MrPoPo/stdafx.cpp` (6 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# MrPoPo.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)
