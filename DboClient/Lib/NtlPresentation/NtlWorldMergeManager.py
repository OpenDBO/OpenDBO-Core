# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldMergeManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldMergeManager.cpp` (8543 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlNaviDataMng import *  # noqa: F403 (it is fine)
from NtlWorldMergeManager import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlStringUtil import *  # noqa: F403 (it is fine)
from NtlPLGameProperty import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)
from NtlPLObjectType import *  # noqa: F403 (it is fine)

from NtlWorldSectorInfo import *  # noqa: F403 (it is fine)
from NtlWorldFieldInfo import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

# #ifdef dNTL_WORLD_TOOL_MODE


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self, arg1) -> "CNtlWorldMergeManager":
    g_NtlWorldMergeManager: "CNtlWorldMergeManager" = None
    return &g_NtlWorldMergeManager

def VerifyMergeWorld(self, _pPathName) -> "RwBool":
    NtlWorldParamSrc: "sNtlWorldParam" = None
    CopyMemory(NtlWorldParamSrc, dGET_WORLD_PARAM(), len(sNtlWorldParam))


    if strcmp(NtlWorldParamSrc.WorldVer, m_NtlWorldParam2Merge.WorldVer):
        return False

    if NtlWorldParamSrc.WorldHeightfieldNum != m_NtlWorldParam2Merge.WorldHeightfieldNum:
        return False

    if NtlWorldParamSrc.WorldSectorTileSize != m_NtlWorldParam2Merge.WorldSectorTileSize:
        return False

    if NtlWorldParamSrc.WorldSectorTileNum != m_NtlWorldParam2Merge.WorldSectorTileNum:
        return False

    if NtlWorldParamSrc.WorldSectorVertNum != m_NtlWorldParam2Merge.WorldSectorVertNum:
        return False

    if NtlWorldParamSrc.WorldSectorSize != m_NtlWorldParam2Merge.WorldSectorSize:
        return False

    if NtlWorldParamSrc.WorldSectorNum != m_NtlWorldParam2Merge.WorldSectorNum:
        return False

    if NtlWorldParamSrc.WorldSectorHalfNum != m_NtlWorldParam2Merge.WorldSectorHalfNum:
        return False

    if NtlWorldParamSrc.WorldSectorPolyNum != m_NtlWorldParam2Merge.WorldSectorPolyNum:
        return False

    if NtlWorldParamSrc.WorldFieldSectorNum != m_NtlWorldParam2Merge.WorldFieldSectorNum:
        return False

    if NtlWorldParamSrc.WorldFieldSize != m_NtlWorldParam2Merge.WorldFieldSize:
        return False

    if NtlWorldParamSrc.WorldFieldNum != m_NtlWorldParam2Merge.WorldFieldNum:
        return False

    if NtlWorldParamSrc.WorldFieldHalfNum != m_NtlWorldParam2Merge.WorldFieldHalfNum:
        return False

    if NtlWorldParamSrc.WorldSize != m_NtlWorldParam2Merge.WorldSize:
        return False

    if NtlWorldParamSrc.WorldSizeHalf != m_NtlWorldParam2Merge.WorldSizeHalf:
        return False

    if NtlWorldParamSrc.WorldValueMax != m_NtlWorldParam2Merge.WorldValueMax:
        return False

    if NtlWorldParamSrc.WorldValueMin != m_NtlWorldParam2Merge.WorldValueMin:
        return False

    if NtlWorldParamSrc.WorldTexAddr != m_NtlWorldParam2Merge.WorldTexAddr:
        return False
    #
    # if(strcmp(NtlWorldParamSrc.WorldRAW, m_NtlWorldParam2Merge.WorldRAW))
    # {
    # return FALSE;
    # }
    # same project check
    BackSlashVerOfPathName = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    strcpy_s(BackSlashVerOfPathName, NTL_MAX_DIR_PATH, _pPathName)
    strcat_s(BackSlashVerOfPathName, "\\")

    if not strcmp(dGET_WORLD_PARAM().WorldProjectFolderName, BackSlashVerOfPathName):
        return False

    # set the folder path of the world 2 merge
    strcpy_s(m_NtlWorldParam2Merge.WorldProjectFolderName, 256, BackSlashVerOfPathName)

    return True

def Load(self, _pPathName) -> "RwBool":
    _chdir(_pPathName)

    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(m_NtlWorldParam2Merge, pFile)
        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    if not VerifyMergeWorld(_pPathName):
        DBO_TRACE(False, "CNtlWorldMergeManager::Load, VerifyMergeWorld(" << _pPathName << ")")

        .MessageBox(None, "These two worlds can't be merged. Please try again.", "SAVER", MB_OK)

        return False

    return True

def OnHeightfieldVariation(self, IdxField) -> "RwBool":
    # sector variables
    pFields = CNtlWorldField(m_pFieldMgr.GetFields())
    int i, j
    SPos = pFields[IdxField].GetSPos()
    RwV3d SectorSPos, PosSectorS

    # heightfield variables
    IdxSector: "RwInt32" = None
    NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
    TileSize = RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
    LenTile = RwInt32(TileSize)
    LenSector = RwReal(dGET_WORLD_PARAM().WorldSectorSize)
    LenSectorHalf = RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2.0)
    NumTilePerSec = dGET_WORLD_PARAM().WorldSectorTileNum
    pNtlWorldSL = None
    pSectors = m_pFieldMgr.CNtlWorldSectorManager.m_pSectors
    pPosVertList = NTL_NEW RwV3d [NumVert]
    PosSectorDatum: "RwV3d" = None
    CurVert: "RwV3d" = None
    RwInt32 LenWidth, LenHeight
    RwInt32 NumTileX, NumTileZ
    PosNbrSecDatum = [None] * 8  # was RwV3d[8]
    PosCurSecDatum: "RwV3d" = None
    PosRetHeight = [None] * 8  # was RwV3d[8]
    PosResult: "RwV3d" = None
    ValMergeHeight: "RwReal" = None
    FlgBreak: "RwBool" = None


    # loop sectors
    while True:  # was: for(i = static_cast<RwInt32>(SPos.z); i < static_cast<RwInt32>(SPos.z) + dGET_WORLD_PARAM()->WorldFieldSize; i += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(j = static_cast<RwInt32>(SPos.x); j < static_cast<RwInt32>(SPos.x) + dGET_WORLD_PARAM()->WorldFieldSize; j += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            SectorSPos.x = RwReal(j)
            SectorSPos.z = RwReal(i)
            IdxSector = m_pFieldMgr.GetSectorIdx(SectorSPos)

            # exception
            if IdxSector == -1:
                DBO_TRACE(False, "CNtlWorldMergeManager::OnHeightfieldVariation, invalid sector index,")
                continue

            CNtlMath.MathRwV3dAssign(PosSectorDatum, pSectors[IdxSector].DatumPoint.x, pSectors[IdxSector].DatumPoint.y, pSectors[IdxSector].DatumPoint.z)
            if not m_pFieldMgr.GetPosVertList(PosSectorDatum, pPosVertList):
                DBO_TRACE(False, "CNtlWorldMergeManager::OnHeightfieldVariation, GetPosVertList return failed.")
                continue

            # change to the sector starting pos.
            CNtlMath.MathRwV3dAssign(PosSectorS, pSectors[IdxSector].DatumPoint.x - LenSectorHalf, 0.0, pSectors[IdxSector].DatumPoint.z - LenSectorHalf)

            for i in range(0, NumVert):
                # current vert.
                CNtlMath.MathRwV3dAssign(CurVert, pPosVertList[i].x, 0.0, pPosVertList[i].z)

                # based on starting pos.
                LenWidth = RwInt32(fabs(CurVert.x - PosSectorS.x))
                LenHeight = RwInt32(fabs(CurVert.z - PosSectorS.z))
                NumTileX = LenWidth / LenTile
                NumTileZ = LenHeight / LenTile

                # This points should be the edge vertices, LenSRadiusMax was calculated to include only the edge vertices.
                if not NumTileX or NumTileX == NumTilePerSec or not NumTileZ or NumTileZ == NumTilePerSec:
                    # 3---2---1
                    # |       |
                    # 4  cur  0
                    # |       |
                    # 5---6---7

                    # classify vertices
                    if not NumTileX and (NumTileZ > 0 and NumTileZ < NumTilePerSec):
                        # 0
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x + TileSize, 0.0, CurVert.z)
                        if m_pFieldMgr.GetHeightFromFile(PosCurSecDatum, PosCurSecDatum):
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            CNtlMath.MathRwV3dAssign(PosRetHeight[0], CurVert.x - TileSize, 0.0, CurVert.z)
                            if m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[0], PosRetHeight[0]):
                                ValMergeHeight = (PosCurSecDatum.y + PosRetHeight[0].y) / 2.0
                                PosResult = CurVert
                                PosResult.y = ValMergeHeight

                                m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                                m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                    elif not NumTileX and NumTileZ == NumTilePerSec:
                        # 1
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], CurVert.x - TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], CurVert.x, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[3], CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[4], CurVert.x + TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[5], CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[6], CurVert.x, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[7], CurVert.x - TileSize, 0.0, CurVert.z - TileSize)

                        CopyMemory(PosRetHeight, PosNbrSecDatum, len(RwV3d) * 8)

                        FlgBreak = False
                        for i in range(0, 8):
                            if not m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[i], PosRetHeight[i]):
                                FlgBreak = True
                                break

                        if not FlgBreak:
                            ValMergeHeight = 0.0

                            for i in range(0, 8):
                                ValMergeHeight += PosRetHeight[i].y

                            ValMergeHeight /= 8.0
                            PosResult = CurVert
                            PosResult.y = ValMergeHeight

                            # set values for each sector
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[1], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[2], PosResult)
                    elif (NumTileX > 0 and NumTileX < NumTilePerSec) and NumTileZ == NumTilePerSec:
                        # 2
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x, 0.0, CurVert.z - TileSize)
                        if m_pFieldMgr.GetHeightFromFile(PosCurSecDatum, PosCurSecDatum):
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            CNtlMath.MathRwV3dAssign(PosRetHeight[0], CurVert.x, 0.0, CurVert.z + TileSize)
                            if m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[0], PosRetHeight[0]):
                                ValMergeHeight = (PosCurSecDatum.y + PosRetHeight[0].y) / 2.0
                                PosResult = CurVert
                                PosResult.y = ValMergeHeight

                                m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                                m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                    elif NumTileX == NumTilePerSec and NumTileZ == NumTilePerSec:
                        # 3
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x - TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], CurVert.x - TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], CurVert.x, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[3], CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[4], CurVert.x + TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[5], CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[6], CurVert.x, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[7], CurVert.x - TileSize, 0.0, CurVert.z - TileSize)

                        CopyMemory(PosRetHeight, PosNbrSecDatum, len(RwV3d) * 8)

                        FlgBreak = False
                        for i in range(0, 8):
                            if not m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[i], PosRetHeight[i]):
                                FlgBreak = True
                                break

                        if not FlgBreak:
                            ValMergeHeight = 0.0

                            for i in range(0, 8):
                                ValMergeHeight += PosRetHeight[i].y

                            ValMergeHeight /= 8.0
                            PosResult = CurVert
                            PosResult.y = ValMergeHeight

                            # set values for each sector
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[1], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[2], PosResult)
                    elif NumTileX == NumTilePerSec and (NumTileZ > 0 and NumTileZ < NumTilePerSec):
                        # 4
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x - TileSize, 0.0, CurVert.z)
                        if m_pFieldMgr.GetHeightFromFile(PosCurSecDatum, PosCurSecDatum):
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            CNtlMath.MathRwV3dAssign(PosRetHeight[0], CurVert.x + TileSize, 0.0, CurVert.z)
                            if m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[0], PosRetHeight[0]):
                                ValMergeHeight = (PosCurSecDatum.y + PosRetHeight[0].y) / 2.0
                                PosResult = CurVert
                                PosResult.y = ValMergeHeight

                                m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                                m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                    elif NumTileX == NumTilePerSec and not NumTileZ:
                        # 5
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], CurVert.x - TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], CurVert.x, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[3], CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[4], CurVert.x + TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[5], CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[6], CurVert.x, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[7], CurVert.x - TileSize, 0.0, CurVert.z - TileSize)

                        CopyMemory(PosRetHeight, PosNbrSecDatum, len(RwV3d) * 8)

                        FlgBreak = False
                        for i in range(0, 8):
                            if not m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[i], PosRetHeight[i]):
                                FlgBreak = True
                                break

                        if not FlgBreak:
                            ValMergeHeight = 0.0

                            for i in range(0, 8):
                                ValMergeHeight += PosRetHeight[i].y

                            ValMergeHeight /= 8.0
                            PosResult = CurVert
                            PosResult.y = ValMergeHeight

                            # set values for each sector
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[1], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[2], PosResult)
                    elif (NumTileX > 0 and NumTileX < NumTilePerSec) and not NumTileZ:
                        # 6
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x, 0.0, CurVert.z + TileSize)
                        if m_pFieldMgr.GetHeightFromFile(PosCurSecDatum, PosCurSecDatum):
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            CNtlMath.MathRwV3dAssign(PosRetHeight[0], CurVert.x, 0.0, CurVert.z - TileSize)
                            if m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[0], PosRetHeight[0]):
                                ValMergeHeight = (PosCurSecDatum.y + PosRetHeight[0].y) / 2.0
                                PosResult = CurVert
                                PosResult.y = ValMergeHeight

                                m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                                m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                    elif not NumTileX and not NumTileZ:
                        # 7
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], CurVert.x - TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], CurVert.x, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[3], CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[4], CurVert.x + TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[5], CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[6], CurVert.x, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[7], CurVert.x - TileSize, 0.0, CurVert.z - TileSize)

                        CopyMemory(PosRetHeight, PosNbrSecDatum, len(RwV3d) * 8)

                        FlgBreak = False
                        for i in range(0, 8):
                            if not m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[i], PosRetHeight[i]):
                                FlgBreak = True
                                break

                        if not FlgBreak:
                            ValMergeHeight = 0.0

                            for i in range(0, 8):
                                ValMergeHeight += PosRetHeight[i].y

                            ValMergeHeight /= 8.0
                            PosResult = CurVert
                            PosResult.y = ValMergeHeight

                            # set values for each sector
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[1], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[2], PosResult)

    NTL_ARRAY_DELETE(pPosVertList)

    return True

def OnExportMapObj(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - Export
    # Export 처리를 위한 부분이다.

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        # name the file for exporting
        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".mobj")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        #pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat());

        for j in range(0, sTmpPrjParam.WorldFieldSectorNum * sTmpPrjParam.WorldFieldSectorNum):
            pFileMemTmp = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorObjectSaveIntoFileFromFileMem(pFile, pFileMemTmp, AW_HEGITHFIELD)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)

        FileMem.Free()
        fclose(pFile)

        _chdir("../")

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportMapName(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - ExportMap

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]
    szWFPFName = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    # current field file name
    strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
    strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
    strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "MapNameChunk")
    pChunkFile: "FILE" = None
    if fopen_s(pChunkFile, szFFPathName, "wb"):
        DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
        return False

    # count
    Num = sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum
    fwrite(Num, 1, len(RwInt32), pChunkFile)

    # data
    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)
        sprintf_s(szWFPFName, 32, "wfpf%d", i)

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(szWFPFName, "rb")
        pFileMemTmp = FileMem.GetDat()

        CurMapName = [None] * 64  # was RwChar[64]
        CopyMemory(CurMapName, pFileMemTmp, 64)
        CurTblIdx = TBLIDX(atoi(CurMapName))
        fwrite(CurTblIdx, len(TBLIDX), 1, pChunkFile)

        FileMem.Free()

        _chdir("../")

    fclose(pChunkFile)

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportMapProp(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - ExportMap

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]
    szWFPFName = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    # current field file name
    strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
    strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
    strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "MapPropChunk")
    pChunkFile: "FILE" = None
    if fopen_s(pChunkFile, szFFPathName, "wb"):
        DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
        return False

    # count
    Num = sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum
    fwrite(Num, 1, len(RwInt32), pChunkFile)

    iTileNumInField = (sTmpPrjParam.WorldSectorTileNum * sTmpPrjParam.WorldFieldSectorNum) *
    (sTmpPrjParam.WorldSectorTileNum * sTmpPrjParam.WorldFieldSectorNum)

    # data
    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)
        sprintf_s(szWFPFName, 32, "wfpf%d", i)

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(szWFPFName, "rb")
        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = GetNtlWorldFieldInfo().FieldNameSkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldBitPropSaveIntoFileFromFileMem(pChunkFile, pFileMemTmp, iTileNumInField)
        FileMem.Free()

        _chdir("../")

    fclose(pChunkFile)

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportHeightfield(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - Export
    # Export 처리를 위한 부분이다.

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        # name the file for exporting
        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".vert")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        #pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat());

        iWorldSectorVertNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
        pvHeightfield = NTL_NEW RwV3d[iWorldSectorVertNum]
        for j in range(0, sTmpPrjParam.WorldFieldSectorNum * sTmpPrjParam.WorldFieldSectorNum):
            pFileMemTmp = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pFileMemTmp)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMemGetVertex(pFileMemTmp, 0, iWorldSectorVertNum, pvHeightfield)
            fwrite(pvHeightfield, len(RwV3d) * iWorldSectorVertNum, 1, pFile)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(pFileMemTmp, AW_HEGITHFIELD)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)
        NTL_ARRAY_DELETE(pvHeightfield)

        FileMem.Free()
        fclose(pFile)

        _chdir("../")

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportHeightfieldPE(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - ExportMap

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    #BYTE*			pFileMemTmp;
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # name the file for exporting
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".peh")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        uiTemp: "RwUInt32" = None
        vTemp: "RwV3d" = None

        #////////////////////////////////////////////////////////////////////////
        #
        #////////////////////////////////////////////////////////////////////////
        # idx
        uiTemp = i
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        # aabb
        vTemp.z = RwReal(((i / sTmpPrjParam.WorldFieldNum) * sTmpPrjParam.WorldFieldSize) - sTmpPrjParam.WorldSizeHalf)
        vTemp.y = 0.0
        vTemp.x = RwReal(((i % sTmpPrjParam.WorldFieldNum) * sTmpPrjParam.WorldFieldSize) - sTmpPrjParam.WorldSizeHalf)
        fwrite(vTemp, len(RwV3d), 1, pFile)

        vTemp.z = RwReal(vTemp.z + sTmpPrjParam.WorldFieldSize)
        vTemp.y = 0.0
        vTemp.x = RwReal(vTemp.x + sTmpPrjParam.WorldFieldSize)
        fwrite(vTemp, len(RwV3d), 1, pFile)

        #////////////////////////////////////////////////////////////////////////
        # filed data
        #////////////////////////////////////////////////////////////////////////
        # 		sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i);
        #
        # 		_chdir(sTmpPrjParam.WorldProjectFolderName);
        # 		_chdir("fields");
        # 		_chdir(sTmpPrjParam.WorldChar64Buf);
        #
        # 		sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfpf%d", i);
        #
        # 		FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb");
        #
        # 		pFileMemTmp = FileMem.GetDat();
        #
        # 		RwChar CurMapName[64];
        # 		CopyMemory(CurMapName, pFileMemTmp, 64);
        # 		TBLIDX CurTblIdx = static_cast<TBLIDX>(atoi(CurMapName));
        # 		fwrite(&CurTblIdx, sizeof(TBLIDX), 1, pFile);
        #
        # 		FileMem.Free();

        #////////////////////////////////////////////////////////////////////////
        # sector data
        #////////////////////////////////////////////////////////////////////////

        #////////////////////////////////////////////////////////////////////////
        # swap data
        #////////////////////////////////////////////////////////////////////////
        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("swap")
        _chdir("pe")

        pTempFile: "FILE" = None
        if fopen_s(pTempFile, "header.pe", "rb"):
            DBO_TRACE(False, "file open failed. (" << "header.pe" << ")")
            return False

        iTemp: "RwInt32" = None
        fread(iTemp, len(RwInt32), 1, pTempFile)
        fclose(pTempFile)

        # ChunkSize
        uiTemp = iTemp
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        uiTemp = (sTmpPrjParam.WorldSectorSize / iTemp) * (sTmpPrjParam.WorldSectorSize / iTemp)

        # total count of path tile in a sector
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        # error
        fError = RwRealMAXVAL
        fwrite(fError, len(RwReal), 1, pFile)

        vTemp.x = RwReal((i % sTmpPrjParam.WorldFieldNum) * sTmpPrjParam.WorldFieldSize)
        vTemp.z = RwReal((i / sTmpPrjParam.WorldFieldNum) * sTmpPrjParam.WorldFieldSize)

        vCount: "RwV3d" = None
        while True:  # was: for(vCount.z = vTemp.z; vCount.z < vTemp.z + sTmpPrjParam.WorldFieldSize; vCount.z += sTmpPrjParam.WorldSectorSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(vCount.x = vTemp.x; vCount.x < vTemp.x + sTmpPrjParam.WorldFieldSize; vCount.x += sTmpPrjParam.WorldSectorSize)  TODO(snake): figure out what this loop does
                iWidthNum = (vCount.x / sTmpPrjParam.WorldSectorSize)
                iDepthNum = (vCount.z / sTmpPrjParam.WorldSectorSize)

                RetIdx = iWidthNum + (iDepthNum * sTmpPrjParam.WorldSectorNum)

                sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "%d_sec.pe", RetIdx)

                pTempFile: "FILE" = None
                if fopen_s(pTempFile, sTmpPrjParam.WorldChar64Buf, "rb"):
                    DBO_TRACE(False, "file open failed. (" << sTmpPrjParam.WorldChar64Buf << ")")
                    return False

                pfHeight = NTL_NEW RwReal [uiTemp]

                fread(pfHeight, len(RwReal) * uiTemp, 1, pTempFile)

                fclose(pTempFile)

                fwrite(pfHeight, len(RwReal) * uiTemp, 1, pFile)

                NTL_DELETE(pfHeight)

        fclose(pFile)

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportMapPropPE(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - ExportMap

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # name the file for exporting
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".pep")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        uiTemp: "RwUInt32" = None
        #////////////////////////////////////////////////////////////////////////
        #
        #////////////////////////////////////////////////////////////////////////
        # idx
        uiTemp = i
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        #////////////////////////////////////////////////////////////////////////
        # filed data
        #////////////////////////////////////////////////////////////////////////
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfpf%d", i)

        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()

        CurMapName = [None] * 64  # was RwChar[64]
        CopyMemory(CurMapName, pFileMemTmp, 64)
        CurTblIdx = TBLIDX(atoi(CurMapName))
        fwrite(CurTblIdx, len(TBLIDX), 1, pFile)

        pBitProp = NTL_NEW DWORD [(sTmpPrjParam.WorldSectorTileNum * 2) * (sTmpPrjParam.WorldSectorTileNum * 2)]

        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = GetNtlWorldFieldInfo().FieldNameSkipToFileMem(pFileMemTmp)

        CopyMemory(pBitProp, pFileMemTmp, len(DWORD) * (sTmpPrjParam.WorldSectorTileNum * 2) * (sTmpPrjParam.WorldSectorTileNum * 2))

        FileMem.Free()

        #////////////////////////////////////////////////////////////////////////
        # sector data
        #////////////////////////////////////////////////////////////////////////

        #////////////////////////////////////////////////////////////////////////
        # swap data
        #////////////////////////////////////////////////////////////////////////
        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("swap")
        _chdir("pe")

        pTempFile: "FILE" = None
        if fopen_s(pTempFile, "header.pe", "rb"):
            DBO_TRACE(False, "file open failed. (" << "header.pe" << ")")
            return False

        iTemp: "RwInt32" = None
        fread(iTemp, len(RwInt32), 1, pTempFile)
        fclose(pTempFile)

        # ChunkSize
        uiTemp = iTemp
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        uiTemp = (sTmpPrjParam.WorldFieldSize / iTemp) * (sTmpPrjParam.WorldFieldSize / iTemp)

        # total count of path tile in a field
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        # 여기서 위에서 읽은 pBitProp을 fwrite 해준다. Chunk 크기에 따라 갯수를 늘려야 한다.

        for e in range(0, (sTmpPrjParam.WorldSectorTileNum * 2)):
            for w in range(0, sTmpPrjParam.WorldSectorTileSize / iTemp):
                for r in range(0, (sTmpPrjParam.WorldSectorTileNum * 2)):
                    for q in range(0, sTmpPrjParam.WorldSectorTileSize / iTemp):
                        fwrite(pBitProp[r + (e * (sTmpPrjParam.WorldSectorTileNum * 2))], len(DWORD), 1, pFile)

        NTL_DELETE(pBitProp)

        fclose(pFile)

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportPathEngineOutDoor(self, _pPathNameOfProject, uiWorldID, _pPathName4Exporting, _pWorldName, _pAgency, _iGroupFieldNum, _iOverlapSize) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    # Swap Header Load
    iTileSize: "RwInt32" = None

    _chdir(sWorldParam.WorldProjectFolderName)
    _chdir("swap")
    _chdir("pe")
    if fopen_s(pFile, "header.pe", "rb"):
        DBO_TRACE(False, "file open failed. (" << "header.pe" << ")")
    else:
        fread(iTileSize, len(RwInt32), 1, pFile)
        fclose(pFile)

    iSectorTileCnt = (sWorldParam.WorldSectorSize / iTileSize) * (sWorldParam.WorldSectorSize / iTileSize)
    iFieldTileCnt = iSectorTileCnt * (sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum)

    CNtlNaviDataMng NtlNaviDataMgr; NtlNaviDataMgr.Create(_pPathName4Exporting)
    pNtlNaviWorldOutDoorInfo = NtlNaviDataMgr.Create_WorldOutDoor()

    pNtlNaviWorldOutDoorInfo.SetWorldID(uiWorldID)
    pNtlNaviWorldOutDoorInfo.SetWorldName(_pWorldName)
    pNtlNaviWorldOutDoorInfo.SetWorldMinPos((float)-sWorldParam.WorldSizeHalf, (float)-sWorldParam.WorldSizeHalf)
    pNtlNaviWorldOutDoorInfo.SetWorldMaxPos(sWorldParam.WorldSizeHalf, sWorldParam.WorldSizeHalf)
    pNtlNaviWorldOutDoorInfo.SetTileSize(iTileSize)
    pNtlNaviWorldOutDoorInfo.SetFieldSize(sWorldParam.WorldFieldSize)
    pNtlNaviWorldOutDoorInfo.SetCrossFieldCntOfGroup(_iGroupFieldNum)
    pNtlNaviWorldOutDoorInfo.SetOverlapSize(_iOverlapSize)


    vecString: "list" = None
    StringTokenize(vecString, str(_pAgency), str(","))
    for i in range(0, vecString.size()):
        pNtlNaviWorldOutDoorInfo.AttachAgency(.atof(vecString.at(i).c_str()))

    while True:  # was: for(int iZ = 0; iZ < sWorldParam.WorldFieldNum; iZ += _iGroupFieldNum)  TODO(snake): figure out what this loop does
        while True:  # was: for(int iX = 0; iX < sWorldParam.WorldFieldNum; iX += _iGroupFieldNum)  TODO(snake): figure out what this loop does
            pNtlNaviGroupOutDoorInfo = NtlNaviDataMgr.Create_GroupOutDoor()
            iGroupIdx = ((iZ / _iGroupFieldNum) * (sWorldParam.WorldFieldNum / _iGroupFieldNum)) + (iX / _iGroupFieldNum)

            pNtlNaviGroupOutDoorInfo.SetGroupID(iGroupIdx)
            pNtlNaviGroupOutDoorInfo.SetInvalidHeightVal(RwRealMAXVAL)
            pNtlNaviGroupOutDoorInfo.SetFieldCntOfGroup(_iGroupFieldNum * _iGroupFieldNum)
            pNtlNaviGroupOutDoorInfo.SetTileCntOfSector(iSectorTileCnt)

            for iGZ in range(iZ, iZ + _iGroupFieldNum):
                for iGX in range(iX, iX + _iGroupFieldNum):
                    pNtlNaviPropOutDoorInfo = NtlNaviDataMgr.Create_PropOutDoor()
                    iFieldIdx = iGZ * sWorldParam.WorldFieldNum + iGX

                    pNtlNaviPropOutDoorInfo.SetFieldID(iFieldIdx)
                    pNtlNaviPropOutDoorInfo.SetTileCntOfField(iFieldTileCnt)

                    # FIELD FILE OPEN
                    sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
                    _chdir(sWorldParam.WorldProjectFolderName)
                    _chdir("fields")
                    _chdir(sWorldParam.WorldChar64Buf)
                    sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfpf%d", iFieldIdx)

                    FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

                    pFileMemTmp = FileMem.GetDat()

                    # NAME
                    CurMapName = [None] * 64  # was RwChar[64]
                    CopyMemory(CurMapName, pFileMemTmp, 64)
                    pNtlNaviPropOutDoorInfo.SetFieldProp(atoi(CurMapName))
                    pFileMemTmp = GetNtlWorldFieldInfo().FieldNameSkipToFileMem(pFileMemTmp)

                    # TILE PROP
                    pBitProp = NTL_NEW DWORD [(sWorldParam.WorldSectorTileNum * sWorldParam.WorldSectorTileNum) * (sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum)]
                    CopyMemory(pBitProp, pFileMemTmp, len(DWORD) * (sWorldParam.WorldSectorTileNum * sWorldParam.WorldSectorTileNum) * (sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum))

                    pTileProp = NTL_NEW DWORD [iFieldTileCnt]
                    iTileCnt = 0
                    for e in range(0, (sWorldParam.WorldSectorTileNum * sWorldParam.WorldFieldSectorNum)):
                        for w in range(0, sWorldParam.WorldSectorTileSize / iTileSize):
                            for r in range(0, (sWorldParam.WorldSectorTileNum * sWorldParam.WorldFieldSectorNum)):
                                for q in range(0, sWorldParam.WorldSectorTileSize / iTileSize):
                                    pTileProp[iTileCnt += 1] = pBitProp[r + (e * (sWorldParam.WorldSectorTileNum * sWorldParam.WorldFieldSectorNum))]
                    NTL_ARRAY_DELETE(pBitProp)
                    pNtlNaviPropOutDoorInfo.SetTileProp(pTileProp)

                    # FIELD FILE FREE
                    FileMem.Free()

                    # SECTOR FILE OPEN
                    sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
                    _chdir(sWorldParam.WorldProjectFolderName)
                    _chdir("fields")
                    _chdir(sWorldParam.WorldChar64Buf)
                    sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

                    FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

                    pFileMemTmp = FileMem.GetDat()

                    for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMemTmp)

                        # Doodads
                        iNumDoodads: "RwInt32" = None
                        CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
                        pFileMemTmp += len(RwInt32)

                        for iDoodadCnt in range(0, iNumDoodads):
                            acDoodadName = [None] * 128  # was RwChar[128]  # Obj. Name
                            avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                                CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                                pFileMemTmp += len(RwChar) * 128

                            elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                                uiLength = 0

                                CopyMemory(uiLength, pFileMemTmp, len(RwUInt32))
                                pFileMemTmp += len(RwUInt32)

                                CopyMemory(acDoodadName, pFileMemTmp , (len(RwChar) * uiLength))
                                pFileMemTmp += (len(RwChar) * uiLength)
                                acDoodadName[uiLength] = '\0'

                            CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                            pFileMemTmp += len(RwV3d) * 3

                            uiObjectType: "RwUInt32" = None
                            CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                            pFileMemTmp += len(RwUInt32)

                            if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                                pFileMemTmp = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMemTmp)

                            pFileMemTmp += (len(RwUInt32))  # trigger obj serial id

                            if sWorldParam.WorldType == 1:
                                pFileMemTmp += (len(RwUInt32))  # object serial id

                            pFileMemTmp += (len(DWORD))  # Obj. name index
                            pFileMemTmp += (len(RwReal))  # visibility distance

                            if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                                pFileMemTmp += (len(RwBool))  # enable trigger
                                pFileMemTmp += (len(RwBool))  # enable selection
                                pFileMemTmp += (len(RwBool))  # enable alterable
                                pFileMemTmp += (len(RwBool))  # enable portal
                                pFileMemTmp += (len(RwBool))  # enable path engine collision
                                pFileMemTmp += (len(RwBool))  # enable shadowprop
                            elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                                pFileMemTmp += (len(RwUInt32))

                            # PS Map Size
                            pFileMemTmp = CNtlPLObject.SkipPSMapToFileMem(pFileMemTmp)

                            # milepost
                            EnableFlg: "RwBool" = None
                            CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                            pFileMemTmp += len(RwBool)

                            if EnableFlg:
                                pFileMemTmp += len(RwUInt32)

                            # attach light object skip
                            pFileMemTmp = CNtlPLObject.SkipLightObjectAttachDataToFileMem(pFileMemTmp)

                            if sWorldParam.WorldType == 1:
                                pFileMemTmp = CNtlPLObject.SkipLightmapToFileMem(pFileMemTmp)

                            # DATA ATTACH
                            findData: "WIN32_FIND_DATA" = None
                            hfindFile: "HANDLE" = None

                            # NaviMesh Find
                            acNaviFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
                            sprintf_s(acNaviFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Nav_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, acDoodadName)

                            hfindFile = .FindFirstFile(acNaviFind, findData)
                            if hfindFile != INVALID_HANDLE_VALUE:
                                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                    if findData.cFileName[0] != '.':
                                        if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                                            continue
                                        else:
                                            pNtlNaviGroupOutDoorInfo.AttachNaviMesh(acDoodadName, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, avDoodadTransform[0].x, avDoodadTransform[0].y, avDoodadTransform[0].z, avDoodadTransform[1].y)
                                            break
                                if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

                                .FindClose(hfindFile)

                            # ObstMesh Find
                            acObstFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
                            sprintf_s(acObstFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Obs_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, acDoodadName)

                            hfindFile = .FindFirstFile(acObstFind, findData)
                            if hfindFile != INVALID_HANDLE_VALUE:
                                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                    if findData.cFileName[0] != '.':
                                        if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                                            continue
                                        else:
                                            pNtlNaviGroupOutDoorInfo.AttachObsMesh(acDoodadName, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, avDoodadTransform[0].x, avDoodadTransform[0].y, avDoodadTransform[0].z, avDoodadTransform[1].y)
                                            break
                                if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

                                .FindClose(hfindFile)

                        pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
                        # CZ-SS
                        #pFileMemTmp = Skip_SS(pFileMemTmp);
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
                        pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)

                    FileMem.Free()

                    # SWAP FILE OPEN
                    _chdir(sWorldParam.WorldProjectFolderName)
                    _chdir("swap")
                    _chdir("pe")

                    pFileMemTmp = FileMem.GetDat()

                    vTemp: "RwV3d" = None
                    vTemp.x = RwReal((iFieldIdx % sWorldParam.WorldFieldNum) * sWorldParam.WorldFieldSize)
                    vTemp.z = RwReal((iFieldIdx / sWorldParam.WorldFieldNum) * sWorldParam.WorldFieldSize)

                    vCount: "RwV3d" = None
                    iCount = 0
                    while True:  # was: for(vCount.z = vTemp.z; vCount.z < vTemp.z + sWorldParam.WorldFieldSize; vCount.z += sWorldParam.WorldSectorSize)  TODO(snake): figure out what this loop does
                        while True:  # was: for(vCount.x = vTemp.x; vCount.x < vTemp.x + sWorldParam.WorldFieldSize; vCount.x += sWorldParam.WorldSectorSize)  TODO(snake): figure out what this loop does
                            iWidthNum = (vCount.x / sWorldParam.WorldSectorSize)
                            iDepthNum = (vCount.z / sWorldParam.WorldSectorSize)

                            RetIdx = iWidthNum + (iDepthNum * sWorldParam.WorldSectorNum)

                            sprintf_s(sWorldParam.WorldChar64Buf, 64, "%d_sec.pe", RetIdx)

                            pTempFile: "FILE" = None
                            if fopen_s(pTempFile, sWorldParam.WorldChar64Buf, "rb"):
                                DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
                            else:
                                pfHeight = NTL_NEW RwReal [iSectorTileCnt]
                                fread(pfHeight, len(RwReal) * iSectorTileCnt, 1, pTempFile)
                                fclose(pTempFile)

                                pNtlNaviGroupOutDoorInfo.AttachSectorHeightList(iFieldIdx, iCount += 1, pfHeight)
            NtlNaviDataMgr.Flush()

    NtlNaviDataMgr.Delete()
    .SetCurrentDirectory(acOldPath)

    return True

def OnExportPathEngineInDoor(self, _pPathNameOfProject, uiWorldID, _pPathName4Exporting, _pWorldName, _pAgency) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    CNtlNaviDataMng NtlNaviDataMgr; NtlNaviDataMgr.Create(_pPathName4Exporting)
    pNtlNaviWorldInDoorInfo = NtlNaviDataMgr.Create_WorldInDoor()

    pNtlNaviWorldInDoorInfo.SetWorldID(uiWorldID)
    pNtlNaviWorldInDoorInfo.SetWorldName(_pWorldName)
    pNtlNaviWorldInDoorInfo.SetWorldMinPos((float)-sWorldParam.WorldSizeHalf, (float)-sWorldParam.WorldSizeHalf)
    pNtlNaviWorldInDoorInfo.SetWorldMaxPos(sWorldParam.WorldSizeHalf, sWorldParam.WorldSizeHalf)

    pNtlNaviWorldInDoorInfo.SetBlockSize(sWorldParam.WorldBlockSize)

    vecString: "list" = None
    StringTokenize(vecString, str(_pAgency), str(","))
    for i in range(0, vecString.size()):
        pNtlNaviWorldInDoorInfo.AttachAgency(.atof(vecString.at(i).c_str()))

    pNtlNaviGroupInDoorInfo = NtlNaviDataMgr.Create_GroupInDoor()
    pNtlNaviGroupInDoorInfo.SetModelName(sWorldParam.WorldBSP)

    @dataclass  # was a struct
    class SGamePropertyData:
        self.uiShape: "RwUInt32" = None
        self.vPos: "RwV3d" = None
        self.vSize: "RwV3d" = None
        self.uiProperty: "RwUInt32" = None
    vecGamePropertyData: "list" = None
    for iFieldIdx in range(0, sWorldParam.WorldFieldNum * sWorldParam.WorldFieldNum):
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
        _chdir(sWorldParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sWorldParam.WorldChar64Buf)
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

        FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
            # Doodads
            iNumDoodads: "RwInt32" = None
            CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)

            for iDoodadCnt in range(0, iNumDoodads):
                acDoodadName = [None] * 128  # was RwChar[128]  # Obj. Name
                avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                    pFileMemTmp += len(RwChar) * 128

                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    uiLength = 0

                    CopyMemory(uiLength, pFileMemTmp, len(RwUInt32))
                    pFileMemTmp += len(RwUInt32)

                    CopyMemory(acDoodadName, pFileMemTmp , (len(RwChar) * uiLength))
                    pFileMemTmp += (len(RwChar) * uiLength)
                    acDoodadName[uiLength] = '\0'

                CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                pFileMemTmp += len(RwV3d) * 3

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    pFileMemTmp = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMemTmp)

                pFileMemTmp += (len(RwUInt32))  # trigger obj serial id

                if sWorldParam.WorldType == 1:
                    pFileMemTmp += (len(RwUInt32))  # object serial id

                pFileMemTmp += (len(DWORD))  # Obj. name index
                pFileMemTmp += (len(RwReal))  # visibility distance

                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    pFileMemTmp += (len(RwBool))  # enable trigger
                    pFileMemTmp += (len(RwBool))  # enable selection
                    pFileMemTmp += (len(RwBool))  # enable alterable
                    pFileMemTmp += (len(RwBool))  # enable portal
                    pFileMemTmp += (len(RwBool))  # enable path engine collision
                    pFileMemTmp += (len(RwBool))  # enable shadowprop
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    pFileMemTmp += (len(RwUInt32))

                # PS Map Size
                pFileMemTmp = CNtlPLObject.SkipPSMapToFileMem(pFileMemTmp)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                pFileMemTmp = CNtlPLObject.SkipLightObjectAttachDataToFileMem(pFileMemTmp)

                if sWorldParam.WorldType == 1:
                    pFileMemTmp = CNtlPLObject.SkipLightmapToFileMem(pFileMemTmp)

                # DATA ATTACH
                findData: "WIN32_FIND_DATA" = None
                hfindFile: "HANDLE" = None

                # NaviMesh Find
                acNaviFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
                sprintf_s(acNaviFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Nav_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, acDoodadName)

                hfindFile = .FindFirstFile(acNaviFind, findData)
                if hfindFile != INVALID_HANDLE_VALUE:
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        if findData.cFileName[0] != '.':
                            if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                                continue
                            else:
                                pNtlNaviGroupInDoorInfo.AttachNaviMesh(acDoodadName, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, avDoodadTransform[0].x, avDoodadTransform[0].y, avDoodadTransform[0].z, avDoodadTransform[1].y)
                                break
                    if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

                    .FindClose(hfindFile)

                # ObstMesh Find
                acObstFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
                sprintf_s(acObstFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Obs_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, acDoodadName)

                hfindFile = .FindFirstFile(acObstFind, findData)
                if hfindFile != INVALID_HANDLE_VALUE:
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        if findData.cFileName[0] != '.':
                            if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                                continue
                            else:
                                pNtlNaviGroupInDoorInfo.AttachObsMesh(acDoodadName, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, avDoodadTransform[0].x, avDoodadTransform[0].y, avDoodadTransform[0].z, avDoodadTransform[1].y)
                                break
                    if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

                    .FindClose(hfindFile)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalVolumeSkipToFileMem(pFileMemTmp)

            iGamePropertyNum: "RwInt32" = None
            CopyMemory(iGamePropertyNum, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)
            for i in range(0, iGamePropertyNum):
                sGamePropertyData: "SGamePropertyData" = None

                CopyMemory(sGamePropertyData.uiShape, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                CopyMemory(sGamePropertyData.vPos, pFileMemTmp, len(RwV3d))
                pFileMemTmp += len(RwV3d)

                CopyMemory(sGamePropertyData.vSize, pFileMemTmp, len(RwV3d))
                pFileMemTmp += len(RwV3d)

                CopyMemory(sGamePropertyData.uiProperty, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                vecGamePropertyData.push_back(sGamePropertyData)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)

        FileMem.Free()

    _chdir(sWorldParam.WorldProjectFolderName)
    FileMem.Load("wfp", "rb")

    for iBlockIdx in range(0, sWorldParam.WorldBlockNum * sWorldParam.WorldBlockNum):
        pNtlNaviPropInDoorInfo = NtlNaviDataMgr.Create_PropInDoor()

        pFileMemTmp = FileMem.GetDat()

        acMapName = [None] * 64  # was char[64]
        CopyMemory(acMapName, pFileMemTmp, 64)
        tlbIdx = TBLIDX(atoi(acMapName))
        pFileMemTmp = GetNtlWorldFieldInfo().FieldNameSkipToFileMem(pFileMemTmp)

        #pFileMemTmp = Skip_BitProp(pFileMemTmp);
        pFileMemTmp = GetNtlWorldFieldInfo().FieldFogSkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldSkySkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldRealLightSkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldBGMSkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldBloomSkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldPlanetSkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldSpecularSkipToFileMem(pFileMemTmp)
        #pFileMemTmp = Skip_WorldMaterial(pFileMemTmp);
        pFileMemTmp = GetNtlWorldFieldInfo().FieldColorSkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldWeatherSkipToFileMem(pFileMemTmp)
        pFileMemTmp = GetNtlWorldFieldInfo().FieldHeatHazeSkipToFileMem(pFileMemTmp)

        uiGameProperty: "RwUInt32" = None
        CopyMemory(uiGameProperty, pFileMemTmp, len(RwUInt32))
        pFileMemTmp += len(RwUInt32)

        pNtlNaviPropInDoorInfo.SetBlockID(iBlockIdx)
        pNtlNaviPropInDoorInfo.SetBlockProp(tlbIdx)
        pNtlNaviPropInDoorInfo.SetGameProp(uiGameProperty)

        vBlockPos: "RwV3d" = None
        vBlockPos.x = RwReal((iBlockIdx % sWorldParam.WorldBlockNum) * sWorldParam.WorldBlockSize - sWorldParam.WorldSizeHalf)
        vBlockPos.y = 0.0
        vBlockPos.z = RwReal((iBlockIdx / sWorldParam.WorldBlockNum) * sWorldParam.WorldBlockSize - sWorldParam.WorldSizeHalf)

        bboxBlock: "RwBBox" = None
        bboxBlock.inf = vBlockPos
        bboxBlock.sup.x = RwReal(vBlockPos.x + sWorldParam.WorldBlockSize)
        bboxBlock.sup.y = 0.0
        bboxBlock.sup.z = RwReal(vBlockPos.z + sWorldParam.WorldBlockSize)

        it = vecGamePropertyData.begin()
        while it != vecGamePropertyData.end():
            sGamePropertyData = *it

            if sGamePropertyData.vPos.x > bboxBlock.inf.x and sGamePropertyData.vPos.z > bboxBlock.inf.z and sGamePropertyData.vPos.x < bboxBlock.sup.x and sGamePropertyData.vPos.z < bboxBlock.sup.z:
                match sGamePropertyData.uiProperty:
                    case ENTL_PL_GAME_PROPERTY_SHAPE_CIRCLE:
                        pNtlNaviPropInDoorInfo.AttachEntityInfo_Sphere(sGamePropertyData.vPos.x, sGamePropertyData.vPos.y, sGamePropertyData.vPos.z, sGamePropertyData.vSize.x)
                    break
                    case ENTL_PL_GAME_PROPERTY_SHAPE_PLANE:
                        pNtlNaviPropInDoorInfo.AttachEntityInfo_Plane(sGamePropertyData.vPos.x, sGamePropertyData.vPos.y, sGamePropertyData.vPos.z, sGamePropertyData.vSize.x * 2.0, sGamePropertyData.vSize.z * 2.0)  # Half Size이기 때문에
                    break

                it = vecGamePropertyData.erase(it)
                continue
            it += 1

    FileMem.Free()

    NtlNaviDataMgr.Flush()
    NtlNaviDataMgr.Delete()
    .SetCurrentDirectory(acOldPath)

    return True

def OnExportTriggerInfoIndoor(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    if .fopen_s(pFile, _pPathName4Exporting, "wt") != 0:
        DBO_TRACE(False, "file open failed. (" << _pPathName4Exporting << ")")

    for iFieldIdx in range(0, sWorldParam.WorldFieldNum * sWorldParam.WorldFieldNum):
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
        _chdir(sWorldParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sWorldParam.WorldChar64Buf)
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

        FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

        .SetCurrentDirectory(acOldPath)

        pFileMemTmp = FileMem.GetDat()
        for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
            # Doodads
            iNumDoodads: "RwInt32" = None
            CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)

            for iDoodadCnt in range(0, iNumDoodads):
                acDoodadName = [None] * 128  # was RwChar[128]
                avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                # Use : Name
                if dNTL_WORLD_VERSION_COMPARE(sWorldParam.WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                    pFileMemTmp += (len(RwChar) * 128)

                elif dNTL_WORLD_VERSION_COMPARE(sWorldParam.WorldVer, dNTL_WORLD_VERSION):
                    uiLength = 0

                    CopyMemory(uiLength, pFileMemTmp, len(RwUInt32))
                    pFileMemTmp += len(RwUInt32)

                    CopyMemory(acDoodadName, pFileMemTmp , (len(RwChar) * uiLength))
                    pFileMemTmp += (len(RwChar) * uiLength)
                    acDoodadName[uiLength] = '\0'

                CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                pFileMemTmp += len(RwV3d) * 3

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    pFileMemTmp = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMemTmp)

                sPLEntityCreateParam: "SPLEntityCreateParam" = None
                sPLEntityCreateParam.pPos = avDoodadTransform[2]

                pNtlPLObject = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_OBJECT, acDoodadName, sPLEntityCreateParam))
                DBO_ASSERT(pNtlPLObject, "Entity create failed.")

                bboxAABB = pNtlPLObject.GetTriggerAABBInfo(avDoodadTransform[2], avDoodadTransform[1], avDoodadTransform[0])

                GetSceneManager().DeleteEntity(CNtlPLEntity(pNtlPLObject))

                uiTriggerID: "RwUInt32" = None
                CopyMemory(uiTriggerID, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += (len(RwUInt32))  # trigger obj serial id

                if sWorldParam.WorldType == 1:
                    pFileMemTmp += (len(RwUInt32))  # Object  serial id

                dwObjectNameIdx: "DWORD" = None
                CopyMemory(dwObjectNameIdx, pFileMemTmp, len(DWORD))
                pFileMemTmp += (len(DWORD))  # Obj. name index

                pFileMemTmp += (len(RwReal))  # visibility distance

                bEnableTrigger: "RwBool" = None
                bEnableSelection: "RwBool" = None
                bEnableAlterable: "RwBool" = None
                bEnablePortal: "RwBool" = None

                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(bEnableTrigger, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable trigger


                    CopyMemory(bEnableSelection, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable selection


                    CopyMemory(bEnableAlterable, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable alterable


                    CopyMemory(bEnablePortal, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable portal

                    pFileMemTmp += (len(RwBool))  # enable path engine collision
                    pFileMemTmp += (len(RwBool))  # enable shadowprop
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    uiFlags: "RwUInt32" = None
                    CopyMemory(uiFlags, pFileMemTmp, len(RwUInt32))
                    pFileMemTmp += (len(RwUInt32))

                    bEnableTrigger = (uiFlags & NTL_PLEFLAG_TRIGGER)
                    bEnableSelection = (uiFlags & NTL_PLEFLAG_SELECTION)
                    bEnableAlterable = (uiFlags & NTL_PLEFLAG_ALTERABLE)
                    bEnablePortal = (uiFlags & NTL_PLEFLAG_PORTAL)

                if uiTriggerID != 0xffffffff and bEnableTrigger:
                    vTempScale = [ 1.0, 1.0, 1.0 ]
                    vTempRot = avDoodadTransform[1]
                    vTempPos = [ 0.0, 0.0, 0.0 ]
                    vTempRotResult: "RwV3d" = None
                    matTemp: "RwMatrix" = None

                    CNtlMath.MathGetMatrix(matTemp, vTempScale, vTempRot, vTempPos)
                    RwV3dTransformVector(vTempRotResult, CNtlPLGlobal.m_vZAxisV3, matTemp)

                    vTempRotResult.y = 0.0
                    RwV3dNormalize(vTempRotResult, vTempRotResult)

                    fprintf_s(pFile, "%d\t%u\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%d\t%d\t%d\t%s\t\n", uiTriggerID, dwObjectNameIdx, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, vTempRotResult.x, vTempRotResult.y, vTempRotResult.z, bboxAABB.inf.x, bboxAABB.inf.y, bboxAABB.inf.z, bboxAABB.sup.x, bboxAABB.sup.y, bboxAABB.sup.z, CLAMP(bEnableAlterable, 0, 1), CLAMP(bEnableSelection, 0, 1), CLAMP(bEnablePortal, 0, 1), acDoodadName)

                # PS Map Size
                pFileMemTmp = CNtlPLObject.SkipPSMapToFileMem(pFileMemTmp)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                pFileMemTmp = CNtlPLObject.SkipLightObjectAttachDataToFileMem(pFileMemTmp)

                if sWorldParam.WorldType == 1:
                    pFileMemTmp = CNtlPLObject.SkipLightmapToFileMem(pFileMemTmp)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalVolumeSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorGamePropertySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)

        FileMem.Free()

    if pFile:
        fclose(pFile)

    .SetCurrentDirectory(acOldPath)

    return True

def OnExportTriggerInfoOutdoor(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    if .fopen_s(pFile, _pPathName4Exporting, "wt") != 0:
        DBO_TRACE(False, "file open failed. (" << _pPathName4Exporting << ")")

    for iFieldIdx in range(0, sWorldParam.WorldFieldNum * sWorldParam.WorldFieldNum):
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
        _chdir(sWorldParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sWorldParam.WorldChar64Buf)
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

        FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

        .SetCurrentDirectory(acOldPath)

        pFileMemTmp = FileMem.GetDat()
        for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
            pFileMemTmp = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMemTmp)

            # Doodads
            iNumDoodads: "RwInt32" = None
            CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)

            for iDoodadCnt in range(0, iNumDoodads):
                acDoodadName = [None] * 128  # was RwChar[128]
                avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                # Use : Name
                if dNTL_WORLD_VERSION_COMPARE(sWorldParam.WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                    pFileMemTmp += (len(RwChar) * 128)

                elif dNTL_WORLD_VERSION_COMPARE(sWorldParam.WorldVer, dNTL_WORLD_VERSION):
                    uiLength = 0

                    CopyMemory(uiLength, pFileMemTmp, len(RwUInt32))
                    pFileMemTmp += len(RwUInt32)

                    CopyMemory(acDoodadName, pFileMemTmp , (len(RwChar) * uiLength))
                    pFileMemTmp += (len(RwChar) * uiLength)
                    acDoodadName[uiLength] = '\0'

                CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                pFileMemTmp += len(RwV3d) * 3

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    pFileMemTmp = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMemTmp)

                sPLEntityCreateParam: "SPLEntityCreateParam" = None
                sPLEntityCreateParam.pPos = avDoodadTransform[2]

                pNtlPLObject = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_OBJECT, acDoodadName, sPLEntityCreateParam))
                DBO_ASSERT(pNtlPLObject, "Entity create failed.")

                bboxAABB = pNtlPLObject.GetTriggerAABBInfo(avDoodadTransform[2], avDoodadTransform[1], avDoodadTransform[0])

                GetSceneManager().DeleteEntity(CNtlPLEntity(pNtlPLObject))

                uiTriggerID: "RwUInt32" = None
                CopyMemory(uiTriggerID, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += (len(RwUInt32))  # trigger obj serial id

                if sWorldParam.WorldType == 1:
                    pFileMemTmp += (len(RwUInt32))  # Object  serial id

                dwObjectNameIdx: "DWORD" = None
                CopyMemory(dwObjectNameIdx, pFileMemTmp, len(DWORD))
                pFileMemTmp += (len(DWORD))  # Obj. name index

                pFileMemTmp += (len(RwReal))  # visibility distance

                bEnableTrigger: "RwBool" = None
                bEnableSelection: "RwBool" = None
                bEnableAlterable: "RwBool" = None
                bEnablePortal: "RwBool" = None

                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(bEnableTrigger, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable trigger


                    CopyMemory(bEnableSelection, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable selection


                    CopyMemory(bEnableAlterable, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable alterable


                    CopyMemory(bEnablePortal, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable portal

                    pFileMemTmp += (len(RwBool))  # enable path engine collision
                    pFileMemTmp += (len(RwBool))  # enable shadowprop
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    uiFlags: "RwUInt32" = None
                    CopyMemory(uiFlags, pFileMemTmp, len(RwUInt32))
                    pFileMemTmp += (len(RwUInt32))

                    bEnableTrigger = (uiFlags & NTL_PLEFLAG_TRIGGER)
                    bEnableSelection = (uiFlags & NTL_PLEFLAG_SELECTION)
                    bEnableAlterable = (uiFlags & NTL_PLEFLAG_ALTERABLE)
                    bEnablePortal = (uiFlags & NTL_PLEFLAG_PORTAL)

                if uiTriggerID != 0xffffffff and bEnableTrigger:
                    vTempScale = [ 1.0, 1.0, 1.0 ]
                    vTempRot = avDoodadTransform[1]
                    vTempPos = [ 0.0, 0.0, 0.0 ]
                    vTempRotResult: "RwV3d" = None
                    matTemp: "RwMatrix" = None

                    CNtlMath.MathGetMatrix(matTemp, vTempScale, vTempRot, vTempPos)
                    RwV3dTransformVector(vTempRotResult, CNtlPLGlobal.m_vZAxisV3, matTemp)

                    vTempRotResult.y = 0.0
                    RwV3dNormalize(vTempRotResult, vTempRotResult)

                    fprintf_s(pFile, "%d\t%u\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%d\t%d\t%d\t%s\t\n", uiTriggerID, dwObjectNameIdx, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, vTempRotResult.x, vTempRotResult.y, vTempRotResult.z, bboxAABB.inf.x, bboxAABB.inf.y, bboxAABB.inf.z, bboxAABB.sup.x, bboxAABB.sup.y, bboxAABB.sup.z, CLAMP(bEnableAlterable, 0, 1), CLAMP(bEnableSelection, 0, 1), CLAMP(bEnablePortal, 0, 1), acDoodadName)

                # PS Map Size
                pFileMemTmp = CNtlPLObject.SkipPSMapToFileMem(pFileMemTmp)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                pFileMemTmp = CNtlPLObject.SkipLightObjectAttachDataToFileMem(pFileMemTmp)

                if sWorldParam.WorldType == 1:
                    pFileMemTmp = CNtlPLObject.SkipLightmapToFileMem(pFileMemTmp)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)

        FileMem.Free()

    if pFile:
        fclose(pFile)

    .SetCurrentDirectory(acOldPath)

    return True

def OnExportHeightfieldY(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - Export
    # Export 처리를 위한 부분이다.

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    iWorldSectorVertNum = sTmpPrjParam.WorldSectorVertNum * sTmpPrjParam.WorldSectorVertNum
    pvHeightfield = NTL_NEW RwV3d[iWorldSectorVertNum]

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        # name the file for exporting
        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        _mkdir(szFFPathName)

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        #pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat());

        for j in range(0, sTmpPrjParam.WorldFieldSectorNum * sTmpPrjParam.WorldFieldSectorNum):
            szPathName = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
            sprintf_s(szPathName, NTL_MAX_DIR_PATH, "%s\\shfy%d.txt", szFFPathName, j)
            if fopen_s(pFile, szPathName, "w"):
                DBO_TRACE(False, "file open failed. (" << szPathName << ")")
                NTL_DELETE(pvHeightfield)
                return False

            pFileMemTmp = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pFileMemTmp)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMemGetVertex(pFileMemTmp, 0, iWorldSectorVertNum, pvHeightfield)

            for x in range(0, sTmpPrjParam.WorldSectorVertNum):
                while True:  # was: for(int y = sTmpPrjParam.WorldSectorVertNum - 1; y >= 0; --y)  TODO(snake): figure out what this loop does
                    .fprintf_s(pFile, "%f\n", pvHeightfield[y * sTmpPrjParam.WorldSectorVertNum + x].y)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(pFileMemTmp, AW_HEGITHFIELD)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)

            fclose(pFile)
        FileMem.Free()

        _chdir("../")

    NTL_DELETE(pvHeightfield)
    .SetCurrentDirectory(szOldPath)

    return True

def OnExportPECollision(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - Export
    # Export 처리를 위한 부분이다.

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        # name the file for exporting
        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".pec")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        #pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat());

        for j in range(0, sTmpPrjParam.WorldFieldSectorNum * sTmpPrjParam.WorldFieldSectorNum):
            pFileMemTmp = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorObjectSaveIntoFileFromFileMemPEC(pFile, pFileMemTmp, AW_HEGITHFIELD)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(pFileMemTmp, AW_HEGITHFIELD)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)

        FileMem.Free()
        fclose(pFile)

        _chdir("../")

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportInvalidSectorLink(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    if .fopen_s(pFile, _pPathName4Exporting, "wt") != 0:
        DBO_TRACE(False, "file open failed. (" << _pPathName4Exporting << ")")

    for iFieldIdx in range(0, sWorldParam.WorldFieldNum * sWorldParam.WorldFieldNum):
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
        _chdir(sWorldParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sWorldParam.WorldChar64Buf)
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

        FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

        .SetCurrentDirectory(acOldPath)

        pFileMemTmp = FileMem.GetDat()
        for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
            pFileMemTmp = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMemTmp)

            # Doodads
            iNumDoodads: "RwInt32" = None
            CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)

            for iDoodadCnt in range(0, iNumDoodads):
                acDoodadName = [None] * 128  # was RwChar[128]
                avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                    pFileMemTmp += len(RwChar) * 128

                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    uiLength = 0

                    CopyMemory(uiLength, pFileMemTmp, len(RwUInt32))
                    pFileMemTmp += len(RwUInt32)

                    CopyMemory(acDoodadName, pFileMemTmp , (len(RwChar) * uiLength))
                    pFileMemTmp += (len(RwChar) * uiLength)
                    acDoodadName[uiLength] = '\0'

                CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                pFileMemTmp += len(RwV3d) * 3

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    pFileMemTmp = CNtlPLObjectTypeHasProperty.SkipToFileMem(pFileMemTmp)

                uiTriggerID: "RwUInt32" = None
                CopyMemory(uiTriggerID, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += (len(RwUInt32))  # trigger obj serial id

                if sWorldParam.WorldType == 1:
                    pFileMemTmp += (len(RwUInt32))  # Object  serial id

                dwObjectNameIdx: "DWORD" = None
                CopyMemory(dwObjectNameIdx, pFileMemTmp, len(DWORD))
                pFileMemTmp += (len(DWORD))  # Obj. name index

                pFileMemTmp += (len(RwReal))  # visibility distance

                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    bEnableTrigger: "RwBool" = None
                    CopyMemory(bEnableTrigger, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable trigger

                    bEnableSelection: "RwBool" = None
                    CopyMemory(bEnableSelection, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable selection

                    bEnableAlterable: "RwBool" = None
                    CopyMemory(bEnableAlterable, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable alterable

                    bEnablePortal: "RwBool" = None
                    CopyMemory(bEnablePortal, pFileMemTmp, len(RwBool))
                    pFileMemTmp += (len(RwBool))  # enable portal

                    pFileMemTmp += (len(RwBool))  # enable path engine collision
                    pFileMemTmp += (len(RwBool))  # enable shadowprop
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    # Skip : enable trigger : enable selection : enable alterable : enable portal : enable path engine collision : enable shadowprop
                    pFileMemTmp += (len(RwUInt32))

                bboxSector: "RwBBox" = None
                bboxSector.inf.x = RwReal((iFieldIdx % sWorldParam.WorldFieldNum) * sWorldParam.WorldFieldSize) - sWorldParam.WorldSizeHalf
                bboxSector.inf.z = RwReal((iFieldIdx / sWorldParam.WorldFieldNum) * sWorldParam.WorldFieldSize) - sWorldParam.WorldSizeHalf

                if iSectorCnt & 1:
                    bboxSector.inf.x += RwReal(sWorldParam.WorldSectorSize)
                if iSectorCnt & 2:
                    bboxSector.inf.z += RwReal(sWorldParam.WorldSectorSize)

                bboxSector.sup.x = bboxSector.inf.x + RwReal(sWorldParam.WorldSectorSize)
                bboxSector.sup.z = bboxSector.inf.z + RwReal(sWorldParam.WorldSectorSize)

                if not (avDoodadTransform[2].x >= bboxSector.inf.x and avDoodadTransform[2].z >= bboxSector.inf.z and avDoodadTransform[2].x < bboxSector.sup.x and avDoodadTransform[2].z < bboxSector.sup.z):

                    RwInt32 iWidthNum, iDepthNum
                    RwReal fXBasedOn0, fZBasedOn0
                    RwInt32 iRetInvalidIdx, iRetValidIdx

                    fXBasedOn0 = bboxSector.inf.x + (sWorldParam.WorldSectorSize / 2) + sWorldParam.WorldSizeHalf
                    fZBasedOn0 = bboxSector.inf.z + (sWorldParam.WorldSectorSize / 2) + sWorldParam.WorldSizeHalf
                    iWidthNum = (fXBasedOn0 / sWorldParam.WorldSectorSize)
                    iDepthNum = (fZBasedOn0 / sWorldParam.WorldSectorSize)
                    iRetInvalidIdx = iWidthNum + (iDepthNum * dGET_WORLD_PARAM().WorldSectorNum)

                    fXBasedOn0 = avDoodadTransform[2].x + sWorldParam.WorldSizeHalf
                    fZBasedOn0 = avDoodadTransform[2].z + sWorldParam.WorldSizeHalf
                    iWidthNum = (fXBasedOn0 / sWorldParam.WorldSectorSize)
                    iDepthNum = (fZBasedOn0 / sWorldParam.WorldSectorSize)
                    iRetValidIdx = iWidthNum + (iDepthNum * dGET_WORLD_PARAM().WorldSectorNum)

                    fprintf_s(pFile, "POS(%.2f, %.2f, %.2f) INVALID_SECTOR(%d) VALID_SECTOR(%d)\n", avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, iRetInvalidIdx, iRetValidIdx)

                # PS Map Size
                pFileMemTmp = CNtlPLObject.SkipPSMapToFileMem(pFileMemTmp)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                pFileMemTmp = CNtlPLObject.SkipLightObjectAttachDataToFileMem(pFileMemTmp)

                if sWorldParam.WorldType == 1:
                    pFileMemTmp = CNtlPLObject.SkipLightmapToFileMem(pFileMemTmp)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMemTmp)

        FileMem.Free()

    if pFile:
        fclose(pFile)

    .SetCurrentDirectory(acOldPath)

    return True

def OnProofsInvalidSectorLink(self, FieldIdx) -> "RwBool":
    pFields = CNtlWorldField(m_pFieldMgr.GetFields())

    if not m_pFieldMgr.IsFieldValid(FieldIdx):
        DBO_TRACE(False, "CNtlWorldMergeManager::OnProofsInvalidSectorLink, invalid field index.")
        return False

    FileMem: "CFileMem" = None
    pPosCurFileMem: "BYTE" = None
    pFile: "FILE" = None

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    FileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        return False

    pPosCurFileMem = FileMem.GetDat()

    for i in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorMaterialSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorHeightfieldSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorPrelightsSaveIntoFileFromFileMem(pFile, pPosCurFileMem)


        bboxSector: "RwBBox" = None
        bboxSector.inf.x = RwReal((FieldIdx % dGET_WORLD_PARAM().WorldFieldNum) * dGET_WORLD_PARAM().WorldFieldSize) - dGET_WORLD_PARAM().WorldSizeHalf
        bboxSector.inf.z = RwReal((FieldIdx / dGET_WORLD_PARAM().WorldFieldNum) * dGET_WORLD_PARAM().WorldFieldSize) - dGET_WORLD_PARAM().WorldSizeHalf

        if i & 1:
            bboxSector.inf.x += RwReal(dGET_WORLD_PARAM().WorldSectorSize)
        if i & 2:
            bboxSector.inf.z += RwReal(dGET_WORLD_PARAM().WorldSectorSize)

        pPosCurFileMem = GetNtlWorldSectorInfo().SectorObjectSaveIntoFileFromFileMemRevisionPos(pFile, pPosCurFileMem, AW_HEGITHFIELD, bboxSector)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorWaterSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorShadowSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorEffectSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorSoundEffectSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorCullSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorTileTransparencySaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorShoreLineSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorDecalSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorPlantSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorWorldLightSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorOccluderSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorHeatHazeObjectSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorLightObjectSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorDojoSaveIntoFileFromFileMem(pFile, pPosCurFileMem)

    fclose(pFile)

    m_pFieldMgr.RefreshField(FieldIdx)

    FileMem.Free()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def OnObjVisibilityDistChange(self, FieldIdx, VisibilityDist, Min, Max) -> "RwBool":
    pFields = CNtlWorldField(m_pFieldMgr.GetFields())

    if not m_pFieldMgr.IsFieldValid(FieldIdx):
        DBO_TRACE(False, "CNtlWorldMergeManager::OnObjVisibilityDistChange, invalid field index.")
        return False

    FileMem: "CFileMem" = None
    pPosCurFileMem: "BYTE" = None
    pFile: "FILE" = None

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    FileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        return False

    pPosCurFileMem = FileMem.GetDat()

    for i in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorMaterialSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorHeightfieldSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorPrelightsSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorObjectSaveIntoFileFromFileMemVisibilityDistance(pFile, pPosCurFileMem, AW_HEGITHFIELD, VisibilityDist, Min, Max)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorWaterSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorShadowSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorEffectSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorSoundEffectSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        # CZ-SS
        #pPosCurFileMem = Save_SS(pPosCurFileMem, pFile);
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorCullSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorTileTransparencySaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorShoreLineSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorDecalSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorPlantSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorWorldLightSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorOccluderSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorHeatHazeObjectSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorLightObjectSaveIntoFileFromFileMem(pFile, pPosCurFileMem)
        pPosCurFileMem = GetNtlWorldSectorInfo().SectorDojoSaveIntoFileFromFileMem(pFile, pPosCurFileMem)

    fclose(pFile)

    m_pFieldMgr.RefreshField(FieldIdx)

    FileMem.Free()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def MergeInformation(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool":
    pPosCurFileMemSrc: "BYTE" = None
    pPosCurFileMemDst: "BYTE" = None
    pFileMerge: "FILE" = None

    _chdir(m_NtlWorldParam2Merge.WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(m_NtlWorldParam2Merge.WorldChar64Buf, 64, "wfif%d", IdxFieldSrc)
    _chdir(m_NtlWorldParam2Merge.WorldChar64Buf)
    m_FileMemSrc.Load(m_NtlWorldParam2Merge.WorldChar64Buf, "rb")

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", IdxFieldDst)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    m_FileMemDst.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    # open dest. field file 2 merge as "wb"
    if fopen_s(pFileMerge, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        return False

    # starting file memory position
    pPosCurFileMemSrc = m_FileMemSrc.GetDat()
    pPosCurFileMemDst = m_FileMemDst.GetDat()
    # 	pPosCurFileMemSrc = GetSPosOfMaterial(m_FileMemSrc.GetDat());
    # 	pPosCurFileMemDst = GetSPosOfMaterial(m_FileMemDst.GetDat());

    # loop sector's num per field & merge the proper spec.
    for i in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
        #////////////////////////////////////////////////////////////////////////
        # Information Update : Material
        #////////////////////////////////////////////////////////////////////////
        if sParam.bMaterial:
            # merge area : move to material and save
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorMaterialSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
        else:
            # old area : move to material and save
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(pPosCurFileMemSrc)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorMaterialSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : HeightField
        #////////////////////////////////////////////////////////////////////////
        if sParam.bHeightField:
            # merge area : heightfield
            GetNtlWorldSectorInfo().SectorHeightfieldSaveIntoFileFromFileMemDiff(pFileMerge, pPosCurFileMemDst, pPosCurFileMemSrc)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pPosCurFileMemSrc)
        else:
            # old area : heightfield
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorHeightfieldSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Diffuse
        #////////////////////////////////////////////////////////////////////////
        if sParam.bDiffuse:
            # merge area : light(limited to diffuse here, (sdw, sl, dif) belong to the swap files)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorPrelightsSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area : light(limited to diffuse here, (sdw, sl, dif) belong to the swap files)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorPrelightsSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Doodads
        #////////////////////////////////////////////////////////////////////////
        if sParam.bDoodads:
            # merge area : doodads
            GetNtlWorldSectorInfo().SectorObjectSaveIntoFileFromFileMemDiff(pFileMerge, pPosCurFileMemDst, pPosCurFileMemSrc, AW_HEGITHFIELD, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(pPosCurFileMemSrc, AW_HEGITHFIELD)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(pPosCurFileMemDst, AW_HEGITHFIELD)
        else:
            # old area : doodads
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorObjectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst, AW_HEGITHFIELD)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(pPosCurFileMemSrc, AW_HEGITHFIELD)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Water
        #////////////////////////////////////////////////////////////////////////
        if sParam.bWater:
            # merge area : water
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorWaterSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area : water
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorWaterSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Shadow : Field Index가 다르면 안된다.
        #////////////////////////////////////////////////////////////////////////
        if sParam.bShadow and IdxFieldDst == IdxFieldSrc:
            # merge area : static projection shadow
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorShadowSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area : static projection shadow
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorShadowSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Effects
        #////////////////////////////////////////////////////////////////////////
        if sParam.bEffects:
            # merge area : effects
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorEffectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area : effects
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorEffectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : SE
        #////////////////////////////////////////////////////////////////////////
        if sParam.bSE:
            # merge area : SE
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorSoundEffectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area : SE
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorSoundEffectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Sector Cull
        #////////////////////////////////////////////////////////////////////////
        if sParam.bSectorCull:
            # merge area : Sector Cull
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorCullSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area : Sector Cull
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorCullSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Tile Transparency
        #////////////////////////////////////////////////////////////////////////
        if sParam.bTileTransparency:
            # merge area : Tile Transparency
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorTileTransparencySaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pPosCurFileMemDst)
        else:
            # old area : Tile Transparency
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorTileTransparencySaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Shoreline
        #////////////////////////////////////////////////////////////////////////
        if sParam.bShoreline:
            # merge area : Shoreline
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorShoreLineSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area : shoreline
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorShoreLineSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Decal
        #////////////////////////////////////////////////////////////////////////
        if sParam.bDecal:
            # merge area : terrain decals
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorDecalSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorDecalSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Plant
        #////////////////////////////////////////////////////////////////////////
        if sParam.bPlant:
            # merge area : plant
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorPlantSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorPlantSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : WorldLight
        #////////////////////////////////////////////////////////////////////////
        if sParam.bWorldLight:
            # merge area : world light
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorWorldLightSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorWorldLightSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Occluder
        #////////////////////////////////////////////////////////////////////////
        if sParam.bOccluder:
            # merge area : occluder
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorOccluderSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorOccluderSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : HeatHaze
        #////////////////////////////////////////////////////////////////////////
        if sParam.bHeatHazeObject:
            # merge area : haethaze
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorHeatHazeObjectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorHeatHazeObjectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Light Object
        #////////////////////////////////////////////////////////////////////////
        if sParam.bLightObject:
            # merge area : light object
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorLightObjectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorLightObjectSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Dojo
        #////////////////////////////////////////////////////////////////////////
        if sParam.bDojo:
            # merge area : dojo
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorDojoSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = GetNtlWorldSectorInfo().SectorDojoSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)
            pPosCurFileMemSrc = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pPosCurFileMemSrc)

    fclose(pFileMerge)

    m_FileMemSrc.Free()
    m_FileMemDst.Free()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    #////////////////////////////////////////////////////////////////////////
    # Heightfield Variation
    #////////////////////////////////////////////////////////////////////////
    if sParam.bHeightField:
        OnHeightfieldVariation(IdxFieldDst)

    return True

def MergeProperty(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool":
    pPosCurFileMemSrc: "BYTE" = None
    pPosCurFileMemDst: "BYTE" = None
    pFileMerge: "FILE" = None

    _chdir(m_NtlWorldParam2Merge.WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(m_NtlWorldParam2Merge.WorldChar64Buf, 64, "wfif%d", IdxFieldSrc)
    _chdir(m_NtlWorldParam2Merge.WorldChar64Buf)
    sprintf_s(m_NtlWorldParam2Merge.WorldChar64Buf, 64, "wfpf%d", IdxFieldSrc)
    m_FileMemSrc.Load(m_NtlWorldParam2Merge.WorldChar64Buf, "rb")

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", IdxFieldDst)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", IdxFieldDst)
    m_FileMemDst.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    # open dest. field file 2 merge as "wb"
    if fopen_s(pFileMerge, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        return False

    iTileNumInField = (dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldSectorTileNum) *
    (dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldSectorTileNum)

    pPosCurFileMemSrc = m_FileMemSrc.GetDat()
    pPosCurFileMemDst = m_FileMemDst.GetDat()

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Name
    #////////////////////////////////////////////////////////////////////////
    if sParam.bName:
        # merge area : name
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldNameSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldNameSkipToFileMem(pPosCurFileMemDst)

    else:
        # old area : name
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldNameSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldNameSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : BitProp
    #////////////////////////////////////////////////////////////////////////
    if sParam.bBitProp:
        # merge area : bitprop
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldBitPropSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, iTileNumInField)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldBitPropSkipToFileMem(pPosCurFileMemDst, iTileNumInField)
    else:
        # old area : bitprop
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldBitPropSkipToFileMem(pPosCurFileMemSrc, iTileNumInField)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldBitPropSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst, iTileNumInField)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Fog
    #////////////////////////////////////////////////////////////////////////
    if sParam.bFog:
        # merge area : fog
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldFogSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldFogSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : fog
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldFogSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldFogSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Sky
    #////////////////////////////////////////////////////////////////////////
    if sParam.bSky:
        # merge area : sky
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldSkySkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldSkySaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : sky
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldSkySkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldSkySaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : RealLight
    #////////////////////////////////////////////////////////////////////////
    if sParam.bRealLight:
        # merge area : real light
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldRealLightSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldRealLightSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : real light
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldRealLightSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldRealLightSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : BGM
    #////////////////////////////////////////////////////////////////////////
    if sParam.bBGM:
        # merge area : bgm
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldBGMSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldBGMSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : bgm
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldBGMSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldBGMSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Bloom
    #////////////////////////////////////////////////////////////////////////
    if sParam.bBloom:
        # merge area : bloom
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldBloomSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldBloomSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : bloom
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldBloomSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldBloomSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Planet
    #////////////////////////////////////////////////////////////////////////
    if sParam.bPlanet:
        # merge area : planets
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldPlanetSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldPlanetSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : planet
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldPlanetSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldPlanetSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Specular
    #////////////////////////////////////////////////////////////////////////
    if sParam.bSpecular:
        # merge area : specular
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldSpecularSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldSpecularSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : specular
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldSpecularSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldSpecularSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : WorldMaterial
    #////////////////////////////////////////////////////////////////////////
    if sParam.bWorldMaterial:
        # merge area : world material
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldWorldMaterialSkipToFileMem(pPosCurFileMemDst, iTileNumInField)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldWorldMaterialSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc, iTileNumInField)
    else:
        # old area : world material
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldWorldMaterialSkipToFileMem(pPosCurFileMemSrc, iTileNumInField)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldWorldMaterialSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst, iTileNumInField)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : FieldColor
    #////////////////////////////////////////////////////////////////////////
    if sParam.bFieldColor:
        # merge area : field color
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldColorSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldColorSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : field color
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldColorSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldColorSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Weather
    #////////////////////////////////////////////////////////////////////////
    if sParam.bWeather:
        # merge area : weather
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldWeatherSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldWeatherSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : weather
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldWeatherSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldWeatherSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : HeatHaze
    #////////////////////////////////////////////////////////////////////////
    if sParam.bFieldHeatHaze:
        # merge area : heathaze
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldHeatHazeSkipToFileMem(pPosCurFileMemDst)
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldHeatHazeSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemSrc)
    else:
        # old area : heathaze
        pPosCurFileMemSrc = GetNtlWorldFieldInfo().FieldHeatHazeSkipToFileMem(pPosCurFileMemSrc)
        pPosCurFileMemDst = GetNtlWorldFieldInfo().FieldHeatHazeSaveIntoFileFromFileMem(pFileMerge, pPosCurFileMemDst)

    fclose(pFileMerge)

    m_FileMemSrc.Free()
    m_FileMemDst.Free()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def MergeSwapFile(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool":
    pFields = CNtlWorldField(m_pFieldMgr.GetFields())

    int l, m
    SectorIdx: "int" = None
    strSrcPathName = [0,]
    strDstPathName = [0,]

    # find sector indices at source merge area
    vecSectorIndices: "vector<RwInt32>" = None
    SPos = pFields[IdxFieldSrc].GetSPos()
    SectorSPos: "RwV3d" = None

    while True:  # was: for(l = static_cast<RwInt32>(SPos.z); l < static_cast<RwInt32>(SPos.z) + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(m = static_cast<RwInt32>(SPos.x); m < static_cast<RwInt32>(SPos.x) + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            SectorSPos.x = m
            SectorSPos.z = l
            vecSectorIndices.push_back(m_pFieldMgr.GetSectorIdx(SectorSPos))

    # match each index and merge
    IdxSectorVec = 0
    SrcFileName = [0,]

    SPos = pFields[IdxFieldDst].GetSPos()

    while True:  # was: for(l = static_cast<RwInt32>(SPos.z); l < static_cast<RwInt32>(SPos.z) + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(m = static_cast<RwInt32>(SPos.x); m < static_cast<RwInt32>(SPos.x) + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            SectorSPos.x = m
            SectorSPos.z = l
            SectorIdx = m_pFieldMgr.GetSectorIdx(SectorSPos)

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : SL
            #////////////////////////////////////////////////////////////////////////
            if sParam.bDiffuse:
                # sl files
                sprintf_s(SrcFileName, 64, "%d_sec.sl", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.sl", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\sl\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\sl\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : DIF
            #////////////////////////////////////////////////////////////////////////
            if sParam.bDiffuse:
                # dif files
                sprintf_s(SrcFileName, 64, "%d_sec.dif", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.dif", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : SDW
            #////////////////////////////////////////////////////////////////////////
            if sParam.bShadow:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.sdw", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.sdw", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : OCQ
            #////////////////////////////////////////////////////////////////////////
            if sParam.bOccluder:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.ocq", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.ocq", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\occ\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\occ\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : HHO
            #////////////////////////////////////////////////////////////////////////
            if sParam.bHeatHazeObject:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.hho", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.hho", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\hho\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\hho\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : OBJ
            #////////////////////////////////////////////////////////////////////////
            if sParam.bDoodads:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.obj", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.obj", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\obj\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\obj\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : EFF
            #////////////////////////////////////////////////////////////////////////
            if sParam.bEffects:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.eff", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.eff", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\eff\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\eff\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            IdxSectorVec += 1

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def RefreshField(self, IdxField) -> None:
    # refresh fields
    vecIdxFields: "vector<RwInt32>" = None
    m_pFieldMgr.GetNeighborFields(IdxField, vecIdxFields)

    for i in range(0, vecIdxFields.size()):
        if vecIdxFields[i] != -1:
            m_pFieldMgr.RefreshField(vecIdxFields[i])
    m_pFieldMgr.RefreshField(IdxField)

    # refresh slope lighting
    for i in range(0, vecIdxFields.size()):
        if vecIdxFields[i] != -1:
            m_pFieldMgr.OnSetSlopeLighting(RwUInt32(vecIdxFields[i]))
    m_pFieldMgr.OnSetSlopeLighting(RwUInt32(IdxField))

def Merge(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool":
    #////////////////////////////////////////////////////////////////////////
    # Information Update
    #////////////////////////////////////////////////////////////////////////
    if sParam.IsInformationUpdate():
        MergeInformation(sParam, IdxFieldSrc, IdxFieldDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update
    #////////////////////////////////////////////////////////////////////////
    if sParam.IsWorldPropertyUpdate():
        MergeProperty(sParam, IdxFieldSrc, IdxFieldDst)

    #////////////////////////////////////////////////////////////////////////
    # Swap Data Update
    #////////////////////////////////////////////////////////////////////////
    if sParam.IsSwapDataUpdate():
        MergeSwapFile(sParam, IdxFieldSrc, IdxFieldDst)

    if sParam.IsWorldParamUpdate():
        SaveCurWorldState()

    #////////////////////////////////////////////////////////////////////////
    # Refresh Fields
    #////////////////////////////////////////////////////////////////////////
    RefreshField(IdxFieldDst)

    return True


def IsFieldValid(self, IdxSField, IdxEField) -> "RwBool":
    # verify field indices
    if not m_pFieldMgr.IsFieldValid(IdxSField):
        DBO_TRACE(False, "CNtlWorldMergeManager::IsFieldValid, invalid field index")
        return False
    else:
        if IdxEField != -1:
            if not m_pFieldMgr.IsFieldValid(IdxEField):
                DBO_TRACE(False, "CNtlWorldMergeManager::IsFieldValid, invalid field index")
                return False
    return True

def OnReindexingObjectSerialID(self) -> "RwBool":
    if dGET_WORLD_PARAM().WorldType != 1:
        return False

    dGET_WORLD_PARAM().WorldObjectSerialID = 1

    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(dGET_WORLD_PARAM().WorldProjectFolderName)

    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        # current field file name
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", i)
        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        _chdir("fields")
        _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

        # export
        FileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            return False

        pFileMemTmp = FileMem.GetDat()

        for j in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
            # the number of doodads
            iNumObject = 0
            CopyMemory(iNumObject, pFileMemTmp, len(RwInt32))
            .fwrite(iNumObject, len(RwInt32), 1, pFile)
            pFileMemTmp += len(RwInt32)

            for i in range(0, iNumObject):
                # Obj. name
                acName = [None] * 128  # was RwChar[128]
                CopyMemory(acName, pFileMemTmp, len(RwChar) * 128)
                .fwrite(pFileMemTmp, len(RwChar) * 128, 1, pFile)
                pFileMemTmp += len(RwChar) * 128

                # Scaling, Rotation, Translation
                .fwrite(pFileMemTmp, len(RwV3d), 1, pFile)
                pFileMemTmp += len(RwV3d)

                .fwrite(pFileMemTmp, len(RwV3d), 1, pFile)
                pFileMemTmp += len(RwV3d)

                vPos: "RwV3d" = None
                CopyMemory(vPos, pFileMemTmp, len(RwV3d))
                .fwrite(vPos, len(RwV3d), 1, pFile)
                pFileMemTmp += len(RwV3d)

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                .fwrite(uiObjectType, len(RwUInt32), 1, pFile)
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    pFileMemTmp = CNtlPLObjectTypeHasProperty.SaveIntoFileFromFileMem(pFile, pFileMemTmp)

                # trigger obj serial id
                .fwrite(pFileMemTmp, len(RwUInt32), 1, pFile)
                pFileMemTmp += len(RwUInt32)

                if dGET_WORLD_PARAM().WorldType == 1:
                    # object serial id
                    .fwrite(dGET_WORLD_PARAM().WorldObjectSerialID, len(RwUInt32), 1, pFile)
                    pFileMemTmp += len(RwUInt32)
                    dGET_WORLD_PARAM().WorldObjectSerialID += 1

                # trigger obj object name index
                .fwrite(pFileMemTmp, len(DWORD), 1, pFile)
                pFileMemTmp += len(DWORD)

                # visibility distance
                .fwrite(pFileMemTmp, len(RwReal), 1, pFile)
                pFileMemTmp += len(RwReal)

                if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
                    # enable trigger
                    .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                    pFileMemTmp += len(RwBool)

                    # enable selection
                    .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                    pFileMemTmp += len(RwBool)

                    # enable alterable
                    .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                    pFileMemTmp += len(RwBool)

                    # enable portal
                    .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                    pFileMemTmp += len(RwBool)

                    # enable path engine collision
                    .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                    pFileMemTmp += len(RwBool)

                    # enable ShadowProp
                    .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                    pFileMemTmp += len(RwBool)
                elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
                    .fwrite(pFileMemTmp, len(RwUInt32), 1, pFile)
                    pFileMemTmp += (len(RwUInt32))

                # doodads psm
                pFileMemTmp = CNtlPLObject.SavePSMapFromFileMem(pFile, pFileMemTmp)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                fwrite(EnableFlg, len(RwBool), 1, pFile)
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    fwrite(pFileMemTmp, len(RwUInt32), 1, pFile)
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                pFileMemTmp = CNtlPLObject.SaveLightObjectAttachDataFromFileMem(pFile, pFileMemTmp)

                if dGET_WORLD_PARAM().WorldType == 1:
                    pFileMemTmp = CNtlPLObject.SaveLightmapFromFileMem(pFile, pFileMemTmp)

            pFileMemTmp = GetNtlWorldSectorInfo().SectorWaterSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShadowSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorEffectSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorSoundEffectSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorCullSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorTileTransparencySaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorShoreLineSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorPlantSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorWorldLightSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorOccluderSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorHeatHazeObjectSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorLightObjectSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDecalVolumeSaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorGamePropertySaveIntoFileFromFileMem(pFile, pFileMemTmp)
            pFileMemTmp = GetNtlWorldSectorInfo().SectorDojoSaveIntoFileFromFileMem(pFile, pFileMemTmp)

        FileMem.Free()
        fclose(pFile)

    SaveCurWorldState()

    .SetCurrentDirectory(szOldPath)

    GetSceneManager().GetWorld().GetWorldFieldMgr().RefreshFieldAll()

    return True

# #endif

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

# #ifdef dNTL_WORLD_TOOL_MODE


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self, arg1) -> "CNtlWorldMergeManager":
    g_NtlWorldMergeManager: "CNtlWorldMergeManager" = None
    return &g_NtlWorldMergeManager

def VerifyMergeWorld(self, _pPathName) -> "RwBool":
    NtlWorldParamSrc: "sNtlWorldParam" = None
    CopyMemory(NtlWorldParamSrc, dGET_WORLD_PARAM(), len(sNtlWorldParam))


    if strcmp(NtlWorldParamSrc.WorldVer, m_NtlWorldParam2Merge.WorldVer):
        return False

    if NtlWorldParamSrc.WorldHeightfieldNum != m_NtlWorldParam2Merge.WorldHeightfieldNum:
        return False

    if NtlWorldParamSrc.WorldSectorTileSize != m_NtlWorldParam2Merge.WorldSectorTileSize:
        return False

    if NtlWorldParamSrc.WorldSectorTileNum != m_NtlWorldParam2Merge.WorldSectorTileNum:
        return False

    if NtlWorldParamSrc.WorldSectorVertNum != m_NtlWorldParam2Merge.WorldSectorVertNum:
        return False

    if NtlWorldParamSrc.WorldSectorSize != m_NtlWorldParam2Merge.WorldSectorSize:
        return False

    if NtlWorldParamSrc.WorldSectorNum != m_NtlWorldParam2Merge.WorldSectorNum:
        return False

    if NtlWorldParamSrc.WorldSectorHalfNum != m_NtlWorldParam2Merge.WorldSectorHalfNum:
        return False

    if NtlWorldParamSrc.WorldSectorPolyNum != m_NtlWorldParam2Merge.WorldSectorPolyNum:
        return False

    if NtlWorldParamSrc.WorldFieldSectorNum != m_NtlWorldParam2Merge.WorldFieldSectorNum:
        return False

    if NtlWorldParamSrc.WorldFieldSize != m_NtlWorldParam2Merge.WorldFieldSize:
        return False

    if NtlWorldParamSrc.WorldFieldNum != m_NtlWorldParam2Merge.WorldFieldNum:
        return False

    if NtlWorldParamSrc.WorldFieldHalfNum != m_NtlWorldParam2Merge.WorldFieldHalfNum:
        return False

    if NtlWorldParamSrc.WorldSize != m_NtlWorldParam2Merge.WorldSize:
        return False

    if NtlWorldParamSrc.WorldSizeHalf != m_NtlWorldParam2Merge.WorldSizeHalf:
        return False

    if NtlWorldParamSrc.WorldValueMax != m_NtlWorldParam2Merge.WorldValueMax:
        return False

    if NtlWorldParamSrc.WorldValueMin != m_NtlWorldParam2Merge.WorldValueMin:
        return False

    if NtlWorldParamSrc.WorldTexAddr != m_NtlWorldParam2Merge.WorldTexAddr:
        return False
    #
    # if(strcmp(NtlWorldParamSrc.WorldRAW, m_NtlWorldParam2Merge.WorldRAW))
    # {
    # return FALSE;
    # }
    # same project check
    BackSlashVerOfPathName = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
    strcpy_s(BackSlashVerOfPathName, NTL_MAX_DIR_PATH, _pPathName)
    strcat_s(BackSlashVerOfPathName, "\\")

    if not strcmp(dGET_WORLD_PARAM().WorldProjectFolderName, BackSlashVerOfPathName):
        return False

    # set the folder path of the world 2 merge
    strcpy_s(m_NtlWorldParam2Merge.WorldProjectFolderName, 256, BackSlashVerOfPathName)

    return True

def Load(self, _pPathName) -> "RwBool":
    _chdir(_pPathName)

    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(m_NtlWorldParam2Merge, pFile)
        fclose(pFile)

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    if not VerifyMergeWorld(_pPathName):
        DBO_TRACE(False, "CNtlWorldMergeManager::Load, VerifyMergeWorld(" << _pPathName << ")")

        .MessageBox(None, "These two worlds can't be merged. Please try again.", "SAVER", MB_OK)

        return False

    return True

def LoadSpawnDst(self, _pFileName) -> "RwBool":
    return m_SpawnMergeContainerDst.Load(_pFileName)

def LoadSpawnSrc(self, _pFileName) -> "RwBool":
    return m_SpawnMergeContainerSrc.Load(_pFileName)

def MergeSpawn(self, bBoxDst, bBoxSrc) -> "RwBool":
    if m_SpawnMergeContainerDst.GetSpawnType() == -1 or m_SpawnMergeContainerSrc.GetSpawnType() == -1:
        return False

    if m_SpawnMergeContainerDst.GetSpawnType() != m_SpawnMergeContainerSrc.GetSpawnType():
        return False

    m_SpawnMergeContainerDst.DeleteSpawn(bBoxDst)
    m_SpawnMergeContainerDst.InsertSpawn(m_SpawnMergeContainerSrc, bBoxSrc, bBoxDst)
    m_SpawnMergeContainerDst.Save()

    return True

def OnHeightfieldVariation(self, IdxField) -> "RwBool":
    # sector variables
    pFields = CNtlWorldField(m_pFieldMgr.GetFields())
    int i, j
    SPos = pFields[IdxField].GetSPos()
    RwV3d SectorSPos, PosSectorS

    # heightfield variables
    IdxSector: "RwInt32" = None
    NumVert = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
    TileSize = RwReal(dGET_WORLD_PARAM().WorldSectorTileSize)
    LenTile = RwInt32(TileSize)
    LenSector = RwReal(dGET_WORLD_PARAM().WorldSectorSize)
    LenSectorHalf = RwReal(dGET_WORLD_PARAM().WorldSectorSize / 2.0)
    NumTilePerSec = dGET_WORLD_PARAM().WorldSectorTileNum
    pNtlWorldSL = None
    pSectors = m_pFieldMgr.CNtlWorldSectorManager.m_pSectors
    pPosVertList = NTL_NEW RwV3d [NumVert]
    PosSectorDatum: "RwV3d" = None
    CurVert: "RwV3d" = None
    RwInt32 LenWidth, LenHeight
    RwInt32 NumTileX, NumTileZ
    PosNbrSecDatum = [None] * 8  # was RwV3d[8]
    PosCurSecDatum: "RwV3d" = None
    PosRetHeight = [None] * 8  # was RwV3d[8]
    PosResult: "RwV3d" = None
    ValMergeHeight: "RwReal" = None
    FlgBreak: "RwBool" = None


    # loop sectors
    while True:  # was: for(i = static_cast<RwInt32>(SPos.z); i < static_cast<RwInt32>(SPos.z) + dGET_WORLD_PARAM()->WorldFieldSize; i += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(j = static_cast<RwInt32>(SPos.x); j < static_cast<RwInt32>(SPos.x) + dGET_WORLD_PARAM()->WorldFieldSize; j += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            SectorSPos.x = RwReal(j)
            SectorSPos.z = RwReal(i)
            IdxSector = m_pFieldMgr.GetSectorIdx(SectorSPos)

            # exception
            if IdxSector == -1:
                DBO_TRACE(False, "CNtlWorldMergeManager::OnHeightfieldVariation, invalid sector index,")
                continue

            CNtlMath.MathRwV3dAssign(PosSectorDatum, pSectors[IdxSector].DatumPoint.x, pSectors[IdxSector].DatumPoint.y, pSectors[IdxSector].DatumPoint.z)
            if not m_pFieldMgr.GetPosVertList(PosSectorDatum, pPosVertList):
                DBO_TRACE(False, "CNtlWorldMergeManager::OnHeightfieldVariation, GetPosVertList return failed.")
                continue

            # change to the sector starting pos.
            CNtlMath.MathRwV3dAssign(PosSectorS, pSectors[IdxSector].DatumPoint.x - LenSectorHalf, 0.0, pSectors[IdxSector].DatumPoint.z - LenSectorHalf)

            for i in range(0, NumVert):
                # current vert.
                CNtlMath.MathRwV3dAssign(CurVert, pPosVertList[i].x, 0.0, pPosVertList[i].z)

                # based on starting pos.
                LenWidth = RwInt32(fabs(CurVert.x - PosSectorS.x))
                LenHeight = RwInt32(fabs(CurVert.z - PosSectorS.z))
                NumTileX = LenWidth / LenTile
                NumTileZ = LenHeight / LenTile

                # This points should be the edge vertices, LenSRadiusMax was calculated to include only the edge vertices.
                if not NumTileX or NumTileX == NumTilePerSec or not NumTileZ or NumTileZ == NumTilePerSec:
                    # 3---2---1
                    # |       |
                    # 4  cur  0
                    # |       |
                    # 5---6---7

                    # classify vertices
                    if not NumTileX and (NumTileZ > 0 and NumTileZ < NumTilePerSec):
                        # 0
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x + TileSize, 0.0, CurVert.z)
                        if m_pFieldMgr.GetHeightFromFile(PosCurSecDatum, PosCurSecDatum):
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            CNtlMath.MathRwV3dAssign(PosRetHeight[0], CurVert.x - TileSize, 0.0, CurVert.z)
                            if m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[0], PosRetHeight[0]):
                                ValMergeHeight = (PosCurSecDatum.y + PosRetHeight[0].y) / 2.0
                                PosResult = CurVert
                                PosResult.y = ValMergeHeight

                                m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                                m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                    elif not NumTileX and NumTileZ == NumTilePerSec:
                        # 1
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], CurVert.x - TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], CurVert.x, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[3], CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[4], CurVert.x + TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[5], CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[6], CurVert.x, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[7], CurVert.x - TileSize, 0.0, CurVert.z - TileSize)

                        CopyMemory(PosRetHeight, PosNbrSecDatum, len(RwV3d) * 8)

                        FlgBreak = False
                        for i in range(0, 8):
                            if not m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[i], PosRetHeight[i]):
                                FlgBreak = True
                                break

                        if not FlgBreak:
                            ValMergeHeight = 0.0

                            for i in range(0, 8):
                                ValMergeHeight += PosRetHeight[i].y

                            ValMergeHeight /= 8.0
                            PosResult = CurVert
                            PosResult.y = ValMergeHeight

                            # set values for each sector
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[1], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[2], PosResult)
                    elif (NumTileX > 0 and NumTileX < NumTilePerSec) and NumTileZ == NumTilePerSec:
                        # 2
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x, 0.0, CurVert.z - TileSize)
                        if m_pFieldMgr.GetHeightFromFile(PosCurSecDatum, PosCurSecDatum):
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            CNtlMath.MathRwV3dAssign(PosRetHeight[0], CurVert.x, 0.0, CurVert.z + TileSize)
                            if m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[0], PosRetHeight[0]):
                                ValMergeHeight = (PosCurSecDatum.y + PosRetHeight[0].y) / 2.0
                                PosResult = CurVert
                                PosResult.y = ValMergeHeight

                                m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                                m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                    elif NumTileX == NumTilePerSec and NumTileZ == NumTilePerSec:
                        # 3
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x - TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], CurVert.x - TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], CurVert.x, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[3], CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[4], CurVert.x + TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[5], CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[6], CurVert.x, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[7], CurVert.x - TileSize, 0.0, CurVert.z - TileSize)

                        CopyMemory(PosRetHeight, PosNbrSecDatum, len(RwV3d) * 8)

                        FlgBreak = False
                        for i in range(0, 8):
                            if not m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[i], PosRetHeight[i]):
                                FlgBreak = True
                                break

                        if not FlgBreak:
                            ValMergeHeight = 0.0

                            for i in range(0, 8):
                                ValMergeHeight += PosRetHeight[i].y

                            ValMergeHeight /= 8.0
                            PosResult = CurVert
                            PosResult.y = ValMergeHeight

                            # set values for each sector
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z + LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[1], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[2], PosResult)
                    elif NumTileX == NumTilePerSec and (NumTileZ > 0 and NumTileZ < NumTilePerSec):
                        # 4
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x - TileSize, 0.0, CurVert.z)
                        if m_pFieldMgr.GetHeightFromFile(PosCurSecDatum, PosCurSecDatum):
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            CNtlMath.MathRwV3dAssign(PosRetHeight[0], CurVert.x + TileSize, 0.0, CurVert.z)
                            if m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[0], PosRetHeight[0]):
                                ValMergeHeight = (PosCurSecDatum.y + PosRetHeight[0].y) / 2.0
                                PosResult = CurVert
                                PosResult.y = ValMergeHeight

                                m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                                m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                    elif NumTileX == NumTilePerSec and not NumTileZ:
                        # 5
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], CurVert.x - TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], CurVert.x, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[3], CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[4], CurVert.x + TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[5], CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[6], CurVert.x, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[7], CurVert.x - TileSize, 0.0, CurVert.z - TileSize)

                        CopyMemory(PosRetHeight, PosNbrSecDatum, len(RwV3d) * 8)

                        FlgBreak = False
                        for i in range(0, 8):
                            if not m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[i], PosRetHeight[i]):
                                FlgBreak = True
                                break

                        if not FlgBreak:
                            ValMergeHeight = 0.0

                            for i in range(0, 8):
                                ValMergeHeight += PosRetHeight[i].y

                            ValMergeHeight /= 8.0
                            PosResult = CurVert
                            PosResult.y = ValMergeHeight

                            # set values for each sector
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], pSectors[IdxSector].DatumPoint.x + LenSector, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[1], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[2], PosResult)
                    elif (NumTileX > 0 and NumTileX < NumTilePerSec) and not NumTileZ:
                        # 6
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x, 0.0, CurVert.z + TileSize)
                        if m_pFieldMgr.GetHeightFromFile(PosCurSecDatum, PosCurSecDatum):
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            CNtlMath.MathRwV3dAssign(PosRetHeight[0], CurVert.x, 0.0, CurVert.z - TileSize)
                            if m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[0], PosRetHeight[0]):
                                ValMergeHeight = (PosCurSecDatum.y + PosRetHeight[0].y) / 2.0
                                PosResult = CurVert
                                PosResult.y = ValMergeHeight

                                m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                                m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                    elif not NumTileX and not NumTileZ:
                        # 7
                        CNtlMath.MathRwV3dAssign(PosCurSecDatum, CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], CurVert.x - TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], CurVert.x - TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], CurVert.x, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[3], CurVert.x + TileSize, 0.0, CurVert.z + TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[4], CurVert.x + TileSize, 0.0, CurVert.z)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[5], CurVert.x + TileSize, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[6], CurVert.x, 0.0, CurVert.z - TileSize)
                        CNtlMath.MathRwV3dAssign(PosNbrSecDatum[7], CurVert.x - TileSize, 0.0, CurVert.z - TileSize)

                        CopyMemory(PosRetHeight, PosNbrSecDatum, len(RwV3d) * 8)

                        FlgBreak = False
                        for i in range(0, 8):
                            if not m_pFieldMgr.GetHeightFromFile(PosNbrSecDatum[i], PosRetHeight[i]):
                                FlgBreak = True
                                break

                        if not FlgBreak:
                            ValMergeHeight = 0.0

                            for i in range(0, 8):
                                ValMergeHeight += PosRetHeight[i].y

                            ValMergeHeight /= 8.0
                            PosResult = CurVert
                            PosResult.y = ValMergeHeight

                            # set values for each sector
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[0], pSectors[IdxSector].DatumPoint.x, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[1], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z - LenSector)
                            CNtlMath.MathRwV3dAssign(PosNbrSecDatum[2], pSectors[IdxSector].DatumPoint.x - LenSector, 0.0, pSectors[IdxSector].DatumPoint.z)
                            m_pFieldMgr.SetHeight(PosCurSecDatum, PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[0], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[1], PosResult)
                            m_pFieldMgr.SetHeight(PosNbrSecDatum[2], PosResult)

    NTL_ARRAY_DELETE(pPosVertList)

    return True

def OnExportMapObj(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - Export
    # Export 처리를 위한 부분이다.

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        # name the file for exporting
        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".mobj")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat())

        for j in range(0, sTmpPrjParam.WorldFieldSectorNum * sTmpPrjParam.WorldFieldSectorNum):
            pFileMemTmp = Skip_Material(pFileMemTmp)
            pFileMemTmp = Skip_Heightfield(pFileMemTmp)
            pFileMemTmp = Skip_Diffuse(pFileMemTmp)
            pFileMemTmp = Save_Doodads(pFileMemTmp, pFile)
            pFileMemTmp = Skip_Water(pFileMemTmp)
            pFileMemTmp = Skip_Shadow(pFileMemTmp)
            pFileMemTmp = Skip_Effects(pFileMemTmp)
            pFileMemTmp = Skip_SE(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = Skip_SectorCull(pFileMemTmp)
            pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
            pFileMemTmp = Skip_Shoreline(pFileMemTmp)
            pFileMemTmp = Skip_Decal(pFileMemTmp)
            pFileMemTmp = Skip_Plant(pFileMemTmp)
            pFileMemTmp = Skip_WorldLight(pFileMemTmp)
            pFileMemTmp = Skip_Occluder(pFileMemTmp)
            pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
            pFileMemTmp = Skip_LightObject(pFileMemTmp)
            pFileMemTmp = Skip_Dojo(pFileMemTmp)

        FileMem.Free()
        fclose(pFile)

        _chdir("../")

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportMapName(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - ExportMap

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]
    szWFPFName = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    # current field file name
    strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
    strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
    strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "MapNameChunk")
    pChunkFile: "FILE" = None
    if fopen_s(pChunkFile, szFFPathName, "wb"):
        DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
        return False

    # count
    Num = sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum
    fwrite(Num, 1, len(RwInt32), pChunkFile)

    # data
    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)
        sprintf_s(szWFPFName, 32, "wfpf%d", i)

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(szWFPFName, "rb")
        pFileMemTmp = FileMem.GetDat()

        CurMapName = [None] * 64  # was RwChar[64]
        CopyMemory(CurMapName, pFileMemTmp, 64)
        CurTblIdx = TBLIDX(atoi(CurMapName))
        fwrite(CurTblIdx, len(TBLIDX), 1, pChunkFile)

        FileMem.Free()

        _chdir("../")

    fclose(pChunkFile)

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportMapProp(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - ExportMap

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]
    szWFPFName = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    # current field file name
    strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
    strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
    strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "MapPropChunk")
    pChunkFile: "FILE" = None
    if fopen_s(pChunkFile, szFFPathName, "wb"):
        DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
        return False

    # count
    Num = sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum
    fwrite(Num, 1, len(RwInt32), pChunkFile)

    # data
    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)
        sprintf_s(szWFPFName, 32, "wfpf%d", i)

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(szWFPFName, "rb")
        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = Skip_Name(pFileMemTmp)
        pFileMemTmp = Save_BitProp(pFileMemTmp, pChunkFile)
        FileMem.Free()

        _chdir("../")

    fclose(pChunkFile)

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportHeightfield(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - Export
    # Export 처리를 위한 부분이다.

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        # name the file for exporting
        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".vert")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat())

        for j in range(0, sTmpPrjParam.WorldFieldSectorNum * sTmpPrjParam.WorldFieldSectorNum):
            pFileMemTmp = Skip_Material(pFileMemTmp)
            pFileMemTmp = Save_Heightfield(pFileMemTmp, pFile)
            pFileMemTmp = Skip_Diffuse(pFileMemTmp)
            pFileMemTmp = Skip_Doodads(pFileMemTmp)
            pFileMemTmp = Skip_Water(pFileMemTmp)
            pFileMemTmp = Skip_Shadow(pFileMemTmp)
            pFileMemTmp = Skip_Effects(pFileMemTmp)
            pFileMemTmp = Skip_SE(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = Skip_SectorCull(pFileMemTmp)
            pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
            pFileMemTmp = Skip_Shoreline(pFileMemTmp)
            pFileMemTmp = Skip_Decal(pFileMemTmp)
            pFileMemTmp = Skip_Plant(pFileMemTmp)
            pFileMemTmp = Skip_WorldLight(pFileMemTmp)
            pFileMemTmp = Skip_Occluder(pFileMemTmp)
            pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
            pFileMemTmp = Skip_LightObject(pFileMemTmp)
            pFileMemTmp = Skip_Dojo(pFileMemTmp)

        FileMem.Free()
        fclose(pFile)

        _chdir("../")

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportHeightfieldPE(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - ExportMap

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    #BYTE*			pFileMemTmp;
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # name the file for exporting
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".peh")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        uiTemp: "RwUInt32" = None
        vTemp: "RwV3d" = None

        #////////////////////////////////////////////////////////////////////////
        #
        #////////////////////////////////////////////////////////////////////////
        # idx
        uiTemp = i
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        # aabb
        vTemp.z = RwReal(((i / sTmpPrjParam.WorldFieldNum) * sTmpPrjParam.WorldFieldSize) - sTmpPrjParam.WorldSizeHalf)
        vTemp.y = 0.0
        vTemp.x = RwReal(((i % sTmpPrjParam.WorldFieldNum) * sTmpPrjParam.WorldFieldSize) - sTmpPrjParam.WorldSizeHalf)
        fwrite(vTemp, len(RwV3d), 1, pFile)

        vTemp.z = RwReal(vTemp.z + sTmpPrjParam.WorldFieldSize)
        vTemp.y = 0.0
        vTemp.x = RwReal(vTemp.x + sTmpPrjParam.WorldFieldSize)
        fwrite(vTemp, len(RwV3d), 1, pFile)

        #////////////////////////////////////////////////////////////////////////
        # filed data
        #////////////////////////////////////////////////////////////////////////
        # 		sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i);
        #
        # 		_chdir(sTmpPrjParam.WorldProjectFolderName);
        # 		_chdir("fields");
        # 		_chdir(sTmpPrjParam.WorldChar64Buf);
        #
        # 		sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfpf%d", i);
        #
        # 		FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb");
        #
        # 		pFileMemTmp = FileMem.GetDat();
        #
        # 		RwChar CurMapName[64];
        # 		CopyMemory(CurMapName, pFileMemTmp, 64);
        # 		TBLIDX CurTblIdx = static_cast<TBLIDX>(atoi(CurMapName));
        # 		fwrite(&CurTblIdx, sizeof(TBLIDX), 1, pFile);
        #
        # 		FileMem.Free();

        #////////////////////////////////////////////////////////////////////////
        # sector data
        #////////////////////////////////////////////////////////////////////////

        #////////////////////////////////////////////////////////////////////////
        # swap data
        #////////////////////////////////////////////////////////////////////////
        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("swap")
        _chdir("pe")

        pTempFile: "FILE" = None
        if fopen_s(pTempFile, "header.pe", "rb"):
            DBO_TRACE(False, "file open failed. (" << "header.pe" << ")")
            return False

        iTemp: "RwInt32" = None
        fread(iTemp, len(RwInt32), 1, pTempFile)
        fclose(pTempFile)

        # ChunkSize
        uiTemp = iTemp
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        uiTemp = (sTmpPrjParam.WorldSectorSize / iTemp) * (sTmpPrjParam.WorldSectorSize / iTemp)

        # total count of path tile in a sector
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        # error
        fError = RwRealMAXVAL
        fwrite(fError, len(RwReal), 1, pFile)

        vTemp.x = RwReal((i % sTmpPrjParam.WorldFieldNum) * sTmpPrjParam.WorldFieldSize)
        vTemp.z = RwReal((i / sTmpPrjParam.WorldFieldNum) * sTmpPrjParam.WorldFieldSize)

        vCount: "RwV3d" = None
        while True:  # was: for(vCount.z = vTemp.z; vCount.z < vTemp.z + sTmpPrjParam.WorldFieldSize; vCount.z += sTmpPrjParam.WorldSectorSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(vCount.x = vTemp.x; vCount.x < vTemp.x + sTmpPrjParam.WorldFieldSize; vCount.x += sTmpPrjParam.WorldSectorSize)  TODO(snake): figure out what this loop does
                iWidthNum = (vCount.x / sTmpPrjParam.WorldSectorSize)
                iDepthNum = (vCount.z / sTmpPrjParam.WorldSectorSize)

                RetIdx = iWidthNum + (iDepthNum * sTmpPrjParam.WorldSectorNum)

                sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "%d_sec.pe", RetIdx)

                pTempFile: "FILE" = None
                if fopen_s(pTempFile, sTmpPrjParam.WorldChar64Buf, "rb"):
                    DBO_TRACE(False, "file open failed. (" << sTmpPrjParam.WorldChar64Buf << ")")
                    return False

                pfHeight = NTL_NEW RwReal [uiTemp]

                fread(pfHeight, len(RwReal) * uiTemp, 1, pTempFile)

                fclose(pTempFile)

                fwrite(pfHeight, len(RwReal) * uiTemp, 1, pFile)

                NTL_DELETE(pfHeight)

        fclose(pFile)

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportMapPropPE(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - ExportMap

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # name the file for exporting
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".pep")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        uiTemp: "RwUInt32" = None
        #////////////////////////////////////////////////////////////////////////
        #
        #////////////////////////////////////////////////////////////////////////
        # idx
        uiTemp = i
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        #////////////////////////////////////////////////////////////////////////
        # filed data
        #////////////////////////////////////////////////////////////////////////
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfpf%d", i)

        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()

        CurMapName = [None] * 64  # was RwChar[64]
        CopyMemory(CurMapName, pFileMemTmp, 64)
        CurTblIdx = TBLIDX(atoi(CurMapName))
        fwrite(CurTblIdx, len(TBLIDX), 1, pFile)

        pBitProp = NTL_NEW DWORD [(sTmpPrjParam.WorldSectorTileNum * 2) * (sTmpPrjParam.WorldSectorTileNum * 2)]

        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = Skip_Name(pFileMemTmp)

        CopyMemory(pBitProp, pFileMemTmp, len(DWORD) * (sTmpPrjParam.WorldSectorTileNum * 2) * (sTmpPrjParam.WorldSectorTileNum * 2))

        FileMem.Free()

        #////////////////////////////////////////////////////////////////////////
        # sector data
        #////////////////////////////////////////////////////////////////////////

        #////////////////////////////////////////////////////////////////////////
        # swap data
        #////////////////////////////////////////////////////////////////////////
        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("swap")
        _chdir("pe")

        pTempFile: "FILE" = None
        if fopen_s(pTempFile, "header.pe", "rb"):
            DBO_TRACE(False, "file open failed. (" << "header.pe" << ")")
            return False

        iTemp: "RwInt32" = None
        fread(iTemp, len(RwInt32), 1, pTempFile)
        fclose(pTempFile)

        # ChunkSize
        uiTemp = iTemp
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        uiTemp = (sTmpPrjParam.WorldFieldSize / iTemp) * (sTmpPrjParam.WorldFieldSize / iTemp)

        # total count of path tile in a field
        fwrite(uiTemp, len(RwUInt32), 1, pFile)

        # 여기서 위에서 읽은 pBitProp을 fwrite 해준다. Chunk 크기에 따라 갯수를 늘려야 한다.

        for e in range(0, (sTmpPrjParam.WorldSectorTileNum * 2)):
            for w in range(0, sTmpPrjParam.WorldSectorTileSize / iTemp):
                for r in range(0, (sTmpPrjParam.WorldSectorTileNum * 2)):
                    for q in range(0, sTmpPrjParam.WorldSectorTileSize / iTemp):
                        fwrite(pBitProp[r + (e * (sTmpPrjParam.WorldSectorTileNum * 2))], len(DWORD), 1, pFile)

        NTL_DELETE(pBitProp)

        fclose(pFile)

    .SetCurrentDirectory(szOldPath)

    return True

def OnExportPathEngineOutDoor(self, _pPathNameOfProject, uiWorldID, _pPathName4Exporting, _pWorldName, _pAgency, _iGroupFieldNum, _iOverlapSize) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    # Swap Header Load
    iTileSize: "RwInt32" = None

    _chdir(sWorldParam.WorldProjectFolderName)
    _chdir("swap")
    _chdir("pe")
    if fopen_s(pFile, "header.pe", "rb"):
        DBO_TRACE(False, "file open failed. (" << "header.pe" << ")")
    else:
        fread(iTileSize, len(RwInt32), 1, pFile)
        fclose(pFile)

    iSectorTileCnt = (sWorldParam.WorldSectorSize / iTileSize) * (sWorldParam.WorldSectorSize / iTileSize)
    iFieldTileCnt = iSectorTileCnt * (sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum)

    CNtlNaviDataMng NtlNaviDataMgr; NtlNaviDataMgr.Create(_pPathName4Exporting)
    pNtlNaviWorldOutDoorInfo = NtlNaviDataMgr.Create_WorldOutDoor()

    pNtlNaviWorldOutDoorInfo.SetWorldID(uiWorldID)
    pNtlNaviWorldOutDoorInfo.SetWorldName(_pWorldName)
    pNtlNaviWorldOutDoorInfo.SetWorldMinPos((float)-sWorldParam.WorldSizeHalf, (float)-sWorldParam.WorldSizeHalf)
    pNtlNaviWorldOutDoorInfo.SetWorldMaxPos(sWorldParam.WorldSizeHalf, sWorldParam.WorldSizeHalf)
    pNtlNaviWorldOutDoorInfo.SetTileSize(iTileSize)
    pNtlNaviWorldOutDoorInfo.SetFieldSize(sWorldParam.WorldFieldSize)
    pNtlNaviWorldOutDoorInfo.SetCrossFieldCntOfGroup(_iGroupFieldNum)
    pNtlNaviWorldOutDoorInfo.SetOverlapSize(_iOverlapSize)


    vecString: "list" = None
    StringTokenize(vecString, str(_pAgency), str(","))
    for i in range(0, vecString.size()):
        pNtlNaviWorldOutDoorInfo.AttachAgency(.atof(vecString.at(i).c_str()))

    while True:  # was: for(int iZ = 0; iZ < sWorldParam.WorldFieldNum; iZ += _iGroupFieldNum)  TODO(snake): figure out what this loop does
        while True:  # was: for(int iX = 0; iX < sWorldParam.WorldFieldNum; iX += _iGroupFieldNum)  TODO(snake): figure out what this loop does
            pNtlNaviGroupOutDoorInfo = NtlNaviDataMgr.Create_GroupOutDoor()
            iGroupIdx = ((iZ / _iGroupFieldNum) * (sWorldParam.WorldFieldNum / _iGroupFieldNum)) + (iX / _iGroupFieldNum)

            pNtlNaviGroupOutDoorInfo.SetGroupID(iGroupIdx)
            pNtlNaviGroupOutDoorInfo.SetInvalidHeightVal(RwRealMAXVAL)
            pNtlNaviGroupOutDoorInfo.SetFieldCntOfGroup(_iGroupFieldNum * _iGroupFieldNum)
            pNtlNaviGroupOutDoorInfo.SetTileCntOfSector(iSectorTileCnt)

            for iGZ in range(iZ, iZ + _iGroupFieldNum):
                for iGX in range(iX, iX + _iGroupFieldNum):
                    pNtlNaviPropOutDoorInfo = NtlNaviDataMgr.Create_PropOutDoor()
                    iFieldIdx = iGZ * sWorldParam.WorldFieldNum + iGX

                    pNtlNaviPropOutDoorInfo.SetFieldID(iFieldIdx)
                    pNtlNaviPropOutDoorInfo.SetTileCntOfField(iFieldTileCnt)

                    # FIELD FILE OPEN
                    sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
                    _chdir(sWorldParam.WorldProjectFolderName)
                    _chdir("fields")
                    _chdir(sWorldParam.WorldChar64Buf)
                    sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfpf%d", iFieldIdx)

                    FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

                    pFileMemTmp = FileMem.GetDat()

                    # NAME
                    CurMapName = [None] * 64  # was RwChar[64]
                    CopyMemory(CurMapName, pFileMemTmp, 64)
                    pNtlNaviPropOutDoorInfo.SetFieldProp(atoi(CurMapName))
                    pFileMemTmp = Skip_Name(pFileMemTmp)

                    # TILE PROP
                    pBitProp = NTL_NEW DWORD [(sWorldParam.WorldSectorTileNum * sWorldParam.WorldSectorTileNum) * (sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum)]
                    CopyMemory(pBitProp, pFileMemTmp, len(DWORD) * (sWorldParam.WorldSectorTileNum * sWorldParam.WorldSectorTileNum) * (sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum))

                    pTileProp = NTL_NEW DWORD [iFieldTileCnt]
                    iTileCnt = 0
                    for e in range(0, (sWorldParam.WorldSectorTileNum * sWorldParam.WorldFieldSectorNum)):
                        for w in range(0, sWorldParam.WorldSectorTileSize / iTileSize):
                            for r in range(0, (sWorldParam.WorldSectorTileNum * sWorldParam.WorldFieldSectorNum)):
                                for q in range(0, sWorldParam.WorldSectorTileSize / iTileSize):
                                    pTileProp[iTileCnt += 1] = pBitProp[r + (e * (sWorldParam.WorldSectorTileNum * sWorldParam.WorldFieldSectorNum))]
                    NTL_ARRAY_DELETE(pBitProp)
                    pNtlNaviPropOutDoorInfo.SetTileProp(pTileProp)

                    # FIELD FILE FREE
                    FileMem.Free()

                    # SECTOR FILE OPEN
                    sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
                    _chdir(sWorldParam.WorldProjectFolderName)
                    _chdir("fields")
                    _chdir(sWorldParam.WorldChar64Buf)
                    sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

                    FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

                    pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat())

                    for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
                        pFileMemTmp = Skip_Material(pFileMemTmp)
                        pFileMemTmp = Skip_Heightfield(pFileMemTmp)
                        pFileMemTmp = Skip_Diffuse(pFileMemTmp)

                        # Doodads
                        iNumDoodads: "RwInt32" = None
                        CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
                        pFileMemTmp += len(RwInt32)

                        for iDoodadCnt in range(0, iNumDoodads):
                            acDoodadName = [None] * 128  # was RwChar[128]  # Obj. Name
                            avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                            CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                            pFileMemTmp += len(RwChar) * 128
                            CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                            pFileMemTmp += len(RwV3d) * 3

                            uiObjectType: "RwUInt32" = None
                            CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                            pFileMemTmp += len(RwUInt32)

                            if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                                # Object Propperty Range
                                iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
                                (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
                                len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
                                (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

                                pFileMemTmp += iPropertyRange

                            pFileMemTmp += (len(RwUInt32))  # trigger obj serial id
                            # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
                            pFileMemTmp += (len(RwUInt32))  # object serial id
                            # #endif
                            pFileMemTmp += (len(DWORD))  # Obj. name index
                            pFileMemTmp += (len(RwReal))  # visibility distance
                            pFileMemTmp += (len(RwBool))  # enable trigger
                            pFileMemTmp += (len(RwBool))  # enable selection
                            pFileMemTmp += (len(RwBool))  # enable alterable
                            pFileMemTmp += (len(RwBool))  # enable portal
                            pFileMemTmp += (len(RwBool))  # enable path engine collision
                            pFileMemTmp += (len(RwBool))  # enable shadowprop

                            # PS Map Size
                            PSAtomicCnt = 0
                            CopyMemory(PSAtomicCnt, pFileMemTmp, len(RwInt32))
                            pFileMemTmp += len(RwInt32)

                            for j in range(0, PSAtomicCnt):
                                # Map name
                                pFileMemTmp += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                                # Frustum view window extent
                                pFileMemTmp += (len(RwReal))

                                # Light matrices
                                pFileMemTmp += (len(RwMatrix))

                                # Map size
                                Size = 0
                                CopyMemory(Size, pFileMemTmp, len(RwInt32))
                                pFileMemTmp += (len(RwInt32))

                                # Map
                                pFileMemTmp += (len(DWORD) * Size * Size)

                            # milepost
                            EnableFlg: "RwBool" = None
                            CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                            pFileMemTmp += len(RwBool)

                            if EnableFlg:
                                pFileMemTmp += len(RwUInt32)

                            # attach light object skip
                            iLightObjectNum: "RwInt32" = None
                            CopyMemory(iLightObjectNum, pFileMemTmp, len(RwInt32))
                            pFileMemTmp += len(RwInt32)

                            for j in range(0, iLightObjectNum):
                                pFileMemTmp += len(RwChar) * MAX_ATTR_BONE_NAME

                                pFileMemTmp += len(RpLightType)
                                pFileMemTmp += len(RwBool)

                                pFileMemTmp += len(RwV3d)

                                pFileMemTmp += len(RwV3d)
                                pFileMemTmp += len(RwRGBAReal)
                                pFileMemTmp += len(RwReal)
                                pFileMemTmp += len(RwReal)

                                pFileMemTmp += len(RwBool)
                                pFileMemTmp += len(RwBool)

                            # DATA ATTACH
                            findData: "WIN32_FIND_DATA" = None
                            hfindFile: "HANDLE" = None

                            # NaviMesh Find
                            acNaviFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
                            sprintf_s(acNaviFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Nav_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, acDoodadName)

                            hfindFile = .FindFirstFile(acNaviFind, findData)
                            if hfindFile != INVALID_HANDLE_VALUE:
                                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                    if findData.cFileName[0] != '.':
                                        if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                                            continue
                                        else:
                                            pNtlNaviGroupOutDoorInfo.AttachNaviMesh(acDoodadName, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, avDoodadTransform[0].x, avDoodadTransform[0].y, avDoodadTransform[0].z, avDoodadTransform[1].y)
                                if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

                                .FindClose(hfindFile)

                            # ObstMesh Find
                            acObstFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
                            sprintf_s(acObstFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Obs_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, acDoodadName)

                            hfindFile = .FindFirstFile(acObstFind, findData)
                            if hfindFile != INVALID_HANDLE_VALUE:
                                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                    if findData.cFileName[0] != '.':
                                        if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                                            continue
                                        else:
                                            pNtlNaviGroupOutDoorInfo.AttachObsMesh(acDoodadName, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, avDoodadTransform[0].x, avDoodadTransform[0].y, avDoodadTransform[0].z, avDoodadTransform[1].y)
                                if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

                                .FindClose(hfindFile)

                        pFileMemTmp = Skip_Water(pFileMemTmp)
                        pFileMemTmp = Skip_Shadow(pFileMemTmp)
                        pFileMemTmp = Skip_Effects(pFileMemTmp)
                        pFileMemTmp = Skip_SE(pFileMemTmp)
                        # CZ-SS
                        #pFileMemTmp = Skip_SS(pFileMemTmp);
                        pFileMemTmp = Skip_SectorCull(pFileMemTmp)
                        pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
                        pFileMemTmp = Skip_Shoreline(pFileMemTmp)
                        pFileMemTmp = Skip_Decal(pFileMemTmp)
                        pFileMemTmp = Skip_Plant(pFileMemTmp)
                        pFileMemTmp = Skip_WorldLight(pFileMemTmp)
                        pFileMemTmp = Skip_Occluder(pFileMemTmp)
                        pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
                        pFileMemTmp = Skip_LightObject(pFileMemTmp)
                        pFileMemTmp = Skip_Dojo(pFileMemTmp)

                    FileMem.Free()

                    # SWAP FILE OPEN
                    _chdir(sWorldParam.WorldProjectFolderName)
                    _chdir("swap")
                    _chdir("pe")

                    pFileMemTmp = FileMem.GetDat()

                    vTemp: "RwV3d" = None
                    vTemp.x = RwReal((iFieldIdx % sWorldParam.WorldFieldNum) * sWorldParam.WorldFieldSize)
                    vTemp.z = RwReal((iFieldIdx / sWorldParam.WorldFieldNum) * sWorldParam.WorldFieldSize)

                    vCount: "RwV3d" = None
                    iCount = 0
                    while True:  # was: for(vCount.z = vTemp.z; vCount.z < vTemp.z + sWorldParam.WorldFieldSize; vCount.z += sWorldParam.WorldSectorSize)  TODO(snake): figure out what this loop does
                        while True:  # was: for(vCount.x = vTemp.x; vCount.x < vTemp.x + sWorldParam.WorldFieldSize; vCount.x += sWorldParam.WorldSectorSize)  TODO(snake): figure out what this loop does
                            iWidthNum = (vCount.x / sWorldParam.WorldSectorSize)
                            iDepthNum = (vCount.z / sWorldParam.WorldSectorSize)

                            RetIdx = iWidthNum + (iDepthNum * sWorldParam.WorldSectorNum)

                            sprintf_s(sWorldParam.WorldChar64Buf, 64, "%d_sec.pe", RetIdx)

                            pTempFile: "FILE" = None
                            if fopen_s(pTempFile, sWorldParam.WorldChar64Buf, "rb"):
                                DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
                            else:
                                pfHeight = NTL_NEW RwReal [iSectorTileCnt]
                                fread(pfHeight, len(RwReal) * iSectorTileCnt, 1, pTempFile)
                                fclose(pTempFile)

                                pNtlNaviGroupOutDoorInfo.AttachSectorHeightList(iFieldIdx, iCount += 1, pfHeight)
            NtlNaviDataMgr.Flush()

    NtlNaviDataMgr.Delete()
    .SetCurrentDirectory(acOldPath)

    return True

def OnExportPathEngineInDoor(self, _pPathNameOfProject, uiWorldID, _pPathName4Exporting, _pWorldName, _pAgency) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    CNtlNaviDataMng NtlNaviDataMgr; NtlNaviDataMgr.Create(_pPathName4Exporting)
    pNtlNaviWorldInDoorInfo = NtlNaviDataMgr.Create_WorldInDoor()

    pNtlNaviWorldInDoorInfo.SetWorldID(uiWorldID)
    pNtlNaviWorldInDoorInfo.SetWorldName(_pWorldName)
    pNtlNaviWorldInDoorInfo.SetWorldMinPos((float)-sWorldParam.WorldSizeHalf, (float)-sWorldParam.WorldSizeHalf)
    pNtlNaviWorldInDoorInfo.SetWorldMaxPos(sWorldParam.WorldSizeHalf, sWorldParam.WorldSizeHalf)

    pNtlNaviWorldInDoorInfo.SetBlockSize(sWorldParam.WorldBlockSize)

    vecString: "list" = None
    StringTokenize(vecString, str(_pAgency), str(","))
    for i in range(0, vecString.size()):
        pNtlNaviWorldInDoorInfo.AttachAgency(.atof(vecString.at(i).c_str()))

    pNtlNaviGroupInDoorInfo = NtlNaviDataMgr.Create_GroupInDoor()
    pNtlNaviGroupInDoorInfo.SetModelName(sWorldParam.WorldBSP)

    @dataclass  # was a struct
    class SGamePropertyData:
        self.uiShape: "RwUInt32" = None
        self.vPos: "RwV3d" = None
        self.vSize: "RwV3d" = None
        self.uiProperty: "RwUInt32" = None
    vecGamePropertyData: "list" = None
    for iFieldIdx in range(0, sWorldParam.WorldFieldNum * sWorldParam.WorldFieldNum):
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
        _chdir(sWorldParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sWorldParam.WorldChar64Buf)
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

        FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
            # Doodads
            iNumDoodads: "RwInt32" = None
            CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)

            for iDoodadCnt in range(0, iNumDoodads):
                acDoodadName = [None] * 128  # was RwChar[128]  # Obj. Name
                avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                pFileMemTmp += len(RwChar) * 128
                CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                pFileMemTmp += len(RwV3d) * 3

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    # Object Propperty Range
                    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
                    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
                    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
                    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

                    pFileMemTmp += iPropertyRange

                pFileMemTmp += (len(RwUInt32))  # trigger obj serial id
                pFileMemTmp += (len(RwUInt32))  # object serial id
                pFileMemTmp += (len(DWORD))  # Obj. name index
                pFileMemTmp += (len(RwReal))  # visibility distance
                pFileMemTmp += (len(RwBool))  # enable trigger
                pFileMemTmp += (len(RwBool))  # enable selection
                pFileMemTmp += (len(RwBool))  # enable alterable
                pFileMemTmp += (len(RwBool))  # enable portal
                pFileMemTmp += (len(RwBool))  # enable path engine collision
                pFileMemTmp += (len(RwBool))  # enable shadowprop

                # PS Map Size
                PSAtomicCnt = 0
                CopyMemory(PSAtomicCnt, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for j in range(0, PSAtomicCnt):
                    # Map name
                    pFileMemTmp += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                    # Frustum view window extent
                    pFileMemTmp += (len(RwReal))

                    # Light matrices
                    pFileMemTmp += (len(RwMatrix))

                    # Map size
                    Size = 0
                    CopyMemory(Size, pFileMemTmp, len(RwInt32))
                    pFileMemTmp += (len(RwInt32))

                    # Map
                    pFileMemTmp += (len(DWORD) * Size * Size)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                iLightObjectNum: "RwInt32" = None
                CopyMemory(iLightObjectNum, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for j in range(0, iLightObjectNum):
                    pFileMemTmp += len(RwChar) * MAX_ATTR_BONE_NAME

                    pFileMemTmp += len(RpLightType)
                    pFileMemTmp += len(RwBool)

                    pFileMemTmp += len(RwV3d)

                    pFileMemTmp += len(RwV3d)
                    pFileMemTmp += len(RwRGBAReal)
                    pFileMemTmp += len(RwReal)
                    pFileMemTmp += len(RwReal)

                    pFileMemTmp += len(RwBool)
                    pFileMemTmp += len(RwBool)

                uiLtMapObjectFlags: "RwUInt32" = None
                uiLtMapMaterialFlags: "RwUInt32" = None

                CopyMemory(uiLtMapObjectFlags, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                CopyMemory(uiLtMapMaterialFlags, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                iAtomicCnt: "RwInt32" = None
                CopyMemory(iAtomicCnt, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for i in range(0, iAtomicCnt):
                    bLitmapExisted: "RwBool" = None
                    CopyMemory(bLitmapExisted, pFileMemTmp, len(RwBool))
                    pFileMemTmp += len(RwBool)

                    if bLitmapExisted:
                        pFileMemTmp += len(RwChar) * 64
                        pFileMemTmp += len(RwChar) * 64

                        iUVCnt: "RwInt32" = None
                        CopyMemory(iUVCnt, pFileMemTmp, len(RwInt32))
                        pFileMemTmp += len(RwInt32)
                        pFileMemTmp += len(RwTexCoords) * iUVCnt

                # DATA ATTACH
                findData: "WIN32_FIND_DATA" = None
                hfindFile: "HANDLE" = None

                # NaviMesh Find
                acNaviFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
                sprintf_s(acNaviFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Nav_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, acDoodadName)

                hfindFile = .FindFirstFile(acNaviFind, findData)
                if hfindFile != INVALID_HANDLE_VALUE:
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        if findData.cFileName[0] != '.':
                            if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                                continue
                            else:
                                pNtlNaviGroupInDoorInfo.AttachNaviMesh(acDoodadName, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, avDoodadTransform[0].x, avDoodadTransform[0].y, avDoodadTransform[0].z, avDoodadTransform[1].y)
                    if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

                    .FindClose(hfindFile)

                # ObstMesh Find
                acObstFind = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
                sprintf_s(acObstFind, NTL_MAX_DIR_PATH, "%s\\Tool\\ToolShareData\\NaviModel\\%s_PE_Obs_*.dff", dGET_WORLD_PARAM().CurWorkingFolderName, acDoodadName)

                hfindFile = .FindFirstFile(acObstFind, findData)
                if hfindFile != INVALID_HANDLE_VALUE:
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        if findData.cFileName[0] != '.':
                            if findData.dwFileAttributes & FILE_ATTRIBUTE_DIRECTORY:
                                continue
                            else:
                                pNtlNaviGroupInDoorInfo.AttachObsMesh(acDoodadName, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, avDoodadTransform[0].x, avDoodadTransform[0].y, avDoodadTransform[0].z, avDoodadTransform[1].y)
                    if not (.FindNextFile(hfindFile, findData)): break  # end of do-while

                    .FindClose(hfindFile)

            pFileMemTmp = Skip_Water(pFileMemTmp)
            pFileMemTmp = Skip_Shadow(pFileMemTmp)
            pFileMemTmp = Skip_Effects(pFileMemTmp)
            pFileMemTmp = Skip_SE(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = Skip_SectorCull(pFileMemTmp)
            pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
            pFileMemTmp = Skip_Shoreline(pFileMemTmp)
            pFileMemTmp = Skip_Decal(pFileMemTmp)
            pFileMemTmp = Skip_Plant(pFileMemTmp)
            pFileMemTmp = Skip_WorldLight(pFileMemTmp)
            pFileMemTmp = Skip_Occluder(pFileMemTmp)
            pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
            pFileMemTmp = Skip_LightObject(pFileMemTmp)
            pFileMemTmp = Skip_DecalVolume(pFileMemTmp)

            iGamePropertyNum: "RwInt32" = None
            CopyMemory(iGamePropertyNum, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)
            for i in range(0, iGamePropertyNum):
                sGamePropertyData: "SGamePropertyData" = None

                CopyMemory(sGamePropertyData.uiShape, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                CopyMemory(sGamePropertyData.vPos, pFileMemTmp, len(RwV3d))
                pFileMemTmp += len(RwV3d)

                CopyMemory(sGamePropertyData.vSize, pFileMemTmp, len(RwV3d))
                pFileMemTmp += len(RwV3d)

                CopyMemory(sGamePropertyData.uiProperty, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                vecGamePropertyData.push_back(sGamePropertyData)

            pFileMemTmp = Skip_Dojo(pFileMemTmp)

        FileMem.Free()

    _chdir(sWorldParam.WorldProjectFolderName)
    FileMem.Load("wfp", "rb")

    for iBlockIdx in range(0, sWorldParam.WorldBlockNum * sWorldParam.WorldBlockNum):
        pNtlNaviPropInDoorInfo = NtlNaviDataMgr.Create_PropInDoor()

        pFileMemTmp = FileMem.GetDat()

        acMapName = [None] * 64  # was char[64]
        CopyMemory(acMapName, pFileMemTmp, 64)
        tlbIdx = TBLIDX(atoi(acMapName))
        pFileMemTmp = Skip_Name(pFileMemTmp)

        #pFileMemTmp = Skip_BitProp(pFileMemTmp);
        pFileMemTmp = Skip_Fog(pFileMemTmp)
        pFileMemTmp = Skip_Sky(pFileMemTmp)
        pFileMemTmp = Skip_RealLight(pFileMemTmp)
        pFileMemTmp = Skip_BGM(pFileMemTmp)
        pFileMemTmp = Skip_Bloom(pFileMemTmp)
        pFileMemTmp = Skip_Planet(pFileMemTmp)
        pFileMemTmp = Skip_Specular(pFileMemTmp)
        #pFileMemTmp = Skip_WorldMaterial(pFileMemTmp);
        pFileMemTmp = Skip_FieldColor(pFileMemTmp)
        pFileMemTmp = Skip_Weather(pFileMemTmp)
        pFileMemTmp = Skip_FieldHeatHaze(pFileMemTmp)

        uiGameProperty: "RwUInt32" = None
        CopyMemory(uiGameProperty, pFileMemTmp, len(RwUInt32))
        pFileMemTmp = Skip_BlockGameProperty(pFileMemTmp)

        pNtlNaviPropInDoorInfo.SetBlockID(iBlockIdx)
        pNtlNaviPropInDoorInfo.SetBlockProp(tlbIdx)
        pNtlNaviPropInDoorInfo.SetGameProp(uiGameProperty)

        vBlockPos: "RwV3d" = None
        vBlockPos.x = RwReal((iBlockIdx % sWorldParam.WorldBlockNum) * sWorldParam.WorldBlockSize - sWorldParam.WorldSizeHalf)
        vBlockPos.y = 0.0
        vBlockPos.z = RwReal((iBlockIdx / sWorldParam.WorldBlockNum) * sWorldParam.WorldBlockSize - sWorldParam.WorldSizeHalf)

        bboxBlock: "RwBBox" = None
        bboxBlock.inf = vBlockPos
        bboxBlock.sup.x = RwReal(vBlockPos.x + sWorldParam.WorldBlockSize)
        bboxBlock.sup.y = 0.0
        bboxBlock.sup.z = RwReal(vBlockPos.z + sWorldParam.WorldBlockSize)

        it = vecGamePropertyData.begin()
        while it != vecGamePropertyData.end():
            sGamePropertyData = *it

            if sGamePropertyData.vPos.x > bboxBlock.inf.x and sGamePropertyData.vPos.z > bboxBlock.inf.z and sGamePropertyData.vPos.x < bboxBlock.sup.x and sGamePropertyData.vPos.z < bboxBlock.sup.z:
                match sGamePropertyData.uiProperty:
                    case ENTL_PL_GAME_PROPERTY_SHAPE_CIRCLE:
                        pNtlNaviPropInDoorInfo.AttachEntityInfo_Sphere(sGamePropertyData.vPos.x, sGamePropertyData.vPos.y, sGamePropertyData.vPos.z, sGamePropertyData.vSize.x)
                    break
                    case ENTL_PL_GAME_PROPERTY_SHAPE_PLANE:
                        pNtlNaviPropInDoorInfo.AttachEntityInfo_Plane(sGamePropertyData.vPos.x, sGamePropertyData.vPos.y, sGamePropertyData.vPos.z, sGamePropertyData.vSize.x * 2.0, sGamePropertyData.vSize.z * 2.0)  # Half Size이기 때문에
                    break

                it = vecGamePropertyData.erase(it)
                continue
            it += 1

    FileMem.Free()

    NtlNaviDataMgr.Flush()
    NtlNaviDataMgr.Delete()
    .SetCurrentDirectory(acOldPath)

    return True

def OnExportTriggerInfoIndoor(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    if .fopen_s(pFile, _pPathName4Exporting, "wt") != 0:
        DBO_TRACE(False, "file open failed. (" << _pPathName4Exporting << ")")

    for iFieldIdx in range(0, sWorldParam.WorldFieldNum * sWorldParam.WorldFieldNum):
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
        _chdir(sWorldParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sWorldParam.WorldChar64Buf)
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

        FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

        .SetCurrentDirectory(acOldPath)

        pFileMemTmp = FileMem.GetDat()
        for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
            # Doodads
            iNumDoodads: "RwInt32" = None
            CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)

            for iDoodadCnt in range(0, iNumDoodads):
                acDoodadName = [None] * 128  # was RwChar[128]
                avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                pFileMemTmp += len(RwChar) * 128
                CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                pFileMemTmp += len(RwV3d) * 3

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    # Object Propperty Range
                    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
                    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
                    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
                    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

                    pFileMemTmp += iPropertyRange

                sPLEntityCreateParam: "SPLEntityCreateParam" = None
                sPLEntityCreateParam.pPos = avDoodadTransform[2]

                pNtlPLObject = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_OBJECT, acDoodadName, sPLEntityCreateParam))
                DBO_ASSERT(pNtlPLObject, "Entity create failed.")

                bboxAABB = pNtlPLObject.GetTriggerAABBInfo(avDoodadTransform[2], avDoodadTransform[1], avDoodadTransform[0])

                GetSceneManager().DeleteEntity(CNtlPLEntity(pNtlPLObject))

                uiTriggerID: "RwUInt32" = None
                CopyMemory(uiTriggerID, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += (len(RwUInt32))  # trigger obj serial id

                pFileMemTmp += (len(RwUInt32))  # Object  serial id

                dwObjectNameIdx: "DWORD" = None
                CopyMemory(dwObjectNameIdx, pFileMemTmp, len(DWORD))
                pFileMemTmp += (len(DWORD))  # Obj. name index

                pFileMemTmp += (len(RwReal))  # visibility distance

                bEnableTrigger: "RwBool" = None
                CopyMemory(bEnableTrigger, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable trigger

                bEnableSelection: "RwBool" = None
                CopyMemory(bEnableSelection, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable selection

                bEnableAlterable: "RwBool" = None
                CopyMemory(bEnableAlterable, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable alterable

                bEnablePortal: "RwBool" = None
                CopyMemory(bEnablePortal, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable portal

                pFileMemTmp += (len(RwBool))  # enable path engine collision
                pFileMemTmp += (len(RwBool))  # enable shadowprop

                if uiTriggerID != 0xffffffff and bEnableTrigger:
                    vTempScale = [ 1.0, 1.0, 1.0 ]
                    vTempRot = avDoodadTransform[1]
                    vTempPos = [ 0.0, 0.0, 0.0 ]
                    vTempRotResult: "RwV3d" = None
                    matTemp: "RwMatrix" = None

                    CNtlMath.MathGetMatrix(matTemp, vTempScale, vTempRot, vTempPos)
                    RwV3dTransformVector(vTempRotResult, CNtlPLGlobal.m_vZAxisV3, matTemp)

                    vTempRotResult.y = 0.0
                    RwV3dNormalize(vTempRotResult, vTempRotResult)

                    fprintf_s(pFile, "%d\t%u\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%d\t%d\t%d\t%s\t\n", uiTriggerID, dwObjectNameIdx, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, vTempRotResult.x, vTempRotResult.y, vTempRotResult.z, bboxAABB.inf.x, bboxAABB.inf.y, bboxAABB.inf.z, bboxAABB.sup.x, bboxAABB.sup.y, bboxAABB.sup.z, CLAMP(bEnableAlterable, 0, 1), CLAMP(bEnableSelection, 0, 1), CLAMP(bEnablePortal, 0, 1), acDoodadName)

                # PS Map Size
                PSAtomicCnt = 0
                CopyMemory(PSAtomicCnt, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for j in range(0, PSAtomicCnt):
                    # Map name
                    pFileMemTmp += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                    # Frustum view window extent
                    pFileMemTmp += (len(RwReal))

                    # Light matrices
                    pFileMemTmp += (len(RwMatrix))

                    # Map size
                    Size = 0
                    CopyMemory(Size, pFileMemTmp, len(RwInt32))
                    pFileMemTmp += (len(RwInt32))

                    # Map
                    pFileMemTmp += (len(DWORD) * Size * Size)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                iLightObjectNum: "RwInt32" = None
                CopyMemory(iLightObjectNum, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for j in range(0, iLightObjectNum):
                    pFileMemTmp += len(RwChar) * MAX_ATTR_BONE_NAME

                    pFileMemTmp += len(RpLightType)
                    pFileMemTmp += len(RwBool)

                    pFileMemTmp += len(RwV3d)

                    pFileMemTmp += len(RwV3d)
                    pFileMemTmp += len(RwRGBAReal)
                    pFileMemTmp += len(RwReal)
                    pFileMemTmp += len(RwReal)

                    pFileMemTmp += len(RwBool)
                    pFileMemTmp += len(RwBool)

                uiLtMapObjectFlags: "RwUInt32" = None
                uiLtMapMaterialFlags: "RwUInt32" = None

                CopyMemory(uiLtMapObjectFlags, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                CopyMemory(uiLtMapMaterialFlags, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                iAtomicCnt: "RwInt32" = None
                CopyMemory(iAtomicCnt, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for i in range(0, iAtomicCnt):
                    bLitmapExisted: "RwBool" = None
                    CopyMemory(bLitmapExisted, pFileMemTmp, len(RwBool))
                    pFileMemTmp += len(RwBool)

                    if bLitmapExisted:
                        pFileMemTmp += len(RwChar) * 64
                        pFileMemTmp += len(RwChar) * 64

                        iUVCnt: "RwInt32" = None
                        CopyMemory(iUVCnt, pFileMemTmp, len(RwInt32))
                        pFileMemTmp += len(RwInt32)
                        pFileMemTmp += len(RwTexCoords) * iUVCnt

            pFileMemTmp = Skip_Water(pFileMemTmp)
            pFileMemTmp = Skip_Shadow(pFileMemTmp)
            pFileMemTmp = Skip_Effects(pFileMemTmp)
            pFileMemTmp = Skip_SE(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = Skip_SectorCull(pFileMemTmp)
            pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
            pFileMemTmp = Skip_Shoreline(pFileMemTmp)
            pFileMemTmp = Skip_Decal(pFileMemTmp)
            pFileMemTmp = Skip_Plant(pFileMemTmp)
            pFileMemTmp = Skip_WorldLight(pFileMemTmp)
            pFileMemTmp = Skip_Occluder(pFileMemTmp)
            pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
            pFileMemTmp = Skip_LightObject(pFileMemTmp)
            pFileMemTmp = Skip_DecalVolume(pFileMemTmp)
            pFileMemTmp = Skip_GameProperty(pFileMemTmp)
            pFileMemTmp = Skip_Dojo(pFileMemTmp)

        FileMem.Free()

    if pFile:
        fclose(pFile)

    .SetCurrentDirectory(acOldPath)

    return True

def OnExportTriggerInfoOutdoor(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    if .fopen_s(pFile, _pPathName4Exporting, "wt") != 0:
        DBO_TRACE(False, "file open failed. (" << _pPathName4Exporting << ")")

    for iFieldIdx in range(0, sWorldParam.WorldFieldNum * sWorldParam.WorldFieldNum):
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
        _chdir(sWorldParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sWorldParam.WorldChar64Buf)
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

        FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

        .SetCurrentDirectory(acOldPath)

        pFileMemTmp = FileMem.GetDat()
        for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
            pFileMemTmp = Skip_Material(pFileMemTmp)
            pFileMemTmp = Skip_Heightfield(pFileMemTmp)
            pFileMemTmp = Skip_Diffuse(pFileMemTmp)

            # Doodads
            iNumDoodads: "RwInt32" = None
            CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)

            for iDoodadCnt in range(0, iNumDoodads):
                acDoodadName = [None] * 128  # was RwChar[128]
                avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                pFileMemTmp += len(RwChar) * 128
                CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                pFileMemTmp += len(RwV3d) * 3

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    # Object Propperty Range
                    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
                    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
                    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
                    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

                    pFileMemTmp += iPropertyRange

                sPLEntityCreateParam: "SPLEntityCreateParam" = None
                sPLEntityCreateParam.pPos = avDoodadTransform[2]

                pNtlPLObject = CNtlPLEntity(GetSceneManager().CreateEntity(PLENTITY_OBJECT, acDoodadName, sPLEntityCreateParam))
                DBO_ASSERT(pNtlPLObject, "Entity create failed.")

                bboxAABB = pNtlPLObject.GetTriggerAABBInfo(avDoodadTransform[2], avDoodadTransform[1], avDoodadTransform[0])

                GetSceneManager().DeleteEntity(CNtlPLEntity(pNtlPLObject))

                uiTriggerID: "RwUInt32" = None
                CopyMemory(uiTriggerID, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += (len(RwUInt32))  # trigger obj serial id

                # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
                pFileMemTmp += (len(RwUInt32))  # Object  serial id
                # #endif
                dwObjectNameIdx: "DWORD" = None
                CopyMemory(dwObjectNameIdx, pFileMemTmp, len(DWORD))
                pFileMemTmp += (len(DWORD))  # Obj. name index

                pFileMemTmp += (len(RwReal))  # visibility distance

                bEnableTrigger: "RwBool" = None
                CopyMemory(bEnableTrigger, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable trigger

                bEnableSelection: "RwBool" = None
                CopyMemory(bEnableSelection, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable selection

                bEnableAlterable: "RwBool" = None
                CopyMemory(bEnableAlterable, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable alterable

                bEnablePortal: "RwBool" = None
                CopyMemory(bEnablePortal, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable portal

                pFileMemTmp += (len(RwBool))  # enable path engine collision
                pFileMemTmp += (len(RwBool))  # enable shadowprop

                if uiTriggerID != 0xffffffff and bEnableTrigger:
                    vTempScale = [ 1.0, 1.0, 1.0 ]
                    vTempRot = avDoodadTransform[1]
                    vTempPos = [ 0.0, 0.0, 0.0 ]
                    vTempRotResult: "RwV3d" = None
                    matTemp: "RwMatrix" = None

                    CNtlMath.MathGetMatrix(matTemp, vTempScale, vTempRot, vTempPos)
                    RwV3dTransformVector(vTempRotResult, CNtlPLGlobal.m_vZAxisV3, matTemp)

                    vTempRotResult.y = 0.0
                    RwV3dNormalize(vTempRotResult, vTempRotResult)

                    fprintf_s(pFile, "%d\t%u\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%.2f\t%d\t%d\t%d\t%s\t\n", uiTriggerID, dwObjectNameIdx, avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, vTempRotResult.x, vTempRotResult.y, vTempRotResult.z, bboxAABB.inf.x, bboxAABB.inf.y, bboxAABB.inf.z, bboxAABB.sup.x, bboxAABB.sup.y, bboxAABB.sup.z, CLAMP(bEnableAlterable, 0, 1), CLAMP(bEnableSelection, 0, 1), CLAMP(bEnablePortal, 0, 1), acDoodadName)

                # PS Map Size
                PSAtomicCnt = 0
                CopyMemory(PSAtomicCnt, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for j in range(0, PSAtomicCnt):
                    # Map name
                    pFileMemTmp += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                    # Frustum view window extent
                    pFileMemTmp += (len(RwReal))

                    # Light matrices
                    pFileMemTmp += (len(RwMatrix))

                    # Map size
                    Size = 0
                    CopyMemory(Size, pFileMemTmp, len(RwInt32))
                    pFileMemTmp += (len(RwInt32))

                    # Map
                    pFileMemTmp += (len(DWORD) * Size * Size)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                iLightObjectNum: "RwInt32" = None
                CopyMemory(iLightObjectNum, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for j in range(0, iLightObjectNum):
                    pFileMemTmp += len(RwChar) * MAX_ATTR_BONE_NAME

                    pFileMemTmp += len(RpLightType)
                    pFileMemTmp += len(RwBool)

                    pFileMemTmp += len(RwV3d)

                    pFileMemTmp += len(RwV3d)
                    pFileMemTmp += len(RwRGBAReal)
                    pFileMemTmp += len(RwReal)
                    pFileMemTmp += len(RwReal)

                    pFileMemTmp += len(RwBool)
                    pFileMemTmp += len(RwBool)

            pFileMemTmp = Skip_Water(pFileMemTmp)
            pFileMemTmp = Skip_Shadow(pFileMemTmp)
            pFileMemTmp = Skip_Effects(pFileMemTmp)
            pFileMemTmp = Skip_SE(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = Skip_SectorCull(pFileMemTmp)
            pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
            pFileMemTmp = Skip_Shoreline(pFileMemTmp)
            pFileMemTmp = Skip_Decal(pFileMemTmp)
            pFileMemTmp = Skip_Plant(pFileMemTmp)
            pFileMemTmp = Skip_WorldLight(pFileMemTmp)
            pFileMemTmp = Skip_Occluder(pFileMemTmp)
            pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
            pFileMemTmp = Skip_LightObject(pFileMemTmp)
            pFileMemTmp = Skip_Dojo(pFileMemTmp)

        FileMem.Free()

    if pFile:
        fclose(pFile)

    .SetCurrentDirectory(acOldPath)

    return True

def OnExportHeightfieldY(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - Export
    # Export 처리를 위한 부분이다.

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    iWorldSectorVertNum = sTmpPrjParam.WorldSectorVertNum * sTmpPrjParam.WorldSectorVertNum
    pvHeightfield = NTL_NEW RwV3d[iWorldSectorVertNum]

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        # name the file for exporting
        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        _mkdir(szFFPathName)

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat())

        for j in range(0, sTmpPrjParam.WorldFieldSectorNum * sTmpPrjParam.WorldFieldSectorNum):
            szPathName = [None] * NTL_MAX_DIR_PATH  # was RwChar[NTL_MAX_DIR_PATH]
            sprintf_s(szPathName, NTL_MAX_DIR_PATH, "%s\\shfy%d.txt", szFFPathName, j)
            if fopen_s(pFile, szPathName, "w"):
                DBO_TRACE(False, "file open failed. (" << szPathName << ")")
                NTL_DELETE(pvHeightfield)
                return False

            pFileMemTmp = Skip_Material(pFileMemTmp)

            CopyMemory(pvHeightfield, pFileMemTmp, len(RwV3d) * iWorldSectorVertNum)
            pFileMemTmp += (len(RwV3d) * iWorldSectorVertNum)

            for x in range(0, sTmpPrjParam.WorldSectorVertNum):
                while True:  # was: for(int y = sTmpPrjParam.WorldSectorVertNum - 1; y >= 0; --y)  TODO(snake): figure out what this loop does
                    .fprintf_s(pFile, "%f\n", pvHeightfield[y * sTmpPrjParam.WorldSectorVertNum + x].y)

            pFileMemTmp = Skip_Diffuse(pFileMemTmp)
            pFileMemTmp = Skip_Doodads(pFileMemTmp)
            pFileMemTmp = Skip_Water(pFileMemTmp)
            pFileMemTmp = Skip_Shadow(pFileMemTmp)
            pFileMemTmp = Skip_Effects(pFileMemTmp)
            pFileMemTmp = Skip_SE(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = Skip_SectorCull(pFileMemTmp)
            pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
            pFileMemTmp = Skip_Shoreline(pFileMemTmp)
            pFileMemTmp = Skip_Decal(pFileMemTmp)
            pFileMemTmp = Skip_Plant(pFileMemTmp)
            pFileMemTmp = Skip_WorldLight(pFileMemTmp)
            pFileMemTmp = Skip_Occluder(pFileMemTmp)
            pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
            pFileMemTmp = Skip_LightObject(pFileMemTmp)
            pFileMemTmp = Skip_Dojo(pFileMemTmp)

            fclose(pFile)
        FileMem.Free()

        _chdir("../")

    NTL_DELETE(pvHeightfield)
    .SetCurrentDirectory(szOldPath)

    return True

def OnExportPECollision(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    #
    # WorldFileFormat - Export
    # Export 처리를 위한 부분이다.

    sTmpPrjParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szFFPathName = [0,]
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << "#######.gwp" << ")")
    else:
        LoadFileWorldState(sTmpPrjParam, pFile)
        fclose(pFile)

    strcpy_s(sTmpPrjParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    for i in range(0, sTmpPrjParam.WorldFieldNum * sTmpPrjParam.WorldFieldNum):
        # current field file name
        sprintf_s(sTmpPrjParam.WorldChar64Buf, 64, "wfif%d", i)

        # name the file for exporting
        strcpy_s(szFFPathName, NTL_MAX_DIR_PATH, _pPathName4Exporting)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, "\\")
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, sTmpPrjParam.WorldChar64Buf)
        strcat_s(szFFPathName, NTL_MAX_DIR_PATH, ".pec")
        if fopen_s(pFile, szFFPathName, "wb"):
            DBO_TRACE(False, "file open failed. (" << szFFPathName << ")")
            return False

        _chdir(sTmpPrjParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sTmpPrjParam.WorldChar64Buf)

        # export
        FileMem.Load(sTmpPrjParam.WorldChar64Buf, "rb")

        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat())

        for j in range(0, sTmpPrjParam.WorldFieldSectorNum * sTmpPrjParam.WorldFieldSectorNum):
            pFileMemTmp = Skip_Material(pFileMemTmp)
            pFileMemTmp = Skip_Heightfield(pFileMemTmp)
            pFileMemTmp = Skip_Diffuse(pFileMemTmp)
            Save_Doodads_Num_PEC(pFileMemTmp, pFile)
            Save_Doodads_PEC(pFileMemTmp, pFile)
            pFileMemTmp = Skip_Doodads(pFileMemTmp)
            pFileMemTmp = Skip_Water(pFileMemTmp)
            pFileMemTmp = Skip_Shadow(pFileMemTmp)
            pFileMemTmp = Skip_Effects(pFileMemTmp)
            pFileMemTmp = Skip_SE(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = Skip_SectorCull(pFileMemTmp)
            pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
            pFileMemTmp = Skip_Shoreline(pFileMemTmp)
            pFileMemTmp = Skip_Decal(pFileMemTmp)
            pFileMemTmp = Skip_Plant(pFileMemTmp)
            pFileMemTmp = Skip_WorldLight(pFileMemTmp)
            pFileMemTmp = Skip_Occluder(pFileMemTmp)
            pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
            pFileMemTmp = Skip_LightObject(pFileMemTmp)
            pFileMemTmp = Skip_Dojo(pFileMemTmp)

        FileMem.Free()
        fclose(pFile)

        _chdir("../")

    .SetCurrentDirectory(szOldPath)

    return True

def OnReindexingObjectSerialID(self) -> "RwBool":
    if dGET_WORLD_PARAM().WorldType != 1:
        return False

    dGET_WORLD_PARAM().WorldObjectSerialID = 1

    pFile: "FILE" = None
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None
    szOldPath = [0,]

    .GetCurrentDirectory(NTL_MAX_DIR_PATH, szOldPath)
    .SetCurrentDirectory(dGET_WORLD_PARAM().WorldProjectFolderName)

    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum):
        # current field file name
        sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", i)
        _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
        _chdir("fields")
        _chdir(dGET_WORLD_PARAM().WorldChar64Buf)

        # export
        FileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

        if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
            DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
            return False

        pFileMemTmp = FileMem.GetDat()
        pFileMemTmp = GetSPosOfMaterial(FileMem.GetDat())

        for j in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
            # the number of doodads
            iNumObject = 0
            CopyMemory(iNumObject, pFileMemTmp, len(RwInt32))
            .fwrite(iNumObject, len(RwInt32), 1, pFile)
            pFileMemTmp += len(RwInt32)

            for i in range(0, iNumObject):
                # Obj. name
                acName = [None] * 128  # was RwChar[128]
                CopyMemory(acName, pFileMemTmp, len(RwChar) * 128)
                .fwrite(pFileMemTmp, len(RwChar) * 128, 1, pFile)
                pFileMemTmp += len(RwChar) * 128

                # Scaling, Rotation, Translation
                .fwrite(pFileMemTmp, len(RwV3d), 1, pFile)
                pFileMemTmp += len(RwV3d)

                .fwrite(pFileMemTmp, len(RwV3d), 1, pFile)
                pFileMemTmp += len(RwV3d)

                vPos: "RwV3d" = None
                CopyMemory(vPos, pFileMemTmp, len(RwV3d))
                .fwrite(vPos, len(RwV3d), 1, pFile)
                pFileMemTmp += len(RwV3d)

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                .fwrite(uiObjectType, len(RwUInt32), 1, pFile)
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    pFileMemTmp = CNtlPLObjectTypeHasProperty.SaveIntoFileFromFileMem(pFile, pFileMemTmp)

                # trigger obj serial id
                .fwrite(pFileMemTmp, len(RwUInt32), 1, pFile)
                pFileMemTmp += len(RwUInt32)

                if dGET_WORLD_PARAM().WorldType == 1:
                    # object serial id
                    .fwrite(dGET_WORLD_PARAM().WorldObjectSerialID, len(RwUInt32), 1, pFile)
                    pFileMemTmp += len(RwUInt32)
                    dGET_WORLD_PARAM().WorldObjectSerialID += 1

                # trigger obj object name index
                .fwrite(pFileMemTmp, len(DWORD), 1, pFile)
                pFileMemTmp += len(DWORD)

                # visibility distance
                .fwrite(pFileMemTmp, len(RwReal), 1, pFile)
                pFileMemTmp += len(RwReal)

                # enable trigger
                .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                pFileMemTmp += len(RwBool)

                # enable selection
                .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                pFileMemTmp += len(RwBool)

                # enable alterable
                .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                pFileMemTmp += len(RwBool)

                # enable portal
                .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                pFileMemTmp += len(RwBool)

                # enable path engine collision
                .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                pFileMemTmp += len(RwBool)

                # enable ShadowProp
                .fwrite(pFileMemTmp, len(RwBool), 1, pFile)
                pFileMemTmp += len(RwBool)

                # doodads psm
                PSAtomicCnt = 0
                CopyMemory(PSAtomicCnt, pFileMemTmp, len(RwInt32))

                .fwrite(PSAtomicCnt, len(RwInt32), 1, pFile)
                pFileMemTmp += len(RwInt32)

                for j in range(0, PSAtomicCnt):
                    # Map name
                    fwrite(pFileMemTmp, len(RwChar) * rwTEXTUREBASENAMELENGTH, 1, pFile)
                    pFileMemTmp += len(RwChar) * rwTEXTUREBASENAMELENGTH

                    # Frustum view window extent
                    fwrite(pFileMemTmp, len(RwReal), 1, pFile)
                    pFileMemTmp += len(RwReal)

                    # Light matrices
                    fwrite(pFileMemTmp, len(RwMatrix), 1, pFile)
                    pFileMemTmp += (len(RwMatrix))

                    # Map size
                    Size = 0
                    CopyMemory(Size, pFileMemTmp, len(RwInt32))
                    fwrite(Size, len(RwInt32), 1, pFile)
                    pFileMemTmp += (len(RwInt32))

                    # Map
                    fwrite(pFileMemTmp, len(DWORD) * Size * Size, 1, pFile)
                    pFileMemTmp += (len(DWORD) * Size * Size)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                fwrite(EnableFlg, len(RwBool), 1, pFile)
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    fwrite(pFileMemTmp, len(RwUInt32), 1, pFile)
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                pFileMemTmp = CNtlPLObject.SaveLightObjectAttachDataFromFileMem(pFile, pFileMemTmp)

                if dGET_WORLD_PARAM().WorldType == 1:
                    pFileMemTmp = CNtlPLObject.SaveLightmapFromFileMem(pFile, pFileMemTmp)

            pFileMemTmp = Save_Water(pFileMemTmp, pFile)
            pFileMemTmp = Save_Shadow(pFileMemTmp, pFile)
            pFileMemTmp = Save_Effects(pFileMemTmp, pFile)
            pFileMemTmp = Save_SE(pFileMemTmp, pFile)
            # CZ-SS
            #pFileMemTmp = Save_SS(pFileMemTmp, pFile);
            pFileMemTmp = Save_SectorCull(pFileMemTmp, pFile)
            pFileMemTmp = Save_TileTransparency(pFileMemTmp, pFile)
            pFileMemTmp = Save_Shoreline(pFileMemTmp, pFile)
            pFileMemTmp = Save_Decal(pFileMemTmp, pFile)
            pFileMemTmp = Save_Plant(pFileMemTmp, pFile)
            pFileMemTmp = Save_WorldLight(pFileMemTmp, pFile)
            pFileMemTmp = Save_Occluder(pFileMemTmp, pFile)
            pFileMemTmp = Save_HeatHazeObject(pFileMemTmp, pFile)
            pFileMemTmp = Save_LightObject(pFileMemTmp, pFile)
            pFileMemTmp = Save_DecalVolume(pFileMemTmp, pFile)
            pFileMemTmp = Save_GameProperty(pFileMemTmp, pFile)
            pFileMemTmp = Save_Dojo(pFileMemTmp, pFile)

        FileMem.Free()
        fclose(pFile)

    SaveCurWorldState()

    .SetCurrentDirectory(szOldPath)

    GetSceneManager().GetWorld().GetWorldFieldMgr().RefreshFieldAll()

    return True

def OnExportInvalidSectorLink(self, _pPathNameOfProject, _pPathName4Exporting) -> "RwBool":
    FileMem: "CFileMem" = None
    pFileMemTmp: "BYTE" = None

    acTempPath = [0,]
    acOldPath = [0,]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, acOldPath)
    .SetCurrentDirectory(_pPathNameOfProject)

    sWorldParam: "sNtlWorldParam" = None
    pFile: "FILE" = None
    if fopen_s(pFile, "#######.gwp", "rb"):
        DBO_TRACE(False, "file open failed. (" << sWorldParam.WorldChar64Buf << ")")
    else:
        LoadFileWorldState(sWorldParam, pFile)
        fclose(pFile)
    strcpy_s(sWorldParam.WorldProjectFolderName, 256, _pPathNameOfProject)

    if .fopen_s(pFile, _pPathName4Exporting, "wt") != 0:
        DBO_TRACE(False, "file open failed. (" << _pPathName4Exporting << ")")

    for iFieldIdx in range(0, sWorldParam.WorldFieldNum * sWorldParam.WorldFieldNum):
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d", iFieldIdx)
        _chdir(sWorldParam.WorldProjectFolderName)
        _chdir("fields")
        _chdir(sWorldParam.WorldChar64Buf)
        sprintf_s(sWorldParam.WorldChar64Buf, 64, "wfif%d",iFieldIdx)

        FileMem.Load(sWorldParam.WorldChar64Buf, "rb")

        .SetCurrentDirectory(acOldPath)

        pFileMemTmp = FileMem.GetDat()
        for iSectorCnt in range(0, sWorldParam.WorldFieldSectorNum * sWorldParam.WorldFieldSectorNum):
            pFileMemTmp = Skip_Material(pFileMemTmp)
            pFileMemTmp = Skip_Heightfield(pFileMemTmp)
            pFileMemTmp = Skip_Diffuse(pFileMemTmp)

            # Doodads
            iNumDoodads: "RwInt32" = None
            CopyMemory(iNumDoodads, pFileMemTmp, len(RwInt32))
            pFileMemTmp += len(RwInt32)

            for iDoodadCnt in range(0, iNumDoodads):
                acDoodadName = [None] * 128  # was RwChar[128]
                avDoodadTransform = [None] * 3  # was RwV3d[3]  # Scale, Rotation, Translation

                CopyMemory(acDoodadName, pFileMemTmp, len(RwChar) * 128)
                pFileMemTmp += len(RwChar) * 128
                CopyMemory(avDoodadTransform, pFileMemTmp, len(RwV3d) * 3)
                pFileMemTmp += len(RwV3d) * 3

                uiObjectType: "RwUInt32" = None
                CopyMemory(uiObjectType, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += len(RwUInt32)

                if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
                    # Object Propperty Range
                    iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
                    (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
                    len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
                    (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

                    pFileMemTmp += iPropertyRange

                uiTriggerID: "RwUInt32" = None
                CopyMemory(uiTriggerID, pFileMemTmp, len(RwUInt32))
                pFileMemTmp += (len(RwUInt32))  # trigger obj serial id

                # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
                pFileMemTmp += (len(RwUInt32))  # Object  serial id
                # #endif
                dwObjectNameIdx: "DWORD" = None
                CopyMemory(dwObjectNameIdx, pFileMemTmp, len(DWORD))
                pFileMemTmp += (len(DWORD))  # Obj. name index

                pFileMemTmp += (len(RwReal))  # visibility distance

                bEnableTrigger: "RwBool" = None
                CopyMemory(bEnableTrigger, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable trigger

                bEnableSelection: "RwBool" = None
                CopyMemory(bEnableSelection, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable selection

                bEnableAlterable: "RwBool" = None
                CopyMemory(bEnableAlterable, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable alterable

                bEnablePortal: "RwBool" = None
                CopyMemory(bEnablePortal, pFileMemTmp, len(RwBool))
                pFileMemTmp += (len(RwBool))  # enable portal

                pFileMemTmp += (len(RwBool))  # enable path engine collision
                pFileMemTmp += (len(RwBool))  # enable shadowprop

                bboxSector: "RwBBox" = None
                bboxSector.inf.x = RwReal((iFieldIdx % sWorldParam.WorldFieldNum) * sWorldParam.WorldFieldSize) - sWorldParam.WorldSizeHalf
                bboxSector.inf.z = RwReal((iFieldIdx / sWorldParam.WorldFieldNum) * sWorldParam.WorldFieldSize) - sWorldParam.WorldSizeHalf

                if iSectorCnt & 1:
                    bboxSector.inf.x += RwReal(sWorldParam.WorldSectorSize)
                if iSectorCnt & 2:
                    bboxSector.inf.z += RwReal(sWorldParam.WorldSectorSize)

                bboxSector.sup.x = bboxSector.inf.x + RwReal(sWorldParam.WorldSectorSize)
                bboxSector.sup.z = bboxSector.inf.z + RwReal(sWorldParam.WorldSectorSize)

                if not (avDoodadTransform[2].x >= bboxSector.inf.x and avDoodadTransform[2].z >= bboxSector.inf.z and avDoodadTransform[2].x < bboxSector.sup.x and avDoodadTransform[2].z < bboxSector.sup.z):

                    RwInt32 iWidthNum, iDepthNum
                    RwReal fXBasedOn0, fZBasedOn0
                    RwInt32 iRetInvalidIdx, iRetValidIdx

                    fXBasedOn0 = bboxSector.inf.x + (sWorldParam.WorldSectorSize / 2) + sWorldParam.WorldSizeHalf
                    fZBasedOn0 = bboxSector.inf.z + (sWorldParam.WorldSectorSize / 2) + sWorldParam.WorldSizeHalf
                    iWidthNum = (fXBasedOn0 / sWorldParam.WorldSectorSize)
                    iDepthNum = (fZBasedOn0 / sWorldParam.WorldSectorSize)
                    iRetInvalidIdx = iWidthNum + (iDepthNum * dGET_WORLD_PARAM().WorldSectorNum)

                    fXBasedOn0 = avDoodadTransform[2].x + sWorldParam.WorldSizeHalf
                    fZBasedOn0 = avDoodadTransform[2].z + sWorldParam.WorldSizeHalf
                    iWidthNum = (fXBasedOn0 / sWorldParam.WorldSectorSize)
                    iDepthNum = (fZBasedOn0 / sWorldParam.WorldSectorSize)
                    iRetValidIdx = iWidthNum + (iDepthNum * dGET_WORLD_PARAM().WorldSectorNum)

                    fprintf_s(pFile, "POS(%.2f, %.2f, %.2f) INVALID_SECTOR(%d) VALID_SECTOR(%d)\n", avDoodadTransform[2].x, avDoodadTransform[2].y, avDoodadTransform[2].z, iRetInvalidIdx, iRetValidIdx)

                # PS Map Size
                PSAtomicCnt = 0
                CopyMemory(PSAtomicCnt, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for j in range(0, PSAtomicCnt):
                    # Map name
                    pFileMemTmp += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                    # Frustum view window extent
                    pFileMemTmp += (len(RwReal))

                    # Light matrices
                    pFileMemTmp += (len(RwMatrix))

                    # Map size
                    Size = 0
                    CopyMemory(Size, pFileMemTmp, len(RwInt32))
                    pFileMemTmp += (len(RwInt32))

                    # Map
                    pFileMemTmp += (len(DWORD) * Size * Size)

                # milepost
                EnableFlg: "RwBool" = None
                CopyMemory(EnableFlg, pFileMemTmp, len(RwBool))
                pFileMemTmp += len(RwBool)

                if EnableFlg:
                    pFileMemTmp += len(RwUInt32)

                # attach light object skip
                iLightObjectNum: "RwInt32" = None
                CopyMemory(iLightObjectNum, pFileMemTmp, len(RwInt32))
                pFileMemTmp += len(RwInt32)

                for j in range(0, iLightObjectNum):
                    pFileMemTmp += len(RwChar) * MAX_ATTR_BONE_NAME

                    pFileMemTmp += len(RpLightType)
                    pFileMemTmp += len(RwBool)

                    pFileMemTmp += len(RwV3d)

                    pFileMemTmp += len(RwV3d)
                    pFileMemTmp += len(RwRGBAReal)
                    pFileMemTmp += len(RwReal)
                    pFileMemTmp += len(RwReal)

                    pFileMemTmp += len(RwBool)
                    pFileMemTmp += len(RwBool)

            pFileMemTmp = Skip_Water(pFileMemTmp)
            pFileMemTmp = Skip_Shadow(pFileMemTmp)
            pFileMemTmp = Skip_Effects(pFileMemTmp)
            pFileMemTmp = Skip_SE(pFileMemTmp)
            # CZ-SS
            #pFileMemTmp = Skip_SS(pFileMemTmp);
            pFileMemTmp = Skip_SectorCull(pFileMemTmp)
            pFileMemTmp = Skip_TileTransparency(pFileMemTmp)
            pFileMemTmp = Skip_Shoreline(pFileMemTmp)
            pFileMemTmp = Skip_Decal(pFileMemTmp)
            pFileMemTmp = Skip_Plant(pFileMemTmp)
            pFileMemTmp = Skip_WorldLight(pFileMemTmp)
            pFileMemTmp = Skip_Occluder(pFileMemTmp)
            pFileMemTmp = Skip_HeatHazeObject(pFileMemTmp)
            pFileMemTmp = Skip_LightObject(pFileMemTmp)
            pFileMemTmp = Skip_Dojo(pFileMemTmp)

        FileMem.Free()

    if pFile:
        fclose(pFile)

    .SetCurrentDirectory(acOldPath)

    return True

def OnProofsInvalidSectorLink(self, FieldIdx) -> "RwBool":
    pFields = CNtlWorldField(m_pFieldMgr.GetFields())

    if not m_pFieldMgr.IsFieldValid(FieldIdx):
        DBO_TRACE(False, "CNtlWorldMergeManager::OnProofsInvalidSectorLink, invalid field index.")
        return False

    FileMem: "CFileMem" = None
    pPosCurFileMem: "BYTE" = None
    pFile: "FILE" = None

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    FileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        return False

    pPosCurFileMem = FileMem.GetDat()

    for i in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
        pPosCurFileMem = Save_Material(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Heightfield(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Diffuse(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Doodads_ProofsInvalidSectorLink(pPosCurFileMem, pFile, FieldIdx, i)
        pPosCurFileMem = Save_Water(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Shadow(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Effects(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_SE(pPosCurFileMem, pFile)
        # CZ-SS
        #pPosCurFileMem = Save_SS(pPosCurFileMem, pFile);
        pPosCurFileMem = Save_SectorCull(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_TileTransparency(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Shoreline(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Decal(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Plant(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_WorldLight(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Occluder(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_HeatHazeObject(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_LightObject(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Dojo(pPosCurFileMem, pFile)

    fclose(pFile)

    m_pFieldMgr.RefreshField(FieldIdx)

    FileMem.Free()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def OnObjVisibilityDistChange(self, FieldIdx, VisibilityDist, Min, Max) -> "RwBool":
    pFields = CNtlWorldField(m_pFieldMgr.GetFields())

    if not m_pFieldMgr.IsFieldValid(FieldIdx):
        DBO_TRACE(False, "CNtlWorldMergeManager::OnObjVisibilityDistChange, invalid field index.")
        return False

    FileMem: "CFileMem" = None
    pPosCurFileMem: "BYTE" = None
    pFile: "FILE" = None

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", FieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    FileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    if fopen_s(pFile, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        return False

    pPosCurFileMem = FileMem.GetDat()

    for i in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
        pPosCurFileMem = Save_Material(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Heightfield(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Diffuse(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Doodads_VisibilityDist(pPosCurFileMem, pFile, VisibilityDist, Min, Max)
        pPosCurFileMem = Save_Water(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Shadow(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Effects(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_SE(pPosCurFileMem, pFile)
        # CZ-SS
        #pPosCurFileMem = Save_SS(pPosCurFileMem, pFile);
        pPosCurFileMem = Save_SectorCull(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_TileTransparency(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Shoreline(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Decal(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Plant(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_WorldLight(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Occluder(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_HeatHazeObject(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_LightObject(pPosCurFileMem, pFile)
        pPosCurFileMem = Save_Dojo(pPosCurFileMem, pFile)

    fclose(pFile)

    m_pFieldMgr.RefreshField(FieldIdx)

    FileMem.Free()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def MergeInformation(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool":
    pPosCurFileMemSrc: "BYTE" = None
    pPosCurFileMemDst: "BYTE" = None
    pFileMerge: "FILE" = None

    _chdir(m_NtlWorldParam2Merge.WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(m_NtlWorldParam2Merge.WorldChar64Buf, 64, "wfif%d", IdxFieldSrc)
    _chdir(m_NtlWorldParam2Merge.WorldChar64Buf)
    m_FileMemSrc.Load(m_NtlWorldParam2Merge.WorldChar64Buf, "rb")

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", IdxFieldDst)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    m_FileMemDst.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    # open dest. field file 2 merge as "wb"
    if fopen_s(pFileMerge, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        return False

    # starting file memory position
    pPosCurFileMemSrc = GetSPosOfMaterial(m_FileMemSrc.GetDat())
    pPosCurFileMemDst = GetSPosOfMaterial(m_FileMemDst.GetDat())

    # loop sector's num per field & merge the proper spec.
    for i in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
        #////////////////////////////////////////////////////////////////////////
        # Information Update : Material
        #////////////////////////////////////////////////////////////////////////
        if sParam.bMaterial:
            # merge area : move to material and save
            pPosCurFileMemDst = Skip_Material(pPosCurFileMemDst)
            pPosCurFileMemSrc = Save_Material(pPosCurFileMemSrc, pFileMerge)
        else:
            # old area : move to material and save
            pPosCurFileMemSrc = Skip_Material(pPosCurFileMemSrc)
            pPosCurFileMemDst = Save_Material(pPosCurFileMemDst, pFileMerge)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : HeightField
        #////////////////////////////////////////////////////////////////////////
        if sParam.bHeightField:
            # merge area : heightfield
            Save_Heightfield(pPosCurFileMemSrc, pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemDst = Skip_Heightfield(pPosCurFileMemDst)
            pPosCurFileMemSrc = Skip_Heightfield(pPosCurFileMemSrc)
        else:
            # old area : heightfield
            pPosCurFileMemDst = Save_Heightfield(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Heightfield(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Diffuse
        #////////////////////////////////////////////////////////////////////////
        if sParam.bDiffuse:
            # merge area : light(limited to diffuse here, (sdw, sl, dif) belong to the swap files)
            pPosCurFileMemSrc = Save_Diffuse(pPosCurFileMemSrc, pFileMerge)
            pPosCurFileMemDst = Skip_Diffuse(pPosCurFileMemDst)
        else:
            # old area : light(limited to diffuse here, (sdw, sl, dif) belong to the swap files)
            pPosCurFileMemDst = Save_Diffuse(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Diffuse(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Doodads
        #////////////////////////////////////////////////////////////////////////
        if sParam.bDoodads:
            # merge area : doodads
            Save_Doodads_Num(pPosCurFileMemSrc, pPosCurFileMemDst, pFileMerge)
            # Dest Stream이 꼭 인자로 들어가야 한다. 내부에서 Pos 이동을 하지 않는 왜냐면 Dest에 있는 Trigger를 그대로 유지하기 위해서다.
            Save_Doodads_Trigger(pPosCurFileMemDst, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            # Src Stream이 꼭 인자로 들어가야 한다. 내부에서 Idx 계산에 따라 Pos가 이동 된다.
            Save_Doodads_NonTrigger(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemSrc = Skip_Doodads(pPosCurFileMemSrc)
            pPosCurFileMemDst = Skip_Doodads(pPosCurFileMemDst)
        else:
            # old area : doodads
            pPosCurFileMemDst = Save_Doodads(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Doodads(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Water
        #////////////////////////////////////////////////////////////////////////
        if sParam.bWater:
            # merge area : water
            pPosCurFileMemSrc = Save_Water(pPosCurFileMemSrc, pFileMerge)
            pPosCurFileMemDst = Skip_Water(pPosCurFileMemDst)
        else:
            # old area : water
            pPosCurFileMemDst = Save_Water(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Water(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Shadow : Field Index가 다르면 안된다.
        #////////////////////////////////////////////////////////////////////////
        if sParam.bShadow and IdxFieldDst == IdxFieldSrc:
            # merge area : static projection shadow
            pPosCurFileMemSrc = Save_Shadow(pPosCurFileMemSrc, pFileMerge)
            pPosCurFileMemDst = Skip_Shadow(pPosCurFileMemDst)
        else:
            # old area : static projection shadow
            pPosCurFileMemDst = Save_Shadow(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Shadow(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Effects
        #////////////////////////////////////////////////////////////////////////
        if sParam.bEffects:
            # merge area : effects
            pPosCurFileMemSrc = Save_Effects(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_Effects(pPosCurFileMemDst)
        else:
            # old area : effects
            pPosCurFileMemDst = Save_Effects(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Effects(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : SE
        #////////////////////////////////////////////////////////////////////////
        if sParam.bSE:
            # merge area : SE
            pPosCurFileMemSrc = Save_SE(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_SE(pPosCurFileMemDst)
        else:
            # old area : SE
            pPosCurFileMemDst = Save_SE(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_SE(pPosCurFileMemSrc)

        # CZ-SS
        #////////////////////////////////////////////////////////////////////////
        # Information Update : SS
        #////////////////////////////////////////////////////////////////////////
        # 		if (sParam.bSS)
        # 		{
        # 			// merge area : SS
        # 			pPosCurFileMemSrc = Save_SS(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr);
        # 			pPosCurFileMemDst = Skip_SS(pPosCurFileMemDst);
        # 		}
        # 		else
        # 		{
        # 			// old area : SS
        # 			pPosCurFileMemDst = Save_SS(pPosCurFileMemDst, pFileMerge);
        # 			pPosCurFileMemSrc = Skip_SS(pPosCurFileMemSrc);
        # 		}

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Sector Cull
        #////////////////////////////////////////////////////////////////////////
        if sParam.bSectorCull:
            # merge area : Sector Cull
            pPosCurFileMemSrc = Save_SectorCull(pPosCurFileMemSrc, pFileMerge)
            pPosCurFileMemDst = Skip_SectorCull(pPosCurFileMemDst)
        else:
            # old area : Sector Cull
            pPosCurFileMemDst = Save_SectorCull(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_SectorCull(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Tile Transparency
        #////////////////////////////////////////////////////////////////////////
        if sParam.bTileTransparency:
            # merge area : Tile Transparency
            pPosCurFileMemSrc = Save_TileTransparency(pPosCurFileMemSrc, pFileMerge)
            pPosCurFileMemDst = Skip_TileTransparency(pPosCurFileMemDst)
        else:
            # old area : Tile Transparency
            pPosCurFileMemDst = Save_TileTransparency(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_TileTransparency(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Shoreline
        #////////////////////////////////////////////////////////////////////////
        if sParam.bShoreline:
            # merge area : Shoreline
            pPosCurFileMemSrc = Save_Shoreline(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_Shoreline(pPosCurFileMemDst)
        else:
            # old area : shoreline
            pPosCurFileMemDst = Save_Shoreline(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Shoreline(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Decal
        #////////////////////////////////////////////////////////////////////////
        if sParam.bDecal:
            # merge area : terrain decals
            pPosCurFileMemSrc = Save_Decal(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_Decal(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = Save_Decal(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Decal(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Plant
        #////////////////////////////////////////////////////////////////////////
        if sParam.bPlant:
            # merge area : plant
            pPosCurFileMemSrc = Save_Plant(pPosCurFileMemSrc, pFileMerge)
            pPosCurFileMemDst = Skip_Plant(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = Save_Plant(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Plant(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : WorldLight
        #////////////////////////////////////////////////////////////////////////
        if sParam.bWorldLight:
            # merge area : world light
            pPosCurFileMemSrc = Save_WorldLight(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_WorldLight(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = Save_WorldLight(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_WorldLight(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Occluder
        #////////////////////////////////////////////////////////////////////////
        if sParam.bOccluder:
            # merge area : occluder
            pPosCurFileMemSrc = Save_Occluder(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_Occluder(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = Save_Occluder(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Occluder(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : HeatHaze
        #////////////////////////////////////////////////////////////////////////
        if sParam.bHeatHazeObject:
            # merge area : haethaze
            pPosCurFileMemSrc = Save_HeatHazeObject(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_HeatHazeObject(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = Save_HeatHazeObject(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_HeatHazeObject(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Light Object
        #////////////////////////////////////////////////////////////////////////
        if sParam.bLightObject:
            # merge area : light object
            pPosCurFileMemSrc = Save_LightObject(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_LightObject(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = Save_LightObject(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_LightObject(pPosCurFileMemSrc)

        #////////////////////////////////////////////////////////////////////////
        # Information Update : Dojo
        #////////////////////////////////////////////////////////////////////////
        if sParam.bDojo:
            # merge area : dojo
            pPosCurFileMemSrc = Save_Dojo(pPosCurFileMemSrc, pFileMerge, IdxFieldSrc, IdxFieldDst, m_pFieldMgr)
            pPosCurFileMemDst = Skip_Dojo(pPosCurFileMemDst)
        else:
            # old area
            pPosCurFileMemDst = Save_Dojo(pPosCurFileMemDst, pFileMerge)
            pPosCurFileMemSrc = Skip_Dojo(pPosCurFileMemSrc)

    fclose(pFileMerge)

    m_FileMemSrc.Free()
    m_FileMemDst.Free()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    #////////////////////////////////////////////////////////////////////////
    # Heightfield Variation
    #////////////////////////////////////////////////////////////////////////
    if sParam.bHeightField:
        OnHeightfieldVariation(IdxFieldDst)

    return True

def MergeProperty(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool":
    pPosCurFileMemSrc: "BYTE" = None
    pPosCurFileMemDst: "BYTE" = None
    pFileMerge: "FILE" = None

    _chdir(m_NtlWorldParam2Merge.WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(m_NtlWorldParam2Merge.WorldChar64Buf, 64, "wfif%d", IdxFieldSrc)
    _chdir(m_NtlWorldParam2Merge.WorldChar64Buf)
    sprintf_s(m_NtlWorldParam2Merge.WorldChar64Buf, 64, "wfpf%d", IdxFieldSrc)
    m_FileMemSrc.Load(m_NtlWorldParam2Merge.WorldChar64Buf, "rb")

    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", IdxFieldDst)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfpf%d", IdxFieldDst)
    m_FileMemDst.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    # open dest. field file 2 merge as "wb"
    if fopen_s(pFileMerge, dGET_WORLD_PARAM().WorldChar64Buf, "wb"):
        DBO_TRACE(False, "file open failed. (" << dGET_WORLD_PARAM().WorldChar64Buf << ")")
        return False

    pPosCurFileMemSrc = m_FileMemSrc.GetDat()
    pPosCurFileMemDst = m_FileMemDst.GetDat()

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Name
    #////////////////////////////////////////////////////////////////////////
    if sParam.bName:
        # merge area : name
        pPosCurFileMemSrc = Save_Name(pPosCurFileMemSrc, pFileMerge)
        pPosCurFileMemDst = Skip_Name(pPosCurFileMemDst)

    else:
        # old area : name
        pPosCurFileMemSrc = Skip_Name(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_Name(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : BitProp
    #////////////////////////////////////////////////////////////////////////
    if sParam.bBitProp:
        # merge area : bitprop
        pPosCurFileMemSrc = Save_BitProp(pPosCurFileMemSrc, pFileMerge)
        pPosCurFileMemDst = Skip_BitProp(pPosCurFileMemDst)
    else:
        # old area : bitprop
        pPosCurFileMemSrc = Skip_BitProp(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_BitProp(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Fog
    #////////////////////////////////////////////////////////////////////////
    if sParam.bFog:
        # merge area : fog
        pPosCurFileMemDst = Skip_Fog(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_Fog(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : fog
        pPosCurFileMemSrc = Skip_Fog(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_Fog(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Sky
    #////////////////////////////////////////////////////////////////////////
    if sParam.bSky:
        # merge area : sky
        pPosCurFileMemDst = Skip_Sky(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_Sky(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : sky
        pPosCurFileMemSrc = Skip_Sky(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_Sky(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : RealLight
    #////////////////////////////////////////////////////////////////////////
    if sParam.bRealLight:
        # merge area : real light
        pPosCurFileMemDst = Skip_RealLight(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_RealLight(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : real light
        pPosCurFileMemSrc = Skip_RealLight(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_RealLight(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : BGM
    #////////////////////////////////////////////////////////////////////////
    if sParam.bBGM:
        # merge area : bgm
        pPosCurFileMemDst = Skip_BGM(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_BGM(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : bgm
        pPosCurFileMemSrc = Skip_BGM(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_BGM(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Bloom
    #////////////////////////////////////////////////////////////////////////
    if sParam.bBloom:
        # merge area : bloom
        pPosCurFileMemDst = Skip_Bloom(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_Bloom(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : bloom
        pPosCurFileMemSrc = Skip_Bloom(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_Bloom(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Planet
    #////////////////////////////////////////////////////////////////////////
    if sParam.bPlanet:
        # merge area : planets
        pPosCurFileMemDst = Skip_Planet(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_Planet(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : planet
        pPosCurFileMemSrc = Skip_Planet(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_Planet(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Specular
    #////////////////////////////////////////////////////////////////////////
    if sParam.bSpecular:
        # merge area : specular
        pPosCurFileMemDst = Skip_Specular(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_Specular(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : specular
        pPosCurFileMemSrc = Skip_Specular(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_Specular(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : WorldMaterial
    #////////////////////////////////////////////////////////////////////////
    if sParam.bWorldMaterial:
        # merge area : world material
        pPosCurFileMemDst = Skip_WorldMaterial(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_WorldMaterial(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : world material
        pPosCurFileMemSrc = Skip_WorldMaterial(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_WorldMaterial(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : FieldColor
    #////////////////////////////////////////////////////////////////////////
    if sParam.bFieldColor:
        # merge area : field color
        pPosCurFileMemDst = Skip_FieldColor(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_FieldColor(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : field color
        pPosCurFileMemSrc = Skip_FieldColor(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_FieldColor(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : Weather
    #////////////////////////////////////////////////////////////////////////
    if sParam.bWeather:
        # merge area : weather
        pPosCurFileMemDst = Skip_Weather(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_Weather(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : weather
        pPosCurFileMemSrc = Skip_Weather(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_Weather(pPosCurFileMemDst, pFileMerge)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update : HeatHaze
    #////////////////////////////////////////////////////////////////////////
    if sParam.bFieldHeatHaze:
        # merge area : heathaze
        pPosCurFileMemDst = Skip_FieldHeatHaze(pPosCurFileMemDst)
        pPosCurFileMemSrc = Save_FieldHeatHaze(pPosCurFileMemSrc, pFileMerge)
    else:
        # old area : heathaze
        pPosCurFileMemSrc = Skip_FieldHeatHaze(pPosCurFileMemSrc)
        pPosCurFileMemDst = Save_FieldHeatHaze(pPosCurFileMemDst, pFileMerge)

    fclose(pFileMerge)

    m_FileMemSrc.Free()
    m_FileMemDst.Free()

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def MergeSwapFile(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool":
    pFields = CNtlWorldField(m_pFieldMgr.GetFields())

    int l, m
    SectorIdx: "int" = None
    strSrcPathName = [0,]
    strDstPathName = [0,]

    # find sector indices at source merge area
    vecSectorIndices: "vector<RwInt32>" = None
    SPos = pFields[IdxFieldSrc].GetSPos()
    SectorSPos: "RwV3d" = None

    while True:  # was: for(l = static_cast<RwInt32>(SPos.z); l < static_cast<RwInt32>(SPos.z) + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(m = static_cast<RwInt32>(SPos.x); m < static_cast<RwInt32>(SPos.x) + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            SectorSPos.x = m
            SectorSPos.z = l
            vecSectorIndices.push_back(m_pFieldMgr.GetSectorIdx(SectorSPos))

    # match each index and merge
    IdxSectorVec = 0
    SrcFileName = [0,]

    SPos = pFields[IdxFieldDst].GetSPos()

    while True:  # was: for(l = static_cast<RwInt32>(SPos.z); l < static_cast<RwInt32>(SPos.z) + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(m = static_cast<RwInt32>(SPos.x); m < static_cast<RwInt32>(SPos.x) + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            SectorSPos.x = m
            SectorSPos.z = l
            SectorIdx = m_pFieldMgr.GetSectorIdx(SectorSPos)

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : SL
            #////////////////////////////////////////////////////////////////////////
            if sParam.bDiffuse:
                # sl files
                sprintf_s(SrcFileName, 64, "%d_sec.sl", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.sl", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\sl\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\sl\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : DIF
            #////////////////////////////////////////////////////////////////////////
            if sParam.bDiffuse:
                # dif files
                sprintf_s(SrcFileName, 64, "%d_sec.dif", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.dif", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : SDW
            #////////////////////////////////////////////////////////////////////////
            if sParam.bShadow:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.sdw", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.sdw", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : OCQ
            #////////////////////////////////////////////////////////////////////////
            if sParam.bOccluder:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.ocq", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.ocq", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\occ\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\occ\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : HHO
            #////////////////////////////////////////////////////////////////////////
            if sParam.bHeatHazeObject:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.hho", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.hho", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\hho\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\hho\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : OBJ
            #////////////////////////////////////////////////////////////////////////
            if sParam.bDoodads:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.obj", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.obj", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\obj\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\obj\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            #////////////////////////////////////////////////////////////////////////
            # Swap Data Update : EFF
            #////////////////////////////////////////////////////////////////////////
            if sParam.bEffects:
                # sdw files
                sprintf_s(SrcFileName, 64, "%d_sec.eff", vecSectorIndices[IdxSectorVec])
                sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "%d_sec.eff", SectorIdx)
                strcpy_s(strSrcPathName, NTL_MAX_DIR_PATH, m_NtlWorldParam2Merge.WorldProjectFolderName)
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, "swap\\eff\\")
                strcat_s(strSrcPathName, NTL_MAX_DIR_PATH, SrcFileName)

                strcpy_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldProjectFolderName)
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, "swap\\eff\\")
                strcat_s(strDstPathName, NTL_MAX_DIR_PATH, dGET_WORLD_PARAM().WorldChar64Buf)

                DBO_TRACE(CopyFile(strSrcPathName, strDstPathName), "CNtlWorldMergeManager::MergeSwapFile, file copy failed.")

            IdxSectorVec += 1

    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

def RefreshField(self, IdxField) -> None:
    # refresh fields
    vecIdxFields: "vector<RwInt32>" = None
    m_pFieldMgr.GetNeighborFields(IdxField, vecIdxFields)

    for i in range(0, vecIdxFields.size()):
        if vecIdxFields[i] != -1:
            m_pFieldMgr.RefreshField(vecIdxFields[i])
    m_pFieldMgr.RefreshField(IdxField)

    # refresh slope lighting
    for i in range(0, vecIdxFields.size()):
        if vecIdxFields[i] != -1:
            m_pFieldMgr.OnSetSlopeLighting(RwUInt32(vecIdxFields[i]))
    m_pFieldMgr.OnSetSlopeLighting(RwUInt32(IdxField))

def Merge(self, sParam, IdxFieldSrc, IdxFieldDst) -> "RwBool":
    #////////////////////////////////////////////////////////////////////////
    # Information Update
    #////////////////////////////////////////////////////////////////////////
    if sParam.IsInformationUpdate():
        MergeInformation(sParam, IdxFieldSrc, IdxFieldDst)

    #////////////////////////////////////////////////////////////////////////
    # World Property Update
    #////////////////////////////////////////////////////////////////////////
    if sParam.IsWorldPropertyUpdate():
        MergeProperty(sParam, IdxFieldSrc, IdxFieldDst)

    #////////////////////////////////////////////////////////////////////////
    # Swap Data Update
    #////////////////////////////////////////////////////////////////////////
    if sParam.IsSwapDataUpdate():
        MergeSwapFile(sParam, IdxFieldSrc, IdxFieldDst)

    if sParam.IsWorldParamUpdate():
        SaveCurWorldState()

    #////////////////////////////////////////////////////////////////////////
    # Refresh Fields
    #////////////////////////////////////////////////////////////////////////
    RefreshField(IdxFieldDst)

    return True


def IsFieldValid(self, IdxSField, IdxEField) -> "RwBool":
    # verify field indices
    if not m_pFieldMgr.IsFieldValid(IdxSField):
        DBO_TRACE(False, "CNtlWorldMergeManager::IsFieldValid, invalid field index")
        return False
    else:
        if IdxEField != -1:
            if not m_pFieldMgr.IsFieldValid(IdxEField):
                DBO_TRACE(False, "CNtlWorldMergeManager::IsFieldValid, invalid field index")
                return False
    return True

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
RwUInt8 g_auiPartyColor[7][3] = [[255, 0, 0], [255, 128, 64], [255, 255, 0], [0, 255, 0], [0, 0, 255], [0, 0, 64], [128, 0, 128]]

def __init__(self):
    super().__init__()  # was a C++ initializer list: m_eSpawnType(-1)

def __del__(self):
    Destroy()

def Destroy(self) -> None:
    for it in range(m_mapParty.begin(), m_mapParty.end()):
        pParty = it.second
        NTL_DELETE(pParty)
    m_mapParty.clear()

    for it in range(m_vecSpawn.begin(), m_vecSpawn.end()):
        pSpawn = *it
        NTL_DELETE(pSpawn)
    m_vecSpawn.clear()

    m_eSpawnType = -1

def Load(self, pcFileName) -> "RwBool":
    if m_eSpawnType != -1:
        Destroy()

    pFile: "FILE" = None
    if .fopen_s(pFile, pcFileName, "rb") != 0:
        DBO_TRACE(False, "file open failed. (" << pcFileName << ")")
        return False

    m_strFilename = pcFileName

    fread(m_eSpawnType, len(RwInt32), 1, pFile)

    LoadParty(pFile)
    LoadSpawn(pFile)

    LinkSpawnParty()

    fclose(pFile)

    return True

def Save(self) -> "RwBool":
    if m_eSpawnType == -1:
        return False

    pFile: "FILE" = None
    if .fopen_s(pFile, m_strFilename.c_str(), "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << m_strFilename.c_str() << ")")
        return False

    fwrite(m_eSpawnType, len(RwInt32), 1, pFile)

    SaveParty(pFile)
    SaveSpawn(pFile)

    fclose(pFile)

    return True

def LoadParty(self, pFile) -> None:
    fread(m_iPartyIdx, len(DWORD), 1, pFile)
    fread(m_iPartyColorIdx, len(RwInt32), 1, pFile)

    # Party count
    iNum = 0
    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        pParty = NTL_NEW SParty
        # Party index
        fread(pParty.dwPartyIndex, len(DWORD), 1, pFile)

        # Party prop.
        fread(pParty.rgbaPartyColor.red, len(RwUInt8), 1, pFile)
        fread(pParty.rgbaPartyColor.green, len(RwUInt8), 1, pFile)
        fread(pParty.rgbaPartyColor.blue, len(RwUInt8), 1, pFile)
        pParty.rgbaPartyColor.alpha = 255

        # Follow
        fread(pParty.bFollow, len(RwBool), 1, pFile)

        fread(pParty.dwCurPartyIndex, len(DWORD), 1, pFile)

        m_mapParty.insert(MAP_PARTY.value_type(pParty.dwPartyIndex, pParty))

def LoadSpawn(self, pFile) -> None:
    iNum: "RwInt32" = None
    fread(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        pSpawn = NTL_NEW SSpawn
        # GUID
        fread(pSpawn.dwMdlGUID, len(DWORD), 1, pFile)

        # Nest prop.
        fread(pSpawn.iNestRange, len(RwInt32), 1, pFile)
        fread(pSpawn.iNestSpawnCnt, len(RwInt32), 1, pFile)
        fread(pSpawn.iNestPathIndex, len(RwInt32), 1, pFile)

        # Party index.
        fread(pSpawn.iPartyIndex, len(RwInt32), 1, pFile)

        fread(pSpawn.bPartyLeader, len(RwBool), 1, pFile)

        # Follow distance.
        fread(pSpawn.vFollowDist, len(RwV3d), 1, pFile)

        # Macro var.
        fread(pSpawn.sSpawnMacro.m_CoolTime, len(RwInt32), 1, pFile)
        fread(pSpawn.sSpawnMacro.m_MoveType, len(RwInt32), 1, pFile)
        fread(pSpawn.sSpawnMacro.m_WanderRange, len(RwReal), 1, pFile)
        fread(pSpawn.sSpawnMacro.m_MoveRange, len(RwReal), 1, pFile)
        fread(pSpawn.sSpawnMacro.m_DelayTime, len(RwReal), 1, pFile)

        # model name
        fread(pSpawn.iLenModelName, len(RwInt32), 1, pFile)
        fread(pSpawn.acModelName, len(RwChar) * pSpawn.iLenModelName, 1, pFile)

        # display name
        fread(pSpawn.iLenDisplayName, len(RwInt32), 1, pFile)
        fread(pSpawn.acDisplayName, len(RwChar) * pSpawn.iLenDisplayName, 1, pFile)

        # S, R, T
        fread(pSpawn.fS, len(RwReal), 1, pFile)
        fread(pSpawn.vR, len(RwV3d), 1, pFile)
        fread(pSpawn.vT, len(RwV3d), 1, pFile)

        # group indices
        fread(pSpawn.iGroupIdx, len(DWORD), 1, pFile)
        fread(pSpawn.iPlayScriptIdx, len(DWORD), 1, pFile)
        fread(pSpawn.iPlayScriptSceneIdx, len(DWORD), 1, pFile)

        # SPAWN FORMAT
        fread(pSpawn.iAIScriptIdx, len(DWORD), 1, pFile)
        fread(pSpawn.iAIScriptSceneIdx, len(DWORD), 1, pFile)

        m_vecSpawn.push_back(pSpawn)

def SaveParty(self, pFile) -> None:
    fwrite(m_iPartyIdx, len(DWORD), 1, pFile)
    fwrite(m_iPartyColorIdx, len(RwInt32), 1, pFile)

    # Party count
    iNum = 0
    for it in range(m_mapParty.begin(), m_mapParty.end()):
        pParty = it.second
        if pParty != None:
            iNum += 1
    fwrite(iNum, len(RwInt32), 1, pFile)

    for it in range(m_mapParty.begin(), m_mapParty.end()):
        pParty = it.second
        if pParty != None:
            # Party index
            fwrite(pParty.dwPartyIndex, len(DWORD), 1, pFile)

            # Party prop.
            fwrite(pParty.rgbaPartyColor.red, len(RwUInt8), 1, pFile)
            fwrite(pParty.rgbaPartyColor.green, len(RwUInt8), 1, pFile)
            fwrite(pParty.rgbaPartyColor.blue, len(RwUInt8), 1, pFile)

            # Follow
            fwrite(pParty.bFollow, len(RwBool), 1, pFile)

            fwrite(pParty.dwCurPartyIndex, len(DWORD), 1, pFile)

def SaveSpawn(self, pFile) -> None:
    iNum = m_vecSpawn.size()
    fwrite(iNum, len(RwInt32), 1, pFile)

    for i in range(0, iNum):
        pSpawn = m_vecSpawn.at(i)
        # GUID
        fwrite(pSpawn.dwMdlGUID, len(DWORD), 1, pFile)

        # Nest prop.
        fwrite(pSpawn.iNestRange, len(RwInt32), 1, pFile)
        fwrite(pSpawn.iNestSpawnCnt, len(RwInt32), 1, pFile)
        fwrite(pSpawn.iNestPathIndex, len(RwInt32), 1, pFile)

        # Party index.
        fwrite(pSpawn.iPartyIndex, len(RwInt32), 1, pFile)

        fwrite(pSpawn.bPartyLeader, len(RwBool), 1, pFile)

        # Follow distance.
        fwrite(pSpawn.vFollowDist, len(RwV3d), 1, pFile)

        # Macro var.
        fwrite(pSpawn.sSpawnMacro.m_CoolTime, len(RwInt32), 1, pFile)
        fwrite(pSpawn.sSpawnMacro.m_MoveType, len(RwInt32), 1, pFile)
        fwrite(pSpawn.sSpawnMacro.m_WanderRange, len(RwReal), 1, pFile)
        fwrite(pSpawn.sSpawnMacro.m_MoveRange, len(RwReal), 1, pFile)
        fwrite(pSpawn.sSpawnMacro.m_DelayTime, len(RwReal), 1, pFile)

        # model name
        fwrite(pSpawn.iLenModelName, len(RwInt32), 1, pFile)
        fwrite(pSpawn.acModelName, len(RwChar) * pSpawn.iLenModelName, 1, pFile)

        # display name
        fwrite(pSpawn.iLenDisplayName, len(RwInt32), 1, pFile)
        fwrite(pSpawn.acDisplayName, len(RwChar) * pSpawn.iLenDisplayName, 1, pFile)

        # S, R, T
        fwrite(pSpawn.fS, len(RwReal), 1, pFile)
        fwrite(pSpawn.vR, len(RwV3d), 1, pFile)
        fwrite(pSpawn.vT, len(RwV3d), 1, pFile)

        # group indices
        fwrite(pSpawn.iGroupIdx, len(DWORD), 1, pFile)
        fwrite(pSpawn.iPlayScriptIdx, len(DWORD), 1, pFile)
        fwrite(pSpawn.iPlayScriptSceneIdx, len(DWORD), 1, pFile)

        # SPAWN FORMAT
        fwrite(pSpawn.iAIScriptIdx, len(DWORD), 1, pFile)
        fwrite(pSpawn.iAIScriptSceneIdx, len(DWORD), 1, pFile)

def LinkSpawnParty(self) -> None:
    for i in range(0, m_vecSpawn.size()):
        pSpawn = m_vecSpawn.at(i)
        if pSpawn.iPartyIndex != -1:
            it = m_mapParty.find(pSpawn.iPartyIndex)
            if it != m_mapParty.end():
                it.second.vecPartySpawn.push_back(pSpawn)

def OptSpawnParty(self) -> None:
    mapPartyNew: "MAP_PARTY" = None
    dwPartyIdxNew = 0
    for it in range(m_mapParty.begin(), m_mapParty.end()):
        pParty = it.second
        if pParty == None:
            continue

        pParty.dwPartyIndex = dwPartyIdxNew += 1
        pParty.rgbaPartyColor.red = g_auiPartyColor[dwPartyIdxNew % 7][0]
        pParty.rgbaPartyColor.green= g_auiPartyColor[dwPartyIdxNew % 7][1]
        pParty.rgbaPartyColor.blue = g_auiPartyColor[dwPartyIdxNew % 7][2]

        for i in range(0, pParty.vecPartySpawn.size()):
            pParty.vecPartySpawn.at(i).iPartyIndex = dwPartyIdxNew
        mapPartyNew[dwPartyIdxNew] = pParty
    m_iPartyIdx = dwPartyIdxNew
    m_iPartyColorIdx = (dwPartyIdxNew % 7)

    m_mapParty.swap(mapPartyNew)

def DeleteSpawn(self, bBox) -> None:
    # Non Party Spawn
    itSpawn = m_vecSpawn.begin()
    while itSpawn != m_vecSpawn.end():
        pSpawn = *itSpawn
        if pSpawn.iPartyIndex == -1:
            if bBox.inf.x <= pSpawn.vT.x and bBox.sup.x > pSpawn.vT.x and bBox.inf.z <= pSpawn.vT.z and bBox.sup.z > pSpawn.vT.z:
                itSpawn = m_vecSpawn.erase(itSpawn)
                NTL_DELETE(pSpawn)
                continue
        itSpawn += 1

    # Party Spawn
    itParty = m_mapParty.begin()
    while itParty != m_mapParty.end():
        pParty = itParty.second
        bCheck = False

        itSpawn = pParty.vecPartySpawn.begin()
        while itSpawn != pParty.vecPartySpawn.end():
            pSpawn = *itSpawn

            if bBox.inf.x <= pSpawn.vT.x and bBox.sup.x > pSpawn.vT.x and bBox.inf.z <= pSpawn.vT.z and bBox.sup.z > pSpawn.vT.z:
                itSpawn = pParty.vecPartySpawn.erase(itSpawn)

                itSpawnDelete = find(m_vecSpawn.begin(), m_vecSpawn.end(), pSpawn)
                if itSpawnDelete != m_vecSpawn.end():
                    m_vecSpawn.erase(itSpawnDelete)

                NTL_DELETE(pSpawn)
                bCheck = True
                continue
            itSpawn += 1
        if bCheck:
            if pParty.vecPartySpawn.empty():
                itParty = m_mapParty.erase(itParty)
                NTL_DELETE(pParty)

                continue
            else:
                DBO_TRACE(False, "LOG SPAWN MERGE DELETE PARTY")
        itParty += 1

def InsertSpawn(self, pSpawnMergeContainer, bBoxSrc, bBoxDst) -> None:
    # Non Party Spawn
    itSpawn = pSpawnMergeContainer.m_vecSpawn.begin()
    while itSpawn != pSpawnMergeContainer.m_vecSpawn.end():
        pSpawn = *itSpawn
        if pSpawn.iPartyIndex == -1:
            if bBoxSrc.inf.x <= pSpawn.vT.x and bBoxSrc.sup.x > pSpawn.vT.x and bBoxSrc.inf.z <= pSpawn.vT.z and bBoxSrc.sup.z > pSpawn.vT.z:
                pSpawnCopy = NTL_NEW SSpawn
                *pSpawnCopy = *pSpawn
                m_vecSpawn.push_back(pSpawnCopy)

                pSpawnCopy.vT.x = bBoxDst.inf.x + (pSpawn.vT.x - bBoxSrc.inf.x)
                pSpawnCopy.vT.z = bBoxDst.inf.z + (pSpawn.vT.z - bBoxSrc.inf.z)
        itSpawn += 1

    # Party Spawn
    itParty = pSpawnMergeContainer.m_mapParty.begin()
    while itParty != pSpawnMergeContainer.m_mapParty.end():
        pParty = itParty.second
        bCheck = False

        pPartyNew = None

        itSpawn = pParty.vecPartySpawn.begin()
        while itSpawn != pParty.vecPartySpawn.end():
            pSpawn = *itSpawn

            if bBoxSrc.inf.x <= pSpawn.vT.x and bBoxSrc.sup.x > pSpawn.vT.x and bBoxSrc.inf.z <= pSpawn.vT.z and bBoxSrc.sup.z > pSpawn.vT.z:
                if bCheck == False:
                    pPartyNew = NTL_NEW SParty
                    *pPartyNew = *pParty
                    pPartyNew.vecPartySpawn.clear()

                    pPartyNew.dwPartyIndex = m_iPartyIdx += 1
                    m_iPartyColorIdx = (m_iPartyIdx % 7)
                    pPartyNew.rgbaPartyColor.red = g_auiPartyColor[m_iPartyColorIdx][0]
                    pPartyNew.rgbaPartyColor.green = g_auiPartyColor[m_iPartyColorIdx][1]
                    pPartyNew.rgbaPartyColor.blue = g_auiPartyColor[m_iPartyColorIdx][2]

                    m_mapParty.insert(MAP_PARTY.value_type(pPartyNew.dwPartyIndex, pPartyNew))

                pSpawnCopy = NTL_NEW SSpawn
                *pSpawnCopy = *pSpawn
                pSpawnCopy.iPartyIndex = pPartyNew.dwPartyIndex
                pPartyNew.vecPartySpawn.push_back(pSpawnCopy)
                m_vecSpawn.push_back(pSpawnCopy)

                pSpawnCopy.vT.x = bBoxDst.inf.x + (pSpawn.vT.x - bBoxSrc.inf.x)
                pSpawnCopy.vT.z = bBoxDst.inf.z + (pSpawn.vT.z - bBoxSrc.inf.z)

                bCheck = True
            itSpawn += 1
        if bCheck:
            if pParty.vecPartySpawn.size() != pPartyNew.vecPartySpawn.size():
                DBO_TRACE(False, "LOG SPAWN MERGE INSERT PARTY")
        itParty += 1

# #endif

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
