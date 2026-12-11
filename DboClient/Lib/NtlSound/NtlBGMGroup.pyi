# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlBGMGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlBGMGroup.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlBGMGroup.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2009. 1. 28
# Abstract		: Background Music Channel Group
#
# Desc			: 다른 배경음악으로 전환될시 이전 배경음악(PostMusic)은
# Fade Out 이 되며 사라진다
#
# 배경음악은 우선순위가 있어서 우선순위 배경음악의 연주가
# 끝나야 대기중인 배경음악이 Play된다.

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlChannelGroup import *  # noqa: F403 (it is fine)

CNtlBGMPlayList = object  # forward declaration (python: "what is a forward declaration")


class CNtlBGMGroup(CNtlChannelGroup, RWS.CEventHandler):
    # protected:  (we are all consenting adults here)
    @dataclass  # was a struct
    class sPLAY_BGM_INFO:
        self.hHandle: "SOUND_HANDLE" = None
        self.eType: "eBGMType" = None

    # public:  (we are all consenting adults here)
    def __init__(self, eGroup): ...
    def __del__(self): ...

    def Create(self, pChannelGroup, uiSoundDuplicatoin=0) -> "bool": ...
    def Update(self, fElapsed) -> None: ...
    def Destory(self) -> None: ...

    def StoreSound(self, pSound, pParameta) -> "eStoreResult": ...
    def Stop(self, hHandle) -> "bool": ...
    def StopImmediately(self, hHandle) -> None: ...

    # public:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def Update_Replay(self, fElapsed) -> None: ...
    def ClearBGMList(self, hHandle) -> None: ...

    def ReleaseFinishedSound(self, fElapsed) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_fReplayElapsed: "float" = None  #/< 현재 음악의 다음 재생까지 남은 시간

    self.m_tPlaySound: "sPLAY_BGM_INFO" = None  #/< 현재 Play 되고 있는 사운드
    self.m_tPostSound: "sPLAY_BGM_INFO" = None  #/< Fade out 후 삭제될 사운드

    self.m_pBGMPlayList: "CNtlBGMPlayList" = None
