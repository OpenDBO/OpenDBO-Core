# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/WorldPathTable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboShared/NtlGameTable/WorldPathTable.h` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	WorldPathTable.h
#
#	Begin		:	2007-06-01
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Shin Woo Teck   ( woody1019@ntl-inc.com )
#
#	Desc		:
#***********************************************************************************


# pragma once: Python only imports a module once, so this is now a feature


from NtlVector import *  # noqa: F403 (it is fine)
from NtlWorld import *  # noqa: F403 (it is fine)
import map  # surely this is on PyPI
import vector  # surely this is on PyPI


@dataclass  # was a struct
class sPATH_POINT:
    self._Pos: "CNtlVector" = None
    self._PrevDist: "float" = None

@dataclass  # was a struct
class sPATH_LIST:
    self._fRadius: "float" = None
    self._NumPathPoint: "BYTE" = None
    self._vecPathPoint: "list" = None

    def __init__(self):
        _fRadius = 0.0
        _NumPathPoint = 0

    def __del__(self):
        _vecPathPoint.clear()

    def GetAt(self, _PathPointIdx) -> "sPATH_POINT":
        if _PathPointIdx >= _NumPathPoint:
            return None

        return &_vecPathPoint[_PathPointIdx]

@dataclass  # was a struct
class sPATH_TABLE:
    tTABLE = dict
    tTABLEIT = tTABLE.iterator
    tTABLEVAL = tTABLE.value_type

    self._NumPathList: "int" = None
    self._mapPathList: "tTABLE" = None

    def __init__(self):
        _NumPathList = 0

    def __del__(self):
        _mapPathList.clear()

    def FindData(self, _TblIdx) -> "sPATH_LIST":
        if 0 == _TblIdx:
            return None

        The = _mapPathList.find(_TblIdx)
        if The == _mapPathList.end():
            return None

        return sPATH_LIST(The.second)


class CWorldPathTable:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    tTABLE = dict
    tTABLEIT = tTABLE.iterator
    tTABLEVAL = tTABLE.value_type

    self.m_NumPathTable: "int" = None
    self.m_mapWorldPathTable: "tTABLE" = None
    self.m_strDataPath: "str" = None

    # public:  (we are all consenting adults here)

    def Create(self, lpszDataPath) -> "bool": ...

    def CreateWorldPath(self, _TblIdx, _pWorldName) -> "bool": ...

    # public:  (we are all consenting adults here)

    def FindData(self, _TblIdx) -> "sPATH_TABLE": ...
    def FindPathList(self, worldTblidx, pathTblidx) -> "sPATH_LIST": ...
    def GetNumPathTable(self) -> "int": ...
