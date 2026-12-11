# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobAvatar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobAvatar.h` (254 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobAvatar.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 02
# Abstract		: Simulation player object
#
# Desc         :
#

# #ifndef __NTL_SOB_AVATAR_H__  (preprocessor? i barely know her)
__NTL_SOB_AVATAR_H__ = True

from NtlSharedType import *  # noqa: F403 (it is fine)
from NtlSobPlayer import *  # noqa: F403 (it is fine)
from NtlSkillContainer import *  # noqa: F403 (it is fine)
from NtlSLParty import *  # noqa: F403 (it is fine)
from NtlSLGuild import *  # noqa: F403 (it is fine)
from NtlWareHouse import *  # noqa: F403 (it is fine)
from NtlOtherParam import *  # noqa: F403 (it is fine)
from NtlSLPrivateShop import *  # noqa: F403 (it is fine)
from NtlSLTMQ import *  # noqa: F403 (it is fine)
from NtlSLCCBD import *  # noqa: F403 (it is fine)
from NtlSLMailSystem import *  # noqa: F403 (it is fine)
from NtlSLRankBattle import *  # noqa: F403 (it is fine)
from NtlSLFriendList import *  # noqa: F403 (it is fine)
from NtlSLBlackList import *  # noqa: F403 (it is fine)
from NtlGuildWarehouse import *  # noqa: F403 (it is fine)
from NtlSLHoipoiMix import *  # noqa: F403 (it is fine)
from NtlSLDojo import *  # noqa: F403 (it is fine)
from NtlSLTBudokai import *  # noqa: F403 (it is fine)
from DboTSCMain import *  # noqa: F403 (it is fine)

CDboTSCQAgency = object  # forward declaration (python: "what is a forward declaration")
CDboTSCTAgency = object  # forward declaration (python: "what is a forward declaration")
CDboTSCObjAgency = object  # forward declaration (python: "what is a forward declaration")


class CNtlSobAvatar(CNtlSobPlayer):
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_charID: "CHARACTERID" = None

    self.m_Inventory: "CNtlInventory" = None
    self.m_WareHouse: "CNtlWarehouse" = None
    self.m_QuestInventory: "CNtlQuestInventory" = None
    self.m_SkillContainer: "CNtlAvatarSkillContainer" = None
    self.m_Party: "CNtlParty" = None
    self.m_Guild: "CNtlGuild" = None
    self.m_OtherParam: "CNtlOtherParam" = None
    self.m_PrivateShop: "CNtlPrivateShop" = None
    self.m_TMQ: "CNtlTMQ" = None
    self.m_CCBD: "CNtlCCBD" = None
    self.m_MailSystem: "CNtlMailSystem" = None
    self.m_RankBattle: "CNtlRankBattle" = None
    self.m_FriendList: "CNtlSLFriendList" = None
    self.m_BlackList: "CNtlSLBlackList" = None
    self.m_GuildWarehouse: "CNtlGuildWarehouse" = None
    self.m_TBudokai: "CNtlTBudokai" = None
    self.m_HoipoiMix: "CNtlSLHoipoiMix" = None
    self.m_Dojo: "CNtlDojo" = None

    self.m_bValidAvatarData: "RwBool" = None

    self.m_pQAgency: "CDboTSCQAgency" = None
    self.m_pPCTAgency: "CDboTSCTAgency" = None
    self.m_pObjAgency: "CDboTSCObjAgency" = None

    # private:  (we are all consenting adults here)

    def CreateContents(self) -> "RwBool": ...
    def DestroyContents(self) -> None: ...

    def CreateEvent(self) -> None: ...
    def DestroyEvent(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def ServerChangeOut(self) -> None: ...

    def ServerChangeIn(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def CreateFSM(self) -> "CNtlFSMLayer": ...

    def HandleEvents(self, pMsg) -> None: ...

    # public:  (we are all consenting adults here)

    def GetCharID(self) -> "CHARACTERID": ...

    def GetInventory(self) -> "CNtlInventory": ...
    def GetWarehouse(self) -> "CNtlWarehouse": ...
    def GetQuestInventory(self) -> "CNtlQuestInventory": ...
    def GetSkillContainer(self) -> "CNtlSkillContainer": ...
    def GetParty(self) -> "CNtlParty": ...
    def GetGuild(self) -> "CNtlGuild": ...
    def GetOtherParam(self) -> "CNtlOtherParam": ...
    def GetPrivateShop(self) -> "CNtlPrivateShop": ...
    def GetTMQ(self) -> "CNtlTMQ": ...
    def GetCCBD(self) -> "CNtlCCBD": ...
    def GetMailSystem(self) -> "CNtlMailSystem": ...
    def GetRankBattle(self) -> "CNtlRankBattle": ...
    def GetFriendList(self) -> "CNtlSLFriendList": ...
    def GetBlackList(self) -> "CNtlSLBlackList": ...
    def GetGuildWarehouse(self) -> "CNtlGuildWarehouse": ...
    def GetTenkaichiBudokai(self) -> "CNtlTBudokai": ...
    def GetHoipoiMix(self) -> "CNtlSLHoipoiMix": ...
    def GetDojo(self) -> "CNtlDojo": ...

    def GetQuestAgency(self) -> "CDboTSCQAgency": ...
    def GetPCTriggerAgency(self) -> "CDboTSCTAgency": ...

    def IsAvatarReady(self) -> "RwBool": ...
    def IsValidAvatarData(self) -> "RwBool": ...

    def DeleteTSAgency(self) -> None: ...

    # avooo's position & direction test
    def SetPosition(self, pPos) -> None: ...
    def SetDirection(self, pDir) -> None: ...

def GetCharID(self) -> "CHARACTERID":
    return m_charID

def GetInventory(self) -> "CNtlInventory":
    return &m_Inventory

def GetWarehouse(self) -> "CNtlWarehouse":
    return &m_WareHouse

def GetQuestInventory(self) -> "CNtlQuestInventory":
    return &m_QuestInventory

def GetSkillContainer(self) -> "CNtlSkillContainer":
    return &m_SkillContainer

def GetParty(self) -> "CNtlParty":
    return &m_Party

def GetPrivateShop(self) -> "CNtlPrivateShop":
    return &m_PrivateShop

def GetGuild(self) -> "CNtlGuild":
    return &m_Guild

def GetOtherParam(self) -> "CNtlOtherParam":
    return &m_OtherParam

def GetTMQ(self) -> "CNtlTMQ":
    return &m_TMQ

def GetCCBD(self) -> "CNtlCCBD":
    return &m_CCBD

def GetQuestAgency(self) -> "CDboTSCQAgency":
    pTSMain = GetTSCMain()
    if None == pTSMain or not pTSMain.IsCreated():
        return None

    return m_pQAgency

def GetPCTriggerAgency(self) -> "CDboTSCTAgency":
    pTSMain = GetTSCMain()
    if None == pTSMain or not pTSMain.IsCreated():
        return None

    return m_pPCTAgency

def GetMailSystem(self) -> "CNtlMailSystem":
    return &m_MailSystem

def GetRankBattle(self) -> "CNtlRankBattle":
    return &m_RankBattle

def GetFriendList(self) -> "CNtlSLFriendList":
    return &m_FriendList

def GetBlackList(self) -> "CNtlSLBlackList":
    return &m_BlackList

def GetGuildWarehouse(self) -> "CNtlGuildWarehouse":
    return &m_GuildWarehouse

def GetTenkaichiBudokai(self) -> "CNtlTBudokai":
    return &m_TBudokai

def GetHoipoiMix(self) -> "CNtlSLHoipoiMix":
    return &m_HoipoiMix

def GetDojo(self) -> "CNtlDojo":
    return &m_Dojo

def IsValidAvatarData(self) -> "RwBool":
    return m_bValidAvatarData

# #endif
