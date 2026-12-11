# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlObjectGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlObjectGroup.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlObjectGroup.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 7. 13
# Abstract		: Object music channel group
#
# Desc			: 오브젝트 채널 그룹이 다른 채널 그룹의 우선 순위에 밀렸을 때
# 임의의 오브젝트 채널 하나를 강제종료 시키고 그 이름을 저장한다
# 차후 빈 채널이 생기면 강제종료된 순서대로 사운드를 플레이한다
#

# pragma once: Python only imports a module once, so this is now a feature

import list  # surely this is on PyPI

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# sound
from NtlSoundDefines import *  # noqa: F403 (it is fine)
from NtlChannelGroup import *  # noqa: F403 (it is fine)

class CNtlObjectGroup(CNtlChannelGroup, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, eGroup): ...
    def __del__(self): ...

    def Destory(self) -> None: ...

    def Stop(self, hHandle) -> "bool": ...
    def GetSound(self, hHandle) -> "CNtlSound": ...

    def ReleaseLowRankChannel(self) -> "bool": ...
    def IsExistSound(self, handle) -> "bool": ...

    # public:  (we are all consenting adults here)
    def PostUpdate(self, fXPos, fYPos, fZPos) -> None: ...

    def StoreReleasedSound(self, pSound) -> None: ...
    def StoreSleepingSound(self, pSound) -> None: ...

    def DelSleepingSound(self, hHandle) -> None: ...
    def DelReleasedSound(self, hHandle) -> None: ...

    def GetReleasedSoundbyPriority(self) -> "CNtlSound": ...  #/< 가장 오래전에 강제 종료된 사운드의 이름을 반환한다.
    def SuccessRelay(self) -> None: ...  #/< 종료됬던 사운드를 다시 플레이하는데 성공했을 때 호출해야 한다.

    # protected:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...


    # public:  (we are all consenting adults here)
    self.m_mapReleasedSound: "SOUND_MAP" = None  #/< 상위 그룹에 의한 강제종료됬던 사운드 이름
    #/< 다른 채널이 release되면 차례대로 플레이한다.

    self.m_mapSleepingSound: "SOUND_MAP" = None  #/< 일정 반경밖의 사운드는 플레이되지 않고 리스트로 관리한다
