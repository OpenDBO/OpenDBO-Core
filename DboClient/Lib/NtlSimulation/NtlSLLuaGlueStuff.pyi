# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSLLuaGlueStuff.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSLLuaGlueStuff.h` (224 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSLLuaGlueStuff.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 2. 20
# Abstract		: simulation lua glue stuff
#
# Desc         :
#

# #ifndef __NTL_SLLUA_GLUE_STUFF_H__  (preprocessor? i barely know her)
__NTL_SLLUA_GLUE_STUFF_H__ = True

from NtlBehaviorData import *  # noqa: F403 (it is fine)
from NtlCameraController import *  # noqa: F403 (it is fine)

CNtlSobActor = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

CNtlFSMStateBase = object  # forward declaration (python: "what is a forward declaration")
CNtlBehaviorBase = object  # forward declaration (python: "what is a forward declaration")
CNtlSob = object  # forward declaration (python: "what is a forward declaration")

class ELuaGlueStackEdit(IntEnum):
    LUA_STACK_EDIT_ACTOR = auto()  # simulation actor
    LUA_STACK_EDIT_OBJECT = auto()  # presentation entity

class ELuaGlueActiveObjType(IntEnum):
    LUA_STACK_ACTIVEOBJ_NONE = auto()  # simulation none
    LUA_STACK_ACTIVEOBJ_STATE = auto()  # simulation state
    LUA_STACK_ACTIVEOBJ_BEHAVIOR = auto()  # simulation behavior
    LUA_STACK_ACTIVEOBJ_SOB = auto()  # simulation object

class ELuaGlueActiveTransType(IntEnum):
    LUA_STACK_ACTIVETRANS_POS = 0x01
    LUA_STACK_ACTIVETRANS_DIR = 0x02
    LUA_STACK_ACTIVETRANS_SCALE = 0x04

@dataclass  # was a struct
class _SLuaStackTF:
    self.byTransMask: "RwUInt8" = None
    self.vPos: "RwV3d" = None
    self.vDir: "RwV3d" = None
    self.vAddAxisValue: "RwV3d" = None
    self.vScale: "RwV3d" = None

class _UActiveObj:
    self.pState: "CNtlFSMStateBase" = None
    self.pBehavior: "CNtlBehaviorBase" = None
    self.pSobObj: "CNtlSob" = None
    self.pObj: "void" = None

@dataclass  # was a struct
class _SActiveObj:
    self.eType: "ELuaGlueActiveObjType" = None
    self.uObj: "UActiveObj" = None

class CNtlLuaGlueStack:
    # private:  (we are all consenting adults here)

    self.m_pInstance: "CNtlLuaGlueStack" = None

    self.m_pActor: "CNtlSobActor" = None

    self.m_pPLEntity: "CNtlPLEntity" = None
    self.m_eEditType: "ELuaGlueStackEdit" = None
    self.m_sActiveObj: "SActiveObj" = None
    self.m_sHit: "SHitStuff" = None

    # transform
    self.m_TM: "SLuaStackTF" = None

    # HTB camera setting
    self.m_hHTBAttack: "SERIAL_HANDLE" = None
    self.m_hHTBTarget: "SERIAL_HANDLE" = None
    self.m_vCameraLookAt: "RwV3d" = None

    # private:  (we are all consenting adults here)

    def ResetTransform(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlLuaGlueStack": ...

    # reset
    def Reset(self) -> None: ...

    # edit data setting
    def SetReferActor(self, pActor) -> None: ...
    def GetReferActor(self) -> "CNtlSobActor": ...

    def SetActor(self, pActor) -> None: ...
    def GetActor(self) -> "CNtlSobActor": ...

    def SetTargetActor(self, pActor) -> None: ...
    def GetTargetActor(self) -> "CNtlSobActor": ...

    def SetPLEntity(self, pPLEntity) -> None: ...
    def GetPLEntity(self) -> "CNtlPLEntity": ...

    def SetEditType(self, eType) -> None: ...
    def GetEditType(self) -> "ELuaGlueStackEdit": ...

    def SetCameraLookAt(self, vLookAt) -> None: ...
    def GetCameraLookAt(self) -> "RwV3d": ...


    def SetHTBAttackSerialId(self, hAttackSerialId) -> None: ...
    def GetHTBAttackSerialId(self) -> "SERIAL_HANDLE": ...

    def SetHTBTargetSerialId(self, hTargetSerialId) -> None: ...
    def GetHTBTargetSerialId(self) -> "SERIAL_HANDLE": ...

    def SetActiveObj(self, eType, pObj) -> None: ...
    def AddActivePLEntity(self, pPLEntity) -> "RwBool": ...

    def SetHit(self, pHit) -> None: ...
    def GetHit(self) -> "SHitStuff": ...

    # transform
    def BeginTransform(self) -> None: ...
    def EndTransform(self) -> None: ...
    def SetPosition(self, fPosX, fPosY, fPosZ) -> None: ...
    def AddPosition(self, fPosX, fPosY, fPosZ) -> None: ...
    def SetDirection(self, fDirX, fDirY, fDirZ) -> None: ...
    def AddDirectionAxisX(self, fMinValue, fMaxValue) -> None: ...
    def AddDirectionAxisY(self, fMinValue, fMaxValue) -> None: ...
    def AddDirectionAxisZ(self, fMinValue, fMaxValue) -> None: ...
    def SetScale(self, fScaleX, fScaleY, fScaleZ) -> None: ...

def GetLuaGlueStack() -> "CNtlLuaGlueStack":
    return CNtlLuaGlueStack.GetInstance()


def SetActor(self, pActor) -> None:
    m_pActor = CNtlSobActor(pActor)

def GetActor(self) -> "CNtlSobActor":
    return m_pActor

def SetPLEntity(self, pPLEntity) -> None:
    m_pPLEntity = CNtlPLEntity(pPLEntity)

def GetPLEntity(self) -> "CNtlPLEntity":
    return m_pPLEntity

def SetEditType(self, eType) -> None:
    m_eEditType = eType

def GetEditType(self) -> "ELuaGlueStackEdit":
    return m_eEditType

def SetCameraLookAt(self, vLookAt) -> None:
    m_vCameraLookAt = vLookAt

def GetCameraLookAt(self) -> "RwV3d":
    return m_vCameraLookAt


def SetHTBAttackSerialId(self, hAttackSerialId) -> None:
    m_hHTBAttack = hAttackSerialId

def GetHTBAttackSerialId(self) -> "SERIAL_HANDLE":
    return m_hHTBAttack

def SetHTBTargetSerialId(self, hTargetSerialId) -> None:
    m_hHTBTarget = hTargetSerialId

def GetHTBTargetSerialId(self) -> "SERIAL_HANDLE":
    return m_hHTBTarget


def GetHit(self) -> "SHitStuff":
    return &m_sHit


# #endif
