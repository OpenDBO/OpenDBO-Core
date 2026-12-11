# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviFieldHeight_WE.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviFieldHeight_WE.cpp` (225 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviFieldHeight_WE import *  # noqa: F403 (it is fine)
from ...NtlNaviDefine import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pParent( NULL )
    def m_uiFieldID(xffffffff) -> ",":
        def m_fTileSize(f) -> ",":
            def m_fInvalidHeightVal(arg0) -> ",":
                def m_uiFieldHeightCnt() -> ",":
                    def m_pFieldHeightList(arg0) -> ",":
                        pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def GetParent(self) -> "CNtlNaviEntity":
    return m_pParent

def SetParent(self, pParent) -> None:
    m_pParent = pParent

def GetFieldID(self) -> "int":
    return m_uiFieldID

def SetFieldID(self, uiFieldID) -> None:
    m_uiFieldID = uiFieldID

def GetFieldRgn(self) -> "CNaviAABB":
    return m_clFieldRgn

def SetFieldRgn(self, clFieldMinPos, clFieldMaxPos) -> None:
    m_clFieldRgn.SetData( clFieldMinPos, clFieldMaxPos )

def GetTileSize(self) -> "float":
    return m_fTileSize

def SetTileSize(self, fTileSize) -> None:
    m_fTileSize = fTileSize

def GetInvalidHeightValue(self) -> "float":
    return m_fInvalidHeightVal

def SetInvalidHeightValue(self, fInvalidHeightValue) -> None:
    m_fInvalidHeightVal = fInvalidHeightValue

def GetFieldHeightCnt(self) -> "int":
    return m_uiFieldHeightCnt

def SetFieldHeightCnt(self, uiFieldHeightCnt) -> None:
    m_uiFieldHeightCnt = uiFieldHeightCnt

def ImportWorldData(self, pPath) -> "bool":
    if not PreLoad( pPath ):
        Destroy()

        return False

    return True

def ExportPathData(self, pPath) -> "bool":
    return True

def Load(self) -> "bool":
    pFile: "FILE" = None

    fopen_s( pFile, m_strPath.c_str(), "rb" )

    if None == pFile:
        return False

    # 1. Field ID ( unsigned int )
    uiFieldID: "int" = None
    fread( uiFieldID, len( unsigned int ), 1, pFile )

    if m_uiFieldID != uiFieldID:
        fclose( pFile )

        return False

    SetFieldID( uiFieldID )

    # 2. Field min pos ( float * 3 )
    clMinPos: "CNaviVec3" = None
    fread( clMinPos, len( CNaviVec3 ), 1, pFile )

    # 3. Field max pos ( float * 3 )
    clMaxPos: "CNaviVec3" = None
    fread( clMaxPos, len( CNaviVec3 ), 1, pFile )

    SetFieldRgn( clMinPos, clMaxPos )

    # 4. Path tile size ( unsigned int )
    uiTileSize: "int" = None
    fread( uiTileSize, len( unsigned int ), 1, pFile )

    SetTileSize( uiTileSize )

    # 5. Total count of path tile in a sector ( unsigned int )
    uiTileCnt: "int" = None
    fread( uiTileCnt, len( unsigned int ), 1, pFile )

    SetFieldHeightCnt( uiTileCnt * 4 )

    m_pFieldHeightList = float [uiTileCnt * 4]
    memset( m_pFieldHeightList, 0, len(float) * uiTileCnt * 4 )

    # 6. Invalid height value
    fInvalidHeightVal: "float" = None
    fread( fInvalidHeightVal, len( float ), 1, pFile )

    SetInvalidHeightValue( fInvalidHeightVal )

    # 7. Heights chunk of the 1th ~ 4th sector ( float * (5.) )
    nFieldCrossCnt = ((m_clFieldRgn.maxPos.x - m_clFieldRgn.minPos.x) / m_fTileSize)
    nSectorCrossCnt = nFieldCrossCnt / 2
    pHeightChunk = float[uiTileCnt]

    for nSectorIdx in range(0, 4):
        fread( pHeightChunk, len(float) * uiTileCnt, 1, pFile )

        while True:  # was: for(unsigned int i = 0; i < uiTileCnt; ++i)  TODO(snake): figure out what this loop does
            nFieldIdx = ((i / nSectorCrossCnt) * nFieldCrossCnt + ((nSectorIdx / 2 == 0) ? 0 : uiTileCnt * 2 )) + (i % nSectorCrossCnt + ((nSectorIdx % 2 == 1) ? nSectorCrossCnt : 0 ))
            m_pFieldHeightList[nFieldIdx] = pHeightChunk[i]

    del pHeightChunk

    fclose( pFile )

    return True

def Unload(self) -> None:
    if m_pFieldHeightList:
        del m_pFieldHeightList
        m_pFieldHeightList = None

def IsValid(self, fX, fZ) -> "bool":
    nFieldCrossCnt = ((m_clFieldRgn.maxPos.x - m_clFieldRgn.minPos.x) / m_fTileSize)
    nFieldIdx = ((fX - m_clFieldRgn.minPos.x) / m_fTileSize) + ((fZ - m_clFieldRgn.minPos.z) / m_fTileSize * nFieldCrossCnt)

    return m_pFieldHeightList[nFieldIdx] == m_fInvalidHeightVal ? False : True

def GetHeight(self, fX, fZ) -> "float":
    nFieldCrossCnt = ((m_clFieldRgn.maxPos.x - m_clFieldRgn.minPos.x) / m_fTileSize)
    nFieldIdx = ((fX - m_clFieldRgn.minPos.x) / m_fTileSize) + ((fZ - m_clFieldRgn.minPos.z) / m_fTileSize * nFieldCrossCnt)

    return m_pFieldHeightList[nFieldIdx] == m_fInvalidHeightVal ? NAVI_FLT_MAX : m_pFieldHeightList[nFieldIdx]

def PreLoad(self, pFileName) -> "bool":
    m_strPath = pFileName

    pFile: "FILE" = None

    fopen_s( pFile, pFileName, "rb" )
    if None == pFile:
        return False

    # Field ID ( unsigned int )
    fread( m_uiFieldID, len( m_uiFieldID ), 1, pFile )

    fclose( pFile )

    return True

def Destroy(self) -> None:
    Unload()
