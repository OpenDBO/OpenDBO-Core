# -*- coding: utf-8 -*-
"""
DboShared/NtlGameTable/DboWeInfoGroup.py

Python module, lovingly hand-ported from `DboShared/NtlGameTable/DboWeInfoGroup.cpp` (384 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlNaviWorldAttribute.cpp
#
#	Begin		:	2006-12-12 first written
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hong Ho Dong   ( battery@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************
from stdafx import *  # noqa: F403 (it is fine)
import crtdbg  # surely this is on PyPI
import stdio  # surely this is on PyPI
import string  # surely this is on PyPI
from DboWeInfoGroup import *  # noqa: F403 (it is fine)


def __init__(self):
    m_bFieldDataLoaded(False),
m_pTileInfo(None),
m_pFieldTextAll(None),
m_pFieldZone(None),
m_nAllFieldNum(0),
m_nWidthFieldNum(0),
m_nHeightFieldNum(0),
m_nWidthHalfSize(0),
m_nHeightHalfSize(0)


def __del__(self):
    Destroy()


def Create(self, pszTileFullPathFileName, pszFieldFullPathFileName) -> "bool":
    if IsTileDataLoaded() or IsFieldDataLoaded():
        Destroy()

    fp = None

    if pszTileFullPathFileName != None:
        if fopen_s(fp, pszTileFullPathFileName, "rb") != 0:
            print("%s: File not load\n", pszTileFullPathFileName)
            return False

        fread(m_nAllFieldNum, len(m_nAllFieldNum), 1, fp)

        m_nWidthFieldNum = sqrt(m_nAllFieldNum)
        m_nHeightFieldNum = m_nWidthFieldNum

        m_nWidthHalfSize = m_nWidthFieldNum * NTL_SIZE_FIELD / 2
        m_nHeightHalfSize = m_nHeightFieldNum * NTL_SIZE_FIELD / 2

        if m_nAllFieldNum != 0:
            m_pTileInfo = DWORD[m_nAllFieldNum * NTL_NUM_FIELD_TILE]
        else:
            _ASSERT(0)

            if fp != None:
                fclose(fp)

            return False

        for i in range(0, m_nAllFieldNum):
            if fread(m_pTileInfo[i*NTL_NUM_FIELD_TILE], NTL_NUM_FIELD_TILE * len(DWORD), 1, fp) != 1:
                _ASSERT(0)
                break

        if fp != None:
            fclose(fp)

        #	sprintf_s(buffer, "%s: File load\n", pszTileFullPathFileName);
        #	OutputDebugString(buffer);
        m_bTileDataLoaded = True

    if pszFieldFullPathFileName != None:
        if fopen_s(fp, pszFieldFullPathFileName, "rb") != 0:
            print("%s: File not load\n", pszFieldFullPathFileName)
            return False

        fread(m_nAllFieldNum, len(m_nAllFieldNum), 1, fp)
        m_nWidthFieldNum = sqrt(m_nAllFieldNum)
        m_nHeightFieldNum = m_nWidthFieldNum

        m_nWidthHalfSize = m_nWidthFieldNum * NTL_SIZE_FIELD / 2
        m_nHeightHalfSize = m_nHeightFieldNum * NTL_SIZE_FIELD / 2

        if m_nAllFieldNum != 0:
            m_pFieldTextAll = TBLIDX[m_nAllFieldNum]
            m_pFieldZone = ZONEID[m_nAllFieldNum]
        else:
            _ASSERT(0)

            if fp != None:
                fclose(fp)

            return False

        for i in range(0, m_nAllFieldNum):
            if fread(m_pFieldTextAll[i], len(TBLIDX), 1, fp) != 1:
                _ASSERT(0)
                break

            if 0 == m_pFieldTextAll[i]:
                m_pFieldTextAll[i] = INVALID_TBLIDX

            if INVALID_TBLIDX == m_pFieldTextAll[i]:
                m_pFieldZone[i] = INVALID_ZONEID
            else:
                m_pFieldZone[i] = m_pFieldTextAll[i] / 1000

        if fp != None:
            fclose(fp)

        #	sprintf_s(buffer, "%s: File load\n", pszFieldFullPathFileName);
        #	OutputDebugString(buffer);

        m_bFieldDataLoaded = True

    return True


def Destroy(self) -> None:
    if m_pTileInfo:
        del m_pTileInfo
        m_pTileInfo = None

    if m_pFieldTextAll:
        del m_pFieldTextAll
        m_pFieldTextAll = None

    if m_pFieldZone:
        del m_pFieldZone
        m_pFieldZone = None

    m_bTileDataLoaded = False
    m_bFieldDataLoaded = False

def GetAttribute(self, x, z) -> "DWORD":
    if not IsTileDataLoaded():
        return 0

    #Tile 좌표계로 변환
    fTileCoordX = x + m_nWidthHalfSize
    fTileCoordZ = z + m_nHeightHalfSize

    nFieldNum = int(fTileCoordX) / NTL_SIZE_FIELD +
    int(fTileCoordZ) / NTL_SIZE_FIELD * m_nWidthFieldNum

    nFieldInTileX = ((int(fTileCoordX) % NTL_SIZE_FIELD) / NTL_SIZE_TILE)
    nFieldInTileZ = ((int(fTileCoordZ) % NTL_SIZE_FIELD) / NTL_SIZE_TILE)

    nTileNum = nFieldInTileZ * NTL_NUM_WIDTH_FIELD_TILE + nFieldInTileX

    return m_pTileInfo[nFieldNum * NTL_NUM_FIELD_TILE + nTileNum]

def GetTextAllIndex(self, x, z) -> "TBLIDX":
    textindex = INVALID_TBLIDX

    if not IsFieldDataLoaded():
        return textindex

    fTileCoordX = x + m_nWidthHalfSize
    fTileCoordZ = z + m_nHeightHalfSize

    nFieldNum = (fTileCoordX / NTL_SIZE_FIELD) + (fTileCoordZ / NTL_SIZE_FIELD) * m_nWidthFieldNum

    return m_pFieldTextAll[nFieldNum]

def GetZoneIndex(self, x, z) -> "ZONEID":
    zoneid = INVALID_ZONEID

    if not IsFieldDataLoaded():
        return zoneid

    fTileCoordX = x + m_nWidthHalfSize
    fTileCoordZ = z + m_nHeightHalfSize

    nFieldNum = (fTileCoordX / NTL_SIZE_FIELD) + (fTileCoordZ / NTL_SIZE_FIELD) * m_nWidthFieldNum

    return m_pFieldZone[nFieldNum]

def CanSee(self, curX, curY, curZ, desX, desY, desZ) -> "bool":
    if not IsTileDataLoaded():
        return True

    float a,b,c,d,e,f
    a = curX
    b = curY
    c = curZ
    d = desX
    e = desY
    f = desZ

    return True

def __init__(self):
    pass  # TODO(snake): port the rest of this


def __del__(self):
    Destroy()

def Create(self, pszTilePath, pszFieldPath, pWorldTable) -> "bool":
    szBuffer1 = [None] * 1024  # was char[1024]
    szBuffer2 = [None] * 1024  # was char[1024]
    pTileFileName = None
    pFieldFileName = None

    pWorldData = None

    for e in :TABLEIT iterTable = pWorldTable.Begin() ; iterTable != pWorldTable.End() ; iterTable += 1:
        pWorldData = (iterTable.second)
        if pWorldData == None:
            _ASSERT(0)
            return False

        if m_mapTableList.find( pWorldData.tblidx ) != m_mapTableList.end():
            _ASSERT(0)
            return False

        if None == pszTilePath:
            pTileFileName = None
        else:
            sprintf_s(szBuffer1,"%s\\%s", pszTilePath, pWorldData.szName)
            pTileFileName = szBuffer1

        if None == pszFieldPath:
            pFieldFileName = None
        else:
            sprintf_s(szBuffer2,"%s\\%s", pszFieldPath, pWorldData.szName)
            pFieldFileName = szBuffer2

        pDboWeInfo = CDboWeInfo
        if pDboWeInfo.Create(pTileFileName, pFieldFileName) == True:
            m_mapTableList[pWorldData.tblidx] = pDboWeInfo
        else:
            del pDboWeInfo
            pDboWeInfo = None
    return True


def Destroy(self) -> None:
    stMapIT = m_mapTableList.begin()
    endMapIT = m_mapTableList.end()

    while True:  # was: for(;stMapIT != endMapIT;)  TODO(snake): figure out what this loop does
        pData = stMapIT.second
        if pData != None:
            del pData
            pData = None
        stMapIT += 1
    m_mapTableList.clear()

def GetAttribute(self, uiWorldIndex, x, z) -> "DWORD":
    if m_mapTableList.find(uiWorldIndex) == m_mapTableList.end():
        print("GetAttribute: world tblidx %d not found \n", uiWorldIndex)
        return 0

    return m_mapTableList[uiWorldIndex].GetAttribute(x, z)

def GetTextAllIndex(self, worldTblidx, x, z) -> "TBLIDX":
    it = m_mapTableList.find(worldTblidx)
    if it == m_mapTableList.end():
        return INVALID_TBLIDX
    else:
        return it.second.GetTextAllIndex(x, z)

    return INVALID_TBLIDX

def GetZoneIndex(self, worldTblidx, x, z) -> "ZONEID":
    it = m_mapTableList.find(worldTblidx)
    if it == m_mapTableList.end():
        return INVALID_TBLIDX
    else:
        return it.second.GetZoneIndex(x, z)

def CanSee(self, uiWorldIndex, curX, curY, curZ, desX, desY, desZ) -> "bool":
    it = m_mapTableList.find(uiWorldIndex)
    if it == m_mapTableList.end():
        return False
    else:
        return it.second.CanSee(curX, curY, curZ, desX, desY, desZ)
