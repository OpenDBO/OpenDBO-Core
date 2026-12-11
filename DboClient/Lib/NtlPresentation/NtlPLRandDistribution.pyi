# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLRandDistribution.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLRandDistribution.h` (16 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


dPI = (3.1415926535)


class CNtlPLRandDistribution:
    # public:  (we are all consenting adults here)
    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    # public:  (we are all consenting adults here)
    def GetRandInCircle(self, XPos, ZPos, Radius) -> "VOID": ...
