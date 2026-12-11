# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobActorCtrlData.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobActorCtrlData.h` (376 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobActorCtrlData.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 10. 31
# Abstract		: Simulation object actor control data
#
# Desc         :
#

# #ifndef __NTL_SOB_ACTOR_CTRLDATA_H__  (preprocessor? i barely know her)
__NTL_SOB_ACTOR_CTRLDATA_H__ = True

from NtlDumpTarget import *  # noqa: F403 (it is fine)
from debugostream import *  # noqa: F403 (it is fine)

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")
CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")

# move control data
class EMoveTagetType(IntEnum):
    EMOVE_TARGET_NONE = auto()
    EMOVE_TARGET_DIRECTION = auto()
    /** keyboard move */ = auto()
    EMOVE_TARGET_LOCATION = auto()
    /** mouse move */ = auto()
    EMOVE_TARGET_ACTOR			/** actor follow */ = auto()

# jump control data
class EJumpState(IntEnum):
    CTRL_JUMP_NONE = auto()
    CTRL_JUMP_START = auto()
    CTRL_JUMP_LOOP = auto()
    CTRL_JUMP_END = auto()

class EJumpType(IntEnum):
    JUMP_STAND = auto()
    JUMP_RUN = auto()

#/////////////////////////////////////////////////////////////
# control data base class

class ESobCtrlDataType(IntEnum):
    SOB_CTRLDATA_NORMAL = auto()
    SOB_CTRLDATA_MOVE = auto()
    SOB_CTRLDATA_ATTACK = auto()
    SOB_CTRLDATA_HURT = auto()
    SOB_CTRLDATA_JUMP = auto()
    SOB_CTRLDATA_SKILL_CASTING = auto()
    SOB_CTRLDATA_SKILL_ACT = auto()
    MAX_SOB_CTRLDATA = auto()



class CSobCtrlData:
    # private:  (we are all consenting adults here)

    self.m_uiType: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        m_uiType = 0
    def __del__(self):
        pass

    def Reset(self) -> None:
        pass

    def Dump(self, dump) -> None:
        pass

    def SetType(self, uiType) -> None: ...
    def GetType(self) -> "RwUInt32": ...

def SetType(self, uiType) -> None:
    m_uiType = uiType

def GetType(self) -> "RwUInt32":
    return m_uiType

#/////////////////////////////////////////////////////////////
# normal control data class

class CSobNormalCtrlData(CSobCtrlData):
    # private:  (we are all consenting adults here)

    self.m_fTime: "RwReal" = None
    self.m_bSit: "RwBool" = None
    self.m_byMoveFlag: "RwUInt8" = None
    self.m_bRegen: "RwBool" = None
    self.m_bTerrainCorrect: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Reset(self) -> None: ...

    def Dump(self, dump) -> None: ...

    def __operator__6e_65_77__(self, size) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def SetTime(self, fTime) -> None: ...
    def SetAddTime(self, fElapsed) -> None: ...
    def GetTime(self) -> "RwReal": ...

    def SetSit(self, bSitDown) -> None: ...
    def GetSit(self) -> "RwBool": ...

    def SetMoveFlag(self, byMoveFlag) -> None: ...
    def GetMoveFlag(self) -> "RwUInt8": ...

    def SetRegen(self, bRegen) -> None: ...
    def GetRegen(self) -> "RwBool": ...

    def SetTerrainCorrect(self, bCorrect) -> None: ...
    def GetTerrainCorrect(self) -> "RwBool": ...


#/////////////////////////////////////////////////////////////
# move control data class
class CSobMoveCtrlData(CSobCtrlData):
    # public:  (we are all consenting adults here)

    self.m_eMoveType: "EMoveTagetType" = None
    self.m_uiMoveFlags: "RwUInt32" = None
    self.m_vDir: "RwV3d" = None
    self.m_vDest: "RwV3d" = None
    self.m_uiTime: "RwUInt32" = None  # fighting pos 와 keyboard move time에 사용.
    self.m_uiTargetSerialId: "RwUInt32" = None  # follow target serial id;

    # adjust move
    self.m_vAdjustDest: "RwV3d" = None
    self.m_vAdjustHeading: "RwV3d" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Reset(self) -> None: ...

    def Dump(self, dump) -> None: ...

    def __operator__6e_65_77__(self, size) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

#/////////////////////////////////////////////////////////////
# attack control data class

@dataclass  # was a struct
class _SDamageInfo:
    self.uiAttackerSerialId: "RwUInt32" = None
    self.uiDefenderSerialId: "RwUInt32" = None
    self.uiDamage: "RwUInt32" = None
    self.uiCurrentHp: "RwUInt32" = None
    self.uiCritical: "RwUInt32" = None
    self.uiStatusSeiralId: "RwUInt32" = None

class CSobAttackCtrlData(CSobCtrlData):
    # private:  (we are all consenting adults here)

    self.m_bAttackMode: "RwBool" = None
    self.m_bCirtical: "RwBool" = None

    self.m_sTempInfo: "SDamageInfo" = None
    self.m_listDamage: "list" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Reset(self) -> None: ...

    def Dump(self, dump) -> None: ...

    def __operator__6e_65_77__(self, size) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    def PushDamage(self, uiAttackerSerialId, uiDefenderSerialId, uiDamage, uiCurrentHP, uiCirtical, uiStatusSerialId) -> None: ...
    def PopDamage(self) -> "SDamageInfo": ...
    def PeekDamage(self) -> "SDamageInfo": ...

    def SetAttackMode(self, bAttackMode) -> None: ...
    def GetAttackMode(self) -> "RwBool": ...

    def SetCritical(self, bCritical) -> None: ...
    def GetCritical(self) -> "RwBool": ...

#/////////////////////////////////////////////////////////////
# hurt control data class
class CSobHurtCtrlData(CSobCtrlData):
    # public:  (we are all consenting adults here)

    self.m_uiAttackerSerialId: "RwUInt32" = None
    self.m_uiDefenderSerialId: "RwUInt32" = None
    self.m_uiDamage: "RwUInt32" = None
    self.m_uiCurrentHp: "RwUInt32" = None
    self.m_uiStatusSerialId: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Reset(self) -> None: ...

    def Dump(self, dump) -> None: ...

    def __operator__6e_65_77__(self, size) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

#/////////////////////////////////////////////////////////////
# jump control data class
class CSobJumpCtrlData(CSobCtrlData):
    # public:  (we are all consenting adults here)

    self.m_fJumpSpeed: "RwReal" = None
    self.m_fJumpStartElapsed: "RwReal" = None
    self.m_eJumpState: "EJumpState" = None
    self.m_eJumpType: "EJumpType" = None
    self.m_bLandingEffectFlag: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Reset(self) -> None: ...

    def Dump(self, dump) -> None: ...

    def __operator__6e_65_77__(self, size) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

#/////////////////////////////////////////////////////////////
# skill casting control data class
class CSobSkillCastingCtrlData(CSobCtrlData):
    # public:  (we are all consenting adults here)

    self.m_fDeltaTime: "RwReal" = None
    self.m_bFire: "RwBool" = None
    self.m_fFireSpeed: "RwReal" = None
    self.m_uiFireNum: "RwUInt32" = None
    self.m_uiTargetSerialId: "RwUInt32" = None
    self.m_vTargetDest: "RwV3d" = None
    self.m_bExplosion: "RwBool" = None

    # private:  (we are all consenting adults here)

    self.m_uiSkillType: "RwUInt32" = None
    list m_listPLEntity

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Reset(self) -> None: ...

    def __operator__6e_65_77__(self, size) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    # public:  (we are all consenting adults here)

    def PushPLEntity(self, pPLEntity) -> None: ...

    def SetSkillType(self, uiType) -> None: ...
    def GetSkillType(self) -> "RwUInt32": ...

#/////////////////////////////////////////////////////////////
# skill act control data class
class CSobSkillActCtrlData(CSobCtrlData):
    # private:  (we are all consenting adults here)

    list m_listPLEntity

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Reset(self) -> None: ...

    def __operator__6e_65_77__(self, size) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, pObj) -> None: ...

    # public:  (we are all consenting adults here)

    def PushPLEntity(self, pPLEntity) -> None: ...

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
# actor control data station

class CSobCtrlDataStation:
    # public:  (we are all consenting adults here)

    self.m_pNormalFreeList: "RwFreeList" = None
    self.m_pMoveFreeList: "RwFreeList" = None
    self.m_pAttackFreeList: "RwFreeList" = None
    self.m_pHurtFreeList: "RwFreeList" = None
    self.m_pJumpFreeList: "RwFreeList" = None
    self.m_pSkillCastingFreeList: "RwFreeList" = None
    self.m_pSkillActFreeList: "RwFreeList" = None

    # public:  (we are all consenting adults here)

    def AllocFreeList(self) -> "RwBool": ...
    def DeAllocFreeList(self) -> None: ...

    def AllocCtrlData(self, eType) -> None: ...
    def FreeCtrlData(self, eType, pObj) -> None: ...

    # private:  (we are all consenting adults here)

    self.m_pCtrlData = [None] * MAX_SOB_CTRLDATA  # was CSobCtrlData[MAX_SOB_CTRLDATA]

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def CreateCtrlData(self, eType) -> "RwBool": ...

    def ResetCtrlDataAll(self) -> None: ...
    def ResetCtrlData(self, eType) -> None: ...
    def GetCtrlData(self, eType) -> "CSobCtrlData": ...

    def Dump(self, dump) -> None: ...


# #endif
