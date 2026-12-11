# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventDojoPalette.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventDojoPalette.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlHistoryController import *  # noqa: F403 (it is fine)

from NtlPLDojo import *  # noqa: F403 (it is fine)

class CUpdateEventDojoPalette:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def UpdateDojoPalette(self) -> None: ...
    def RenderDojoPalette(self) -> None: ...

    def DeleteDojoPaletteDummies(self) -> None: ...

    def RenderDisplayInfoDojoPalette(self, pRtCharSet, iWindowWidth, iWindowHeight) -> None: ...

    def GetCurDojo(self) -> "CNtlPLDojo": ...

    # private:  (we are all consenting adults here)
    list m_vecSelected
    self.m_pBrushSelection: "CNtlWorldBrush" = None
