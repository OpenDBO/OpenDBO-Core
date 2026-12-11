# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobActor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobActor.h` (158 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobActor.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 9. 01
# Abstract		: Simulation object actor
#
# Desc         :
#

# #ifndef __NTL_SOB_ACTOR_H__  (preprocessor? i barely know her)
__NTL_SOB_ACTOR_H__ = True

from NtlSob import *  # noqa: F403 (it is fine)
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlCharacter import *  # noqa: F403 (it is fine)

CNtlPLCharacter = object  # forward declaration (python: "what is a forward declaration")

CNtlFSMStateBase = object  # forward declaration (python: "what is a forward declaration")
CNtlFSMLayer = object  # forward declaration (python: "what is a forward declaration")
CNtlSobInfluence = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobActor(CNtlSob):
    # protected:  (we are all consenting adults here)

    self.m_uiActFlags: "RwUInt32" = None

    self.m_pFSMLayer: "CNtlFSMLayer" = None
    /** fsm */
    self.m_pSobInfluence: "CNtlSobInfluence" = None
    /** influence */
    self.m_byServerSyncAvatarType: "RwUInt8" = None
    /** avatar type */

    self.m_hFinialHurtSerialId: "SERIAL_HANDLE" = None
    self.m_fHurtOverTime: "RwReal" = None

    # typedef void (CNtlSobActor::*FuncEventHander)(RWS::CMsg &pMsg)
    MapFuncEventHandler = dict
    self.m_mapEventFunc: "MapFuncEventHandler" = None

    # protected:  (we are all consenting adults here)

    # 생성자.
    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def __del__(self): ...

    def Create(self) -> "RwBool": ...

    def Destroy(self) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def ServerChangeOut(self) -> None: ...

    def ServerChangeIn(self) -> None: ...

    def CreateFSM(self) -> "CNtlFSMLayer":
        return None

    def CreateSobInfluence(self) -> "CNtlSobInfluence":
        return None

    def HandleEvents(self, pMsg) -> None: ...

    def Dump(self, dump) -> None: ...

    def AddSob(self, pSobObj) -> None: ...

    def RemoveSob(self, pSobObj) -> None: ...

    # public:  (we are all consenting adults here)

    def CanMove(self) -> "RwBool": ...
    def CanAttack(self) -> "RwBool": ...
    def CanHurted(self) -> "RwBool": ...
    def CanClick(self) -> "RwBool": ...  # 이 액터를 클릭해서 선택할 수 있는지에 대한 유무

    def IsAirMode(self) -> "RwBool": ...
    def IsFightingMode(self) -> "RwBool": ...
    def IsClickDisable(self) -> "RwBool": ...
    def IsClientUIDisable(self) -> "RwBool": ...
    def IsDie(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def SetActorFlags(self, uiActorFlags) -> None: ...
    def GetActorFlags(self) -> "RwUInt32": ...

    def SetServerSyncAvatarType(self, byAvatarType) -> None: ...
    def GetServerSyncAvatarType(self) -> "RwUInt8": ...

    def NotifyStateEnter(self, uiStateId) -> None: ...
    def NotifyStateExit(self, uiOldState, uiNewState) -> None: ...

    def SetFinialHurtSerialId(self, hAttackSerialId) -> None: ...
    def GetFinialHurtSerialId(self) -> "SERIAL_HANDLE": ...

    def GetFSMLayer(self) -> "CNtlFSMLayer": ...
    def GetServerFullState(self) -> "sCHARSTATE": ...
    def GetCurrentState(self) -> "CNtlFSMStateBase": ...
    def GetSobInfluence(self) -> "CNtlSobInfluence": ...

    #///////////////////////////////////////////////////
    # control data station
    def GetBehaviorData(self) -> None:
        return None


    #/////////////////////////////////////////////////////
    # event handler
    #/////////////////////////////////////////////////////

    # public:  (we are all consenting adults here)
    def SobTargetSelectEventHandler(self, pMsg) -> None: ...
    def SobAttackSelectEventHandler(self, pMsg) -> None: ...
    def SobTargetSelectReleaseEventHandler(self, pMsg) -> None: ...
    def SobProxyEventHandler(self, pMsg) -> None: ...

def SetActorFlags(self, uiActorFlags) -> None:
    m_uiActFlags = uiActorFlags

def GetActorFlags(self) -> "RwUInt32":
    return m_uiActFlags

def SetServerSyncAvatarType(self, byAvatarType) -> None:
    m_byServerSyncAvatarType = byAvatarType

def GetServerSyncAvatarType(self) -> "RwUInt8":
    return m_byServerSyncAvatarType

def GetFinialHurtSerialId(self) -> "SERIAL_HANDLE":
    return m_hFinialHurtSerialId

def GetFSMLayer(self) -> "CNtlFSMLayer":
    return m_pFSMLayer

def GetSobInfluence(self) -> "CNtlSobInfluence":
    return m_pSobInfluence

# #endif
