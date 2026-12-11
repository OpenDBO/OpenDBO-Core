# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLGuild.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLGuild.h` (162 lines of C++)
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
# File			: NtlSLGuild.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2007. 4. 11
# Abstract		: Simulation guild info class
#
# Desc         :
#

# #ifndef __NTL_GUILD_INFO_H__  (preprocessor? i barely know her)
__NTL_GUILD_INFO_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# Share
from NtlGuild import *  # noqa: F403 (it is fine)

# simulation
from NtlSLCommunityGroup import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sGuildMember(sCommunityMember):
    self.charID: "CHARACTERID" = None  #/< DB character id
    self.uiWorldNameTable: "RwUInt32" = None  #/< 지역 이름 테이블 인덱스
    self.byRace: "RwUInt8" = None  #/< 종족
    self.byLevel: "RwUInt8" = None  #/< 레벨
    self.byClass: "RwUInt8" = None  #/< 클래스
    self.bOnline: "RwBool" = None  #/< 게임 접속 여부
    self.uiSerialID: "RwUInt32" = None  #/< 시리얼ID (핸들)
    self.uiReputation: "RwUInt32" = None  #/< 평판 점수
    self.wstrArea: "str" = None  #/< 현재 위치 이름

@dataclass  # was a struct
class sGuildNotice:
    self.awcCharName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.awcNotice = [None] * NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1  # was WCHAR[NTL_MAX_LENGTH_OF_GUILD_NOTICE + 1]

class eGuildDataType(IntEnum):
    COMMUNITY_GUILD_LEVEL = COMMUNITY_DATA_NEXT_INDEX
    COMMUNITY_GUILD_AREA = auto()

class eDOJO_TEAM_STATE(IntEnum):
    DOJO_TEAM_NONE = auto()
    DOJO_TEAM_SCRAMBLE_RESERV_OFFENCE = auto()
    DOJO_TEAM_SCRAMBLE_RESERV_DEFENCE = auto()

class CNtlGuild(CNtlSLCommunityGroup, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Leave(self) -> "VOID": ...

    def HandleEvents(self, pMsg) -> None: ...

    def GetGuildName(self) -> "WCHAR": ...  #/< 길드 이름을 반환한다

    def GetGuildID(self) -> "GUILDID": ...
    def GetMasterID(self) -> "CHARACTERID": ...  #/< 길드 마스터 ID을 반환한다
    def GetSecondMasterID(self, iIndex) -> "CHARACTERID": ...  #/< 길드 부마스터 ID을 반환한다

    def GetCountSecondMaster(self) -> "RwInt32": ...  #/< 길드 부마스터 인원수를 반환한다
    def GetReputation(self) -> "RwUInt32": ...  #/< 길드 명성 포인트를 반환한다
    def GetReputationEver(self) -> "RwUInt32": ...  #/< 길드 누적 평판 포인트를 반환한다
    def GetTimeToDisband(self) -> "time_t": ...  #/< 길드가 해산되기까지 남은 시간을 반환한다
    def GetNotice(self) -> "sGuildNotice": ...  #/< 갈드 공지내용 반환
    def GetOnlineMemberCount(self) -> "RwInt32": ...
    def GetGuildDogiColorIndex(self) -> "RwUInt8": ...
    def GetDojoDogiColorIndex(self) -> "RwUInt8": ...

    # Sort를 실행하고 나서는 이전에 GetMemberbyIndex()로 받은 맴버 구조체와 다를 수 있다
    def Sort(self, byDataType, bAscent) -> "VOID": ...

    def IsHaveGroup(self) -> "RwBool": ...
    def IsBeingDisband(self) -> "RwBool": ...  #/< 길드가 해산되기인지 여부
    def IsGuildMaster(self, charID) -> "RwBool": ...  #/< 길드장인지 여부
    def IsSecondGuildMaster(self, charID) -> "RwBool": ...  #/< 부길드장인지 여부
    def IsHaveEmblem(self) -> "RwBool": ...  #/< 길드 문장이 있는지 여부
    def IsChangedGuildDogiColor(self) -> "RwBool": ...
    def IsChangedDojoDogiColor(self) -> "RwBool": ...
    def IsExistFunction(self, eFunctionIndex) -> "RwBool": ...  #/< 길드 기능이 존재하는지 여부

    def CanGetGuildFunction(self, eFunctionIndex) -> "RwBool": ...  #/< 길드 기능을 얻을 수 있는지 여부
    def CanGetDojoFunction(self, eFunctionIndex) -> "RwBool": ...  #/< 도장 기능을 얻을 수 있는지 여부

    def EnableUIGuildFunction(self, eFunctionIndex) -> "RwBool": ...  #/< 길드 기능 메뉴를 열 수 있는지 여부
    def EnableUIDojoFunction(self, eFunctionIndex) -> "RwBool": ...  #/< 도장 기능 메뉴를 열 수 있는지 여부

    # protected:  (we are all consenting adults here)
    def AppointSecondMaster(self, charID) -> "VOID": ...  #/< 부길드장으로 임명한다
    def DismissSecondMaster(self, charID) -> "VOID": ...  #/< 부길드장의 직위를 해제한다

    def ChangeAllMemberDogiColor(self, byGuildDogiColor, byDojoDogiColor) -> "VOID": ...
    def ChangeMemberDogiColor(self, charID, byGuildDogiColor, byDojoDogiColor) -> "VOID": ...

    def CompareAscentLevel(self, pMember, pMember2) -> "RwBool":
        if not pMember or not pMember2:
            return False

        return sGuildMember( pMember ).byLevel < sGuildMember( pMember2 ).byLevel
    def CompareDecentLevel(self, pMember, pMember2) -> "RwBool":
        if not pMember or not pMember2:
            return False

        return sGuildMember( pMember ).byLevel > sGuildMember( pMember2 ).byLevel
    def CompareAscentArea(self, pMember, pMember2) -> "RwBool":
        if not pMember or not pMember2:
            return False

        return (wcscmp(sGuildMember( pMember ).wstrArea.c_str(), sGuildMember( pMember2 ).wstrArea.c_str()) < 0 )
    def CompareDecentArea(self, pMember, pMember2) -> "RwBool":
        if not pMember or not pMember2:
            return False

        return (wcscmp(sGuildMember( pMember ).wstrArea.c_str(), sGuildMember( pMember2 ).wstrArea.c_str()) > 0 )

    # protected:  (we are all consenting adults here)
    self.m_wszGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME+1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME+1]  #/< 길드 이름

    self.m_guildID: "GUILDID" = None

    self.m_masterID: "CHARACTERID" = None  #/< 마스터 ID
    self.m_secondMasterID = [None] * DBO_MAX_SECOND_MASTER_IN_GUILD  # was CHARACTERID[DBO_MAX_SECOND_MASTER_IN_GUILD]  #/< 부마스터 ID

    self.m_uiReputation: "RwUInt32" = None  #/< 길드 명성
    self.m_uiMaxReputationEver: "RwUInt32" = None  #/< 길드 최대 누적 명성 포인트
    self.m_timeToDisband: "time_t" = None  #/< 길드가 해산되기까지 남은 시간

    self.m_iOnlineMember: "RwInt32" = None

    self.m_ui64Function: "RwUInt64" = None  #/< 길드 기능
    self.m_GuildNotice: "sGuildNotice" = None  #/< 길드 공지

    self.m_byGuildDogiColorIndex: "RwUInt8" = None  #/< 유파 도복 색상
    self.m_byDojoDogiColorIndex: "RwUInt8" = None  #/< 도장 도복 색상

# #endif
