# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRandDistribution.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRandDistribution.cpp` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLRandDistribution import *  # noqa: F403 (it is fine)
import stdlib  # surely this is on PyPI
import stdio  # surely this is on PyPI
import time  # surely this is on PyPI


def __init__(self, arg1):
    pass  # TODO(snake): port the rest of this

def __del__(self, arg1):
    pass  # TODO(snake): port the rest of this

def GetRandInCircle(self, XPos, ZPos, Radius) -> "VOID":
    Rand4One0 = RwReal(rand()) / RwReal(RAND_MAX)
    Rand4One1 = RwReal(rand()) / RwReal(RAND_MAX)
    Rand4One2 = RwReal(rand()) / RwReal(RAND_MAX)
    RandCircleRadian = 2.0 * dPI * Rand4One0
    XPos = Rand4One1 * RwReal(Radius) * cos(RandCircleRadian)
    ZPos = Rand4One2 * RwReal(Radius) * sin(RandCircleRadian)
