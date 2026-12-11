# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLAtomicSorter.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLAtomicSorter.h` (115 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
#
# File			: NtlPLAtomicSorter.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 12. 06
# Abstract		: Presentation atomic sorter
#
# Desc         :
#

# #ifndef __NTL_PLATOMICSORTER_H__  (preprocessor? i barely know her)
__NTL_PLATOMICSORTER_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import map  # surely this is on PyPI
from NtlPLDef import *  # noqa: F403 (it is fine)

class EPlSortType(IntEnum):
    PLSORT_ATOMIC = auto()
    PLSORT_WATER = auto()
    PLSORT_ENTITY = auto()

class CNtlPLAtomicSorter:
    # public:  (we are all consenting adults here)

    @dataclass  # was a struct
    class SSortData:
        self.eSortType: "EPlSortType" = None
        self.pRenderEntity: "void" = None  # 레더링할 객체의 포인터
        self.fDepth: "RwReal" = None  # 카메라와 렌더링 객체와의 거리

    # private:  (we are all consenting adults here)

    self.m_pSortData: "SSortData" = None
    self.m_pSortList: "SSortData" = None

    self.m_uiGrowSize: "RwUInt32" = None
    self.m_uiSizeSortList: "RwUInt32" = None
    self.m_uiNumItems: "RwUInt32" = None

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, uiSizeSortList) -> None: ...
    def Destroy(self) -> None: ...

    def Reset(self) -> None: ...
    def Push(self, eType, pRenderEntity, fDepth) -> None: ...

    def PreSort(self) -> None: ...
    def DepthSort(self) -> None: ...

    def GetSortNum(self) -> "RwUInt32": ...
    def GetSortList(self) -> "SSortData": ...


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#////////////////////////////////////////////////////////////////////////////////////////////////////////////////

class CNtlPLAtomicSorterContainter:
    # private:  (we are all consenting adults here)

    self.m_pInstance: "CNtlPLAtomicSorterContainter" = None

    self.m_pWaterInAlphaSorter: "CNtlPLAtomicSorter" = None
    self.m_pWaterSorter: "CNtlPLAtomicSorter" = None
    self.m_pWaterWaveSorter: "CNtlPLAtomicSorter" = None
    self.m_pWaterOutAlphaSorter: "CNtlPLAtomicSorter" = None

    # private:  (we are all consenting adults here)

    def Push(self, eType, pRenderEntity, fDepth) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlPLAtomicSorterContainter": ...

    def Crete(self) -> "RwBool": ...
    def Destroy(self) -> None: ...

    def Reset(self) -> None: ...

    def CreatSorter(self) -> None: ...
    def DestroySorter(self) -> None: ...

    def Push(self, eType, pRenderEntity, pCameraPos) -> None: ...

    def DepthSort(self) -> None: ...
    def Render(self) -> None: ...

def GetAtomicSorterContainer() -> "CNtlPLAtomicSorterContainter":
    return CNtlPLAtomicSorterContainter.GetInstance()



# #endif
