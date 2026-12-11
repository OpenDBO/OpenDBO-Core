# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundPool.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundPool.h` (73 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboEvent.h
# Author		: Hong Sungbock
# Copyright	: (주)NTL
# Date			: 2007. 5. 29
# Abstract		: Ntl sound event.
#
# Desc         :
#

# pragma once: Python only imports a module once, so this is now a feature

from ceventhandler import *  # noqa: F403 (it is fine)

g_EventSoundReleaseSound: "RWS.CEventId" = None  # 한 개 채널의 사운드가 해제되었다

g_EventSoundFinishFade: "RWS.CEventId" = None  # 페이드 인/아웃이 끝났다

g_EventSoundDSP: "RWS.CEventId" = None  # 효과음 관련 이벤트

g_EventSoundEventMusic: "RWS.CEventId" = None  # 이벤트음악 채널 이벤트

g_EventSoundRestTime: "RWS.CEventId" = None  # 반복되는 음악의 다음 플레이까지 휴식 시간

g_EventSoundKnockdown: "RWS.CEventId" = None  # 넉다운 될 때

g_EventSoundMinMaxRate: "RWS.CEventId" = None  # 3D 사운드의 전체 Min, Max값을 바꾼다

#////////////////////////////////////////////////////////////////////////
#	Structure
#////////////////////////////////////////////////////////////////////////

class eDSPEvent(IntEnum):
    DSP_ADD_REVERV = auto()  #/< 특정 채널그룹에 reverv 효과를 적용한다
    DSP_REMOVE_REVERV = auto()  #/< 특정 채널그룹에 reverv 효과를 해제힌다
    DSP_REMOVE_ALL = auto()  #/< 특정 채널그룹에 모든 효과를 해제한다

@dataclass  # was a struct
class SNtlEventDSP:
    self.byType: "RwUInt8" = None

class eEventMusic(IntEnum):
    EVENT_MUSIC_EVENT_MUSIC_HAD_PLAY = auto()  #/< Event 음악이 플레이를 시작했다
    EVENT_MUSIC_ALL_EVENT_MUSIC_FINISH = auto()  #/< 모든 Event 음악이 플레이를 종료했다

@dataclass  # was a struct
class SNtlEeventMusic:
    self.byType: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventMusicRestTime:
    self.byChannelGroup: "RwUInt8" = None
    self.fRestTime: "RwReal" = None  #/< 단위 : 초

@dataclass  # was a struct
class SNtlEventKnockdown:
    self.bKnockdown: "RwBool" = None

@dataclass  # was a struct
class SNtlEventMinMaxRate:
    self.fMinMaxRate: "RwReal" = None
