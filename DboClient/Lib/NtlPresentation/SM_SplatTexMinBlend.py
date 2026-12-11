# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SM_SplatTexMinBlend.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SM_SplatTexMinBlend.cpp` (595 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from SM_SplatTexMinBlend import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)
from NtlWorldSectorInfo import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlWorldField import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from FileMem import *  # noqa: F403 (it is fine)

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
        pDel = CSM_SplatTexMinBlend_RetContainer((*The).second)
        NTL_DELETE(pDel)

        The += 1
    m_SelfRetMap.clear()

    return True

def RemoveSplatTex(self, _FieldIdx, _SectorIdx, _Indices2Del) -> "VOID":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    CurFieldFileMem: "CFileMem" = None
    SelSectorIdxCntInField: "RwInt32" = None
    pPosCurFileMem: "BYTE" = None

    SelSectorIdxCntInField = pMgr.GetSelSectorIdxCntInField(_SectorIdx, _FieldIdx)

    # load a field file and check the sector
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", _FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    CurFieldFileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    pPosCurFileMem = CurFieldFileMem.GetDat()
    #pPosCurFileMem = CNtlWorldFileMemAccessor::GetSPosOfMaterial(CurFieldFileMem.GetDat());

    pNewFieldFile: "FILE" = None
    if not fopen_s(pNewFieldFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        for i in range(0, 4):
            if SelSectorIdxCntInField != i:
                pPosCurFileMem = GetNtlWorldSectorInfo().OutdoorSectorSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
            else:
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorMaterialSaveIntoFileFromFileMemSplatTexMinBlend(pNewFieldFile, pPosCurFileMem, _Indices2Del)

                pPosCurFileMem = GetNtlWorldSectorInfo().SectorHeightfieldSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorPrelightsSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)

                pPosCurFileMem = GetNtlWorldSectorInfo().SectorObjectSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem, AW_HEGITHFIELD)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorWaterSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorShadowSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorEffectSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorSoundEffectSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorCullSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorTileTransparencySaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorShoreLineSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorDecalSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorPlantSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorWorldLightSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorOccluderSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorHeatHazeObjectSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorLightObjectSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
                pPosCurFileMem = GetNtlWorldSectorInfo().SectorDojoSaveIntoFileFromFileMem(pNewFieldFile, pPosCurFileMem)
    fclose(pNewFieldFile)

    CurFieldFileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def Execute(self, _SMETI) -> "RwBool":
    if _SMETI != eSMETI_SECTOR:
        return True

    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    TmpPos: "RwV3d" = None
    CurSectorIdx: "RwInt32" = None
    CurFieldIdx: "RwInt32" = None
    CurFieldFileMem: "CFileMem" = None

    The = m_SelfRetMap.begin()
    while The != m_SelfRetMap.end():
        # get current sector and field indices
        CurSectorIdx = (*The).first

        CNtlMath.MathRwV3dAssign(TmpPos, pMgr.m_pSectors[CurSectorIdx].DatumPoint.x, pMgr.m_pSectors[CurSectorIdx].DatumPoint.y, pMgr.m_pSectors[CurSectorIdx].DatumPoint.z)
        CurFieldIdx = pMgr.GetFieldIdx(TmpPos)

        pCurRetContainer = CSM_SplatTexMinBlend_RetContainer((*The).second)
        SplatLayerIndices2Del = [None] * dNTL_SPLAT_LAYER_NUM  # was RwBool[dNTL_SPLAT_LAYER_NUM]

        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            SplatLayerIndices2Del[i] = ((pCurRetContainer.m_AverageAlphaDensity[i] < dMIN_BLEND_DENSITY) ? True : False)

        RemoveSplatTex(CurFieldIdx, CurSectorIdx, SplatLayerIndices2Del)

        The += 1

    return True

def CheckSector(self, _pFileMemPos) -> "RwBool":
    #
    # WorldFileFormat - SectorMethod

    BoolFlag: "RwBool" = None
    pAlphaValueArray = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]
    Ret = False

    _pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)
    _pFileMemPos += (len(D3DXMATRIX))
    _pFileMemPos += (len(D3DXMATRIX))
    _pFileMemPos += (len(RwReal))
    _pFileMemPos += (len(RwUInt8))

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        CopyMemory(BoolFlag, _pFileMemPos, len(RwBool))
        _pFileMemPos += (len(RwBool))

        if BoolFlag:
            _pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            CopyMemory(BoolFlag, _pFileMemPos, len(RwBool))
            _pFileMemPos += (len(RwBool))

            if BoolFlag:
                _pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                CopyMemory(pAlphaValueArray, _pFileMemPos, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                _pFileMemPos += (len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)

                m_RetContainer.m_AverageAlphaDensity[i] = CNtlPLResourceManager.GetInstance().GetAlphaAverageDensity(pAlphaValueArray, dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                if m_RetContainer.m_AverageAlphaDensity[i] < dMIN_BLEND_DENSITY:
                    Ret = True

            _pFileMemPos += (len(D3DXMATRIX))
            _pFileMemPos += (len(D3DXMATRIX))
            _pFileMemPos += (len(RwReal))
            _pFileMemPos += (len(RwUInt8))
        else:
            m_RetContainer.m_AverageAlphaDensity[i] = -999.0

    NTL_ARRAY_DELETE(pAlphaValueArray)

    return Ret

def GetAnalysis(self) -> "VOID":
    _pRet = NTL_NEW CSM_SplatTexMinBlend_RetContainer

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        _pRet.m_AverageAlphaDensity[i] = m_RetContainer.m_AverageAlphaDensity[i]

    return VOID(_pRet)

def Analyze(self, _SectorIdx) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    Pos: "RwV3d" = None
    CurFieldIdx: "RwInt32" = None
    CurFieldFileMem: "CFileMem" = None
    SelSectorIdxCntInField: "RwInt32" = None
    pPosCurFileMem: "BYTE" = None
    Ret = False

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
        Ret = True

    CurFieldFileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return Ret

def Report(self) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    CurSectorIdx: "RwInt32" = None
    pFile: "FILE" = None

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    ._chdir("Tool")
    ._chdir("Saber")
    ._chdir("Report")
    ._chdir("Sector Method")

    if not fopen_s(pFile, "SM_SPLAT_TEX_MIN_BLEND.rpt", "wt"):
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
            CurSectorIdx = RwInt32((*The).first)

            TmpPos: "RwV3d" = None
            CNtlMath.MathRwV3dAssign(TmpPos, pMgr.m_pSectors[CurSectorIdx].DatumPoint.x, pMgr.m_pSectors[CurSectorIdx].DatumPoint.y, pMgr.m_pSectors[CurSectorIdx].DatumPoint.z)
            fprintf(pFile, "%d's sector(%d's field)\n", CurSectorIdx, pMgr.GetFieldIdx(TmpPos))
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
        pDel = CSM_SplatTexMinBlend_RetContainer((*The).second)
        NTL_DELETE(pDel)

        The += 1
    m_SelfRetMap.clear()

    return True

def RemoveSplatTex(self, _FieldIdx, _SectorIdx, _Indices2Del) -> "VOID":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    CurFieldFileMem: "CFileMem" = None
    SelSectorIdxCntInField: "RwInt32" = None
    pPosCurFileMem: "BYTE" = None

    SelSectorIdxCntInField = pMgr.GetSelSectorIdxCntInField(_SectorIdx, _FieldIdx)

    # load a field file and check the sector
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", _FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    CurFieldFileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")
    pPosCurFileMem = CNtlWorldFileMemAccessor.GetSPosOfMaterial(CurFieldFileMem.GetDat())

    pNewFieldFile: "FILE" = None
    if not fopen_s(pNewFieldFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        for i in range(0, 4):
            if SelSectorIdxCntInField != i:
                pPosCurFileMem = Save_Sector(pPosCurFileMem, pNewFieldFile)
            else:
                pPosCurFileMem = OnSM_SplatTexMinBlend(pPosCurFileMem, pNewFieldFile, _Indices2Del)
                pPosCurFileMem = Save_Heightfield(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Diffuse(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Doodads(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Water(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Shadow(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Effects(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_SE(pPosCurFileMem, pNewFieldFile)
                # CZ-SS
                #pPosCurFileMem = Save_SS(pPosCurFileMem, pNewFieldFile);
                pPosCurFileMem = Save_SectorCull(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_TileTransparency(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Shoreline(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Decal(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Plant(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_WorldLight(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Occluder(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_HeatHazeObject(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_LightObject(pPosCurFileMem, pNewFieldFile)
                pPosCurFileMem = Save_Dojo(pPosCurFileMem, pNewFieldFile)
    fclose(pNewFieldFile)

    CurFieldFileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

def Execute(self, _SMETI) -> "RwBool":
    if _SMETI != eSMETI_SECTOR:
        return True

    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    TmpPos: "RwV3d" = None
    CurSectorIdx: "RwInt32" = None
    CurFieldIdx: "RwInt32" = None
    CurFieldFileMem: "CFileMem" = None

    The = m_SelfRetMap.begin()
    while The != m_SelfRetMap.end():
        # get current sector and field indices
        CurSectorIdx = (*The).first

        CNtlMath.MathRwV3dAssign(TmpPos, pMgr.m_pSectors[CurSectorIdx].DatumPoint.x, pMgr.m_pSectors[CurSectorIdx].DatumPoint.y, pMgr.m_pSectors[CurSectorIdx].DatumPoint.z)
        CurFieldIdx = pMgr.GetFieldIdx(TmpPos)

        pCurRetContainer = CSM_SplatTexMinBlend_RetContainer((*The).second)
        SplatLayerIndices2Del = [None] * dNTL_SPLAT_LAYER_NUM  # was RwBool[dNTL_SPLAT_LAYER_NUM]

        for i in range(0, dNTL_SPLAT_LAYER_NUM):
            SplatLayerIndices2Del[i] = ((pCurRetContainer.m_AverageAlphaDensity[i] < dMIN_BLEND_DENSITY) ? True : False)

        RemoveSplatTex(CurFieldIdx, CurSectorIdx, SplatLayerIndices2Del)

        The += 1

    return True

def CheckSector(self, _pFileMemPos) -> "RwBool":
    #
    # WorldFileFormat - SectorMethod

    BoolFlag: "RwBool" = None
    pAlphaValueArray = NTL_NEW BYTE [dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum]
    Ret = False

    _pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)
    _pFileMemPos += (len(D3DXMATRIX))
    _pFileMemPos += (len(D3DXMATRIX))
    _pFileMemPos += (len(RwReal))
    _pFileMemPos += (len(RwUInt8))

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        CopyMemory(BoolFlag, _pFileMemPos, len(RwBool))
        _pFileMemPos += (len(RwBool))

        if BoolFlag:
            _pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            CopyMemory(BoolFlag, _pFileMemPos, len(RwBool))
            _pFileMemPos += (len(RwBool))

            if BoolFlag:
                _pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                CopyMemory(pAlphaValueArray, _pFileMemPos, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                _pFileMemPos += (len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)

                m_RetContainer.m_AverageAlphaDensity[i] = CNtlPLResourceManager.GetInstance().GetAlphaAverageDensity(pAlphaValueArray, dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                if m_RetContainer.m_AverageAlphaDensity[i] < dMIN_BLEND_DENSITY:
                    Ret = True

            _pFileMemPos += (len(D3DXMATRIX))
            _pFileMemPos += (len(D3DXMATRIX))
            _pFileMemPos += (len(RwReal))
            _pFileMemPos += (len(RwUInt8))
        else:
            m_RetContainer.m_AverageAlphaDensity[i] = -999.0

    NTL_ARRAY_DELETE(pAlphaValueArray)

    return Ret

def GetAnalysis(self) -> "VOID":
    _pRet = NTL_NEW CSM_SplatTexMinBlend_RetContainer

    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        _pRet.m_AverageAlphaDensity[i] = m_RetContainer.m_AverageAlphaDensity[i]

    return VOID(_pRet)

def Analyze(self, _SectorIdx) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    Pos: "RwV3d" = None
    CurFieldIdx: "RwInt32" = None
    CurFieldFileMem: "CFileMem" = None
    SelSectorIdxCntInField: "RwInt32" = None
    pPosCurFileMem: "BYTE" = None
    Ret = False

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
        Ret = True

    CurFieldFileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return Ret

def Report(self) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    CurSectorIdx: "RwInt32" = None
    pFile: "FILE" = None

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    ._chdir("Tool")
    ._chdir("Saber")
    ._chdir("Report")
    ._chdir("Sector Method")

    if not fopen_s(pFile, "SM_SPLAT_TEX_MIN_BLEND.rpt", "wt"):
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
            CurSectorIdx = RwInt32((*The).first)

            TmpPos: "RwV3d" = None
            CNtlMath.MathRwV3dAssign(TmpPos, pMgr.m_pSectors[CurSectorIdx].DatumPoint.x, pMgr.m_pSectors[CurSectorIdx].DatumPoint.y, pMgr.m_pSectors[CurSectorIdx].DatumPoint.z)
            fprintf(pFile, "%d's sector(%d's field)\n", CurSectorIdx, pMgr.GetFieldIdx(TmpPos))
            The += 1

        fclose(pFile)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
