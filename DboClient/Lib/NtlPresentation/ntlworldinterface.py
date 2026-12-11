# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/ntlworldinterface.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/ntlworldinterface.cpp` (346 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# ntlworldinterface.h
#
# copyright (c) 2005 ntl-inc Ltd.
#
# author : woody1019
#
# purpose :
#


#
# headers
from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)


def RpNtlWorldGetVisibleSectorsCB(pWorldSector, pData) -> "RpWorldSector":
    pNtlSector = dNTL_WORLD_LOCAL(pWorldSector, pNtlSector)
    if not pNtlSector:
        return pWorldSector

    pVecVisibleSectors = static_cast< vector<RwInt32>* >(pData)

    Pos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(Pos, pNtlSector.pNtlWorldSector.DatumPoint.x, 0.0, pNtlSector.pNtlWorldSector.DatumPoint.z)

    WidthNum = (( Pos.x + dGET_WORLD_PARAM().WorldSizeHalf ) / dGET_WORLD_PARAM().WorldSectorSize)
    DepthNum = (( Pos.z + dGET_WORLD_PARAM().WorldSizeHalf ) / dGET_WORLD_PARAM().WorldSectorSize)
    RetIdx = WidthNum + (DepthNum * dGET_WORLD_PARAM().WorldSectorNum)

    # verify the sector index is being in current world
    if RetIdx < 0 or RetIdx > (dGET_WORLD_PARAM().WorldSectorNum * dGET_WORLD_PARAM().WorldSectorNum - 1):
        return pWorldSector

    pVecVisibleSectors.push_back(RetIdx)

    return pWorldSector

def RpNtlWorldGetVisibleSectors(vecVisibleSectors) -> None:
    RwCameraForAllSectorsInFrustum(CNtlPLGlobal.m_RwCamera, RpNtlWorldGetVisibleSectorsCB, vecVisibleSectors)

#
# NtlWorldImportTerminationBuildCB : initialzie spatial algorithm related terminator
def NtlWorldImportTerminationBuildCB(pBuildSector, pBuildStatus, pData) -> "RwBool":
    if (pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x) == dGET_WORLD_PARAM().WorldSectorSize and (pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z) == dGET_WORLD_PARAM().WorldSectorSize:
        return True

    return False

#
# NtlWorldImportPartitionBuildCB : initialzie spatial algorithm related constructor
def NtlWorldImportPartitionBuildCB(pBuildSector, pBuildStatus, pPartition, pData) -> "RwReal":
    if (pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x) == (pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z):
        # this partition is square. therefore, we split it perp. to the x axis

        # Perp. to the X axis
        pPartition.type = 0

        pPartition.value = (pBuildSector.boundingBox.sup.x - pBuildSector.boundingBox.inf.x) / 2 + pBuildSector.boundingBox.inf.x
        RtWorldImportSetPartitionStatistics(pBuildSector, pPartition)
    else:
        # this partition is not square. therefore, we split it perp. to the z axis

        # perp. to the z axis
        pPartition.type = 8

        pPartition.value = (pBuildSector.boundingBox.sup.z - pBuildSector.boundingBox.inf.z) / 2 + pBuildSector.boundingBox.inf.z
        RtWorldImportSetPartitionStatistics(pBuildSector, pPartition)

    return 0.0

def RpNtlWorldSectorGetHeight(pRpWorldSector, pPos) -> "RwReal":
    NTL_FUNCTION("RpNtlWorldSectorGetHeight")

    pVList: "RwV3d" = None
    pNtlSector = dNTL_WORLD_LOCAL(pRpWorldSector, pNtlSector)

    if not pNtlSector:
        NTL_RETURN(-999.0)

    pVList = RpMorphTargetGetVertices(pNtlSector.pNtlWorldSector.m_pAtomic.geometry.morphTarget)

    TileSize = dGET_WORLD_PARAM().WorldSectorTileSize

    SPosX = pRpWorldSector.boundingBox.inf.x + dGET_WORLD_PARAM().WorldSizeHalf
    SPosZ = pRpWorldSector.boundingBox.inf.z + dGET_WORLD_PARAM().WorldSizeHalf
    CPosX = pPos.x + dGET_WORLD_PARAM().WorldSizeHalf
    CPosZ = pPos.z + dGET_WORLD_PARAM().WorldSizeHalf

    XCnt = (dGET_WORLD_PARAM().WorldSectorTileNum - ((CPosX - SPosX) / TileSize) - 1)
    ZCnt = ((CPosZ - SPosZ) / TileSize)

    if XCnt > dGET_WORLD_PARAM().WorldSectorTileNum or ZCnt > dGET_WORLD_PARAM().WorldSectorTileNum or XCnt < 0 or ZCnt < 0:
        NTL_RETURN(-999.0)

    LT = D3DXVECTOR3(XCnt * TileSize, 0.0, ZCnt * TileSize + TileSize)
    RT = D3DXVECTOR3(XCnt * TileSize + TileSize, 0.0, ZCnt * TileSize + TileSize)
    LB = D3DXVECTOR3(XCnt * TileSize, 0.0, ZCnt * TileSize)
    RB = D3DXVECTOR3(XCnt * TileSize + TileSize, 0.0, ZCnt * TileSize)

    Idx: "RwInt32" = None
    Idx = ((LT.x / TileSize) + (LT.z / TileSize) * dGET_WORLD_PARAM().WorldSectorVertNum); LT.y = pVList[Idx].y
    Idx = ((RT.x / TileSize) + (RT.z / TileSize) * dGET_WORLD_PARAM().WorldSectorVertNum); RT.y = pVList[Idx].y
    Idx = ((LB.x / TileSize) + (LB.z / TileSize) * dGET_WORLD_PARAM().WorldSectorVertNum); LB.y = pVList[Idx].y
    Idx = ((RB.x / TileSize) + (RB.z / TileSize) * dGET_WORLD_PARAM().WorldSectorVertNum); RB.y = pVList[Idx].y
    LT.x = dGET_WORLD_PARAM().WorldSectorSize - LT.x + SPosX; LT.z += SPosZ
    RT.x = dGET_WORLD_PARAM().WorldSectorSize - RT.x + SPosX; RT.z += SPosZ
    LB.x = dGET_WORLD_PARAM().WorldSectorSize - LB.x + SPosX; LB.z += SPosZ
    RB.x = dGET_WORLD_PARAM().WorldSectorSize - RB.x + SPosX; RB.z += SPosZ

    p: "D3DXPLANE" = None
    DX = CPosX - RB.x
    DZ = CPosZ - RB.z
    if DZ > TileSize - DX:
        D3DXPlaneFromPoints(p, LB, LT, RT)
    else:
        D3DXPlaneFromPoints(p, LB, RT, RB)

    D3DXPlaneNormalize(p, p)

    NTL_RETURN(-(p.a * CPosX + p.c * CPosZ + p.d) / p.b)

def RpNtlWorldSectorGetHeight(pNtlWorldSector, pPos, pVList) -> "RwReal":
    NTL_FUNCTION("RpNtlWorldSectorGetHeight")

    if not pNtlWorldSector:
        NTL_RETURN(-999.0)

    TileSize = dGET_WORLD_PARAM().WorldSectorTileSize

    SPosX = pNtlWorldSector.DatumPoint.x - (dGET_WORLD_PARAM().WorldSectorSize / 2) + dGET_WORLD_PARAM().WorldSizeHalf
    SPosZ = pNtlWorldSector.DatumPoint.z - (dGET_WORLD_PARAM().WorldSectorSize / 2) + dGET_WORLD_PARAM().WorldSizeHalf
    CPosX = pPos.x + dGET_WORLD_PARAM().WorldSizeHalf
    CPosZ = pPos.z + dGET_WORLD_PARAM().WorldSizeHalf

    XCnt = (dGET_WORLD_PARAM().WorldSectorTileNum - ((CPosX - SPosX) / TileSize) - 1)
    ZCnt = ((CPosZ - SPosZ) / TileSize)

    if XCnt > dGET_WORLD_PARAM().WorldSectorTileNum or ZCnt > dGET_WORLD_PARAM().WorldSectorTileNum or XCnt < 0 or ZCnt < 0:
        NTL_RETURN(-999.0)

    LT = D3DXVECTOR3(XCnt * TileSize, 0.0, ZCnt * TileSize + TileSize)
    RT = D3DXVECTOR3(XCnt * TileSize + TileSize, 0.0, ZCnt * TileSize + TileSize)
    LB = D3DXVECTOR3(XCnt * TileSize, 0.0, ZCnt * TileSize)
    RB = D3DXVECTOR3(XCnt * TileSize + TileSize, 0.0, ZCnt * TileSize)

    Idx: "RwInt32" = None
    Idx = ((LT.x / TileSize) + (LT.z / TileSize) * dGET_WORLD_PARAM().WorldSectorVertNum); LT.y = pVList[Idx].y
    Idx = ((RT.x / TileSize) + (RT.z / TileSize) * dGET_WORLD_PARAM().WorldSectorVertNum); RT.y = pVList[Idx].y
    Idx = ((LB.x / TileSize) + (LB.z / TileSize) * dGET_WORLD_PARAM().WorldSectorVertNum); LB.y = pVList[Idx].y
    Idx = ((RB.x / TileSize) + (RB.z / TileSize) * dGET_WORLD_PARAM().WorldSectorVertNum); RB.y = pVList[Idx].y
    LT.x = dGET_WORLD_PARAM().WorldSectorSize - LT.x + SPosX; LT.z += SPosZ
    RT.x = dGET_WORLD_PARAM().WorldSectorSize - RT.x + SPosX; RT.z += SPosZ
    LB.x = dGET_WORLD_PARAM().WorldSectorSize - LB.x + SPosX; LB.z += SPosZ
    RB.x = dGET_WORLD_PARAM().WorldSectorSize - RB.x + SPosX; RB.z += SPosZ

    p: "D3DXPLANE" = None
    DX = CPosX - RB.x
    DZ = CPosZ - RB.z
    if DZ > TileSize - DX:
        D3DXPlaneFromPoints(p, LB, LT, RT)
    else:
        D3DXPlaneFromPoints(p, LB, RT, RB)

    D3DXPlaneNormalize(p, p)

    NTL_RETURN(-(p.a * CPosX + p.c * CPosZ + p.d) / p.b)

#
# RpGeoMipTileDestroy :
def RpNtlWorldCreate() -> "RpWorld":
    NTL_FUNCTION( "RpNtlWorldCreate ")

    pWorld: "RpWorld" = None
    pWorldImport: "RtWorldImport" = None
    WorldImportParams: "RtWorldImportParameters" = None
    NtlWorldPlugInParam: "sNtlWorldPlugInParam" = None

    NtlWorldBBox = [ [dGET_WORLD_PARAM().WorldValueMax, 768.0, dGET_WORLD_PARAM().WorldValueMax],
    {dGET_WORLD_PARAM().WorldValueMin, -768.0, dGET_WORLD_PARAM().WorldValueMin}}

    # initialize rtworldimport toolkit
    pWorldImport = RtWorldImportCreate()
    if pWorldImport == None:
        NTL_RETURN(None)

    # initialize rtworldimport parameter and we don't need any flags, as the bsp itself will have no geometry so flags = 0
    RtWorldImportParametersInit(WorldImportParams)
    WorldImportParams.flags = 0
    WorldImportParams.conditionGeometry = False
    WorldImportParams.calcNormals = False
    WorldImportParams.userSpecifiedBBox = True
    WorldImportParams.userBBox = NtlWorldBBox

    # set the bsp tree building callbacks (these will generate a quadtree-like structure of sectors which the geoMip tiles will fit exactly into).
    RtWorldImportSetBuildCallBacks(NtlWorldImportPartitionBuildCB, NtlWorldImportTerminationBuildCB)

    # create the bsp world from the worldImport.
    pWorld = RtWorldImportCreateWorld(pWorldImport, WorldImportParams)

    # now populate the bsp with the GeoMipTiles
    NtlWorldPlugInParam.pWorld = pWorld

    # for optimisation reasons, all tiles share one frame
    dNTL_WORLD_SECTOR_LOCAL(pWorld, pParentFrame) = RwFrameCreate()
    NtlWorldPlugInParam.pParentFrame = dNTL_WORLD_SECTOR_LOCAL(pWorld, pParentFrame)

    # set the world sector render callback to render tiled geometry
    #RpWorldSetSectorRenderCallBack(pWorld, dNTL_WORLD_GLOBAL(WorldSectorCBRender));

    RtWorldImportDestroy(pWorldImport)

    NTL_RETURN(pWorld)

def RpNtlWorldUInt8PropLerp(Src, Dst, SrcTime, DstTime) -> "RwUInt8":
    if Src < 0 or Dst < 0:
        return False

    TimeRate = (DstTime - SrcTime) / DstTime
    DistRate = RwReal(.fabs(RwReal(Src) - RwReal(Dst)))
    Variation = RwUInt8(DistRate * TimeRate)

    if Src < Dst and Variation:
        Src = Src + Variation
    elif Src > Dst and Variation:
        Src = Src - Variation

    return Src

def RpNtlWorldRealPropLerp(Src, Dst, SrcTime, DstTime) -> "RwReal":
    if Src < 0 or Dst < 0:
        return False

    TimeRate = (DstTime - SrcTime) / DstTime
    DistRate = RwReal(.fabs((Src - Dst)))
    Variation = DistRate * TimeRate

    if Src < Dst and Variation:
        Src = Src + Variation
    elif Src > Dst and Variation:
        Src = Src - Variation

    return Src


#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def GetInstance(self) -> "CNtlWorldObjVisionAnalyzer":
    NtlWorldObjVisionAnalyzer: "CNtlWorldObjVisionAnalyzer" = None
    return &NtlWorldObjVisionAnalyzer

def __init__(self):
    m_ObjVision = 0x00000000

    m_ObjVision |= (eNWOVA_MINI_INDOOR_CULL | eNWOVA_DOODADS | eNWOVA_WATER | eNWOVA_EFFECTS | eNWOVA_VISIBILTITY_DIST | eNWOVA_BLOOM_EFFECT | eNWOVA_PERFORMANCE_SECTORCULL | eNWOVA_PROJECTION_SHADOW | eNWOVA_FOG_ACTIVATION | eNWOVA_PLNAT | eNWOVA_OCCLUDER_ACTIVATION | eNWOVA_WEATHER | eNWOVA_HEATHAZE | eNWOVA_LIGHTMAP | eNWOVA_SOUND | eNWOVA_OBJECT_ANIMATION)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetCheck(self, eNWOVA_ID) -> "BOOL":
    if m_ObjVision & eNWOVA_ID:
        return True
    else:
        return False

def SetCheck(self, eNWOVA_ID, SetFlag) -> "VOID":
    if SetFlag:
        m_ObjVision |= eNWOVA_ID
    else:
        m_ObjVision &= ~eNWOVA_ID

def Toggle(self, eNWOVA_ID) -> "VOID":
    if m_ObjVision & eNWOVA_ID:
        m_ObjVision &= ~eNWOVA_ID
    else:
        m_ObjVision |= eNWOVA_ID

#////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////
