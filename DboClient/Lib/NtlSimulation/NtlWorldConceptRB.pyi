# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptRB.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptRB.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldConceptController import *  # noqa: F403 (it is fine)

#
# \ingroup NtlSimulation
# \brief Control class in normal state (do not control anything)
# \date 2007-06-14
# \author peessi

class CNtlWorldConceptRB(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...
    def ChangeState(self, eState) -> None: ...
    def ChangeRBState(self, eRBState) -> None: ...

    def IsEnableAction(self, eAction) -> "RwBool": ...

    def IsMoveableArea(self, pActor, pPos, pDestPos) -> "RwBool": ...

    def CanUseSkill(self, hSerialID, uiResultCode) -> "RwBool": ...

    def IsRingOut(self, hSerialID) -> "RwBool": ...

    def GetRBState(self, arg1) -> "RwInt32":
        return m_eRBState

    def SetFirstMatchStart(self, bFlag) -> None:
        m_bFirstMatchStart = bFlag
    def IsFirstMatchStart(self) -> "bool":
        return m_bFirstMatchStart


    # private:  (we are all consenting adults here)
    def ResetCamera(self, arg1) -> None: ...

    def UpdateState_None(self, fElapsed) -> None: ...
    def UpdateState_Wait(self, fElapsed) -> None: ...
    def UpdateState_Direction(self, fElapsed) -> None: ...
    def UpdateState_Stage_Ready(self, fElapsed) -> None: ...
    def UpdateState_Stage_Run(self, fElapsed) -> None: ...
    def UpdateState_Stage_Finish(self, fElapsed) -> None: ...
    def UpdateState_Boss_Direction(self, fElapsed) -> None: ...
    def UpdateState_Boss_Ready(self, fElapsed) -> None: ...
    def UpdateState_Boss_Run(self, fElapsed) -> None: ...
    def UpdateState_Boss_Finish(self, fElapsed) -> None: ...
    def UpdateState_End(self, fElapsed) -> None: ...

    def void(self, fElapsed): ...

    @dataclass  # was a struct
    class stMemberInfo:
        self.hSerial: "SERIAL_HANDLE" = None

    self.m_eRBState: "RwInt32" = None
    self.m_bFirstMatchStart: "bool" = None
