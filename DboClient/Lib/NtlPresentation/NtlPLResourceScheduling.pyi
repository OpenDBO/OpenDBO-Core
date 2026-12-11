# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLResourceScheduling.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLResourceScheduling.h` (162 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLResourcePack.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2007. 3. 20
# Abstract		: Presentation layer resource pack class
#
# Desc         :
# Adjust		:
#

# #ifndef __NTL_PLRESOURCE_SCHEDULING_H__  (preprocessor? i barely know her)
__NTL_PLRESOURCE_SCHEDULING_H__ = True

from PerformanceChecker import *  # noqa: F403 (it is fine)
from NtlCallbackWidget import *  # noqa: F403 (it is fine)
from NtlCharsetPrint import *  # noqa: F403 (it is fine)

CNtlPLResource = object  # forward declaration (python: "what is a forward declaration")
CNtlPLEntity = object  # forward declaration (python: "what is a forward declaration")

@dataclass  # was a struct
class SResourceScheduleNode:
    self.uiResType: "RwUInt32" = None
    self.chResourcePath = [None] * 1024  # was RwChar[1024]
    self.chFileName = [None] * 64  # was RwChar[64]

#
# \brief Serial ID 로 하나씩 묶어서 사용하기 위한 CharUnit의 구조체
@dataclass  # was a struct
class SResourceScheduleCharUnit:
    self.pPLEntity: "CNtlPLEntity" = None
    self.pNode: "SResourceScheduleNode" = None

#
# \ingroup presentation
class CNtlResourceScheduleUnit:
    # protected:  (we are all consenting adults here)

    MapScheduling = dict
    ListScheduling = list

    self.m_byEntityType: "RwUInt8" = None

    self.m_fLoadSchedulingTime: "RwReal" = None
    self.m_fLoadCurrTime: "RwReal" = None

    self.m_mapClumpLoadSchedule: "MapScheduling" = None
    self.m_listClumpDeleteSchedule: "ListScheduling" = None

    # protected:  (we are all consenting adults here)
    def UpdateObjectLoadScheduling(self, fElapsed) -> None: ...
    def UpdateObjectLoadSeamlessScheduling(self, fElapsed) -> None: ...

    def UpdateLoadScheduling(self, fElapsed) -> None: ...
    def UpdateLoadSeamlessScheduling(self, fElapsed) -> None: ...
    def UpdateDeleteScheduling(self, fElapsed) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def SetEntityType(self, byEntityType) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def AddSchedulingNode(self, pPLEntity, pNode) -> None: ...

    def UnLoadScheduling(self, pPLEntity, pResource) -> None: ...

    def IsEmptyLoadScheduling(self) -> "RwBool": ...

#///////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////

#
# \ingroup client
# \brief 캐릭터를 위한 Schedule Unit
class CNtlResourceScheduleCharUnit(CNtlResourceScheduleUnit):
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Update(self, fElapsed) -> None: ...

    def AddSchedulingNode(self, pPLEntity, pNode) -> None: ...

    def UnLoadScheduling(self, pPLEntity, pResource) -> None: ...

    def IsEmptyLoadScheduling(self) -> "RwBool": ...

    # protected:  (we are all consenting adults here)
    def UpdateCharacterLoadScheduling(self, fElapsed) -> None: ...

    def UpdateCharacterLoadSeamlessScheduling(self, fElapsed) -> None: ...

    # list
    ListCharScheduling = list
    self.m_listCharClumpLoadSchedule: "ListCharScheduling" = None


#///////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlResourceScheduleManager:
    # private:  (we are all consenting adults here)

    MapScheduleUnit = dict

    self.m_mapUnit: "MapScheduleUnit" = None

    self.m_pScheduleNodeFreeList: "RwFreeList" = None
    /* scheduling node memory pool **/

    # private:  (we are all consenting adults here)

    def FindUnit(self, byEntityType) -> "CNtlResourceScheduleUnit": ...

    # public:  (we are all consenting adults here)

    def __init__(self):
        pass

    def __del__(self): ...


    def AllocFreeList(self) -> "RwBool": ...

    def DeAllocFreeList(self) -> None: ...

    def FreeListFree(self, pData) -> None: ...

    def Update(self, fElapsed) -> None: ...

    def AddSchedulingClump(self, pStrName, pResourcePath, pEntity) -> None: ...

    def UnLoadScheduling(self, pPLEntity, pResource) -> None: ...

    def IsEmptyLoadScheduling(self, byEntityType) -> "RwBool": ...


def GetLoadObjectSeamlessScheduling() -> "RwBool": ...
def SetLoadObjectSeamlessScheduling(bEnable) -> None: ...

def SetLoadObjectSchedulingOneTickTime(fTime) -> None: ...
def SetLoadObjectSeamlessSchedulingOneTickTime(fTime) -> None: ...


# #endif
