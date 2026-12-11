# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLParty.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLParty.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlParty.h
# Author		: Hong SungBock
# Copyright		: (주)NTL
# Date			: 2006. 10. 20
# Abstract		: Simulation party info class
#
# Desc         :
#

# #ifndef __NTL_PARTY_INFO_H__  (preprocessor? i barely know her)
__NTL_PARTY_INFO_H__ = True

# core
from ceventhandler import *  # noqa: F403 (it is fine)

# share
from NtlParty import *  # noqa: F403 (it is fine)
from NtlPartyDungeon import *  # noqa: F403 (it is fine)

# simulation
from NtlSharedDef import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlSLCommunityGroup import *  # noqa: F403 (it is fine)

dINVALID_CHARM_BUFF_INDEX = NTL_PARTY_CHARM_INVENTORY_COUNT

CNtlFakeBuffContainer = object  # forward declaration (python: "what is a forward declaration")
sITEM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")
sCHARM_TBLDAT = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class sPartyMember(sCommunityMember):
    self.hSerial: "SERIAL_HANDLE" = None  #/< 맴버 핸들
    self.byRace: "RwUInt8" = None  #/< 종족
    self.byClass: "RwUInt8" = None  #/< 직업
    self.byLevel: "RwUInt8" = None  #/< 레벨
    self.wCurLP: "RwUInt16" = None  #/< 현재 LP
    self.wMaxLP: "RwUInt16" = None  #/< 최대 LP
    self.wCurEP: "RwUInt16" = None  #/< 현재 EP
    self.wMaxEP: "RwUInt16" = None  #/< 최대 EP
    self.uiWorldID: "RwUInt32" = None  #/< 월드 ID
    self.uiWorldTbl: "RwUInt32" = None  #/< 월드 테이블 Index
    self.vPos: "RwV3d" = None  #/< 위치(가시거리 밖에 있을 때는 패킷을 받는다)
    self.hBusSerial: "SERIAL_HANDLE" = None  #/< 타고 있는 버스의 핸들

    self.pFakeBuffContainer: "CNtlFakeBuffContainer" = None  #/< Save buff information of members except yourself

class ePartyMemberDataType(IntEnum):
    PARTY_MEMBER_DATA_RACE = auto()

    NUM_PARTY_MEMBER_DATA = auto()

class CNtlParty(CNtlSLCommunityGroup, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Update(self, fElapsed) -> "VOID": ...
    def Destroy(self) -> "VOID": ...

    def ClearMember(self) -> "VOID": ...
    def Leave(self) -> "VOID": ...

    def HandleEvents(self, pMsg) -> None: ...

    def SetPartyName(self, pcName) -> "VOID": ...  #/< 파티 이름 설정

    def GetPartyName(self) -> "WCHAR": ...  #/< 파티 이름을 반환한다
    def GetLeaderHandle(self) -> "SERIAL_HANDLE": ...  #/< 리더 핸들을 반환한다
    def GetAvatarIndex(self) -> "RwInt32": ...

    # 분배 방식 반환
    def GetZennyLootingMethod(self) -> "RwUInt8": ...
    def GetItemLootingMethod(self) -> "RwUInt8": ...

    def GetPartyDungeonState(self) -> "ePARTY_DUNGEON_STATE": ...

    # After executing Sort, it may be different from the member structure previously received with GetMemberbyIndex ()
    def Sort(self, byDataType, bAscent) -> "VOID": ...

    def IsHaveGroup(self) -> "RwBool": ...

    def GetShareTargetInfos(self) -> "sSHARETARGET_INFO":  #/< 파티 공유타겟 정보를 반환한다
        return m_aShareTargetInfo

    # protected:  (we are all consenting adults here)
    def PartyShareTargetResHandler(self, pMsg) -> None: ...  #/< 파티 공유 타겟 응답 처리
    def PartyShareTargetNfyHandler(self, pMsg) -> None: ...  #/< 파티 공유 타겟 알림 처리

    # protected:  (we are all consenting adults here)
    self.m_pwPartyName = [None] * NTL_MAX_SIZE_PARTY_NAME+1  # was WCHAR[NTL_MAX_SIZE_PARTY_NAME+1]  #/< 파티 이름

    self.m_hLeaderHandle: "SERIAL_HANDLE" = None  #/< 파티 리더 핸들

    self.m_aShareTargetInfo = [None] * NTL_MAX_SHARETARGET_COUNT  # was sSHARETARGET_INFO[NTL_MAX_SHARETARGET_COUNT]  # 파티 공유 타겟 정보, 배열의 인덱스가 공유 타겟 번호이다

    self.m_byZennyLootingMethod: "RwUInt8" = None  #/< 제니 분배 방식
    self.m_byItemLootingMethod: "RwUInt8" = None  #/< 아이템 분배 방식

    self.m_eDungeonState: "ePARTY_DUNGEON_STATE" = None  #/< 파티 인스턴스 던전의 상태

def GetZennyLootingMethod(self) -> "RwUInt8":
    return m_byZennyLootingMethod

def GetItemLootingMethod(self) -> "RwUInt8":
    return m_byItemLootingMethod

def GetPartyDungeonState(self) -> "ePARTY_DUNGEON_STATE":
    return m_eDungeonState

# #endif
