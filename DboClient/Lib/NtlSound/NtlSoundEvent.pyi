# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSound/NtlSoundEvent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSound/NtlSoundEvent.h` (168 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from NtlSoundDefines import *  # noqa: F403 (it is fine)

g_EventSoundReleaseSound: "RWS.CEventId" = None  # 한 개 채널의 사운드가 해제되었다

g_EventSoundFinishFade: "RWS.CEventId" = None  # 페이드 인/아웃이 끝났다

g_EventSoundDSP: "RWS.CEventId" = None  # 효과음 관련 이벤트

g_EventSoundEventMusic: "RWS.CEventId" = None  # 채널 이벤트

g_EventSoundRestTime: "RWS.CEventId" = None  # 반복되는 음악의 다음 플레이까지 휴식 시간

g_EventSoundKnockdown: "RWS.CEventId" = None  # 넉다운 될 때

g_EventSoundMinMaxRate: "RWS.CEventId" = None  # 3D 사운드의 전체 Min, Max값을 바꾼다

g_EventSoundAddListRangeBGM: "RWS.CEventId" = None  # Range BGM을 리스트에 추가

g_EventSoundDelListRangeBGM: "RWS.CEventId" = None  # Range BGM을 리스트에서 삭제

g_EventSoundChangeListRangeBGM: "RWS.CEventId" = None  # Range BGM의 값을 변경

g_EventSoundAddListShareBGM: "RWS.CEventId" = None  # Shard BGM을 리스트에 추가

g_EventSoundDeleteAllListShareBGM: "RWS.CEventId" = None  # Shard BGM을 리스트에서 모두 삭제

g_EventSoundShareBGMPlayRate: "RWS.CEventId" = None  # Shard BGM을 플레이 할 수 있는 확률 조절

g_EventSoundReleaseObjectGroup: "RWS.CEventId" = None  # Object Group의 모든 사운드를 해제한다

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

    EVENT_MUSIC_LEAVE_MAIN_WORLD_CONCEPT = auto()  #/< 메인월드 컨셉에서 다른 컨셉으로 변경이 되었다

    EVENT_MUSIC_START_PVP_BGM = auto()  #/< PVP BGM 시작
    EVENT_MUSIC_END_PVP_BGM = auto()  #/< PVP BGM 끝

    EVENT_MUSIC_WAIT_PVP_BGM = auto()
    EVENT_MUSIC_END_WAIT = auto()

    EVENT_MUSIC_START_PRIVATE_RANKBATTLE_BGM = auto()  #/< 랭크배틀 개인전 BGM 시작
    EVENT_MUSIC_END_PRIVATE_RANKBATTLE_BGM = auto()  #/< 랭크배틀 개인전 끝

    EVENT_MUSIC_START_PARTY_RANKBATTLE_BGM = auto()  #/< 랭크배틀 파티전 BGM 시작
    EVENT_MUSIC_END_PARTY_RANKBATTLE_BGM = auto()  #/< 랭크배틀 파티전 끝

    EVENT_MUSIC_END_CINEMATIC_BGM = auto()  #/< 시네마틱 BGM 끝

    EVENT_MUSIC_START_MAIN_THEME = auto()  #/< 메인테마 BGM 시작
    EVENT_MUSIC_PROLOG_THMEM_BGM_PLAY = auto()  #/< Prolog BGM Play
    EVENT_MUSIC_END_MAIN_THEME = auto()  #/< 메인테마 끝
    EVENT_MUSIC_IMMEDIATELY_END_MAIN_THEME = auto()  #/< 메인테마 FadeOut 없이 바로 종료

    EVENT_MUSIC_VOLUME_DOWN_BECAUSE_MOVIE_PLAY = auto()  #/< Movie를 플레이하기에 Master 볼륨을 줄인다
    EVENT_MUSIC_VOLUME_UP_BECAUSE_MOVIE_PLAY = auto()  #/< Movie가 플레이 종료되어 Master 볼륨을 높인다

    EVENT_MUSIC_FINISH_THEME_BGM = auto()  #/< THEME BGM이 플레이 중이면 종료하라

    EVENT_MUSIC_LOOP_THEME_BGM = auto()  #/< THEME BGM를 Loop 한다
    EVENT_MUSIC_NOT_LOOP_THEME_BGM = auto()  #/< THEME BGM를 한 번만 플레이 한다

    EVENT_MUSIC_TEMP_FINISH_TMQ = auto()  #/< 임시 TMQ 종료

    EVENT_MUSIC_TB_DIRECTION_BGM_PLAY = auto()  #/< 천하제일 무도회 연출 BGM Play
    EVENT_MUSIC_TB_DIRECTION_BGM_STOP = auto()  #/< 천하제일 무도회 연출 BGM Stop

    EVENT_MUSIC_TB_PARTY_BGM_PLAY = auto()  #/< 천하제일 무도회 파티전 BGM Play
    EVENT_MUSIC_TB_PARTY_BGM_STOP = auto()  #/< 천하제일 무도회 파티전 BGM Stop

    EVENT_MUSIC_TB_PRIVATE_BGM_PLAY = auto()  #/< 천하제일 무도회 개인전 BGM Play
    EVENT_MUSIC_TB_PRIVATE_BGM_STOP = auto()  #/< 천하제일 무도회 개인전 BGM Stop

    EVENT_MUSIC_RAGNE_STOP = auto()  #/< Range BGM Stop
    EVENT_MUSIC_REMOVE_RAGNE_BGM = auto()  #/< BGM 그룹에서 Range BGM 리스트를 지웠다

    EVENT_MUSIC_START_SCRAMBLE_READY_BGM = auto()  #/< 도장 쟁탈전
    EVENT_MUSIC_STOP_SCRAMBLE_READY_BGM = auto()
    EVENT_MUSIC_START_SCRAMBLE_START_BGM = auto()
    EVENT_MUSIC_END_SCRAMBLE_START_BGM = auto()

@dataclass  # was a struct
class SNtlEeventMusic:
    self.byType: "RwUInt8" = None

@dataclass  # was a struct
class SNtlEventMusicRestTime:
    self.byChannelGroup: "RwUInt8" = None
    self.fRestTime: "RwReal" = None  #/< 단위 : 초
    self.byBGMType: "RwUInt8" = None  #/< BGM 채널 그룹일 때만 유효하다

@dataclass  # was a struct
class SNtlEventKnockdown:
    self.bKnockdown: "RwBool" = None

@dataclass  # was a struct
class SNtlEventMinMaxRate:
    self.fMinMaxRate: "RwReal" = None

@dataclass  # was a struct
class SNtlEventAddListRangeBGM:
    self.phResultHandle: "RwUInt32" = None
    self.pcFileName: "RwChar" = None
    self.fRadius: "RwReal" = None
    self.pPosition: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventDelListRangeBGM:
    self.hSound: "RwUInt32" = None

@dataclass  # was a struct
class SNtlEventRangeBGMChangeParam:
    self.hSound: "RwUInt32" = None
    self.pcFileName: "RwChar" = None
    self.fRadius: "RwReal" = None
    self.pPosition: "RwV3d" = None

@dataclass  # was a struct
class SNtlEventAddListShareBGM:
    self.pcFileName: "RwChar" = None

@dataclass  # was a struct
class SNtlEventShareBGMPlayRate:
    self.fPlayRate: "RwReal" = None
