# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSectorManager.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSectorManager.cpp` (611 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldsectormanager import *  # noqa: F403 (it is fine)
from ntlworldsector import *  # noqa: F403 (it is fine)
from ntlworldsectorinfo import *  # noqa: F403 (it is fine)
from ntlworldplugin import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)
from NtlWorldSectorLOD import *  # noqa: F403 (it is fine)
from NtlPLOptionManager import *  # noqa: F403 (it is fine)
from PerformanceChecker import *  # noqa: F403 (it is fine)

import ntldebug  # surely this is on PyPI

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def __init__(self, NULL):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    NTL_FUNCTION("CNtlWorldSectorManager::Init")

    m_IdxCurSector = -1

    # generate sector lod
    dGET_SECTOR_LOD() = NTL_NEW gbDxGenLODIdx( LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice()), dGET_WORLD_PARAM().WorldSectorTileSize, dGET_WORLD_PARAM().WorldSectorTileNum)

    m_pSectors = NTL_NEW CNtlWorldSector [dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum]


    CNtlWorldSectorInfo.CreateInstance()

    NTL_RETURNVOID()

def Free(self) -> None:
    NTL_FUNCTION("CNtlWorldSectorManager::Free")

    CNtlWorldSectorInfo.DestroyInstance()

    NTL_DELETE(dGET_SECTOR_LOD())

    NTL_ARRAY_DELETE(m_pSectors)

    NTL_RETURNVOID()

def SetWorldSector(self, pWorldSector) -> None:
    NTL_FUNCTION("CNtlWorldSectorManager::SetWorldSector")

    if not pWorldSector:
        NTL_ASSERTE(pWorldSector)

    BBox = pWorldSector.boundingBox

    CenterCoor: "RwV3d" = None
    CenterCoor.x = (BBox.sup.x + BBox.inf.x) / 2
    CenterCoor.z = (BBox.sup.z + BBox.inf.z) / 2

    m_pSectors[GetSectorIdx(CenterCoor)].DatumPoint.x = CenterCoor.x
    m_pSectors[GetSectorIdx(CenterCoor)].DatumPoint.z = CenterCoor.z
    m_pSectors[GetSectorIdx(CenterCoor)].DatumPoint.y = 0.0
    m_pSectors[GetSectorIdx(CenterCoor)].m_pWorldSector = pWorldSector

    NTL_RETURNVOID()

def GetNeighborSectors(self, _IdxCurSector, _vecNeighborSectorIndices) -> "RwBool":
    # exceptions
    if not IsSectorValid(_IdxCurSector):
        DBO_TRACE(False, "CNtlWorldSectorManager::GetNeighborSectors, invalid sector index")
        return False

    # reserve 8 space for indices
    _vecNeighborSectorIndices.reserve(8)

    # calculate neighbor sectors
    PosTmpSectorS: "RwV3d" = None
    PosCurSectorS: "RwV3d" = None
    PosCurSectorS.x = m_pSectors[_IdxCurSector].DatumPoint.x
    PosCurSectorS.y = m_pSectors[_IdxCurSector].DatumPoint.y
    PosCurSectorS.z = m_pSectors[_IdxCurSector].DatumPoint.z

    # 3---2---1
    # |       |
    # 4   8   0
    # |       |
    # 5---6---7

    # 0
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x -= dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 1
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x -= dGET_WORLD_PARAM().WorldSectorSize
    PosTmpSectorS.z += dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 2
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.z += dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 3
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x += dGET_WORLD_PARAM().WorldSectorSize
    PosTmpSectorS.z += dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 4
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x += dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 5
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x += dGET_WORLD_PARAM().WorldSectorSize
    PosTmpSectorS.z -= dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 6
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.z -= dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 7
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x -= dGET_WORLD_PARAM().WorldSectorSize
    PosTmpSectorS.z -= dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    return True

def IsSectorValid(self, Idx) -> "RwBool":
    # verify the sector index is being in current world
    if Idx < 0 or Idx > (dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum - 1):
        return False

    return True

def IsSectorValid(self, Pos) -> "RwBool":
    if Pos.x < dGET_WORLD_PARAM().WorldValueMax and Pos.z < dGET_WORLD_PARAM().WorldValueMax and Pos.x >= dGET_WORLD_PARAM().WorldValueMin and Pos.z >= dGET_WORLD_PARAM().WorldValueMin:
        return True

    return False

def GetSectorIdx(self, Pos) -> "RwInt32":
    if not IsSectorValid(Pos):
        return -1

    RetIdx = CNtlMath.GetSafeIdx3D(Pos, dGET_WORLD_PARAM().WorldSizeHalf, dGET_WORLD_PARAM().WorldSectorSize, dGET_WORLD_PARAM().WorldSectorNum)

    # 	RwInt32 WidthNum, DepthNum;
    # 	RwReal XBasedOn0 = (RwReal)((RwInt32)Pos.x + dGET_WORLD_PARAM()->WorldSizeHalf);
    # 	RwReal ZBasedOn0 = (RwReal)((RwInt32)Pos.z + dGET_WORLD_PARAM()->WorldSizeHalf);
    # 	WidthNum = (RwInt32)(XBasedOn0 / (RwReal)dGET_WORLD_PARAM()->WorldSectorSize);
    # 	DepthNum = (RwInt32)(ZBasedOn0 / (RwReal)dGET_WORLD_PARAM()->WorldSectorSize);
    #
    # 	RwInt32 RetIdx = WidthNum + (DepthNum * dGET_WORLD_PARAM()->WorldSectorNum);
    if not IsSectorValid(RetIdx):
        return -1

    return RetIdx

def IsSectorLoaded(self, SectorIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::IsSectorLoaded")

    if m_pSectors[SectorIdx].m_bLoaded:
        NTL_RETURN(True)
    NTL_RETURN(False)

def CreateInMemory(self, SectorIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::CreateInMemory")

    # #ifdef dNTL_WORLD_TOOL_MODE

    RpNtlWorldSectorGeometryCreate(m_pSectors[SectorIdx])

    # #endif

    NTL_RETURN(True)

def DeleteInMemory(self, SectorIdx, SaveSwapInToolMode=True*/) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::DeleteInMemory")

    if SaveSwapInToolMode:
        RpNtlWorldSectorGeometryDelete(m_pSectors[SectorIdx])
    else:
        RpNtlWorldSectorGeometryDeleteWithoutSwapFileSaving(m_pSectors[SectorIdx])

    NTL_RETURN(True)

def CreateFromFile(self, FieldTexInfo, SectorIdx, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::CreateFromFile")

    RpNtlWorldSectorGeometryCreateFromFile(FieldTexInfo, m_pSectors[SectorIdx], pFile)

    # #ifdef dNTL_WORLD_COMBINE
    if CNtlPLOptionManager.GetInstance().GetTerrainTextrueCombine():
        m_pSectors[SectorIdx].m_pTextureCombine = NtlTerrainCombineTextureGenerator(SectorIdx)
    # #endif

    NTL_RETURN(True)

def DeleteIntoFile(self, SectorIdx, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::DeleteIntoFile")

    RpNtlWorldSectorGeometryDeleteIntoFile(m_pSectors[SectorIdx], pFile)

    NTL_RETURN(True)

def UpdateTexLyr(self, CurFieldTexInfo, SectorIdx, IdxLyr, IdxMenu) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::UpdateTexLyr")

    NTL_RETURN(RpNtlWorldSectorUpdateTexLyr(CurFieldTexInfo, m_pSectors[SectorIdx], IdxLyr, IdxMenu))

def UpdateTexMat(self, CurFieldTexInfo, SectorIdx, IdxLyr) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::UpdateTexMat")

    NTL_RETURN(RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, m_pSectors[SectorIdx], IdxLyr))

def UpdateSectorMap(self, Pos) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::UpdateSectorMap")
    CurSecIdx = GetSectorIdx(Pos)
    if CurSecIdx <= -1:
        NTL_RETURN(False)

    if CurSecIdx != m_IdxCurSector:
        m_IdxCurSector = CurSecIdx

        # send event
        CNtlPLEventGenerator.IsAnotherSectorChangedWithoutDelay(m_pSectors[m_IdxCurSector])

    NTL_RETURN(True)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def __init__(self, NULL):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Init(self) -> None:
    NTL_FUNCTION("CNtlWorldSectorManager::Init")

    m_IdxCurSector = -1

    # generate sector lod
    dGET_SECTOR_LOD() = NTL_NEW gbDxGenLODIdx( LPDIRECT3DDEVICE9(RwD3D9GetCurrentD3DDevice()), dGET_WORLD_PARAM().WorldSectorTileSize, dGET_WORLD_PARAM().WorldSectorTileNum)

    m_pSectors = NTL_NEW CNtlWorldSector [dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum]

    NTL_RETURNVOID()

def Free(self) -> None:
    NTL_FUNCTION("CNtlWorldSectorManager::Free")

    NTL_DELETE(dGET_SECTOR_LOD())

    NTL_ARRAY_DELETE(m_pSectors)

    NTL_RETURNVOID()

def SetWorldSector(self, pWorldSector) -> None:
    NTL_FUNCTION("CNtlWorldSectorManager::SetWorldSector")

    if not pWorldSector:
        NTL_ASSERTE(pWorldSector)

    BBox = pWorldSector.boundingBox

    CenterCoor: "RwV3d" = None
    CenterCoor.x = (BBox.sup.x + BBox.inf.x) / 2
    CenterCoor.z = (BBox.sup.z + BBox.inf.z) / 2

    m_pSectors[GetSectorIdx(CenterCoor)].DatumPoint.x = CenterCoor.x
    m_pSectors[GetSectorIdx(CenterCoor)].DatumPoint.z = CenterCoor.z
    m_pSectors[GetSectorIdx(CenterCoor)].DatumPoint.y = 0.0
    m_pSectors[GetSectorIdx(CenterCoor)].m_pWorldSector = pWorldSector

    NTL_RETURNVOID()

def GetNeighborSectors(self, _IdxCurSector, _vecNeighborSectorIndices) -> "RwBool":
    # exceptions
    if not IsSectorValid(_IdxCurSector):
        DBO_TRACE(False, "CNtlWorldSectorManager::GetNeighborSectors, invalid sector index")
        return False

    # reserve 8 space for indices
    _vecNeighborSectorIndices.reserve(8)

    # calculate neighbor sectors
    PosTmpSectorS: "RwV3d" = None
    PosCurSectorS: "RwV3d" = None
    PosCurSectorS.x = m_pSectors[_IdxCurSector].DatumPoint.x
    PosCurSectorS.y = m_pSectors[_IdxCurSector].DatumPoint.y
    PosCurSectorS.z = m_pSectors[_IdxCurSector].DatumPoint.z

    # 3---2---1
    # |       |
    # 4   8   0
    # |       |
    # 5---6---7

    # 0
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x -= dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 1
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x -= dGET_WORLD_PARAM().WorldSectorSize
    PosTmpSectorS.z += dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 2
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.z += dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 3
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x += dGET_WORLD_PARAM().WorldSectorSize
    PosTmpSectorS.z += dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 4
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x += dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 5
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x += dGET_WORLD_PARAM().WorldSectorSize
    PosTmpSectorS.z -= dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 6
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.z -= dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    # 7
    PosTmpSectorS = PosCurSectorS
    PosTmpSectorS.x -= dGET_WORLD_PARAM().WorldSectorSize
    PosTmpSectorS.z -= dGET_WORLD_PARAM().WorldSectorSize
    _vecNeighborSectorIndices.push_back(GetSectorIdx(PosTmpSectorS))

    return True

def IsSectorValid(self, Idx) -> "RwBool":
    # verify the sector index is being in current world
    if Idx < 0 or Idx > (dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum - 1):
        return False

    return True

def IsSectorValid(self, Pos) -> "RwBool":
    if Pos.x < dGET_WORLD_PARAM().WorldValueMax and Pos.z < dGET_WORLD_PARAM().WorldValueMax and Pos.x >= dGET_WORLD_PARAM().WorldValueMin and Pos.z >= dGET_WORLD_PARAM().WorldValueMin:
        return True

    return False

def GetSectorIdx(self, Pos) -> "RwInt32":
    if not IsSectorValid(Pos):
        return -1

    RetIdx = CNtlMath.GetSafeIdx3D(Pos, dGET_WORLD_PARAM().WorldSizeHalf, dGET_WORLD_PARAM().WorldSectorSize, dGET_WORLD_PARAM().WorldSectorNum)

    # 	RwInt32 WidthNum, DepthNum;
    # 	RwReal XBasedOn0 = (RwReal)((RwInt32)Pos.x + dGET_WORLD_PARAM()->WorldSizeHalf);
    # 	RwReal ZBasedOn0 = (RwReal)((RwInt32)Pos.z + dGET_WORLD_PARAM()->WorldSizeHalf);
    # 	WidthNum = (RwInt32)(XBasedOn0 / (RwReal)dGET_WORLD_PARAM()->WorldSectorSize);
    # 	DepthNum = (RwInt32)(ZBasedOn0 / (RwReal)dGET_WORLD_PARAM()->WorldSectorSize);
    #
    # 	RwInt32 RetIdx = WidthNum + (DepthNum * dGET_WORLD_PARAM()->WorldSectorNum);
    if not IsSectorValid(RetIdx):
        return -1

    return RetIdx

def IsSectorLoaded(self, SectorIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::IsSectorLoaded")

    if m_pSectors[SectorIdx].m_bLoaded:
        NTL_RETURN(True)
    NTL_RETURN(False)

def CreateInMemory(self, SectorIdx) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::CreateInMemory")

    # #ifdef dNTL_WORLD_TOOL_MODE

    RpNtlWorldSectorGeometryCreate(m_pSectors[SectorIdx])

    # #endif

    NTL_RETURN(True)

def DeleteInMemory(self, SectorIdx, SaveSwapInToolMode=True*/) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::DeleteInMemory")

    if SaveSwapInToolMode:
        RpNtlWorldSectorGeometryDelete(m_pSectors[SectorIdx])
    else:
        _RpNtlWorldSectorGeometryDeleteWithoutSwapFileSaving(m_pSectors[SectorIdx])

    NTL_RETURN(True)

from NtlWorldShadow import *  # noqa: F403 (it is fine)
def CreateFromFile(self, FieldTexInfo, SectorIdx, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::CreateFromFile")

    RpNtlWorldSectorGeometryCreateFromFile(FieldTexInfo, m_pSectors[SectorIdx], pFile)

    # #ifdef dNTL_WORLD_TOOL_MODE
    # 	CNtlWorldShadow* pNtlWorldShadow = m_pSectors[SectorIdx].m_pNtlWorldShadow;
    # 	if (pNtlWorldShadow && pNtlWorldShadow->m_pTexShadow)
    # 	{
    # 		if ((pNtlWorldShadow->m_rgbaShadow.red == 128 &&
    # 			pNtlWorldShadow->m_rgbaShadow.green == 128 &&
    # 			pNtlWorldShadow->m_rgbaShadow.blue == 128) &&
    # 			(pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.red == 128 &&
    # 			pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.green == 128 &&
    # 			pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.blue == 128))
    # 		{
    # 			NTL_TRACE(FALSE, "[SECTOR_SHADOW_DEFAULT] IDX(" << SectorIdx << ")");
    # 		}
    # 		else if ((pNtlWorldShadow->m_rgbaShadow.red == 128 &&
    # 			pNtlWorldShadow->m_rgbaShadow.green == 128 &&
    # 			pNtlWorldShadow->m_rgbaShadow.blue == 128) &&
    # 			(pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.red != 128 ||
    # 			pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.green != 128 ||
    # 			pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.blue != 128))
    # 		{
    # 			pNtlWorldShadow->m_rgbaShadow = pNtlWorldShadow->m_NtlWorldShadowParam._RGBA;
    # 		}
    # 		else if ((pNtlWorldShadow->m_rgbaShadow.red != 128 ||
    # 			pNtlWorldShadow->m_rgbaShadow.green != 128 ||
    # 			pNtlWorldShadow->m_rgbaShadow.blue != 128) &&
    # 			(pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.red == 128 &&
    # 			pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.green == 128 &&
    # 			pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.blue == 128))
    # 		{
    # 			pNtlWorldShadow->m_NtlWorldShadowParam._RGBA = pNtlWorldShadow->m_rgbaShadow;
    # 		}
    # 		else if (pNtlWorldShadow->m_rgbaShadow.red != pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.red ||
    # 			pNtlWorldShadow->m_rgbaShadow.green != pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.green ||
    # 			pNtlWorldShadow->m_rgbaShadow.blue != pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.blue)
    # 		{
    # 			NTL_TRACE(FALSE, "[SECTOR_SHADOW_COLOR] IDX(" << SectorIdx << ") ShadowColor(" <<
    # 				(RwInt32)pNtlWorldShadow->m_rgbaShadow.red << "," << (RwInt32)pNtlWorldShadow->m_rgbaShadow.green << "," <<
    # 				(RwInt32)pNtlWorldShadow->m_rgbaShadow.blue << ") SwapColor(" << (RwInt32)pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.red << "," <<
    # 				(RwInt32)pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.green << "," << (RwInt32)pNtlWorldShadow->m_NtlWorldShadowParam._RGBA.blue << ")");
    # 			pNtlWorldShadow->m_NtlWorldShadowParam._RGBA = pNtlWorldShadow->m_rgbaShadow;
    # 		}
    # 	}
    # #endif

    # #ifdef dNTL_WORLD_COMBINE
    if CNtlPLOptionManager.GetInstance().GetTerrainTextrueCombine():
        m_pSectors[SectorIdx].m_pTextureCombine = NtlTerrainCombineTextureGenerator(SectorIdx)
    # #endif

    NTL_RETURN(True)

def DeleteIntoFile(self, SectorIdx, pFile) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::DeleteIntoFile")

    RpNtlWorldSectorGeometryDeleteIntoFile(m_pSectors[SectorIdx], pFile)

    NTL_RETURN(True)

def UpdateTexLyr(self, CurFieldTexInfo, SectorIdx, IdxLyr, IdxMenu) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::UpdateTexLyr")

    NTL_RETURN(RpNtlWorldSectorUpdateTexLyr(CurFieldTexInfo, m_pSectors[SectorIdx], IdxLyr, IdxMenu))

def UpdateTexMat(self, CurFieldTexInfo, SectorIdx, IdxLyr) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::UpdateTexMat")

    NTL_RETURN(RpNtlWorldSectorUpdateTexMat(CurFieldTexInfo, m_pSectors[SectorIdx], IdxLyr))

def UpdateSectorMap(self, Pos) -> "RwBool":
    NTL_FUNCTION("CNtlWorldSectorManager::UpdateSectorMap")
    CurSecIdx = GetSectorIdx(Pos)
    if CurSecIdx <= -1:
        NTL_RETURN(False)

    if CurSecIdx != m_IdxCurSector:
        m_IdxCurSector = CurSecIdx

        # send event
        CNtlPLEventGenerator.IsAnotherSectorChangedWithoutDelay(m_pSectors[m_IdxCurSector])

    NTL_RETURN(True)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
