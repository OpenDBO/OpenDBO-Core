# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlMusicGroup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlMusicGroup.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlMusicGroup.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 7. 11
# Abstract		: Background Music Channel Group
#
# Desc			: 다른 음악으로 전환될시 이전 음악(PostMusic)은
# Fade Out 이 되며 map의 처음에 위치하고 새로운 음악은
# map의 두번째에 위치한다
#
# 일단 Fade Out이 시작된 PostMusic은 사라져야만 한다

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlChannelGroup import *  # noqa: F403 (it is fine)


class CNtlMusicGroup(CNtlChannelGroup, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self, eGroup): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def StoreSound(self, pSound, pParameta) -> "eStoreResult": ...
    def Stop(self, hHandle) -> "bool": ...

    # public:  (we are all consenting adults here)
    def HandleEvents(self, msg) -> "VOID": ...

    # protected:  (we are all consenting adults here)
    def ReleaseFinishedSound(self, fElapsed) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_fDelayReplayTime: "float" = None  #/< 반복되는 음악의 다음 재생까지 휴식 시간(단위 : 초)
    self.m_fReplayElapsed: "float" = None  #/< 현재 음악의 다음 재생까지 남은 시간

    self.m_hPostSound: "SOUND_HANDLE" = None  #/< Fade out 후 삭제될 사운드 핸들
