# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLWorldState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLWorldState.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlPLObject = object  # forward declaration (python: "what is a forward declaration")

class CNtlPLWorldState:
    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def Terminate(self) -> None: ...

    def InitSpace(self) -> None: ...

    def Update(self, vPos) -> None: ...

    def GetActiveMiniIndoor(self) -> "CNtlPLObject": ...

    # protected:  (we are all consenting adults here)
    def UpdateSpace(self, vPos) -> None: ...

    # public:  (we are all consenting adults here)
    self.eActiveWorldType: "RwUInt32" = None
    self.pActiveMiniIndoor: "CNtlPLObject" = None
    self.pActiveMiniIndoorNew: "CNtlPLObject" = None

# RESTURN : TRUE(내부), FALSE(외부)
def GetNtlWorldSpace(pvPos, ppPLEntity, pfDist) -> "RwBool": ...

# Evnet Check
def CheckEventsWorldEffectChanged(Msg) -> "RwBool": ...
def CheckEventsWorldEffectChangedWithOutDelay(Msg) -> "RwBool": ...
