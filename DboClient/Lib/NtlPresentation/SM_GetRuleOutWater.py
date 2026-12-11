# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SM_GetRuleOutWater.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SM_GetRuleOutWater.cpp` (506 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from SM_GetRuleOutWater import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

dSM_GETRULEOUTWATER_OFFSET_ALPHA = 127

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    DestroySelfRetMap()

def DestroySelfRetMap(self) -> "RwBool":
    The = m_SelfRetMap.begin()
    while The != m_SelfRetMap.end():
        pDel = CSM_GetRuleOutWater_RetContainer((*The).second)
        NTL_DELETE(pDel)

        The += 1
    m_SelfRetMap.clear()

    return True

def Execute(self, _SMETI) -> "RwBool":
    return True

def GetAnalysis(self) -> "VOID":
    _pRet = NTL_NEW CSM_GetRuleOutWater_RetContainer

    _pRet.eRuleOutType = m_RetContainer.eRuleOutType
    _pRet.vTranslation = m_RetContainer.vTranslation

    return VOID(_pRet)

def CheckSector(self, _pFileMemPos) -> "RwBool":
    #
    # WorldFileFormat - SectorMethod

    iWorldSectorVertNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
    pvHeightfield = NTL_NEW RwV3d[iWorldSectorVertNum]
    bRet = False
    bWaterExistence = False

    _pFileMemPos = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMemGetVertex(_pFileMemPos, 0, iWorldSectorVertNum, pvHeightfield)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(_pFileMemPos, AW_HEGITHFIELD)

    CopyMemory(bWaterExistence, _pFileMemPos, len(RwBool))
    _pFileMemPos += (len(RwBool))

    if bWaterExistence:
        fHeight: "RwReal" = None
        rgbaDiffuse: "RwRGBA" = None

        #////////////////////////////////////////////////////////////////////////
        # 필요한 정보를 복사해두고 파일포인터를 스킵해둔다.
        #////////////////////////////////////////////////////////////////////////
        # Use : Height
        CopyMemory(fHeight, _pFileMemPos, len(RwReal))
        _pFileMemPos += (len(RwReal))

        # Use : Diffuse
        CopyMemory(rgbaDiffuse, _pFileMemPos, len(RwRGBA))
        _pFileMemPos += (len(RwRGBA))

        # Skip : renderstate source : dst : rotate : scale
        _pFileMemPos += (len(DWORD) * 2) + (len(RwReal) * 2)

        # Skip : Depth Map Size
        Size = 0
        CopyMemory(Size, _pFileMemPos, len(RwInt32))
        _pFileMemPos += len(RwInt32)

        _pFileMemPos += (len(RwReal) * 2) + len(RwInt32)

        bDepthMapExistence: "RwBool" = None
        CopyMemory(bDepthMapExistence, _pFileMemPos, len(RwBool))
        _pFileMemPos += len(RwBool)

        if bDepthMapExistence:
            _pFileMemPos += (len(BYTE) * Size * Size)

        #////////////////////////////////////////////////////////////////////////
        # 실질적인 검사를 한다.
        #////////////////////////////////////////////////////////////////////////
        # Water Check
        if True:  # scoped block (python does not have those, so here is an if)
            # Ahpha Check
            m_RetContainer.eRuleOutType = CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_NONE
            if rgbaDiffuse.alpha <= dSM_GETRULEOUTWATER_OFFSET_ALPHA:
                m_RetContainer.eRuleOutType |= CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_ALPHA

            # Heightfield Check
            bCheckHeightfield = False
            for i in range(0, iWorldSectorVertNum):
                if pvHeightfield[i].y < fHeight:
                    bCheckHeightfield = True
                    break

            if not bCheckHeightfield:
                m_RetContainer.eRuleOutType |= CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_LOWER

            if m_RetContainer.eRuleOutType:
                m_RetContainer.vTranslation = pvHeightfield[iWorldSectorVertNum / 2]
                m_RetContainer.vTranslation.y = fHeight
                bRet = True

    NTL_ARRAY_DELETE(pvHeightfield)
    return bRet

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

    if not fopen_s(pFile, "SM_GET_RULE_OUT_WATER.rpt", "wt"):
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
            pRetContainer = CSM_GetRuleOutWater_RetContainer((*The).second)

            if pRetContainer.eRuleOutType & CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_ALPHA:
                fprintf(pFile, "(ALPHA)")
            if pRetContainer.eRuleOutType & CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_LOWER:
                fprintf(pFile, "(LOWER)")

            fprintf(pFile, " : POS(%.1f, %.1f, %.1f)\n", pRetContainer.vTranslation.x, pRetContainer.vTranslation.y, pRetContainer.vTranslation.z)

            The += 1

        fclose(pFile)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

dSM_GETRULEOUTWATER_OFFSET_ALPHA = 127

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    DestroySelfRetMap()

def DestroySelfRetMap(self) -> "RwBool":
    The = m_SelfRetMap.begin()
    while The != m_SelfRetMap.end():
        pDel = CSM_GetRuleOutWater_RetContainer((*The).second)
        NTL_DELETE(pDel)

        The += 1
    m_SelfRetMap.clear()

    return True

def Execute(self, _SMETI) -> "RwBool":
    return True

def GetAnalysis(self) -> "VOID":
    _pRet = NTL_NEW CSM_GetRuleOutWater_RetContainer

    _pRet.eRuleOutType = m_RetContainer.eRuleOutType
    _pRet.vTranslation = m_RetContainer.vTranslation

    return VOID(_pRet)

def CheckSector(self, _pFileMemPos) -> "RwBool":
    #
    # WorldFileFormat - SectorMethod

    iWorldSectorVertNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
    pvHeightfield = NTL_NEW RwV3d[iWorldSectorVertNum]
    bRet = False
    bWaterExistence = False

    _pFileMemPos = Skip_Material(_pFileMemPos)

    CopyMemory(pvHeightfield, _pFileMemPos, len(RwV3d) * iWorldSectorVertNum)
    _pFileMemPos += (len(RwV3d) * iWorldSectorVertNum)

    _pFileMemPos = Skip_Diffuse(_pFileMemPos)
    _pFileMemPos = Skip_Doodads(_pFileMemPos)

    CopyMemory(bWaterExistence, _pFileMemPos, len(RwBool))
    _pFileMemPos += (len(RwBool))

    if bWaterExistence:
        fHeight: "RwReal" = None
        rgbaDiffuse: "RwRGBA" = None

        #////////////////////////////////////////////////////////////////////////
        # 필요한 정보를 복사해두고 파일포인터를 스킵해둔다.
        #////////////////////////////////////////////////////////////////////////
        # Use : Height
        CopyMemory(fHeight, _pFileMemPos, len(RwReal))
        _pFileMemPos += (len(RwReal))

        # Use : Diffuse
        CopyMemory(rgbaDiffuse, _pFileMemPos, len(RwRGBA))
        _pFileMemPos += (len(RwRGBA))

        # Skip : renderstate source : dst : rotate : scale
        _pFileMemPos += (len(DWORD) * 2) + (len(RwReal) * 2)

        # Skip : Depth Map Size
        Size = 0
        CopyMemory(Size, _pFileMemPos, len(RwInt32))
        _pFileMemPos += len(RwInt32)

        _pFileMemPos += (len(RwReal) * 2) + len(RwInt32)

        bDepthMapExistence: "RwBool" = None
        CopyMemory(bDepthMapExistence, _pFileMemPos, len(RwBool))
        _pFileMemPos += len(RwBool)

        if bDepthMapExistence:
            _pFileMemPos += (len(BYTE) * Size * Size)

        #////////////////////////////////////////////////////////////////////////
        # 실질적인 검사를 한다.
        #////////////////////////////////////////////////////////////////////////
        # Water Check
        if True:  # scoped block (python does not have those, so here is an if)
            # Ahpha Check
            m_RetContainer.eRuleOutType = CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_NONE
            if rgbaDiffuse.alpha <= dSM_GETRULEOUTWATER_OFFSET_ALPHA:
                m_RetContainer.eRuleOutType |= CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_ALPHA

            # Heightfield Check
            bCheckHeightfield = False
            for i in range(0, iWorldSectorVertNum):
                if pvHeightfield[i].y < fHeight:
                    bCheckHeightfield = True
                    break

            if not bCheckHeightfield:
                m_RetContainer.eRuleOutType |= CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_LOWER

            if m_RetContainer.eRuleOutType:
                m_RetContainer.vTranslation = pvHeightfield[iWorldSectorVertNum / 2]
                m_RetContainer.vTranslation.y = fHeight
                bRet = True

    NTL_ARRAY_DELETE(pvHeightfield)
    return bRet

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

    if not fopen_s(pFile, "SM_GET_RULE_OUT_WATER.rpt", "wt"):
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
            pRetContainer = CSM_GetRuleOutWater_RetContainer((*The).second)

            if pRetContainer.eRuleOutType & CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_ALPHA:
                fprintf(pFile, "(ALPHA)")
            if pRetContainer.eRuleOutType & CSM_GetRuleOutWater_RetContainer.eRULEOUT_TYPE_LOWER:
                fprintf(pFile, "(LOWER)")

            fprintf(pFile, " : POS(%.1f, %.1f, %.1f)\n", pRetContainer.vTranslation.x, pRetContainer.vTranslation.y, pRetContainer.vTranslation.z)

            The += 1

        fclose(pFile)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
