# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviUtility.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviUtility.cpp` (242 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviSync import *  # noqa: F403 (it is fine)


g_clUtilityCS: "CNtlNaviCS" = None


#--------------------------------------------------------------------
#	File chunk
#--------------------------------------------------------------------


def LoadFileChunk(pFileName) -> "sFILE_CHUNK_INFO":
    CNtlNaviAutoCS clAuto( g_clUtilityCS )

    pFile: "FILE" = None

    sFILE_CHUNK_INFO sFileChunkInfo( 0, None )

    fopen_s( pFile, pFileName, "rb" )

    if None == pFile:
        return sFILE_CHUNK_INFO( 0xffffffff, None )

    fseek( pFile, 0, SEEK_END )
    sFileChunkInfo.lChunkSize = ftell( pFile )
    fseek( pFile, 0, SEEK_SET )

    if 0 != sFileChunkInfo.lChunkSize:
        sFileChunkInfo.pChunk = char[sFileChunkInfo.lChunkSize]
        fread( sFileChunkInfo.pChunk, sFileChunkInfo.lChunkSize, 1, pFile )

    fclose( pFile )

    return sFileChunkInfo

def UnloadFileChunk(sFileChunkInfo) -> None:
    CNtlNaviAutoCS clAuto( g_clUtilityCS )

    sFileChunkInfo.lChunkSize = 0

    if sFileChunkInfo.pChunk:
        del sFileChunkInfo.pChunk
        sFileChunkInfo.pChunk = None


#--------------------------------------------------------------------
#	Attach back slash
#--------------------------------------------------------------------


def AttachBackSlash(strString) -> None:
    CNtlNaviAutoCS clAuto( g_clUtilityCS )

    if strString.empty():
        strString += "\\"
    else:
        if strString[strString.size() - 1] != '\\':
            strString += "\\"


#--------------------------------------------------------------------
#	Upper case
#--------------------------------------------------------------------


def MakeUpperCase(strString) -> "str":
    strRet: "str" = None

    it = strString.begin()
    while True:  # was: for(; it != strString.end(); ++it)  TODO(snake): figure out what this loop does
        strRet += islower( *it ) ? _toupper( *it ) : *it

    return strRet

def MakeUpperCase(pString) -> "str":
    strRet: "str" = None

    nStrLen = strlen( pString )
    for i in range(0, nStrLen):
        strRet += islower( pString[i] ) ? _toupper( pString[i] ) : pString[i]

    return strRet


#--------------------------------------------------------------------
#	Radian <=> Degree
#--------------------------------------------------------------------


def RadianToDegree(fRadian) -> "float":
    return fRadian * 180. / NAVI_PI

def DegreeToRadian(fDegree) -> "float":
    return fDegree * NAVI_PI / 180.

#--------------------------------------------------------------------
# Line to Line collision test
#--------------------------------------------------------------------

def LineToLineIntersect2D(x1, y1, x2, y2, x3, y3, x4, y4, x, y) -> "int":
    float Ax, Bx, Cx, Ay, By, Cy, d, e, f, num, offset
    float x1lo, x1hi, y1lo, y1hi

    Ax = x2 - x1
    Bx = x3 - x4

    if Ax < 0:
        x1lo = x2
        x1hi = x1
    else:
        x1hi = x2
        x1lo = x1

    if Bx > 0:
        if x1hi < x4 or x3 < x1lo:
            return LCTR_NO_COLLISION
    else:
        if x1hi < x3 or x4 < x1lo:
            return LCTR_NO_COLLISION

    Ay = y2 - y1
    By = y3 - y4

    if Ay < 0:
        y1lo = y2
        y1hi = y1
    else:
        y1hi = y2
        y1lo = y1

    if By > 0:
        if y1hi < y4 or y3 < y1lo:
            return LCTR_NO_COLLISION
    else:
        if y1hi < y3 or y4 < y1lo:
            return LCTR_NO_COLLISION

    Cx = x1 - x3
    Cy = y1 - y3
    d = By*Cx - Bx*Cy
    f = Ay*Bx - Ax*By

    if f > 0:
        if d< 0 or d > f:
            return LCTR_NO_COLLISION
    else:
        if d > 0 or d < f:
            return LCTR_NO_COLLISION

    e = Ax*Cy - Ay*Cx

    if f > 0:
        if e < 0 or e > f:
            return LCTR_NO_COLLISION
    else:
        if e > 0 or e < f:
            return LCTR_NO_COLLISION

    if f == 0:
        return LCTR_PARALLEL

    num = d*Ax
    if (num >= 0.0 and f >= 0.0) or (num < 0.0 and f < 0.0):
        offset = f / 2.0
    else:
        offset = -f / 2.0

    if ( ( num < 0.0 ) and ( f < 0.0 ) ) or ( ( num >= 0.0 ) and (f >= 0.0) ):
        *x = x1 + ((num+offset) / f ) - 0.5
    else:
        *x = x1 + ((num+offset) / f ) + 0.5

    num = d * Ay
    if ( num >= 0.0 and f >= 0.0 ) or ( num < 0.0 and f < 0.0 ):
        offset = f / 2.0
    else:
        offset = -f / 2.0

    if ( ( num < 0.0 ) and ( f < 0.0 ) ) or ( ( num >= 0.0 ) and ( f >= 0.0 ) ):
        *y = y1 + ((num+offset) / f) - 0.5
    else:
        *y = y1 + ((num+offset) / f ) + 0.5

    return LCTR_INTERSECT
