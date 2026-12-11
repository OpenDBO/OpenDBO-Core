# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SM_GetAABB.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/SM_GetAABB.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from isectormethod import *  # noqa: F403 (it is fine)


class CSM_GetAABB(ISectorMethod):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def CheckSector(self, _pFileMemPos) -> "RwBool":
        return True
    def DestroySelfRetMap(self) -> "RwBool":
        return True
    def Analyze(self, _SectorIdx) -> "RwBool":
        return True
    def GetAnalysis(self) -> "VOID":
        return None
    def Execute(self, _SMETI) -> "RwBool":
        return True
    def Report(self) -> "RwBool":
        return True
