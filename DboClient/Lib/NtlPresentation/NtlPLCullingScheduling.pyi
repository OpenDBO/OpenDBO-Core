# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLCullingScheduling.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLCullingScheduling.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLCullingScheduling.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2009. 06. 06
# Abstract		: Presentation Entity Culling Scheduling
#
# Desc         :
#

# #ifndef __NTL_PLCULLINGSCHEDULING_H__  (preprocessor? i barely know her)
__NTL_PLCULLINGSCHEDULING_H__ = True

from NtlPLDef import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)

MAX_CULLING_UNIT = 50000

class CNtlPLCullingOperator:
    # private:  (we are all consenting adults here)

    @dataclass  # was a struct
    class SCullOp:
        self.pPLEntity = [None] * MAX_CULLING_UNIT  # was CNtlPLEntity[MAX_CULLING_UNIT]
        self.iStartPointer: "RwInt32" = None
        self.iEndPointer: "RwInt32" = None

    self.m_sCullOp: "SCullOp" = None

    self.m_iMaxCullAtomicNum: "RwInt32" = None
    self.m_iCurrAtomicNum: "RwInt32" = None

    self.m_bFpsRatio: "RwBool" = None

    # private:  (we are all consenting adults here)

    def GetCullingFpsRatio(self) -> "RwReal": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def AddCulling(self, pPLEntity) -> None: ...
    def RemoveCulling(self, pPLEntity) -> None: ...

    def EnableFpsRatio(self, bEnable) -> None: ...

    def IsFinish(self) -> "RwBool": ...

    def SetMaxCullAtomicNum(self, iNum) -> None: ...
    def IncAtomicOperator(self) -> None: ...


#////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////


class CNtlPLCullingScheduling:
    # #ifndef dNTL_WORLD_CULLING_NEW
    # private:  (we are all consenting adults here)

    MapCulling = dict

    self.m_mapObjCulling: "MapCulling" = None
    self.m_mapCharCulling: "MapCulling" = None
    self.m_mapEffCulling: "MapCulling" = None

    self.m_CullObjOp: "CNtlPLCullingOperator" = None
    self.m_CullOp: "CNtlPLCullingOperator" = None

    self.m_pInstance: "CNtlPLCullingScheduling" = None

    # private:  (we are all consenting adults here)

    def FillObjOp(self) -> None: ...
    def FillOp(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlPLCullingScheduling": ...


    def Update(self, fElapsed) -> None: ...

    def AddCulling(self, pPLEntity) -> None: ...
    def RemoveCulling(self, uiClassType, pPLEntity) -> None: ...

    def SetMaxCullAtomicNum(self, uiClassType, iNum) -> None: ...
    def IncAtomicOperator(self, uiClassType) -> None: ...
    # #endif

# #ifndef dNTL_WORLD_CULLING_NEW
def GetNtlPLCullingScheduler() -> "CNtlPLCullingScheduling":
    return CNtlPLCullingScheduling.GetInstance()
# #endif

# #endif
