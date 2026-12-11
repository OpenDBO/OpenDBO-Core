# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobTriggerObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobTriggerObject.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobTriggerObject.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 16
# Abstract		: Simulation trigger object
#
# Desc         : trigger가 설정되어 있는 object 대해 기능을 제공해주며,
# 서버와 동기를 이룬다.
# handle은 일반적인 simulation object 방식처럼 서버에 의한 handle
# 할당 방식이 아니라, 서버와 클라이언트간의 동일한 알고리즘을
# 사용하여, 클라이언트 자체적으로 handle을 할당한다.

# #ifndef __NTL_SOB_TRIGGEROBJECT_H__  (preprocessor? i barely know her)
__NTL_SOB_TRIGGEROBJECT_H__ = True

from NtlSobActor import *  # noqa: F403 (it is fine)

SNtlEventTObjectUpdateState = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class SNtlSobTriggerObjectState:
    self.byMainState: "RwUInt8" = None
    self.bySubState: "RwUInt8" = None

class CNtlSobTriggerObject(CNtlSobActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    self.m_fTime: "RwReal" = None
    self.m_byQuestMark: "RwUInt8" = None
    self.m_bActiveQuestMark: "RwBool" = None
    self.m_tID: "RwUInt16" = None

    # 트리거 오브젝트의 상태
    self.m_byStateType: "RwUInt8" = None
    self.m_sPreState: "SNtlSobTriggerObjectState" = None
    self.m_sCurState: "SNtlSobTriggerObjectState" = None

    # protected:  (we are all consenting adults here)

    def QeustMarkCheck(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, arg1): ...
    def __del__(self, arg1): ...

    def Create(self, arg1) -> "RwBool": ...
    def Destroy(self, arg1) -> None: ...

    def CreateFSM(self) -> "CNtlFSMLayer": ...

    def CreateSobInfluence(self) -> "CNtlSobInfluence": ...

    def Update(self, fElapsed) -> None: ...

    def HandleEvents(self, pMsg) -> None: ...

    def SetDirection(self, pDir) -> None: ...

    # public:  (we are all consenting adults here)

    def CanClicked(self) -> "RwBool": ...

    def IsScouterObject(self) -> "RwBool": ...

    def IsTLQObject(self) -> "RwBool": ...

    def IsPIDObject(self) -> "RwBool": ...

    def IsDojoSealObject(self) -> "RwBool": ...

    def ActiveQuestMark(self, bQuestMark) -> None: ...

    def ShowTOForSCT(self, bShow) -> "RwBool": ...

    def GetCurrentTriggerObject(self) -> "SNtlSobTriggerObjectState":
        return m_sCurState

    # protected:  (we are all consenting adults here)

    def InitState(self) -> None: ...
    def UpdateState(self, pSobTObjUpdateState) -> None: ...

    def PlayClickSound(self) -> None: ...

# #endif
