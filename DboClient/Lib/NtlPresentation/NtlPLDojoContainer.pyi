# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLDojoContainer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLDojoContainer.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlPLEmblemMaker import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class SNtlPLDojoProp:
    def __init__(self):
        iLevel = 1

    self.iLevel: "RwInt32" = None
    self.sEmblem: "sEmblemFactor" = None

class CNtlPLDojoContainer:
    # public:  (we are all consenting adults here)
    MAP_DOJO = dict
    MAP_DOJO_IT = MAP_DOJO.iterator

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Clear(self) -> None: ...

    def SetDojo(self, iID, iLevel, pEmblem) -> None: ...  # iID는 0보다 커야 한다.
    def SetDojo_Level(self, iID, iLevel) -> None: ...  # iID는 0보다 커야 한다.
    def SetDojo_Emblem(self, iID, pEmblem) -> None: ...  # iID는 0보다 커야 한다.
    def GetDojo(self, iID, pEmblemOut) -> "RwBool": ...

    def SetDojoWorld(self, iLevel, pEmblem) -> None: ...
    def SetDojoWorld_Level(self, iLevel) -> None: ...
    def SetDojoWorld_Emblem(self, pEmblem) -> None: ...
    def GetDojoWorld(self, pEmblemOut) -> "RwBool": ...

    def RefreshDojo(self) -> None: ...  # Upgrade 또는 Downgrade Effect도 같이 작동 된다.

    # private:  (we are all consenting adults here)
    self.m_mapDojoContainer: "MAP_DOJO" = None
