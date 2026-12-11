# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlSimulation/NtlSobElapsedController.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlSimulation/NtlSobElapsedController.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlSobElapsedController.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2006. 8. 23
# Abstract		: simulation object elapsed controller
#
# Desc         :
#

# #ifndef __NTL_SOBELAPSED_CONTROLLER_H__  (preprocessor? i barely know her)
__NTL_SOBELAPSED_CONTROLLER_H__ = True

from NtlSLDef import *  # noqa: F403 (it is fine)

class CNtlSobElapsedController:
    def DECLEAR_MEMORY_POOL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    self.m_hSerialId: "SERIAL_HANDLE" = None
    /** control simulation object serial */
    self.m_fCurrTime: "RwReal" = None
    /** 현재 흐른 시간 */
    self.m_fLifeTime: "RwReal" = None
    /** control 시간 */
    self.m_fWeightValue: "RwReal" = None
    /** elapsed weight value */

    self.m_bFinish: "RwBool" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Enter(self, hSerialId, fLifeTime, fWeightValue) -> None: ...
    def Update(self, fElapsed) -> None: ...
    def Exit(self) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def GetSeiralID(self) -> "SERIAL_HANDLE": ...

def GetSeiralID(self) -> "SERIAL_HANDLE":
    return m_hSerialId

#////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////

CNtlSob = object  # forward declaration (python: "what is a forward declaration")

class CNtlSobElapsedControlManager:
    # private:  (we are all consenting adults here)

    @dataclass  # was a struct
    class SSobElapsedDelay:
        self.pSobObj: "CNtlSob" = None
        self.fLifeTime: "RwReal" = None
        self.fWeightValue: "RwReal" = None
        self.fDelayTime: "RwReal" = None
        self.fCurrTime: "RwReal" = None
        self.pController: "CNtlSobElapsedController" = None

    MultiMapController = std.multimap<SERIAL_HANDLE, CNtlSobElapsedController>
    ListReserved = list

    self.m_mmapController: "MultiMapController" = None
    self.m_listReserved: "ListReserved" = None

    # private:  (we are all consenting adults here)

    def AddController(self, pController, pSobObj, fLifeTime, fWeightValue) -> None: ...

    def UpdateReserved(self, fElapsed) -> None: ...
    def UpdateController(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlSobElapsedControlManager": ...

    def Reset(self) -> None: ...

    def CreateController(self, pSobObj, fLifeTime, fWeightValue, fDelayTime=0.0) -> "CNtlSobElapsedController": ...
    def CreateController(self, pSobObj, pReferSobObj) -> None: ...
    def DeleteController(self, pController) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def GetControlFactor(self, pSobObj, fLifeTime, fWeightValue) -> "RwBool": ...

def GetNtlSobElapsedControlManager() -> "CNtlSobElapsedControlManager":
    return CNtlSobElapsedControlManager.GetInstance()

# #endif
