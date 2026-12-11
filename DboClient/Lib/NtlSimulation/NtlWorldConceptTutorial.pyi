# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlWorldConceptTutorial.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlWorldConceptTutorial.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

# share
from NtlTimeQuest import *  # noqa: F403 (it is fine)

# simulation
from NtlWorldConceptController import *  # noqa: F403 (it is fine)
from DboTLSystem import *  # noqa: F403 (it is fine)
from DboTLConditionCheck import *  # noqa: F403 (it is fine)

#
# \ingroup NtlSimulation
# \brief Tutorial시의 제어 클래스
# \date 2007-07-20
# \author avooo
# TMQ와 동일한 클라이언트 상태를 유지한다
class CNtlWorldConceptTutorial(CNtlWorldConceptController):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsedTime) -> None: ...
    def IsEnableAction(self, eAction) -> "RwBool": ...
    def HandleEvents(self, pMsg) -> None: ...

    def BeforeLoadingDirect(self) -> None: ...
    def AfterLoadingDirect(self) -> None: ...

    def IsBeforeLoadingDirect(self) -> "RwBool": ...
    def IsAfterLoadingDirect(self) -> "RwBool": ...
    def CanMouseInput(self, byType) -> "RwBool": ...
    def CanKeybaordInput(self, byType) -> "RwBool": ...
    def CanAttack(self, byType) -> "RwBool": ...
    def IsDisableMinimap(self) -> "RwBool": ...
    def IsStepSkipping(self) -> "RwBool": ...

    def SetTMQState(self, eState) -> None: ...
    def SetTMQState_from_Cleint(self, byState) -> None: ...  # 클라이언트 자체적으로 상태를 변경한다

    def NotifyTMQStateUpdate(self) -> None: ...
    def GetTMQState(self) -> "eTIMEQUEST_GAME_STATE": ...

    def NextStep(self) -> None: ...

    def LoadScript(self) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    self.m_byTMQState: "RwUInt8" = None
    self.m_bDisableMinimap: "RwBool" = None

    self.m_pTLSystem: "CDboTLSystem" = None
    self.m_pConditionCheck: "CDboTLConditionCheck" = None

def GetTMQState(self) -> "eTIMEQUEST_GAME_STATE":
    return m_byTMQState
