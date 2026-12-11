# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlBehaviorCharSwimmingMove.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlBehaviorCharSwimmingMove.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlBehaviorCharMove import *  # noqa: F403 (it is fine)

class CNtlBehaviorCharSwimmingMove(CNtlBehaviorCharMove):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        def DECLEAR_BEHAVIOR_FACTROY(self, arg1):
            pass  # TODO(snake): port the rest of this

            # protected:  (we are all consenting adults here)

    # move stuff
    self.m_MoveStuff: "SMoveStuff" = None
    self.m_sHStuff: "SWorldHeightStuff" = None
    /** world height stuff */

    self.m_pPLSwimFront: "CNtlPLEntity" = None
    self.m_pPLSwimBack: "CNtlPLEntity" = None

    # possible 변화 check
    self.m_fPosChangeTime: "RwReal" = None
    self.m_byPosChangeCnt: "RwUInt8" = None
    self.m_vChangeOldPos: "RwV3d" = None

    # collision
    self.m_byCollMoveImpossCnt: "RwUInt8" = None  # collision move impossible count

    # protected:  (we are all consenting adults here)

    def SetTransform(self) -> None: ...
    def SetAnim(self) -> None: ...
    def SetPathNode(self) -> None: ...

    def IsInMoveRound(self) -> "RwBool": ...
    def IsInDestMoveRound(self) -> "RwBool": ...

    def CreateSwimFrontEffect(self) -> None: ...
    def CreateSwimBackEffect(self) -> None: ...

    def DestroySwimFrontEffect(self) -> None: ...
    def DestroySwimBackEffect(self) -> None: ...

    # position 변화 check
    def LimitPositionChangeCheck(self, fElapsed) -> None: ...

    def UpdateDirectionMove(self, fElapsed) -> "RwBool": ...
    def UpdateLocationMove(self, fElapsed) -> "RwBool": ...
    def UpdateTargetMove(self, fElapsed) -> "RwBool": ...  #/< 물에서 타겟을 따라갈때

    def UpdateSwimEffect(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self) -> None: ...
    def Exit(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> "RwUInt32": ...
    def UpdateData(self) -> None: ...
