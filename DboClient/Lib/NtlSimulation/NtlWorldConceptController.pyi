# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptController.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlWorldConceptDefine import *  # noqa: F403 (it is fine)
#
# \ingroup NtlSimulation
# \brief 각 World Concept들의 상위 클래스
# \date 2007-06-14
# \author agebreak

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

class CNtlWorldConceptController:
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsedTime) -> None: ...  #/< 각 컨셉에 맞는 내용들의 Update처리 함수
    def IsEnableAction(self, eAction) -> "RwBool": ...  #/< Avatar의 Action이 현재 처리 가능한지를 각 컨셉에 따라 판별한다.
    def ChangeState(self, iState) -> None: ...  #/< State 상태를 변경한다.
    def GetState(self) -> "RwInt32":  #/< 현재 State 상태를 반환한다.
        return m_iWorldState

    def BeforeLoadingDirect(self) -> None:
        pass
    def AfterLoadingDirect(self) -> None:
        pass

    def IsBeforeLoadingDirect(self) -> "RwBool":
        return True
    def IsAfterLoadingDirect(self) -> "RwBool":
        return True

    def IsMoveableArea(self, pActor, pPos, pDestPos) -> "RwBool":
        return True
    def IsVisiblePCInCinematic(self, arg1) -> "RwBool":
        return False

    def CanUseSkill(self, hSerialID, uiResultCode) -> "RwBool":
        return True

    def SetConceptType(self, eType) -> None: ...
    def GetConceptType(self) -> "EWorldPlayConcept": ...

    def Pause(self, bPause) -> None: ...
    def IsPause(self) -> "RwBool":
        return m_bPause

    def HandleEvents(self, pMsg) -> None:
        return


    # protected:  (we are all consenting adults here)

    self.m_fStateTime: "RwReal" = None  #/< 각 State에서의 경과된 시간
    self.m_iWorldState: "RwInt32" = None  #/< 현재의 State 상태
    self.m_eType: "EWorldPlayConcept" = None
    self.m_bPause: "RwBool" = None
