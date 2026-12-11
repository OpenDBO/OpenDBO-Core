# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlTriggerDirectSync.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlTriggerDirectSync.h` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlTriggerDirectSync.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 23
# Abstract		: Simulation trigger direct sync manager class
#
# Desc         :
#

# #ifndef __NTL_TRIGGER_DIRECT_SYNC_H__  (preprocessor? i barely know her)
__NTL_TRIGGER_DIRECT_SYNC_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from DboTSCore import *  # noqa: F403 (it is fine)

TC_HANDLE = RwUInt32  # trigger community handle
INVALID_TC_HANDLE = 0xffffffff

class ETriggerDirectType(IntEnum):
    ETD_None = auto()
    ETD_QuestProposal = auto()
    ETD_QuestUserSelect = auto()
    ETD_QuestReward = auto()
    ETD_QuestNarration = auto()
    ETD_QuestNarrationUserSelect = auto()
    ETD_Camera = auto()

class CNtlTCUnit:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2): ...

    # private:  (we are all consenting adults here)

    self.m_hHandle: "TC_HANDLE" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetHandle(self, hHandle) -> None: ...
    def GetHandle(self) -> "TC_HANDLE": ...

#/////////////////////////////////////////////////////////////////////////////////////////////////////
# tirgger community unit register

class CNtlTCUnitReg:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2): ...

    # private:  (we are all consenting adults here)

    MAX_TC_UNIT_DATA = 512

    self.m_iRef: "RwInt32" = None
    struct sTS_KEY m_sKey
    self.m_eTDType: "ETriggerDirectType" = None
    self.m_chData = [None] * MAX_TC_UNIT_DATA  # was RwChar[MAX_TC_UNIT_DATA]

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetTSKey(self, key) -> None: ...
    def GetTSKey(self) -> "sTS_KEY": ...

    def SetTriggerDirectType(self, eTDType) -> None: ...
    def GetTriggerDirectType(self) -> "ETriggerDirectType": ...

    def SetData(self, pData, iSize) -> None: ...
    def GetData(self) -> "RwChar": ...

    def IncRef(self) -> None: ...
    def DecRef(self) -> None: ...
    def IsValid(self) -> "RwBool": ...

#/////////////////////////////////////////////////////////////////////////////////////////////////////
#/////////////////////////////////////////////////////////////////////////////////////////////////////
# tirgger community manager

class CNtlTriggerSyncManager(RWS.CEventHandler):
    # private:  (we are all consenting adults here)

    self.m_uiHandle: "TC_HANDLE" = None
    self.m_pInstance: "CNtlTriggerSyncManager" = None

    MapUnitRegister = dict

    self.m_mapUnitReg: "MapUnitRegister" = None

    # private:  (we are all consenting adults here)

    def AcquireHandle(self) -> "RwUInt32": ...

    def CreateUnit(self) -> "CNtlTCUnit": ...
    def CreateUnit(self, hHandle) -> "CNtlTCUnit": ...
    def ReleaseUnit(self, pUnit, pData) -> None: ...

    def CreateUnitReg(self, key, eTDType, pData, iSize) -> "CNtlTCUnitReg": ...
    def ReleaseUnitReg(self, pUnitReg) -> None: ...

    def RegisterUnit(self, pTCUnit, pTCUnitReg) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstace(self) -> "CNtlTriggerSyncManager": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Reset(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    #
    # event send

    # public:  (we are all consenting adults here)

    def ResponseQuestTriggerSystem(self, pTCUnitReg, pData) -> None: ...

    def ResponseQuestProposalDialog(self, key, pData) -> None: ...
    def ResponseQuestUserSelectDialog(self, key, pData) -> None: ...
    def ResponseQuestRewardDialog(self, key, pData) -> None: ...
    def ResponseQuestNarrationDialog(self, key, pData) -> None: ...
    def ResponseQuestNarrationUserSelectDialog(self, key, pData) -> None: ...
    def ResponseCameraDirect(self, key, pData) -> None: ...

    #
    # event handler

    # public:  (we are all consenting adults here)

    def QuestProposalDialogEventHandler(self, pMsg) -> None: ...
    def QuestUserSelectDialogEventHandler(self, pMsg) -> None: ...
    def QuestRewardDialogEventHandler(self, pMsg) -> None: ...
    def QuestNarrationDialogEventHandler(self, pMsg) -> None: ...
    def QuestNarrationUserSelectDialogEventHandler(self, pMsg) -> None: ...

    def QuestDirectEchoEventHandler(self, pMsg) -> None: ...

def GetNtlTriggerSyncManager() -> "CNtlTriggerSyncManager":
    return CNtlTriggerSyncManager.GetInstace()

# #endif
