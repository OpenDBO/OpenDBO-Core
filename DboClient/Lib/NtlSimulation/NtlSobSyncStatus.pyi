# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobSyncStatus.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobSyncStatus.h` (112 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobSyncStatus.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 11. 16
# Abstract		: Simulation Status object
#
# Desc         : 서버에서 내려주는 damage와 hp/mp/cp 채우기 packet에 동기화 처리에 사용한다.
# 서버에서 먼저 damage를 내려주어도, 공격 animation 동기화로 인하여, 나중에 처리될 수 있다.
# 이런 경우에 current hp를 그대로 actor에 적용한다면, avatar gui hp bar가 들쑥날쑥 이상해
# 보인다. 이런 경우에 animation 동기화 damage 및 hp/mp/cp 처리를 하기 위하여 만들었다.

# #ifndef __NTL_SOB_SYNC_STATUS_H__  (preprocessor? i barely know her)
__NTL_SOB_SYNC_STATUS_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobSyncStatus(CNtlSob):
    # protected:  (we are all consenting adults here)

    self.m_bActive: "RwBool" = None
    self.m_bFinish: "RwBool" = None

    #
    # 생성자
    def __init__(self): ...

    # public:  (we are all consenting adults here)

    #
    # 소멸자
    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def Update(self, fElapsed) -> None: ...


    # public:  (we are all consenting adults here)

    def Active(self) -> None: ...

    def EventGenerator(self) -> None:
        pass

def Active(self) -> None:
    m_bActive = True

#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlSobAttackSyncStatus(CNtlSobSyncStatus):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_fActiveTime: "RwReal" = None
    self.m_fCurrTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def Update(self, fElapsed) -> None: ...

    def ActiveTime(self, fTime) -> None: ...

#/////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////


class CNtlSobDieSyncStatus(CNtlSobSyncStatus):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    self.m_fTime: "RwReal" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def EventGenerator(self) -> None: ...
    def Update(self, fElapsed) -> None: ...


# #endif
