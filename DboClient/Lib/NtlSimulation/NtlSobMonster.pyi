# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobMonster.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobMonster.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobMonster.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 10. 31
# Abstract		: Simulation monster object
#
# Desc         :
#

# #ifndef __NTL_SOB_MONSTER_H__  (preprocessor? i barely know her)
__NTL_SOB_MONSTER_H__ = True

from NtlSobFeelingActor import *  # noqa: F403 (it is fine)
from NtlBuffContainer import *  # noqa: F403 (it is fine)

CNtlBeCharData = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobMonster(CNtlSobFeelingActor):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def CreateFSM(self) -> "CNtlFSMLayer": ...
    def HandleEvents(self, pMsg) -> None: ...

    # control data station
    def GetBehaviorData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    # 이벤트 처리
    def OnEventBotCautionNfy_Handler(self, pMsg) -> None: ...  #/< 선공몹이 캐릭터를 발견했을때
    def OnEventBotHelpMeNfy_Handler(self, pMsg) -> None: ...  #/< 몹이 주위몹에게 도움을 요청할때

    # scan range shown around the mob (patrol robots), configured in the common config table
    def CreateScanRangeEffect(self, bAlert) -> None: ...
    def DeleteScanRangeEffect(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_pBeData: "CNtlBeCharData" = None
    /** character behavior data */
    self.m_pScanRangeEffect: "CNtlPLEntity" = None


def GetBehaviorData(self) -> None:
    return void(m_pBeData)


# #endif
