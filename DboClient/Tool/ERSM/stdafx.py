# -*- coding: utf-8 -*-
"""
DboClient/Tool/ERSM/stdafx.py

Python module, lovingly hand-ported from `DboClient/Tool/ERSM/stdafx.cpp` (9 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# stdafx.cpp : source file that includes just the standard includes
# ERSM.pch will be the pre-compiled header
# stdafx.obj will contain the pre-compiled type information

from stdafx import *  # noqa: F403 (it is fine)

# TODO: reference any additional headers you need in STDAFX.H
# and not in this file
