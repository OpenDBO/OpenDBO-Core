# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviUtility.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviUtility.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_NAVI_UTILITY_H_  (preprocessor? i barely know her)
_NTL_NAVI_UTILITY_H_ = True


#--------------------------------------------------------------------
#	File chunk
#--------------------------------------------------------------------


@dataclass  # was a struct
class sFILE_CHUNK_INFO:
    def __init__(self):
        return

    def __init__(self, lChunkSize, pChunk):
        self.lChunkSize = lChunkSize
        self.pChunk = pChunk

    self.lChunkSize: "long" = None
    self.pChunk: "char" = None


def LoadFileChunk(pFileName) -> "sFILE_CHUNK_INFO": ...

def UnloadFileChunk(sFileChunkInfo) -> None: ...


#--------------------------------------------------------------------
#	Attach back slash
#--------------------------------------------------------------------


def AttachBackSlash(strString) -> None: ...


#--------------------------------------------------------------------
#	Upper case
#--------------------------------------------------------------------


def MakeUpperCase(strString) -> "str": ...

def MakeUpperCase(pString) -> "str": ...


#--------------------------------------------------------------------
#	Radian <=> Degree
#--------------------------------------------------------------------

def RadianToDegree(fRadian) -> "float": ...

def DegreeToRadian(fDegree) -> "float": ...

#--------------------------------------------------------------------
# Line to Line collision test
#--------------------------------------------------------------------

class eLineCollisionTestResult(IntEnum):
    LCTR_NO_COLLISION = 0
    LCTR_INTERSECT = auto()
    LCTR_PARALLEL = auto()

def LineToLineIntersect2D(x1, y1, x2, y2, x3, y3, x4, y4, x, y) -> "int": ...


# #endif
