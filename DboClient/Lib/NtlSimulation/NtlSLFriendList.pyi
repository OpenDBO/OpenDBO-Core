# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLFriendList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLFriendList.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlSLCommunityGroup import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLEvent import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class sFriendMember(sCommunityMember):
    self.charID: "CHARACTERID" = None  #/< DB character id
    self.mapTblIdx: "RwUInt32" = None  #/< 맵 테이블 인덱스
    self.byLevel: "RwUInt8" = None  #/< 레벨
    self.byClass: "RwUInt8" = None  #/< 클래스
    self.bOnline: "RwBool" = None  #/< 게임 접속 여부
    self.uiSerialID: "RwUInt32" = None  #/< 시리얼ID (핸들)
    self.byChannel: "RwUInt8" = None  #/< 채널

class FriendDataType(IntEnum):
    COMMUNITY_FRIEND_LEVEL = COMMUNITY_DATA_NEXT_INDEX
    COMMUNITY_FRIEND_ONLINE = auto()

#/ 친구리스트의 데이터를 관리하는 클래스
#/ by agebreak 2007.12.14
class CNtlSLFriendList(CNtlSLCommunityGroup, RWS.CEventHandler):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "VOID": ...
    def Leave(self) -> "VOID": ...
    def HandleEvents(self, pMsg) -> None: ...

    # Sort를 실행하고 나서는 이전에 GetMemberbyIndex()로 받은 맴버 구조체와 다를 수 있다
    def Sort(self, byDataType, bAscent) -> "VOID": ...
    def IsHaveGroup(self) -> "RwBool":
        return True

    # protected:  (we are all consenting adults here)
    def OnFriendAddRes(self, pData) -> "VOID": ...
    def OnFriendDelRes(self, pData) -> "VOID": ...
    def OnFriendMoveRes(self, pData) -> "VOID": ...
    def OnFriendListInfo(self, pData) -> "VOID": ...
    def OnFriendInfo(self, pData) -> "VOID": ...
    def OnFriendInfoChange(self, pData) -> "VOID": ...
    def OnFriendNameChange(self, pData) -> None: ...

    def CompareAscentLevel(self, pMember1, pMember2) -> "RwBool": ...
    def CompareDecentLevel(self, pMember1, pMember2) -> "RwBool": ...
    def CompareAscentLoc(self, pMember1, pMember2) -> "RwBool": ...
    def CompareDecentLoc(self, pMember1, pMember2) -> "RwBool": ...
    def CompareAscentChannel(self, pMember1, pMember2) -> "RwBool": ...
    def CompareDecentChannel(self, pMember1, pMember2) -> "RwBool": ...
    # protected:  (we are all consenting adults here)
