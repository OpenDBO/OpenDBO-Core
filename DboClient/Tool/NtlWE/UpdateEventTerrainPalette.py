# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/UpdateEventTerrainPalette.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/UpdateEventTerrainPalette.cpp` (1328 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from stdafx import *  # noqa: F403 (it is fine)

from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)

from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldBrush2DCircle import *  # noqa: F403 (it is fine)
from NtlWorldBrushCircle import *  # noqa: F403 (it is fine)
from NtlWorldBrushRectangle import *  # noqa: F403 (it is fine)
from NtlWorldBrushTile import *  # noqa: F403 (it is fine)
from NtlWorldBrushTileEx import *  # noqa: F403 (it is fine)
from NtlWorldBrushFrustum import *  # noqa: F403 (it is fine)
from NtlWorldBrushRoad import *  # noqa: F403 (it is fine)
from NtlWorldBrushController import *  # noqa: F403 (it is fine)

from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)

from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLRenderState import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from PaletteTerrain import *  # noqa: F403 (it is fine)

from UpdateEventTerrainPalette import *  # noqa: F403 (it is fine)


def TerrainDrop(self, pHistoryData) -> None:
    pHistoryDataTemp = pHistoryData

    pMgr = dGETMGR()
    MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
    TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
    vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)

    bbox: "RwBBox" = None
    bbox.inf.x = RwReal((RwInt32(pHistoryDataTemp.vCenter.x - pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize - 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.inf.z = RwReal((RwInt32(pHistoryDataTemp.vCenter.z - pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize - 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.sup.x = RwReal((RwInt32(pHistoryDataTemp.vCenter.x + pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize + 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.sup.z = RwReal((RwInt32(pHistoryDataTemp.vCenter.z + pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize + 1) * dGET_WORLD_PARAM().WorldSectorSize)


    while True:  # was: for(RwReal z = bbox.inf.z; z < bbox.sup.z; z += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = bbox.inf.x; x < bbox.sup.x; x += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.z = z
            iIdx = pMgr.GetSectorIdx(vPos)

            if iIdx != -1:
                pCurAtomic = pMgr.m_pSectors[iIdx].m_pAtomic
                if pCurAtomic:
                    pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
                    pPrelights = RpGeometryGetPreLightColors(pCurAtomic.geometry)
                    VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)

                    RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)
                        for i in range(0, VertNum):
                            Distance = sqrtf( (pVList[i].x - pHistoryDataTemp.vCenter.x) * (pVList[i].x - pHistoryDataTemp.vCenter.x) + (pVList[i].z - pHistoryDataTemp.vCenter.z) * (pVList[i].z - pHistoryDataTemp.vCenter.z))

                            if Distance <= pHistoryDataTemp.fRadius:
                                pVList[i].y -= pHistoryDataTemp.fSensitivity * sinf(D3DXToRadian((90.0 * (pHistoryDataTemp.fRadius - Distance) / pHistoryDataTemp.fRadius)))

                                # set slope lighting
                                TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[iIdx]
                                TargetVertSLInfo.IdxVert = i
                                vecTargetVertSLInfo.push_back(TargetVertSLInfo)

                            elif Distance <= pHistoryDataTemp.fRadius + RwReal(dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                                # set slope lighting
                                TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[iIdx]
                                TargetVertSLInfo.IdxVert = i
                                vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                    RpGeometryUnlock(pCurAtomic.geometry)

                    sphereBounding: "RwSphere" = None
                    RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
                    RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
    pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

def TerrainRaise(self, pHistoryData) -> None:
    pHistoryDataTemp = pHistoryData

    pMgr = dGETMGR()
    MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
    TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
    vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)

    bbox: "RwBBox" = None
    bbox.inf.x = RwReal((RwInt32(pHistoryDataTemp.vCenter.x - pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize - 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.inf.z = RwReal((RwInt32(pHistoryDataTemp.vCenter.z - pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize - 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.sup.x = RwReal((RwInt32(pHistoryDataTemp.vCenter.x + pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize + 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.sup.z = RwReal((RwInt32(pHistoryDataTemp.vCenter.z + pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize + 1) * dGET_WORLD_PARAM().WorldSectorSize)

    while True:  # was: for(RwReal z = bbox.inf.z; z < bbox.sup.z; z += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = bbox.inf.x; x < bbox.sup.x; x += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.z = z
            iIdx = pMgr.GetSectorIdx(vPos)

            if iIdx != -1:
                pCurAtomic = pMgr.m_pSectors[iIdx].m_pAtomic
                if pCurAtomic:
                    pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
                    pPrelights = RpGeometryGetPreLightColors(pCurAtomic.geometry)
                    VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)

                    RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)
                        for i in range(0, VertNum):
                            Distance = sqrtf( (pVList[i].x - pHistoryDataTemp.vCenter.x) * (pVList[i].x - pHistoryDataTemp.vCenter.x) + (pVList[i].z - pHistoryDataTemp.vCenter.z) * (pVList[i].z - pHistoryDataTemp.vCenter.z))

                            if Distance <= pHistoryDataTemp.fRadius:
                                pVList[i].y += pHistoryDataTemp.fSensitivity * sinf(D3DXToRadian((90.0 * (pHistoryDataTemp.fRadius - Distance) / pHistoryDataTemp.fRadius)))

                                # set slope lighting
                                TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[iIdx]
                                TargetVertSLInfo.IdxVert = i
                                vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                            elif Distance <= pHistoryDataTemp.fRadius + RwReal(dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                                # set slope lighting
                                TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[iIdx]
                                TargetVertSLInfo.IdxVert = i
                                vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                    RpGeometryUnlock(pCurAtomic.geometry)

                    sphereBounding: "RwSphere" = None
                    RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
                    RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
    pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

def CheckExceptionTerrainRaiseDrop(self, pHistoryData) -> "RwBool":
    pHistoryDataTemp = pHistoryData

    pMgr = dGETMGR()

    bbox: "RwBBox" = None
    bbox.inf.x = RwReal((RwInt32(pHistoryDataTemp.vCenter.x - pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize - 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.inf.z = RwReal((RwInt32(pHistoryDataTemp.vCenter.z - pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize - 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.sup.x = RwReal((RwInt32(pHistoryDataTemp.vCenter.x + pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize + 1) * dGET_WORLD_PARAM().WorldSectorSize)
    bbox.sup.z = RwReal((RwInt32(pHistoryDataTemp.vCenter.z + pHistoryDataTemp.fRadius) / dGET_WORLD_PARAM().WorldSectorSize + 1) * dGET_WORLD_PARAM().WorldSectorSize)

    while True:  # was: for(RwReal z = bbox.inf.z; z < bbox.sup.z; z += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwReal x = bbox.inf.x; x < bbox.sup.x; x += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            vPos: "RwV3d" = None
            vPos.x = x
            vPos.z = z
            iIdx = pMgr.GetSectorIdx(vPos)

            if iIdx == -1 or not pMgr.IsSectorLoaded(iIdx):
                return True
    return False

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Undo(self, pHistoryData) -> None:
    TerrainDrop(pHistoryData)

def Redo(self, pHistoryData) -> None:
    TerrainRaise(pHistoryData)

def CheckException(self, pHistoryData) -> "RwBool":
    return CheckExceptionTerrainRaiseDrop(pHistoryData)


#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def Undo(self, pHistoryData) -> None:
    TerrainRaise(pHistoryData)

def Redo(self, pHistoryData) -> None:
    TerrainDrop(pHistoryData)

def CheckException(self, pHistoryData) -> "RwBool":
    return CheckExceptionTerrainRaiseDrop(pHistoryData)

#//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////

def __init__(self):
    m_pNtlHistoryCtrl = NTL_NEW CNtlHistoryController

    m_pBrushSelector = None

    .ZeroMemory(m_CustomizedTerrainBrush, len(sTERRAIN_CUSTOMIZE_BRUSH_INFO))

def __del__(self):
    NTL_DELETE(m_pNtlHistoryCtrl)

    NTL_DELETE(m_pBrushSelector)

    if m_CustomizedTerrainBrush.m_pMultiSelection:
        NTL_DELETE(m_CustomizedTerrainBrush.m_pMultiSelection)
        m_CustomizedTerrainBrush.m_vecMulti.clear()

def DeleteTerrainPaletteDummies(self) -> None:
    m_pNtlHistoryCtrl.DeleteHistroyActionAll()

    NTL_DELETE(m_pBrushSelector)

def UpdateWorldSectorHeightInRectangle(self, Height) -> None:
    pMgr = dGETMGR()
    RectAreaNum = m_CustomizedTerrainBrush.m_vecMulti.size()

    for i in range(0, RectAreaNum):
        pMgr.SetWorldSectorHeightInRectangle(m_CustomizedTerrainBrush.m_vecMulti[i].SPos, m_CustomizedTerrainBrush.m_vecMulti[i].EPos, Height)

def RenderTerrainPalette(self) -> None:
    if dGET_CUR_PALETTE() == ePM_TERRAIN:
        if dGET_TERRAIN_MODE() == eMEM_CUSTOMIZE:
            if m_pBrushSelector:
                m_pBrushSelector.Render()

            if m_CustomizedTerrainBrush.m_pMultiSelection:
                for i in range(0, m_CustomizedTerrainBrush.m_vecMulti.size()):
                    pMgr = dGETMGR()
                    pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_CustomizedTerrainBrush.m_pMultiSelection.GetController())

                    pCurBrush.SetPosS(m_CustomizedTerrainBrush.m_vecMulti[i].SPos)
                    pCurBrush.SetPosE(m_CustomizedTerrainBrush.m_vecMulti[i].EPos)
                    pCurBrush.Render()

def UpdateTerrainPalette(self) -> None:
    if dGET_CUR_PALETTE() != ePM_TERRAIN:
        return

    if dKEY(DIK_LALT) and dGET_MOUSE().GetBehavior(MB_LBDN):
        dGETFRM().m_pTerrainPalette.SetCustomizeEnhancedData(dGET_COLLISION_INFO().RayIntersectionPt4Terrain.y)
        return

    if dGET_TERRAIN_MODE() == eMEM_RAISE or dGET_TERRAIN_MODE() == eMEM_DROP:
        if dOKEY(DIK_LEFT):
            m_pNtlHistoryCtrl.Undo()
        elif dOKEY(DIK_RIGHT):
            m_pNtlHistoryCtrl.Redo()
        elif dKEY(DIK_LCONTROL) and dOKEY(DIK_Z):
            if m_pNtlHistoryCtrl.GetHistoryActionCur() == m_pNtlHistoryCtrl.GetHistoryActionNum():
                m_pNtlHistoryCtrl.Undo()
            else:
                m_pNtlHistoryCtrl.Redo()
    else:
        m_pNtlHistoryCtrl.DeleteHistroyActionAll()

    match dGET_TERRAIN_MODE():
        case eMEM_RAISE:
            UpdateTerrainPaletteRaise()
            break
        case eMEM_DROP:
            UpdateTerrainPaletteDrop()
            break
        case eMEM_PLATEAU:
            UpdateTerrainPalettePlateAU()
            break
        case eMEM_JUST:
            UpdateTerrainPaletteJust()
            break
        case eMEM_STANDARDIZE:
            UpdateTerrainPaletteStandardize()
            break
        case eMEM_SMOOTH:
            UpdateTerrainPaletteSmooth()
            break
        case eMEM_SMOOTH_RANGE:
            UpdateTerrainPaletteRange()
            break
        case eMEM_ROAD:
            UpdateTerrainPaletteRoad()
            break
        case eMEM_CUSTOMIZE:
            UpdateTerrainPaletteCustomize()
            break
        case eMEM_CUSTOMIZE_E:
            UpdateTerrainPaletteCustomizeE()
            break
        case eMEM_SLOPE:
            UpdateTerrainPaletteSlope()
            break

def UpdateTerrainPaletteCustomize(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_CUSTOMIZE:
        return

    pMgr = dGETMGR()
    if dGET_MOUSE().GetLBUp():
        if dKEY(DIK_LSHIFT) and m_pBrushSelector:
            if not m_CustomizedTerrainBrush.m_pMultiSelection:
                m_CustomizedTerrainBrush.m_pMultiSelection = NTL_NEW CNtlWorldBrush
                pController = CNtlWB_Rectangle<CNtlWorldFieldManager>(eNBT_RECTANGLE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
                m_CustomizedTerrainBrush.m_pMultiSelection.SetController(pController)

            pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushSelector.GetController())

            rt: "sRECT" = None
            .CopyMemory(rt.SPos, pCurBrush.GetPosS(), len(RwV3d))
            .CopyMemory(rt.EPos, pCurBrush.GetPosE(), len(RwV3d))
            m_CustomizedTerrainBrush.m_vecMulti.push_back(rt)
        else:
            m_CustomizedTerrainBrush.m_vecMulti.clear()

        if m_pBrushSelector:
            NTL_DELETE(m_pBrushSelector)

    if dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
        if not m_pBrushSelector:
            m_pBrushSelector = NTL_NEW CNtlWorldBrush

            pController = CNtlWB_Rectangle<CNtlWorldFieldManager>(eNBT_RECTANGLE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
            m_pBrushSelector.SetController(pController)

            pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushSelector.GetController())
            pCurBrush.SetPosS(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)

        pMgr = dGETMGR()
        pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushSelector.GetController())
        pCurBrush.SetPosE(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)

def UpdateTerrainPaletteRaise(self) -> None:
    pHistoryAction = None

    if dGET_TERRAIN_MODE() != eMEM_RAISE:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        if not pHistoryAction:
            pHistoryAction = NTL_NEW CNtlHistoryActionTerrainRaise()

        pHistoryData = NTL_NEW CNtlHistoryDataTerrainRaiseDrop()

        pHistoryData.vCenter = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
        pHistoryData.fRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
        pHistoryData.fSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity

        pHistoryAction.Action(pHistoryData)
        pHistoryAction.PushHistoryData(pHistoryData)
    elif pHistoryAction:
        pHistoryAction = m_pNtlHistoryCtrl.PushHistoryAction(pHistoryAction, dGET_CUR_PALETTE())

def UpdateTerrainPaletteDrop(self) -> None:
    pHistoryAction = None

    if dGET_TERRAIN_MODE() != eMEM_DROP:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        if not pHistoryAction:
            pHistoryAction = NTL_NEW CNtlHistoryActionTerrainDrop()

        pHistoryData = NTL_NEW CNtlHistoryDataTerrainRaiseDrop()

        pHistoryData.vCenter = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
        pHistoryData.fRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
        pHistoryData.fSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity

        pHistoryAction.Action(pHistoryData)
        pHistoryAction.PushHistoryData(pHistoryData)
    elif pHistoryAction:
        pHistoryAction = m_pNtlHistoryCtrl.PushHistoryAction(pHistoryAction, dGET_CUR_PALETTE())

def UpdateTerrainPaletteRoad(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_ROAD:
        return

    pMgr = dGETMGR()
    if dGET_MOUSE().GetLBUp():
        if dKEY(DIK_SPACE):
            TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
            vecTargetVertSLInfo: "vector<sTARGET_VERT_SL_INFO>" = None

            pCurBrush = reinterpret_cast<CNtlWB_Road<CNtlWorldFieldManager>*>(dGETAPP().GetNtlPLWorldEntity().m_pNtlBrush.GetController())

            for j in range(0, g_vecVisibleSectors.size()):
                pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
                pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
                pPrelights = RpGeometryGetPreLightColors(pCurAtomic.geometry)
                VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
                Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
                MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
                BrushSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity
                RwV3d vCollLine[2], vLineDelta
                ResultDist: "RwReal" = None
                vResult: "RwV3d" = None

                RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)
                    for i in range(0, VertNum):
                        # collision
                        CNtlMath.MathRwV3dAssign(vCollLine[0], pVList[i].x, pVList[i].y, pVList[i].z)
                        CNtlMath.MathRwV3dAssign(vCollLine[1], pVList[i].x, pVList[i].y, pVList[i].z)
                        vCollLine[0].y += dGET_WORLD_PARAM().WorldValueMax
                        vCollLine[1].y += dGET_WORLD_PARAM().WorldValueMin
                        RwV3dSubMacro(vLineDelta, vCollLine[1], vCollLine[0])

                        if RtIntersectionLineTriangle( vCollLine[0], vLineDelta, pCurBrush.m_OrhogonalOBB[0][0], pCurBrush.m_OrhogonalOBB[0][1], pCurBrush.m_OrhogonalOBB[0][2], ResultDist):
                            RwV3dScale(vResult, vLineDelta, ResultDist)
                            RwV3dAdd(pVList[i], vCollLine[0], vResult)
                            #CNtlMath::MathRwV3dAssign(&pVList[i], vResult.x, vResult.y, vResult.z);
                        elif RtIntersectionLineTriangle( vCollLine[0], vLineDelta, pCurBrush.m_OrhogonalOBB[1][0], pCurBrush.m_OrhogonalOBB[1][1], pCurBrush.m_OrhogonalOBB[1][2], ResultDist):
                            RwV3dScale(vResult, vLineDelta, ResultDist)
                            RwV3dAdd(pVList[i], vCollLine[0], vResult)
                            #CNtlMath::MathRwV3dAssign(&pVList[i], vResult.x, vResult.y, vResult.z);

                        # stand by for the slope lighting
                        TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                        TargetVertSLInfo.IdxVert = i
                        vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                RpGeometryUnlock(pCurAtomic.geometry)

                sphereBounding: "RwSphere" = None
                RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
                RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)

            pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

        # set controller null
        dGETAPP().GetNtlPLWorldEntity().m_pNtlBrush.SetController(None)

    if dGET_MOUSE().GetLBOnce():
        pController = CNtlWB_Road<CNtlWorldFieldManager>(eNBT_LINE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
        dGETAPP().GetNtlPLWorldEntity().m_pNtlBrush.SetController(pController)

        pCurBrush = reinterpret_cast<CNtlWB_Road<CNtlWorldFieldManager>*>(dGETAPP().GetNtlPLWorldEntity().m_pNtlBrush.GetController())
        pCurBrush.SetPosS(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)
    elif dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
        pCurBrush = reinterpret_cast<CNtlWB_Road<CNtlWorldFieldManager>*>(dGETAPP().GetNtlPLWorldEntity().m_pNtlBrush.GetController())
        pCurBrush.SetPosE(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)

    pCurBrush = reinterpret_cast<CNtlWB_Road<CNtlWorldFieldManager>*>(dGETAPP().GetNtlPLWorldEntity().m_pNtlBrush.GetController())
    if pCurBrush:
        pCurBrush.SetLength(dGET_WORLD_PARAM().NumBrushRadiusInTile * 2.0)

def UpdateTerrainPalettePlateAU(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_PLATEAU:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        pMgr = dGETMGR()
        MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
        TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
        vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)
        vector<sTARGET_VERT_INFO> vecTargetVertInfo; vecTargetVertInfo.reserve(MaxCurBrushTileNum)

        First = True
        RwReal Min, MinTemp

        for j in range(0, g_vecVisibleSectors.size()):
            pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
            Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
            BrushSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity
            RwV3d DatumPt, Result

            for i in range(0, VertNum):
                Distance = sqrtf( (pVList[i].x - Center.x) * (pVList[i].x - Center.x) + (pVList[i].z - Center.z) * (pVList[i].z - Center.z))

                if Distance <= MaxRadius:
                    DatumPt.x = pVList[i].x
                    DatumPt.z = pVList[i].z
                    pMgr.GetVertInMemory(DatumPt, Result)

                    if First:
                        Min = Result.y
                        First = False
                    else:
                        MinTemp = Result.y
                        if MinTemp < Min:
                            Min = MinTemp

                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                elif Distance <= MaxRadius + RwReal(dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)

        for j in range(0, g_vecVisibleSectors.size()):
            pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
            Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
            BrushSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity
            RwV3d DatumPt, Result

            for i in range(0, VertNum):
                Distance = sqrtf( (pVList[i].x - Center.x) * (pVList[i].x - Center.x) + (pVList[i].z - Center.z) * (pVList[i].z - Center.z))

                if Distance <= MaxRadius:
                    DatumPt.x = pVList[i].x
                    DatumPt.z = pVList[i].z
                    pMgr.GetVertInMemory(DatumPt, Result)

                    if Result.y == Min:
                        continue

                    if (Result.y >= (Min - 4.0)) and (Result.y <= (Min + 4.0)):
                        TargetVertInfo: "sTARGET_VERT_INFO" = None
                        TargetVertInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                        TargetVertInfo.IdxVert = i
                        TargetVertInfo.ValHeight = Min
                        TargetVertInfo.ValHeight2Append = False
                        vecTargetVertInfo.push_back(TargetVertInfo)

                        continue

                    if (Result.y - 1.0) > Min:
                        TargetVertInfo: "sTARGET_VERT_INFO" = None
                        TargetVertInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                        TargetVertInfo.IdxVert = i
                        TargetVertInfo.ValHeight = -BrushSensitivity
                        TargetVertInfo.ValHeight2Append = True
                        vecTargetVertInfo.push_back(TargetVertInfo)

                        continue

        for j in range(0, vecTargetVertInfo.size()):
            CurTargetVertInfo = vecTargetVertInfo[j]
            pCurAtomic = CurTargetVertInfo.pNtlWorldSector.m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)

            RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)
                if CurTargetVertInfo.ValHeight2Append:
                    pVList[CurTargetVertInfo.IdxVert].y += CurTargetVertInfo.ValHeight
                else:
                    pVList[CurTargetVertInfo.IdxVert].y = CurTargetVertInfo.ValHeight
            RpGeometryUnlock(pCurAtomic.geometry)

            sphereBounding: "RwSphere" = None
            RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
            RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)

        pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

def UpdateTerrainPaletteJust(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_JUST:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        if not dGET_MOUSE().GetYMovementWithRate(10.0):
            return

        pMgr = dGETMGR()
        MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
        TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
        vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)

        for j in range(0, g_vecVisibleSectors.size()):
            pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            pPrelights = RpGeometryGetPreLightColors(pCurAtomic.geometry)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
            Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
            BrushSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity
            HemisphereHeightRate: "RwReal" = None
            Angle: "RwReal" = None
            Value: "RwReal" = None

            RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)

            for i in range(0, VertNum):
                Distance = sqrtf( (pVList[i].x - Center.x) * (pVList[i].x - Center.x) + (pVList[i].z - Center.z) * (pVList[i].z - Center.z))

                if Distance <= MaxRadius:
                    HemisphereHeightRate = (MaxRadius - Distance) / MaxRadius
                    Angle = 90.0 * HemisphereHeightRate
                    Value = BrushSensitivity * -dGET_MOUSE().GetYMovementWithRate(10.0) * sinf(D3DXToRadian(Angle))
                    pVList[i].y += Value

                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                elif Distance <= MaxRadius + RwReal(dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)

            RpGeometryUnlock(pCurAtomic.geometry)

            sphereBounding: "RwSphere" = None
            RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
            RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)

        pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

def UpdateTerrainPaletteSmooth(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_SMOOTH:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        pMgr = dGETMGR()
        MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
        TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
        vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)
        vector<sTARGET_VERT_INFO> vecTargetVertInfo; vecTargetVertInfo.reserve(MaxCurBrushTileNum)

        for j in range(0, g_vecVisibleSectors.size()):
            pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
            Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
            BrushSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity
            Average: "RwReal" = None
            Deviation: "RwReal" = None

            for i in range(0, VertNum):
                Distance = sqrtf( (pVList[i].x - Center.x) * (pVList[i].x - Center.x) + (pVList[i].z - Center.z) * (pVList[i].z - Center.z))

                if Distance <= MaxRadius:
                    #
                    # 3---2---1
                    # |       |
                    # 4  cur  0
                    # |       |
                    # 5---6---7
                    #
                    RwV3d DatumPt, Result[8]

                    # 0
                    DatumPt.x = pVList[i].x - dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z
                    pMgr.GetVertInMemory(DatumPt, Result[0])

                    # 1
                    DatumPt.x = pVList[i].x - dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z + dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[1])

                    # 2
                    DatumPt.x = pVList[i].x
                    DatumPt.z = pVList[i].z + dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[2])

                    # 3
                    DatumPt.x = pVList[i].x + dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z + dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[3])

                    # 4
                    DatumPt.x = pVList[i].x + dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z
                    pMgr.GetVertInMemory(DatumPt, Result[4])

                    # 5
                    DatumPt.x = pVList[i].x + dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z - dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[5])

                    # 6
                    DatumPt.x = pVList[i].x
                    DatumPt.z = pVList[i].z - dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[6])

                    # 7
                    DatumPt.x = pVList[i].x - dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z - dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[7])

                    Average = 0.0
                    for v in range(0, 8):
                        Average += Result[v].y
                    Average /= 8.0

                    #
                    # RwInt32 ValidCnt = 0;
                    # Average = 0.0f;
                    # for(int v = 0; v < 8; ++v)
                    # {
                    # float DistanceTmp = sqrtf(	(Result[v].x - Center.x) * (Result[v].x - Center.x) + (Result[v].z - Center.z) * (Result[v].z - Center.z));
                    #
                    # if(DistanceTmp <= MaxRadius)
                    # {
                    # ValidCnt++;
                    # Average += Result[v].y;
                    # }
                    # }
                    # Average /= static_cast<RwReal>(ValidCnt);

                    if Average > pVList[i].y:
                        Deviation = (Average - pVList[i].y)
                        Average = (BrushSensitivity / 10.0) * Deviation
                    elif Average < pVList[i].y:
                        Deviation = (pVList[i].y - Average)
                        Average = (BrushSensitivity / 10.0) * -Deviation
                    else:
                        Average = 0.0

                    TargetVertInfo: "sTARGET_VERT_INFO" = None
                    TargetVertInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertInfo.ValHeight = Average
                    TargetVertInfo.IdxVert = i
                    vecTargetVertInfo.push_back(TargetVertInfo)

                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                elif Distance <= MaxRadius + RwReal(dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)

        for j in range(0, vecTargetVertInfo.size()):
            CurTargetVertInfo = vecTargetVertInfo[j]
            pCurAtomic = CurTargetVertInfo.pNtlWorldSector.m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)

            RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)
                pVList[CurTargetVertInfo.IdxVert].y += CurTargetVertInfo.ValHeight
            RpGeometryUnlock(pCurAtomic.geometry)

            sphereBounding: "RwSphere" = None
            RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
            RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)

        pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

def UpdateTerrainPaletteStandardize(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_STANDARDIZE:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        pMgr = dGETMGR()
        MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
        TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
        vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)

        for j in range(0, g_vecVisibleSectors.size()):
            pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            pPrelights = RpGeometryGetPreLightColors(pCurAtomic.geometry)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
            Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
            BrushSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity

            RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)

            for i in range(0, VertNum):
                Distance = sqrtf( (pVList[i].x - Center.x) * (pVList[i].x - Center.x) + (pVList[i].z - Center.z) * (pVList[i].z - Center.z))

                if Distance <= MaxRadius:
                    SeaLevelHeight = 0.0

                    if pVList[i].y > SeaLevelHeight:
                        if -0.5 + pVList[i].y < SeaLevelHeight:
                            pVList[i].y = SeaLevelHeight
                        else:
                            pVList[i].y += -BrushSensitivity
                    elif pVList[i].y < SeaLevelHeight:
                        if 0.5 + pVList[i].y > SeaLevelHeight:
                            pVList[i].y = SeaLevelHeight
                        else:
                            pVList[i].y += BrushSensitivity

                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                elif Distance <= MaxRadius + RwReal(dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)

            RpGeometryUnlock(pCurAtomic.geometry)

            sphereBounding: "RwSphere" = None
            RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
            RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)

        pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

def UpdateTerrainPaletteRange(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_SMOOTH_RANGE:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        pMgr = dGETMGR()
        MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
        TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
        vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)
        vector<sTARGET_VERT_INFO> vecTargetVertInfo; vecTargetVertInfo.reserve(MaxCurBrushTileNum)

        for j in range(0, g_vecVisibleSectors.size()):
            pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
            Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile
            BrushSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity
            Average: "RwReal" = None
            Deviation: "RwReal" = None

            for i in range(0, VertNum):
                Distance = sqrtf( (pVList[i].x - Center.x) * (pVList[i].x - Center.x) + (pVList[i].z - Center.z) * (pVList[i].z - Center.z))

                if Distance <= MaxRadius:
                    #
                    # 3---2---1
                    # |       |
                    # 4  cur  0
                    # |       |
                    # 5---6---7
                    #
                    RwV3d DatumPt, Result[8]

                    # 0
                    DatumPt.x = pVList[i].x - dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z
                    pMgr.GetVertInMemory(DatumPt, Result[0])

                    # 1
                    DatumPt.x = pVList[i].x - dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z + dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[1])

                    # 2
                    DatumPt.x = pVList[i].x
                    DatumPt.z = pVList[i].z + dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[2])

                    # 3
                    DatumPt.x = pVList[i].x + dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z + dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[3])

                    # 4
                    DatumPt.x = pVList[i].x + dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z
                    pMgr.GetVertInMemory(DatumPt, Result[4])

                    # 5
                    DatumPt.x = pVList[i].x + dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z - dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[5])

                    # 6
                    DatumPt.x = pVList[i].x
                    DatumPt.z = pVList[i].z - dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[6])

                    # 7
                    DatumPt.x = pVList[i].x - dGET_WORLD_PARAM().WorldSectorTileSize
                    DatumPt.z = pVList[i].z - dGET_WORLD_PARAM().WorldSectorTileSize
                    pMgr.GetVertInMemory(DatumPt, Result[7])

                    ValidCnt = 0
                    Average = 0.0
                    for v in range(0, 8):
                        DistanceTmp = sqrtf( (Result[v].x - Center.x) * (Result[v].x - Center.x) + (Result[v].z - Center.z) * (Result[v].z - Center.z))

                        if DistanceTmp <= MaxRadius:
                            ValidCnt += 1
                            Average += Result[v].y
                    Average /= RwReal(ValidCnt)

                    if Average > pVList[i].y:
                        Deviation = (Average - pVList[i].y)
                        Average = (BrushSensitivity / 10.0) * Deviation
                    elif Average < pVList[i].y:
                        Deviation = (pVList[i].y - Average)
                        Average = (BrushSensitivity / 10.0) * -Deviation
                    else:
                        Average = 0.0

                    TargetVertInfo: "sTARGET_VERT_INFO" = None
                    TargetVertInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertInfo.ValHeight = Average
                    TargetVertInfo.IdxVert = i
                    vecTargetVertInfo.push_back(TargetVertInfo)

                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                elif Distance <= MaxRadius + RwReal(dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                    # set slope lighting
                    TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                    TargetVertSLInfo.IdxVert = i
                    vecTargetVertSLInfo.push_back(TargetVertSLInfo)

        for j in range(0, vecTargetVertInfo.size()):
            CurTargetVertInfo = vecTargetVertInfo[j]
            pCurAtomic = CurTargetVertInfo.pNtlWorldSector.m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)

            RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)
                pVList[CurTargetVertInfo.IdxVert].y += CurTargetVertInfo.ValHeight
            RpGeometryUnlock(pCurAtomic.geometry)

            sphereBounding: "RwSphere" = None
            RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
            RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)

        pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

def UpdateTerrainPaletteCustomizeE(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_CUSTOMIZE_E:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        pMgr = dGETMGR()
        MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
        TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
        vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)

        for j in range(0, g_vecVisibleSectors.size()):
            pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
            Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile

            RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)
                for i in range(0, VertNum):
                    Distance = sqrtf( (pVList[i].x - Center.x) * (pVList[i].x - Center.x) + (pVList[i].z - Center.z) * (pVList[i].z - Center.z))

                    if Distance <= MaxRadius:
                        pVList[i].y = dGETFRM().m_pTerrainPalette.GetCustomizeEnhancedData()

                        # set slope lighting
                        TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                        TargetVertSLInfo.IdxVert = i
                        vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                    elif Distance <= MaxRadius + (dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                        # set slope lighting
                        TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                        TargetVertSLInfo.IdxVert = i
                        vecTargetVertSLInfo.push_back(TargetVertSLInfo)
            RpGeometryUnlock(pCurAtomic.geometry)

            sphereBounding: "RwSphere" = None
            RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
            RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)

        pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)

def UpdateTerrainPaletteSlope(self) -> None:
    if dGET_TERRAIN_MODE() != eMEM_SLOPE:
        return

    if dGET_MOUSE().GetBehavior(MB_LBDN):
        pMgr = dGETMGR()
        MaxCurBrushTileNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum * 4
        TargetVertSLInfo: "sTARGET_VERT_SL_INFO" = None
        vector<sTARGET_VERT_SL_INFO> vecTargetVertSLInfo; vecTargetVertSLInfo.reserve(MaxCurBrushTileNum)

        Value = dGETFRM().m_pTerrainPalette.GetCustomizeEnhancedData()
        BrushSensitivity = dGET_WORLD_PARAM().ValHeightfieldSensitivity

        for j in range(0, g_vecVisibleSectors.size()):
            pCurAtomic = pMgr.m_pSectors[g_vecVisibleSectors[j]].m_pAtomic
            pVList = RpMorphTargetGetVertices(pCurAtomic.geometry.morphTarget)
            VertNum = RpGeometryGetNumVertices(pCurAtomic.geometry)
            Center = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
            MaxRadius = dGET_WORLD_PARAM().WorldSectorTileSize * dGET_WORLD_PARAM().NumBrushRadiusInTile

            RpGeometryLock(pCurAtomic.geometry, rpGEOMETRYLOCKVERTICES)
                for i in range(0, VertNum):
                    Distance = sqrtf( (pVList[i].x - Center.x) * (pVList[i].x - Center.x) + (pVList[i].z - Center.z) * (pVList[i].z - Center.z))

                    if Distance <= MaxRadius:
                        SrcHeight = dGET_POSITIVE_VALUE(pVList[i].y)
                        DstHeight = dGET_POSITIVE_VALUE(Value)

                        if SrcHeight < DstHeight:
                            if SrcHeight + BrushSensitivity > DstHeight:
                                SrcHeight = DstHeight
                            else:
                                SrcHeight += BrushSensitivity
                        elif SrcHeight > DstHeight:
                            if SrcHeight- BrushSensitivity < DstHeight:
                                SrcHeight = DstHeight
                            else:
                                SrcHeight -= BrushSensitivity

                        pVList[i].y = dGET_NEGATIVE_VALUE(SrcHeight)

                        # set slope lighting
                        TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                        TargetVertSLInfo.IdxVert = i
                        vecTargetVertSLInfo.push_back(TargetVertSLInfo)
                    elif Distance <= MaxRadius + (dGET_WORLD_PARAM().WorldSectorTileSize * 2):
                        # set slope lighting
                        TargetVertSLInfo.pNtlWorldSector = pMgr.m_pSectors[g_vecVisibleSectors[j]]
                        TargetVertSLInfo.IdxVert = i
                        vecTargetVertSLInfo.push_back(TargetVertSLInfo)
            RpGeometryUnlock(pCurAtomic.geometry)

            sphereBounding: "RwSphere" = None
            RpMorphTargetCalcBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)
            RpMorphTargetSetBoundingSphere(pCurAtomic.geometry.morphTarget, sphereBounding)

        pMgr.OnSetSlopeLighting(vecTargetVertSLInfo)
