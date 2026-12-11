# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSob.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSob.h` (391 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSob.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 8. 10
# Abstract		: Simulation object entity base class
#
# Desc         :
#


# #ifndef __NTL_SOBENTITY_H__  (preprocessor? i barely know her)
__NTL_SOBENTITY_H__ = True

from ceventhandler import *  # noqa: F403 (it is fine)
from NtlSLDef import *  # noqa: F403 (it is fine)
from NtlDumpTarget import *  # noqa: F403 (it is fine)

CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

CNtlSob = object  # forward declaration (python: "what is a forward declaration")
CNtlSobAttr = object  # forward declaration (python: "what is a forward declaration")
CNtlSobProxy = object  # forward declaration (python: "what is a forward declaration")
CNtlSobIcon = object  # forward declaration (python: "what is a forward declaration")
CNtlSobElapsedController = object  # forward declaration (python: "what is a forward declaration")


#//////////////////////////////////////////////////////////////////////////////////////////////////
# simualtion object factory macro
#//////////////////////////////////////////////////////////////////////////////////////////////////

# 잠시 주석처리(장형석)
#
# class CNtlSLFactory
# {
# public:
#
# static CNtlSLFactory *m_pFactory[MAX_SLCLASS];
#
# public:
#
# CNtlSLFactory() {}
# virtual CNtlSob* CreateFactory(void) const { return NULL; }
# };
#
#
#
# #define DECLEAR_SLSOB_FACTORY(class_name, classid) \
# protected: \
# class class_name##Factory : public CNtlSLFactory \
# { \
# public: \
# class_name##Factory() \
# { \
# m_pFactory[classid] = this; \
# } \
# CNtlSob* CreateFactory(void) const { return NTL_NEW class_name; } \
# };\
# public:\
# static class_name##Factory m_##class_name##Factory;
#
#
#
# #define DEFINITION_SLSOB_FACTORY(class_name)\
# class_name::class_name##Factory class_name::m_##class_name##Factory;

#//////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlSob(RWS.CEventHandler):
    # protected:  (we are all consenting adults here)

    @dataclass  # was a struct
    class sWAGU_INFO:
        self.MachineIndex: "WORD" = None
        self.Type: "BYTE" = None
        self.NeedCoin: "BYTE" = None

    self.m_uiClassID: "RwUInt32" = None
    /** class id */
    self.m_strName = [None] * MAX_SLCLASS_NAME  # was RwChar[MAX_SLCLASS_NAME]
    /** class name */
    self.m_uiFlags: "RwUInt32" = None
    /** flags */

    self.m_hSerialID: "SERIAL_HANDLE" = None
    /** unique serial id */
    self.m_hOwnerID: "SERIAL_HANDLE" = None
    /** owner id */
    self.m_hTargetID: "SERIAL_HANDLE" = None
    /** target id */
    self.m_hVehicleID: "SERIAL_HANDLE" = None
    /** vehicle id */
    self.m_hLastAttackerID: "SERIAL_HANDLE" = None
    /** LastAttacker id */
    self.m_uiVisualLuaID: "RwUInt32" = None
    /** visual lua id */

    self.m_pSobParent: "CNtlSob" = None
    /** owner id와는 다르다 */
    self.m_pSobAttr: "CNtlSobAttr" = None
    /** simulation object attribute */
    self.m_pSobProxy: "CNtlSobProxy" = None
    /** simulation object rendering proxy */

    # coordinate
    self.m_vPos: "RwV3d" = None
    /** position */
    self.m_vDirection: "RwV3d" = None
    /** direction */

    # weight elapsed time
    self.m_fWeightElapsedTime: "RwReal" = None
    /** 가중치 elapsed time */

    self.m_bEventHook: "RwBool" = None

    self.m_sWaguInfo: "sWAGU_INFO" = None

    # 생성자.
    def __init__(self): ...

    # public:  (we are all consenting adults here)

    def __del__(self): ...

    #	static CNtlSob* CreateSobFactory(RwUInt32 uiClassId);
    #	static void DeleteSobFactory(CNtlSob *pSobObj);

    def Create(self) -> "RwBool": ...
    def PostCreate(self) -> None: ...
    def Destroy(self) -> None: ...
    def ServerChangeOut(self) -> None: ...
    def ServerChangeIn(self) -> None: ...

    def Update(self, fElapsed) -> None: ...
    def HandleEvents(self, pMsg) -> None:
        pass
    def Dump(self, dump) -> None: ...

    def IsFinish(self) -> "RwBool":
        return False

    # public:  (we are all consenting adults here)

    #///////////////////////////////////////////////////
    # sob identity
    def SetClassID(self, uiClassID) -> None: ...
    def GetClassID(self) -> "RwUInt32": ...

    def SetClassName(self, pName) -> None: ...
    def GetClassName(self) -> "RwChar": ...

    def SetFlags(self, uiFlags) -> None: ...
    def GetFlags(self) -> "RwUInt32": ...

    def SetSerialID(self, uiSerialID) -> None: ...
    def GetSerialID(self) -> "SERIAL_HANDLE": ...

    def SetOwnerID(self, uiOwnerID) -> None: ...
    def GetOwnerID(self) -> "SERIAL_HANDLE": ...

    def SetTargetID(self, uiTargetID) -> None: ...
    def GetTargetID(self) -> "SERIAL_HANDLE": ...

    def SetVehicleID(self, hVehicleID) -> None: ...
    def GetVehicleID(self) -> "SERIAL_HANDLE": ...

    def SetLastAttackerID(self, hLastAttackerID) -> None: ...
    def GetLastAttackerID(self) -> "SERIAL_HANDLE": ...

    def SetVisualLuaID(self, uiLuaID) -> None: ...
    def GetVisualLuaID(self) -> "RwUInt32": ...

    def SetSobParent(self, pSobObj) -> None: ...
    def GetSobParent(self) -> "CNtlSob": ...

    def SetWaguInfo(self, MachineIndex, NeedCoin, Type) -> None: ...
    def GetWaguInfo(self) -> "auto": ...

    #///////////////////////////////////////////////////
    # coordinate
    def SetPosition(self, pPos) -> None: ...
    def GetPosition(self) -> "RwV3d": ...

    def SetDirection(self, pDir) -> None: ...
    def GetDirection(self) -> "RwV3d": ...

    def SetAngleY(self, fAngle) -> None: ...
    def SetDeltaAngleY(self, fAngle) -> None: ...

    def SetAngleX(self, fAngle) -> None: ...
    def SetDeltaAngleX(self, fAngle) -> None: ...

    #///////////////////////////////////////////////////
    # weight elapsed time
    def SetWeightElapsedTime(self, fWeightValue) -> None: ...
    def GetWeightElapsedTime(self) -> "RwReal": ...

    #///////////////////////////////////////////////////
    # event hook
    def SetEventHook(self, bEventHook) -> None: ...
    def GetEventHook(self) -> "RwBool": ...

    #///////////////////////////////////////////////////
    # sob add/remove
    def AddSob(self, pSobObj) -> None:
        pass
    def RemoveSob(self, pSobObj) -> None:
        pass

    def GetSobAttr(self) -> "CNtlSobAttr": ...
    def GetSobProxy(self) -> "CNtlSobProxy": ...
    def GetIcon(self) -> "CNtlSobIcon": ...

    # public:  (we are all consenting adults here)

    def EnableInput(self, bEnable) -> None: ...
    def EnableVisible(self, bEnable) -> None: ...
    def EnableWeightElapsedTime(self, bEnable) -> None: ...

    def IsInput(self) -> "RwBool": ...
    def IsVisible(self) -> "RwBool": ...
    def IsWeightElapsedTime(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    # 움직일 수 있는가?
    def CanMove(self) -> "RwBool": ...

    # 공격할 수 있는가?
    def CanAttack(self) -> "RwBool": ...

    # 공격 받을 수 있는가?
    def CanHurted(self) -> "RwBool": ...

def SetClassID(self, uiClassID) -> None:
    m_uiClassID = uiClassID

def GetClassID(self) -> "RwUInt32":
    return m_uiClassID

def SetClassName(self, pName) -> None:
    if pName:
        strcpy_s(m_strName, MAX_SLCLASS_NAME, pName)

def GetClassName(self) -> "RwChar":
    return m_strName

def SetFlags(self, uiFlags) -> None:
    m_uiFlags = uiFlags

def GetFlags(self) -> "RwUInt32":
    return m_uiFlags

def SetSerialID(self, hSerialID) -> None:
    m_hSerialID = hSerialID

def GetSerialID(self) -> "SERIAL_HANDLE":
    return m_hSerialID

def SetOwnerID(self, hOwnerID) -> None:
    m_hOwnerID = hOwnerID

def GetOwnerID(self) -> "SERIAL_HANDLE":
    return m_hOwnerID

def SetTargetID(self, hTargetID) -> None:
    m_hTargetID = hTargetID

def GetTargetID(self) -> "SERIAL_HANDLE":
    return m_hTargetID

def SetVehicleID(self, hVehicleID) -> None:
    m_hVehicleID = hVehicleID

def GetVehicleID(self) -> "SERIAL_HANDLE":
    return m_hVehicleID

def SetLastAttackerID(self, hLastAttackerID) -> None:
    m_hLastAttackerID = hLastAttackerID

def GetLastAttackerID(self) -> "SERIAL_HANDLE":
    return m_hLastAttackerID

def SetVisualLuaID(self, uiLuaID) -> None:
    m_uiVisualLuaID = uiLuaID

def GetVisualLuaID(self) -> "RwUInt32":
    return m_uiVisualLuaID


def SetSobParent(self, pSobObj) -> None:
    m_pSobParent = CNtlSob(pSobObj)

def GetSobParent(self) -> "CNtlSob":
    return m_pSobParent

def GetWaguInfo(self) -> "auto":
    return m_sWaguInfo

def SetWaguInfo(self, MachineIndex, NeedCoin, Type) -> None:
    m_sWaguInfo.MachineIndex = MachineIndex
    m_sWaguInfo.NeedCoin = NeedCoin
    m_sWaguInfo.Type = Type

def GetSobAttr(self) -> "CNtlSobAttr":
    return m_pSobAttr

def GetSobProxy(self) -> "CNtlSobProxy":
    return m_pSobProxy


def GetPosition(self) -> "RwV3d":
    return m_vPos

def GetDirection(self) -> "RwV3d":
    return m_vDirection

def GetWeightElapsedTime(self) -> "RwReal":
    return m_fWeightElapsedTime

def GetEventHook(self) -> "RwBool":
    return m_bEventHook

def CanMove(self) -> "RwBool":
    return False

def CanAttack(self) -> "RwBool":
    return False

def CanHurted(self) -> "RwBool":
    return False

def GetIcon(self) -> "CNtlSobIcon":
    return None

# #endif
