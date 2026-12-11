# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SectorMethodImp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SectorMethodImp.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from ISectorMethodContainer import *  # noqa: F403 (it is fine)


class CSectorMethodImp(ISectorMethodContainer):
    # public:  (we are all consenting adults here)
    def __init__(self, _MethodStyle): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def Analyze(self) -> "RwBool": ...
    def Execute(self) -> "RwBool": ...
    def Report(self) -> "RwBool": ...
