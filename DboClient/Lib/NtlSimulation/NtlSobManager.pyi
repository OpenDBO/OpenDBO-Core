# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobManager.h` (215 lines of C++)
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
# File			: NtlSobManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 23
# Abstract		: Simulation entity manager class
#
# Desc         :
#


# #ifndef __NTL_SOB_MANAGER_H__  (preprocessor? i barely know her)
__NTL_SOB_MANAGER_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)

# Define the item GetRank ID
ITEM_RARITY_NORMAL = 1
ITEM_RARITY_SUPERIOR = 2
ITEM_RARITY_EXCELLENT = 3
ITEM_RARITY_RARE = 4
ITEM_RARITY_LEGENDARY = 5

# Define the Stone ByItemType ID
ITEM_STONE_BLUE = 74
ITEM_STONE_RED = 73
ITEM_STONE_GREEN = 76
ITEM_STONE_PURPLE = 75
ITEM_STONE_WHITE = 60
ITEM_STONE_ADOWN = 78
ITEM_STONE_WDOWN = 77

# Define the Consumables ByItemType ID
ITEM_CONSUMABLE = 30

CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobGroup = object  # forward declaration (python: "what is a forward declaration")
CNtlSobStatusAnimSyncManager = object  # forward declaration (python: "what is a forward declaration")
CNtlSobCharPerfController = object  # forward declaration (python: "what is a forward declaration")
CNtlFrameSkipScheduler = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobManager(RWS.CEventHandler):
    # public:  (we are all consenting adults here)

    class ESobGroupVisibleFilter(IntEnum):
        E_SOB_GROUP_VISIBLE_FILTER_RANGE_OUT = auto()
        E_SOB_GROUP_VISIBLE_FILTER_CINEMATIC = auto()
        E_SOB_GROUP_VISIBLE_FILTER_NPC_SHOP = auto()
        E_SOB_GROUP_VISIBLE_FILTER_PRIVATE_SHOP = auto()
        E_SOB_GROUP_VISIBLE_FILTER_END = auto()

    # private:  (we are all consenting adults here)

    self.m_bActive: "RwBool" = None
    self.m_fOptionOutRange: "RwReal" = None
    self.m_pInstance: "CNtlSobManager" = None

    MapObject = dict
    MapObjectGroup = dict
    self.m_mapObject: "MapObject" = None
    self.m_mapUpdate: "MapObject" = None
    self.m_mapGroup: "MapObjectGroup" = None

    ListObject = list
    ListHandle = list
    self.m_listRemoveQueue: "ListHandle" = None

    MapSerialTrigger = dict
    self.m_mapTriggerNpc: "MapSerialTrigger" = None
    self.m_mapTriggerObject: "MapSerialTrigger" = None

    # typedef void (CNtlSobManager::*FuncEventHander)(RWS::CMsg &pMsg)
    MapFuncEventHandler = dict
    self.m_mapEventFunc: "MapFuncEventHandler" = None

    # 특정 group에 visual proxy 처리.
    MapVisible = dict
    self.m_mapGroupVisible = [None] * E_SOB_GROUP_VISIBLE_FILTER_END  # was MapVisible[E_SOB_GROUP_VISIBLE_FILTER_END]

    # Character 가시거리에 따른 visual proxy 처리.
    self.m_fOptiionRangeTick: "RwReal" = None

    # status animation sync 처리.
    self.m_pAnimSyncManager: "CNtlSobStatusAnimSyncManager" = None

    self.m_pCharPerfCtrl: "CNtlSobCharPerfController" = None

    self.m_pMoveFrameSkip: "CNtlFrameSkipScheduler" = None

    # private:  (we are all consenting adults here)

    def FindEntity(self, uiClassId, hSerialId) -> "CNtlSob": ...
    def FindGroup(self, uiClassId) -> "CNtlSobGroup": ...

    def AddTriggerIdMapping(self, uiClassId, pObj) -> None: ...
    def RemoveTriggerIdMapping(self, uiClassId, pObj) -> None: ...

    def RemoveOptionRangeOut(self, hSerialId) -> None: ...

    def UpdateOptionRangeOut(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetOptionOutRange(self, fRange) -> None: ...
    def GetOptionOutRange(self) -> "RwReal": ...
    def GetInstance(self) -> "CNtlSobManager": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Reset(self) -> None: ...

    def SetActive(self, bActive) -> None: ...
    def GetActive(self) -> "RwBool": ...

    def Update(self, fElapsed) -> None: ...

    def CreateObject(self, uiClassId, hSerialId=INVALID_SLCLASS_ID) -> "CNtlSob": ...
    def DeleteObject(self, pObj) -> None: ...
    def DeleteObjectGroup(self, uiClassId) -> None: ...

    def AddObject(self, uiClassId, pObj) -> None: ...
    def RemoveObject(self, uiClassId, pObj) -> "MapObject.iterator": ...
    def RemoveAllObject(self) -> None: ...
    def RemoveWorld(self) -> None: ...

    def AddUpdate(self, pSobObj) -> None: ...
    def RemoveUpdateQueue(self, pSobObj) -> None: ...

    def SetFlagSobGroup(self, uiClassID, bEnable, nFlag) -> None: ...

    def AddGroupVisible(self, eFilter, hSerialId) -> None: ...
    def RemoveGroupVisible(self, eFilter, hSerialId) -> None: ...
    def VisibleAllObject(self, eFilter, uiClassId, bVisible) -> None: ...

    def GetSobObject(self, hSerialId) -> "CNtlSob": ...
    def GetSobGroup(self, uiClassId) -> "CNtlSobGroup": ...
    def GetSobObjectCount(self) -> "RwUInt32": ...
    def GetSobObjectCount(self, uiClassId) -> "RwUInt32": ...
    def GetSobObjectUpdateCount(self) -> "RwUInt32": ...
    def GetSobNearWorldItem(self, vLoc) -> "CNtlSob": ...

    # serid form trigger id
    def GetNpcTriggerSerialFromId(self, uiId) -> "SERIAL_HANDLE": ...
    def GetObjectTriggerSerialFromId(self, uiId) -> "SERIAL_HANDLE": ...


    def GetMoveFrameSkipScheduler(self) -> "CNtlFrameSkipScheduler":
        return m_pMoveFrameSkip
    def GetAnimSyncManager(self) -> "CNtlSobStatusAnimSyncManager":
        return m_pAnimSyncManager

    #
    # simulation option flags
    #

    def GameOptionShadowOnOff(self, bShadowOnOff) -> None: ...

    #
    # simulation entity manager의 event handler
    # \param pMsg는 event가 발생할 경우 넘어오는 message.
    def HandleEvents(self, pMsg) -> None: ...

    def UpdateTickEventHandler(self, pMsg) -> None: ...
    def ActionMapSkillUseEventHandler(self, pMsg) -> None: ...

    def SobEventHandler(self, pMsg) -> None: ...
    def SobCreateEventHandler(self, pMsg) -> None: ...
    def SobDeleteEventHandler(self, pMsg) -> None: ...
    def SobShareTargetReleaseHandler(self, pMsg) -> None: ...
    def SobPlayerChangeGuildEmblemHandler(self, pMsg) -> None: ...
    def SobPrivateShopStateEventHandler(self, pMsg) -> None: ...
    def SobCondConfusedEventHandler(self, pMsg) -> None: ...
    def SobCondTerrorEventHandler(self, pMsg) -> None: ...
    def SobGetFightingMode(self, pMsg) -> None: ...
    def PlayerNameVisibleEventHandler(self, pMsg) -> None: ...
    def AnimFootStepEventHandler(self, pMsg) -> None: ...
    def AnimDirectEventHandler(self, pMsg) -> None: ...
    def AlphaBlendEventHandler(self, pMsg) -> None: ...
    def TriggerObjectEventHandler(self, pMsg) -> None: ...
    def TMQEventHandler(self, pMsg) -> None: ...
    def ExplosionHandler(self, pMsg) -> None: ...
    def PostEffectEventHandler(self, pMsg) -> None: ...
    def BotHelpMeNotifyHandler(self, pMsg) -> None: ...

    # Event Object
    def EventObjectEventHandler(self, pMsg) -> None: ...
    def EventObjectThreadLoadCompleteEventHandler(self, pMsg) -> None: ...

    # World Create
    def EventCreateWorldHandler(self, pMsg) -> None: ...  #/< 월드가 생성/제거 될때의 이벤트

    # Naming
    def ChangeCharName(self, pMsg) -> None: ...
    def ChangeNickName(self, pMsg) -> None: ...


def GetNtlSobManager() -> "CNtlSobManager":
    return CNtlSobManager.GetInstance()


# #endif
