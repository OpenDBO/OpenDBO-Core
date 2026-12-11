# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SM_GetTileTransparency.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SM_GetTileTransparency.cpp` (347 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)

from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)

from NtlWorldField import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlWorldSectorInfo import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from SM_GetTileTransparency import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    DestroySelfRetMap()

def DestroySelfRetMap(self) -> "RwBool":
    The = m_SelfRetMap.begin()
    while The != m_SelfRetMap.end():
        pDel = CSM_GetTileTransparency_RetContainer((*The).second)
        NTL_DELETE(pDel)

        The += 1
    m_SelfRetMap.clear()

    return True

def Execute(self, _SMETI) -> "RwBool":
    return True

def GetAnalysis(self) -> "VOID":
    _pRet = NTL_NEW CSM_GetTileTransparency_RetContainer

    _pRet.iFieldIndex = m_RetContainer.iFieldIndex
    _pRet.vTranslation = m_RetContainer.vTranslation

    return VOID(_pRet)

def CheckSector(self, _pFileMemPos) -> "RwBool":
    #
    # WorldFileFormat - SectorMethod

    #RwInt32		iWorldSectorVertNum		= dGET_WORLD_PARAM()->WorldSectorVertNum * dGET_WORLD_PARAM()->WorldSectorVertNum;
    bTileTransparency = False

    _pFileMemPos = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(_pFileMemPos, AW_HEGITHFIELD)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(_pFileMemPos)

    CopyMemory(bTileTransparency, _pFileMemPos, len(RwBool))
    _pFileMemPos += (len(RwBool))

    return bTileTransparency

def Analyze(self, _SectorIdx) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    Pos: "RwV3d" = None
    CurFieldIdx: "RwInt32" = None
    CurFieldFileMem: "CFileMem" = None
    SelSectorIdxCntInField: "RwInt32" = None
    pPosCurFileMem: "BYTE" = None
    bRet = False

    CNtlMath.MathRwV3dAssign(Pos, pMgr.m_pSectors[_SectorIdx].DatumPoint.x, pMgr.m_pSectors[_SectorIdx].DatumPoint.y, pMgr.m_pSectors[_SectorIdx].DatumPoint.z)
    CurFieldIdx = pMgr.GetFieldIdx(Pos)

    # selected sector index count in the current field file
    SelSectorIdxCntInField = pMgr.GetSelSectorIdxCntInField(_SectorIdx, CurFieldIdx)

    # load a field file and check the sector
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", CurFieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    CurFieldFileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    pPosCurFileMem = CurFieldFileMem.GetDat()
    #pPosCurFileMem = CNtlWorldFileMemAccessor::GetSPosOfMaterial(CurFieldFileMem.GetDat());

    for i in range(0, SelSectorIdxCntInField):
        pPosCurFileMem = GetNtlWorldSectorInfo().OutdoorSectorSkipToFileMem(pPosCurFileMem)

    if CheckSector(pPosCurFileMem):
        m_RetContainer.iFieldIndex = CurFieldIdx
        m_RetContainer.vTranslation = Pos
        bRet = True

    CurFieldFileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return bRet

def Report(self) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    pFile: "FILE" = None

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    ._chdir("Tool")
    ._chdir("Saber")
    ._chdir("Report")
    ._chdir("Sector Method")

    if not fopen_s(pFile, "SM_GET_TILE_TRANSPARENCY.rpt", "wt"):
        systemTime: "SYSTEMTIME" = None
        GetLocalTime(systemTime)

        szBuffer = [None] * 256  # was RwChar[256]
        nYear = systemTime.wYear
        nMonth = systemTime.wMonth
        nDay = systemTime.wDay
        nHour = systemTime.wHour
        nSecond = systemTime.wSecond
        nMinute = systemTime.wMinute
        fMilliseconds = systemTime.wMilliseconds / 1000.
        sprintf_s(szBuffer, "%d년 %d월 %d일 %d시 %d분 %d초", nYear, nMonth, nDay, nHour, nMinute, nSecond)

        fprintf(pFile, "========== %s ==========\n", szBuffer)

        The = m_SelfRetMap.begin()
        while The != m_SelfRetMap.end():
            pRetContainer = CSM_GetTileTransparency_RetContainer((*The).second)

            fprintf(pFile, " : FIELD_INDEX(%d) : SECTOR_POS(%.1f, %.1f, %.1f)\n", pRetContainer.iFieldIndex, pRetContainer.vTranslation.x, pRetContainer.vTranslation.y, pRetContainer.vTranslation.z)
            The += 1

        fclose(pFile)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    DestroySelfRetMap()

def DestroySelfRetMap(self) -> "RwBool":
    The = m_SelfRetMap.begin()
    while The != m_SelfRetMap.end():
        pDel = CSM_GetTileTransparency_RetContainer((*The).second)
        NTL_DELETE(pDel)

        The += 1
    m_SelfRetMap.clear()

    return True

def Execute(self, _SMETI) -> "RwBool":
    return True

def GetAnalysis(self) -> "VOID":
    _pRet = NTL_NEW CSM_GetTileTransparency_RetContainer

    _pRet.iFieldIndex = m_RetContainer.iFieldIndex
    _pRet.vTranslation = m_RetContainer.vTranslation

    return VOID(_pRet)

def CheckSector(self, _pFileMemPos) -> "RwBool":
    #
    # WorldFileFormat - SectorMethod

    #RwInt32		iWorldSectorVertNum		= dGET_WORLD_PARAM()->WorldSectorVertNum * dGET_WORLD_PARAM()->WorldSectorVertNum;
    bTileTransparency = False

    _pFileMemPos = Skip_Material(_pFileMemPos)
    _pFileMemPos = Skip_Heightfield(_pFileMemPos)
    _pFileMemPos = Skip_Diffuse(_pFileMemPos)
    _pFileMemPos = Skip_Doodads(_pFileMemPos)
    _pFileMemPos = Skip_Water(_pFileMemPos)
    _pFileMemPos = Skip_Shadow(_pFileMemPos)
    _pFileMemPos = Skip_Effects(_pFileMemPos)
    _pFileMemPos = Skip_SE(_pFileMemPos)
    # CZ-SS
    #_pFileMemPos = Skip_SS(_pFileMemPos);
    _pFileMemPos = Skip_SectorCull(_pFileMemPos)

    CopyMemory(bTileTransparency, _pFileMemPos, len(RwBool))
    _pFileMemPos += (len(RwBool))

    return bTileTransparency

def Analyze(self, _SectorIdx) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    Pos: "RwV3d" = None
    CurFieldIdx: "RwInt32" = None
    CurFieldFileMem: "CFileMem" = None
    SelSectorIdxCntInField: "RwInt32" = None
    pPosCurFileMem: "BYTE" = None
    bRet = False

    CNtlMath.MathRwV3dAssign(Pos, pMgr.m_pSectors[_SectorIdx].DatumPoint.x, pMgr.m_pSectors[_SectorIdx].DatumPoint.y, pMgr.m_pSectors[_SectorIdx].DatumPoint.z)
    CurFieldIdx = pMgr.GetFieldIdx(Pos)

    # selected sector index count in the current field file
    SelSectorIdxCntInField = pMgr.GetSelSectorIdxCntInField(_SectorIdx, CurFieldIdx)

    # load a field file and check the sector
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", CurFieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    CurFieldFileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    pPosCurFileMem = CNtlWorldFileMemAccessor.GetSPosOfMaterial(CurFieldFileMem.GetDat())

    for i in range(0, SelSectorIdxCntInField):
        pPosCurFileMem = CNtlWorldFileMemAccessor.Skip_Sector(pPosCurFileMem)

    if CheckSector(pPosCurFileMem):
        m_RetContainer.iFieldIndex = CurFieldIdx
        m_RetContainer.vTranslation = Pos
        bRet = True

    CurFieldFileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return bRet

def Report(self) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    pFile: "FILE" = None

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    ._chdir("Tool")
    ._chdir("Saber")
    ._chdir("Report")
    ._chdir("Sector Method")

    if not fopen_s(pFile, "SM_GET_TILE_TRANSPARENCY.rpt", "wt"):
        systemTime: "SYSTEMTIME" = None
        GetLocalTime(systemTime)

        szBuffer = [None] * 256  # was RwChar[256]
        nYear = systemTime.wYear
        nMonth = systemTime.wMonth
        nDay = systemTime.wDay
        nHour = systemTime.wHour
        nSecond = systemTime.wSecond
        nMinute = systemTime.wMinute
        fMilliseconds = systemTime.wMilliseconds / 1000.
        sprintf_s(szBuffer, "%d년 %d월 %d일 %d시 %d분 %d초", nYear, nMonth, nDay, nHour, nMinute, nSecond)

        fprintf(pFile, "========== %s ==========\n", szBuffer)

        The = m_SelfRetMap.begin()
        while The != m_SelfRetMap.end():
            pRetContainer = CSM_GetTileTransparency_RetContainer((*The).second)

            fprintf(pFile, " : FIELD_INDEX(%d) : SECTOR_POS(%.1f, %.1f, %.1f)\n", pRetContainer.iFieldIndex, pRetContainer.vTranslation.x, pRetContainer.vTranslation.y, pRetContainer.vTranslation.z)
            The += 1

        fclose(pFile)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
