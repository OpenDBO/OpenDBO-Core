# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobStatusAnimSyncManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobStatusAnimSyncManager.h` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobStatusSyncManager.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2008. 11. 08
# Abstract		: Simulation object LP/EP Animation Hit Event 동기 관리자.
#
# Desc         :
#


# #ifndef __NTL_SOBSTATUS_ANIMSYNC_MANAGER_H__  (preprocessor? i barely know her)
__NTL_SOBSTATUS_ANIMSYNC_MANAGER_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)

class CNtlSobStatusAnimSyncUnit:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    self.m_hUnit: "SERIAL_HANDLE" = None
    self.m_iCurValue: "RwInt32" = None
    self.m_iMaxValue: "RwInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def SetUIntHandle(self, hUnit) -> None: ...
    def GetUIntHandle(self) -> "SERIAL_HANDLE": ...
    def SetValue(self, iCurrValue, iMaxValue) -> None: ...
    def GetValue(self, iCurrvalue, iMaxValue) -> None: ...



#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////


class CNtlSobStatusAnimSync:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    ListAnimSyncUnit = list

    self.m_hSerialId: "SERIAL_HANDLE" = None
    self.m_hSyncStatus: "SYNCEVENT_HANDLE" = None
    self.m_listAnimSyncUnit: "ListAnimSyncUnit" = None
    self.m_pServerSyncUnit: "CNtlSobStatusAnimSyncUnit" = None

    self.m_fExceptTime: "RwReal" = None
    self.m_fLifeTime: "RwReal" = None
    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def SetSerialId(self, hSerialId) -> None: ...
    def SetServerSyncUnit(self, iCurrValue, iMaxValue) -> None: ...

    def SetSyncHandle(self, hSyncStatus) -> None: ...
    def GetSyncHandle(self) -> "SYNCEVENT_HANDLE": ...

    def AddAnimSyncUnit(self, iDamageValue) -> "SYNCEVENT_HANDLE": ...
    def PopAnimSyncUnit(self) -> None: ...
    def PopAnimSyncUnitAll(self) -> None: ...


    def SetAnimSyncUnitLifeTime(self, fLifeTime) -> None: ...

    def ProcFinialServerSyncUnit(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...



#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlSobStatusAnimSyncContainer:
    def DECLEAR_MEMORY_POOL(self, arg1, arg2):
        pass  # TODO(snake): port the rest of this

        # private:  (we are all consenting adults here)

    ListAnimSync = list

    self.m_hSerialId: "SERIAL_HANDLE" = None
    self.m_listAnimSync: "ListAnimSync" = None
    self.m_bFinish: "RwBool" = None

    # private:  (we are all consenting adults here)

    def FindAnimSync(self, hSyncStatus) -> "CNtlSobStatusAnimSync": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def SetSerialId(self, hSerialId) -> None: ...
    def SetFinialServerSyncUnit(self, hSyncStatus, iCurrValue, iMaxValue) -> None: ...

    def AddAnimSyncUnit(self, hSyncStatus, iValue) -> "SERIAL_HANDLE": ...
    def PopAnimSyncUnit(self, hSyncStatus) -> None: ...
    def PopAnimSyncUnitAll(self, hSyncStatus) -> None: ...

    def SetAnimSyncUnitLifeTime(self, hSyncStatus, fLifeTime) -> None: ...

    def IsFinish(self) -> "RwBool": ...


#//////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////

class CNtlSobStatusAnimSyncManager:
    # private:  (we are all consenting adults here)

    MapAnimSync = dict
    ListAnimSyncTarget = list

    self.m_mapLPAnimSync: "MapAnimSync" = None
    self.m_listAnimSyncTarget: "ListAnimSyncTarget" = None

    # private:  (we are all consenting adults here)

    def RemoveLPAnimSyncContainer(self, hSerialId) -> None: ...
    def IsActive(self) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElasped) -> None: ...

    def SetFinialServerSyncUnit(self, hSerialId, hSyncStatus, iCurrValue, iMaxValue) -> None: ...

    def AddLPAnimSyncUnit(self, hSerialId, hSyncStatus, iValue) -> "SERIAL_HANDLE": ...
    def PopLPAnimSyncUnit(self, hSerialId, hSyncStatus) -> None: ...
    def PopLPAnimSyncUnitAll(self, hSerialId, hSyncStatus) -> None: ...

    def SetLPAnimSyncUnitLifeTime(self, hSerialId, hSyncStatus, fLifeTime) -> None: ...

    def AddAnimSyncTarget(self, hSerialId) -> None: ...
    def RemoveAnimSyncTarget(self, hSerialId) -> None: ...

    def IsExistTarget(self, hSerialId) -> "RwBool": ...


# #endif
