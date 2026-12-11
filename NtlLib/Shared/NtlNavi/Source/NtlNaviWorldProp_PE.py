# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlNavi/Source/NtlNaviWorldProp_PE.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlNavi/Source/NtlNaviWorldProp_PE.cpp` (207 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_navi import *  # noqa: F403 (it is fine)
from NtlNaviWorldProp_PE import *  # noqa: F403 (it is fine)
from ...NtlNaviDefine import *  # noqa: F403 (it is fine)
from NtlNaviUtility import *  # noqa: F403 (it is fine)
from NtlNaviMath import *  # noqa: F403 (it is fine)
from NtlNaviWorld_PE import *  # noqa: F403 (it is fine)


def __init__(self):
    super().__init__()  # was a C++ initializer list: m_pParent( NULL )
    def m_uiFieldPropCnt() -> ",":
        def m_ppFieldPropList(arg0) -> ",":
            pass  # TODO(snake): port the rest of this

def __del__(self):
    Destroy()

def GetParent(self) -> "CNtlNaviWorld_PE":
    return m_pParent

def SetParent(self, pParent) -> None:
    m_pParent = pParent

def ImportPathData(self, pPath, byLoadFlags) -> "bool":
    #////////////////////////////////////////////////////////////////////////
    # World property
    #////////////////////////////////////////////////////////////////////////

    strWorldPropFile = pPath
    AttachBackSlash( strWorldPropFile )

    strWorldPropFile += PE_WORLD_PROPERTY_FOLDER
    AttachBackSlash( strWorldPropFile )

    strWorldPropFile += PE_WORLD_PROPERTY_FILE

    pFile: "FILE" = None
    fopen_s( pFile, strWorldPropFile.c_str(), "rb" )
    if None == pFile:
        return False

    # Field property count
    fread( m_uiFieldPropCnt, len(m_uiFieldPropCnt), 1, pFile )

    m_ppFieldPropList = sFIELD_PROPERTY* [m_uiFieldPropCnt]

    memset( m_ppFieldPropList, 0, len(sFIELD_PROPERTY*) * m_uiFieldPropCnt )

    while True:  # was: for(unsigned int i = 0; i < m_uiFieldPropCnt; ++i)  TODO(snake): figure out what this loop does
        pFieldProp = sFIELD_PROPERTY

        # Field ID
        fread( pFieldProp.uiFieldID, len(pFieldProp.uiFieldID), 1, pFile )

        # Field property
        fread( pFieldProp.uiFieldProp, len(pFieldProp.uiFieldProp), 1, pFile )

        # Tile size
        fread( pFieldProp.fTileSize, len(pFieldProp.fTileSize), 1, pFile )

        # Tile count
        fread( pFieldProp.uiTileCnt, len(pFieldProp.uiTileCnt), 1, pFile )

        # Tile property chunk
        pFieldProp.pTilePropChunk = unsigned int [pFieldProp.uiTileCnt]
        fread( pFieldProp.pTilePropChunk, len(unsigned int) * pFieldProp.uiTileCnt, 1, pFile )

        m_ppFieldPropList[pFieldProp.uiFieldID] = pFieldProp

    fclose( pFile )

    return True

def GetAttribute(self, x, z) -> "int":
    if None == m_ppFieldPropList:
        return 0

    clWorldRgn = m_pParent.GetWorldRgn()

    #////////////////////////////////////////////////////////////////////////
    # Field
    #////////////////////////////////////////////////////////////////////////

    uiFieldCrossCnt = (( clWorldRgn.maxPos.x - clWorldRgn.minPos.x ) / FIELD_SIZE)
    uiFieldX = ((x - clWorldRgn.minPos.x) / FIELD_SIZE)
    uiFieldZ = ((z - clWorldRgn.minPos.z) / FIELD_SIZE)

    uiFieldIdx = uiFieldX + uiFieldZ * uiFieldCrossCnt

    if uiFieldIdx < 0 or uiFieldIdx >= m_uiFieldPropCnt:
        return 0

    if None == m_ppFieldPropList[uiFieldIdx].pTilePropChunk:
        return 0

    #////////////////////////////////////////////////////////////////////////
    # Tile
    #////////////////////////////////////////////////////////////////////////

    pFieldProp = m_ppFieldPropList[uiFieldIdx]

    uiTileCrossCnt = (FIELD_SIZE / pFieldProp.fTileSize)
    uiTileX = (((x - clWorldRgn.minPos.x) - uiFieldX * FIELD_SIZE) / pFieldProp.fTileSize)
    uiTileZ = (((z - clWorldRgn.minPos.z) - uiFieldZ * FIELD_SIZE) / pFieldProp.fTileSize)

    uiTileIdx = uiTileX + uiTileZ * uiTileCrossCnt

    if uiTileIdx >= pFieldProp.uiTileCnt:
        return 0

    return pFieldProp.pTilePropChunk[uiTileIdx]

def GetTextAllIndex(self, x, z) -> "int":
    if None == m_ppFieldPropList:
        return 0xffffffff

    clWorldRgn = m_pParent.GetWorldRgn()

    #////////////////////////////////////////////////////////////////////////
    # Field
    #////////////////////////////////////////////////////////////////////////

    uiFieldCrossCnt = (( clWorldRgn.maxPos.x - clWorldRgn.minPos.x ) / FIELD_SIZE)
    uiFieldX = ((x - clWorldRgn.minPos.x) / FIELD_SIZE)
    uiFieldZ = ((z - clWorldRgn.minPos.z) / FIELD_SIZE)

    uiFieldIdx = uiFieldX + uiFieldZ * uiFieldCrossCnt

    if uiFieldIdx >= m_uiFieldPropCnt:
        return 0xffffffff

    return m_ppFieldPropList[uiFieldIdx].uiFieldProp == 0 ? 0xffffffff : m_ppFieldPropList[uiFieldIdx].uiFieldProp

def GetZoneIndex(self, x, z) -> "int":
    if None == m_ppFieldPropList:
        return 0xffffffff

    clWorldRgn = m_pParent.GetWorldRgn()

    #////////////////////////////////////////////////////////////////////////
    # Field
    #////////////////////////////////////////////////////////////////////////

    uiFieldCrossCnt = (( clWorldRgn.maxPos.x - clWorldRgn.minPos.x ) / FIELD_SIZE)
    uiFieldX = ((x - clWorldRgn.minPos.x) / FIELD_SIZE)
    uiFieldZ = ((z - clWorldRgn.minPos.z) / FIELD_SIZE)

    uiFieldIdx = uiFieldX + uiFieldZ * uiFieldCrossCnt

    if uiFieldIdx >= m_uiFieldPropCnt:
        return 0xffffffff

    return m_ppFieldPropList[uiFieldIdx].uiFieldProp == 0 ? 0xffffffff : m_ppFieldPropList[uiFieldIdx].uiFieldProp / 1000

def Destroy(self) -> None:
    if m_ppFieldPropList:
        while True:  # was: for(unsigned int i = 0; i < m_uiFieldPropCnt; ++i)  TODO(snake): figure out what this loop does
            if m_ppFieldPropList[i]:
                if m_ppFieldPropList[i].pTilePropChunk:
                    del m_ppFieldPropList[i].pTilePropChunk

                    m_ppFieldPropList[i].pTilePropChunk = None

                del m_ppFieldPropList[i]

                m_ppFieldPropList[i] = None

        del m_ppFieldPropList

        m_ppFieldPropList = None
