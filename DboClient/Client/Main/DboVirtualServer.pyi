# -*- coding: utf-8 -*-
"""
DboClient/Client/Main/DboVirtualServer.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Main/DboVirtualServer.h` (203 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: DboVirtualServer.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 30
# Abstract		: DBO virtual server
#
# Desc         :
#

# #ifndef __DBO_VIRTUAL_SERVER_H__  (preprocessor? i barely know her)
__DBO_VIRTUAL_SERVER_H__ = True

from NtlSharedDef import *  # noqa: F403 (it is fine)

# core
from NtlTokenizer import *  # noqa: F403 (it is fine)

# simulation
from NtlNetSender import *  # noqa: F403 (it is fine)

# dbo
from DboDef import *  # noqa: F403 (it is fine)


# #ifndef NET_SERVER_SYNC

VIRTUAL_PLAYER_SPAWN_NUM = 0

VIRTUAL_MONSTER_SPAWN_NUM = 1
VIRTUAL_MONSTER_MOVE_UPDATE_TICK = 300000
VIRTUAL_MONSTER_ATTACK_UPDATE_TICK = 2000

@dataclass  # was a struct
class _SVirtualPcData:
    self.byCharId: "RwUInt8" = None
    self.wchName = [None] * NTL_MAX_SIZE_CHAR_NAME + 1  # was WCHAR[NTL_MAX_SIZE_CHAR_NAME + 1]
    self.byRace: "RwUInt8" = None
    self.byClass: "RwUInt8" = None
    self.byGender: "RwUInt8" = None
    self.byFace: "RwUInt8" = None
    self.byHair: "RwUInt8" = None
    self.byHairColor: "RwUInt8" = None
    self.bySkinColor: "RwUInt8" = None
    self.byBlood: "RwUInt8" = None


@dataclass  # was a struct
class _SVirtualBattleData:
    self.uiSerialId: "RwUInt32" = None
    self.uiTargetSerialId: "RwUInt32" = None
    self.bAttackMode: "RwBool" = None
    self.dwCurrTime: "DWORD" = None

class CDboVirtualServer:
    # private:  (we are all consenting adults here)

    self.m_uiSerialId: "RwUInt32" = None

    self.m_uiAvatarSerialId: "RwUInt32" = None
    self.m_byLevel: "RwUInt8" = None
    self.m_bySelCharId: "RwUInt8" = None

    self.m_uiMobSerial = [None] * VIRTUAL_MONSTER_SPAWN_NUM  # was RwUInt32[VIRTUAL_MONSTER_SPAWN_NUM]
    self.m_uiMobMoveCurrTime: "RwUInt32" = None

    self.m_bSitDown: "RwBool" = None
    self.m_uiCurrTime: "RwUInt32" = None
    self.m_uiAttackerSerialId: "RwUInt32" = None
    self.m_uiDefenderSerialId: "RwUInt32" = None
    self.m_iCurrentHp: "RwInt32" = None

    self.m_uiTargetSerialId: "RwUInt32" = None
    self.m_uiSkillReqSerialId: "RwUInt32" = None
    self.m_bySkillActiveType: "RwUInt8" = None
    self.m_uiSkillTblId: "RwUInt32" = None
    self.m_uiSkillTime: "RwUInt32" = None

    ListAttackBegin = list
    self.m_listAttackBegin: "ListAttackBegin" = None

    # private:  (we are all consenting adults here)

    ListPcData = list
    ListPacket = list

    self.m_listPcData: "ListPcData" = None
    self.m_listPacket: "ListPacket" = None

    def AddPcData(self, byCharId, pName, byRace, byClass, byGender, byFace, byHair, byHairColor, bySkinColor, byBlood) -> None: ...
    def RemovePcData(self, byCharId) -> None: ...
    def FindPcData(self, byCharId) -> "SVirtualPcData": ...

    def AddAttackBegin(self, uiSerialId) -> None: ...
    def RemoveAttackBegin(self, uiSerialId) -> None: ...

    def AcquireSerialId(self) -> "RwUInt32": ...

    def PacketProc(self, pPacket) -> None: ...
    def PopPacket(self) -> None: ...
    def SendEvent(self, iDataLen, pData) -> None: ...

    # private:  (we are all consenting adults here)

    def IsSkillCastingExist(self) -> "RwBool": ...

    #
    # /* server command parsing

    #
    # recv packet process
    def RecvCharTargetSelect(self, pPacket) -> None: ...
    def RecvCharAttackBegin(self, pPacket) -> None: ...
    def RecvCharAttackEnd(self, pPacket) -> None: ...
    def RecvServerCommand(self, pPacket) -> None: ...

    #
    # send packet process
    def SendLoginCreateUserRes(self, pPacket) -> None: ...
    def SendLoginRes(self, pPacket) -> None: ...
    def SendCharLoginRes(self, pPacket) -> None: ...
    def SendServerListRes(self, pPacket) -> None: ...
    def SendOneServerRes(self, pPacket) -> None: ...
    def SendCharLoadRes(self, pPacket) -> None: ...
    def SendCharAddRes(self, pPacket) -> None: ...
    def SendCharDelRes(self, pPacket) -> None: ...
    def SendCharSelectRes(self, pPacket) -> None: ...
    def SendGameEnterRes(self, pPacket) -> None: ...

    def SendAvatarCharInfo(self) -> None: ...
    def SendAvatarItemInfo(self) -> None: ...
    def SendAvatarSkillInfo(self) -> None: ...
    def SendAvatarInfoEnd(self) -> None: ...
    def SendAvatarWorldInfo(self) -> None: ...
    def SendPlayerCreate(self) -> None: ...
    def SendMonsterCreate(self) -> None: ...
    def SendMonsterCreate(self, uiTblId, fDist) -> None: ...
    def SendMonsterGroupCreate(self, iNum) -> None: ...
    def SendEnterWorldComplete(self) -> None: ...

    def SendItemMoveRes(self, pPacket) -> None: ...

    # update state
    def SendCharUpdateFaintingState(self) -> None: ...
    def SendCharUpdateHTBState(self) -> None: ...
    def SendCharUpdateHTBSendbagState(self) -> None: ...

    # attack
    def SendCharToggleFighting(self, pPacket) -> None: ...
    def SendCharActionAttack(self, uiSerialId) -> None: ...

    # sit down and stand up
    def SendCharSitDown(self) -> None: ...
    def SendCharStandUp(self) -> None: ...

    # item
    def SendAddItem(self, uiTblId) -> None: ...

    # skill
    def SendCharSkillRes(self, pPacket) -> None: ...
    def SendCharSkillCasting(self) -> None: ...
    def SendCharSkillAction(self) -> None: ...
    def SendCharLearnSkillRes(self, uiTblId) -> None: ...
    def SendCharLearnHTBRes(self, uiTblId) -> None: ...
    def SendCharHTBSkillRes(self, pPacket) -> None: ...

    # update
    def SendCharUpdateLp(self, wLp) -> None: ...

    # server command
    def SendUpdateCharSpeed(self, fSpeed) -> None: ...

    # buff
    def SendCharTestBuffRegistered(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CDboVirtualServer": ...

    def Update(self, fElapsed) -> None: ...

    def SendPacket(self, iDataLen, pData) -> "bool": ...

def DboVirtualNetSenderFunc(iDataLen, pData) -> "bool": ...

# #endif


# #endif
