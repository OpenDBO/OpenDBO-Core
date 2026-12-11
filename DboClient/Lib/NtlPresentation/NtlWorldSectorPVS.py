# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlWorldSectorPVS.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlWorldSectorPVS.cpp` (562 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlWorldSectorPVS import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from ntlworldinterface import *  # noqa: F403 (it is fine)
from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldBrushLine import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Base import *  # noqa: F403 (it is fine)
from NtlPLOccluder_Quad import *  # noqa: F403 (it is fine)

# Static members
RwImage* CNtlWorldSectorPVS.m_pPVSAreaFilter = None
RwInt32 CNtlWorldSectorPVS.m_LockedPVSSector = -999

# Constants for readability and maintainability
PVS_LAYER_HEIGHT_INCREMENT = 10.0
PVS_SECTOR_TEST_RANGE = 2  # Reduced range for occluder testing
PVS_CLOSEST_NEIGHBOR_THRESHOLD = 1.41421356  # sqrt(2) for sector distance

def __init__(self):
    m_Visibility = True
    m_pVisibilityNeighbor = None
    m_pPVSAreaFilter = None

def __del__(self):
    if m_pPVSAreaFilter:
        RwImageDestroy(m_pPVSAreaFilter)
        m_pPVSAreaFilter = None
    NTL_DELETE(m_pVisibilityNeighbor)

def SetVisibilityNeighbor(self, _VisibilityNeighbor) -> "VOID":
    NTL_DELETE(m_pVisibilityNeighbor)

    m_pVisibilityNeighbor = NTL_NEW BYTE[dPVS_TOT_CELL_CNT * dPVS_LAYER_CNT]
    if not m_pVisibilityNeighbor:
        return

    CopyMemory(m_pVisibilityNeighbor, _VisibilityNeighbor, len(BYTE) * dPVS_TOT_CELL_CNT * dPVS_LAYER_CNT)

def SetVisibility(self, _SectorIdx, _Visible) -> "VOID":
    if _SectorIdx < 0:
        return

    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()


    bCulled = not _Visible

    # Doodads (ornaments)
    NumDoodads = RwInt32(pFMgr.m_pSectors[_SectorIdx].m_vecNtlPLEntityOrnament.size())
    for j in range(0, NumDoodads):
        pObjTmp = CNtlPLObject(pFMgr.m_pSectors[_SectorIdx].m_vecNtlPLEntityOrnament[j])
        pProperty = pObjTmp.GetProperty()
        if not pProperty.GetApplyPVS():
            continue
        pObjTmp.SetCullFlags(NTL_PLEFLAG_CULLED_PVS, bCulled)

    # Effects
    NumEffects = RwInt32(pFMgr.m_pSectors[_SectorIdx].m_vecNtlPLEntityEffect.size())
    for j in range(0, NumEffects):
        pFMgr.m_pSectors[_SectorIdx].m_vecNtlPLEntityEffect[j].SetCullFlags(NTL_PLEFLAG_CULLED_PVS, bCulled)

    # Decals
    NumDecals = RwInt32(pFMgr.m_pSectors[_SectorIdx].m_vecNtlPLEntityDecal.size())
    for j in range(0, NumDecals):
        pFMgr.m_pSectors[_SectorIdx].m_vecNtlPLEntityDecal[j].SetCullFlags(NTL_PLEFLAG_CULLED_PVS, bCulled)

    # Shoreline
    if pFMgr.m_pSectors[_SectorIdx].m_pNtlPLEntityShoreLine:
        pFMgr.m_pSectors[_SectorIdx].m_pNtlPLEntityShoreLine.SetCullFlags(NTL_PLEFLAG_CULLED_PVS, bCulled)

    # Terrain & water
    m_Visibility = _Visible

def GetVisibilityNeighbor(self, _NeighborIdx, _iLayer) -> "RwInt32":
    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    if CNtlPLGlobal.m_iCurrentPVSLayer >= 0:
        _iLayer = CNtlPLGlobal.m_iCurrentPVSLayer
    # #endif

    if _NeighborIdx < 0 or _NeighborIdx >= dPVS_TOT_CELL_CNT or _iLayer < 0 or _iLayer >= dPVS_LAYER_CNT:
        return 0

    return m_pVisibilityNeighbor[_NeighborIdx + dPVS_TOT_CELL_CNT * _iLayer]

def TestPVS(self, _SrcSecIdx, _DstSecIdx, _CurArrayIdx, fEpsilsonHeight) -> "RwBool":
    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    if not pFMgr or _SrcSecIdx < 0 or _DstSecIdx < 0:
        return False

    # Sector midpoints and starting positions
    RwV3d srcMidPos, dstMidPos
    CNtlMath.MathRwV3dAssign(srcMidPos, pFMgr.m_pSectors[_SrcSecIdx].DatumPoint.x, pFMgr.m_pSectors[_SrcSecIdx].DatumPoint.y, pFMgr.m_pSectors[_SrcSecIdx].DatumPoint.z)
    CNtlMath.MathRwV3dAssign(dstMidPos, pFMgr.m_pSectors[_DstSecIdx].DatumPoint.x, pFMgr.m_pSectors[_DstSecIdx].DatumPoint.y, pFMgr.m_pSectors[_DstSecIdx].DatumPoint.z)

    RwV3d srcStartPos, dstStartPos
    srcStartPos.x = srcMidPos.x - dGET_WORLD_PARAM().WorldSectorSize / 2.0
    srcStartPos.z = srcMidPos.z - dGET_WORLD_PARAM().WorldSectorSize / 2.0
    dstStartPos.x = dstMidPos.x - dGET_WORLD_PARAM().WorldSectorSize / 2.0
    dstStartPos.z = dstMidPos.z - dGET_WORLD_PARAM().WorldSectorSize / 2.0

    # Sample only key points (center and corners) for performance
    sectorSize = dGET_WORLD_PARAM().WorldSectorSize
    halfSize = sectorSize / 2.0
    srcPoints = [  # initializer list, now a list
        ,  # Center
        ,  # Bottom-left
        ,  # Bottom-right
        ,  # Top-left
        ,  # Top-right
        ]
    dstPoints = [  # initializer list, now a list
        ,  # Center
        ,  # Bottom-left
        ,  # Bottom-right
        ,  # Top-left
        ,  # Top-right
        ]

    # Layer-specific height offsets and results
    layerEpsilonHeights = [None] * dPVS_LAYER_CNT  # was RwReal[dPVS_LAYER_CNT]
    layerTestResults = [None] * dPVS_LAYER_CNT  # was RwBool[dPVS_LAYER_CNT]
    while True:  # was: for(RwInt32 iLayerCnt = dPVS_LAYER_CNT - 1; iLayerCnt >= 0; --iLayerCnt)  TODO(snake): figure out what this loop does
        layerEpsilonHeights[iLayerCnt] = fEpsilsonHeight + (iLayerCnt * PVS_LAYER_HEIGHT_INCREMENT)
        layerTestResults[iLayerCnt] = True

    # Test visibility between sampled points
    for srcIdx in range(0, 5):
        curSrcVert = srcPoints[srcIdx]
        pFMgr.GetHeight(curSrcVert)
        curSrcSecIdx = pFMgr.GetSectorIdx(curSrcVert)
        if curSrcSecIdx == -1:
            continue

        for dstIdx in range(0, 5):
            curDstVert = dstPoints[dstIdx]
            pFMgr.GetHeight(curDstVert)
            curDstSecIdx = pFMgr.GetSectorIdx(curDstVert)
            if curDstSecIdx == -1:
                continue

            curDir: "RwV3d" = None
            RwV3dSubMacro(curDir, curDstVert, curSrcVert)
            finDist = RwV3dLength(curDir)
            RwV3dNormalize(curDir, curDir)

            curDist = 0.0
            curTestCnt = 1

            layerOccluded = [ False ]
            allClear = True

            # Line-of-sight test
            while curDist < finDist:
                curPosVert = curSrcVert
                RwV3dIncrementScaled(curPosVert, curDir, RwReal(dPVS_LINE_TEST_EXTENT) * curTestCnt)
                curDist = RwV3dLength(&(curPosVert - curSrcVert))

                pFMgr.GetHeight(curPosVert)
                curPosSecIdx = pFMgr.GetSectorIdx(curPosVert)

                if curPosSecIdx == curSrcSecIdx or curPosSecIdx == curDstSecIdx:
                    curTestCnt += 1
                    continue

                lastTestPVS = False
                allClear = True
                for iLayerCnt in range(0, dPVS_LAYER_CNT):
                    if layerTestResults[iLayerCnt] and not layerOccluded[iLayerCnt]:
                        if lastTestPVS:
                            layerOccluded[iLayerCnt] = lastTestPVS
                        elif curPosVert.y > curDstVert.y + layerEpsilonHeights[iLayerCnt] and curPosVert.y > curSrcVert.y + fEpsilsonHeight + layerEpsilonHeights[iLayerCnt]:
                            layerOccluded[iLayerCnt] = lastTestPVS = True
                        else:
                            allClear = False

                if allClear:
                    break

                curTestCnt += 1

            # Occluder test for nearby sectors only
            lastTestOcc = False
            for iLayerCnt in range(0, dPVS_LAYER_CNT):
                if lastTestOcc:
                    layerOccluded[iLayerCnt] = lastTestOcc
                    continue

                if layerTestResults[iLayerCnt] and not layerOccluded[iLayerCnt]:
                    curSrcVertOcc = curSrcVert
                    curSrcVertOcc.y += layerEpsilonHeights[iLayerCnt]
                    curDstVertOcc = curDstVert
                    curDstVertOcc.y += layerEpsilonHeights[iLayerCnt]

                    for i in range(-PVS_SECTOR_TEST_RANGE, PVS_SECTOR_TEST_RANGE + 1):
                        for j in range(-PVS_SECTOR_TEST_RANGE, PVS_SECTOR_TEST_RANGE + 1):
                            vTemp: "RwV3d" = None
                            vTemp.x = srcMidPos.x + j * dGET_WORLD_PARAM().WorldSectorSize
                            vTemp.z = srcMidPos.z + i * dGET_WORLD_PARAM().WorldSectorSize
                            iIndex = pFMgr.GetSectorIdx(vTemp)

                            if iIndex == -1 or iIndex == curSrcSecIdx or iIndex == curDstSecIdx:
                                continue

                            pSector = &pFMgr.m_pSectors[iIndex]
                            for k in range(0, int(pSector.m_vecNtlPLEntityOccluder_Quad.size())):
                                pOccluder = CNtlPLOccluder_Base(pSector.m_vecNtlPLEntityOccluder_Quad[k])
                                if pOccluder.IsOccluderFuncFlag(EPLOCCLUDER_FUNC_PVS) and pOccluder.PVSTest(curSrcVertOcc, curDstVertOcc):
                                    layerOccluded[iLayerCnt] = lastTestOcc = True
                                    break
                            if lastTestOcc:
                                break
                        if lastTestOcc:
                            break

            # Update layer test results
            allFailed = True
            for iLayerCnt in range(0, dPVS_LAYER_CNT):
                if not layerOccluded[iLayerCnt]:
                    layerTestResults[iLayerCnt] = False
                else:
                    allFailed = False
            if allFailed:
                return False

    # Update visibility neighbor array
    for iLayerCnt in range(0, dPVS_LAYER_CNT):
        m_pVisibilityNeighbor[_CurArrayIdx + (iLayerCnt * dPVS_TOT_CELL_CNT)] = layerTestResults[iLayerCnt] ? 0 : 1

    return True

def CreatePVS(self, _SectorIdx, fEpsilsonHeight) -> "VOID":
    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    if not pFMgr or _SectorIdx < 0:
        return

    DestroyPVS(_SectorIdx)

    m_Visibility = True
    m_pVisibilityNeighbor = NTL_NEW BYTE[dPVS_TOT_CELL_CNT * dPVS_LAYER_CNT]
    if not m_pVisibilityNeighbor:
        return

    # Initialize all neighbors as visible
    tmpCnt = dPVS_TOT_CELL_CNT * dPVS_LAYER_CNT
    while tmpCnt -= 1:
        m_pVisibilityNeighbor[tmpCnt] = 1

    pos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(pos, pFMgr.m_pSectors[_SectorIdx].DatumPoint.x, pFMgr.m_pSectors[_SectorIdx].DatumPoint.y, pFMgr.m_pSectors[_SectorIdx].DatumPoint.z)

    cellCnt = dPVS_SECTOR_EXTENT_CNT * 2 + 1
    startPos: "RwV3d" = None
    startPos.x = pos.x - (dPVS_SECTOR_EXTENT_CNT * dGET_WORLD_PARAM().WorldSectorSize)
    startPos.z = pos.z - (dPVS_SECTOR_EXTENT_CNT * dGET_WORLD_PARAM().WorldSectorSize)

    closestDistThreshold = (dGET_WORLD_PARAM().WorldSectorSize / 2.0) * PVS_CLOSEST_NEIGHBOR_THRESHOLD

    for i in range(0, cellCnt):
        for j in range(0, cellCnt):
            curSectorPos: "RwV3d" = None
            curSectorPos.x = startPos.x + j * dGET_WORLD_PARAM().WorldSectorSize
            curSectorPos.z = startPos.z + i * dGET_WORLD_PARAM().WorldSectorSize
            curSectorIdx = pFMgr.GetSectorIdx(curSectorPos)
            curArrayIdx = i * cellCnt + j

            if curSectorIdx == -1 or curSectorIdx == _SectorIdx:
                for iLayerCnt in range(0, dPVS_LAYER_CNT):
                    m_pVisibilityNeighbor[curArrayIdx + (iLayerCnt * dPVS_TOT_CELL_CNT)] = 1
                continue

            curTmp: "RwV3d" = None
            CNtlMath.MathRwV3dAssign(curTmp, pFMgr.m_pSectors[curSectorIdx].DatumPoint.x, pFMgr.m_pSectors[curSectorIdx].DatumPoint.y, pFMgr.m_pSectors[curSectorIdx].DatumPoint.z)
            curNeighborSecDist = RwV3dLength(&(pos - curTmp))
            if curNeighborSecDist < closestDistThreshold:
                for iLayerCnt in range(0, dPVS_LAYER_CNT):
                    m_pVisibilityNeighbor[curArrayIdx + (iLayerCnt * dPVS_TOT_CELL_CNT)] = 1
                continue

            TestPVS(_SectorIdx, curSectorIdx, curArrayIdx, fEpsilsonHeight)

def DestroyPVS(self, _SectorIdx) -> "VOID":
    m_Visibility = True
    NTL_DELETE(m_pVisibilityNeighbor)

def SetPVSAreaFilter(self, _pPVSAreaFilter) -> "VOID":
    if m_pPVSAreaFilter:
        RwImageDestroy(m_pPVSAreaFilter)
        m_pPVSAreaFilter = None
    if _pPVSAreaFilter:
        m_pPVSAreaFilter = _pPVSAreaFilter

def GetPVSAreaTotNum(self) -> "RwInt32":
    if not m_pPVSAreaFilter:
        return -1

    texelCnt = m_pPVSAreaFilter.width
    pBits = RwImageGetPixels(m_pPVSAreaFilter)
    totPVSAreaCnt = 0

    for i in range(0, texelCnt * texelCnt):
        texel = pBits[i]
        rgba: "RwRGBA" = None
        rgba.red = ((texel & 0x000000ff) >> 0)
        rgba.green = ((texel & 0x0000ff00) >> 8)
        rgba.blue = ((texel & 0x00ff0000) >> 16)
        rgba.alpha = ((texel & 0xff000000) >> 24)

        if rgba.red == 0 and rgba.green == 0 and rgba.blue == 0:
            totPVSAreaCnt += 1

    return totPVSAreaCnt

def GetPVSAppliedNeighborSectorNum(self, _CurSectorIdx, _iLayer) -> "RwInt32":
    # #ifdef dNTL_WORLD_TOOL_MODE
    if CNtlPLGlobal.m_iCurrentPVSLayer >= 0:
        _iLayer = CNtlPLGlobal.m_iCurrentPVSLayer
    # #endif

    if _CurSectorIdx < 0 or not m_pVisibilityNeighbor or _iLayer < 0 or _iLayer >= dPVS_LAYER_CNT:
        return 0

    retCnt = 0
    for i in range(0, dPVS_TOT_CELL_CNT):
        if not m_pVisibilityNeighbor[i + (_iLayer * dPVS_TOT_CELL_CNT)]:
            retCnt += 1

    return retCnt

def GetPVSAreaSectorArray(self, _vecPVSAreaSectorArray) -> "RwBool":
    if not m_pPVSAreaFilter:
        return False

    _vecPVSAreaSectorArray.clear()

    texelCnt = m_pPVSAreaFilter.width
    pBits = RwImageGetPixels(m_pPVSAreaFilter)
    pFieldMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    curFieldSecIdx = [None] * 4  # was RwInt32[4]

    for i in range(0, texelCnt * texelCnt):
        texel = pBits[i]
        rgba: "RwRGBA" = None
        rgba.red = ((texel & 0x000000ff) >> 0)
        rgba.green = ((texel & 0x0000ff00) >> 8)
        rgba.blue = ((texel & 0x00ff0000) >> 16)
        rgba.alpha = ((texel & 0xff000000) >> 24)

        if rgba.red or rgba.green or rgba.blue:
            continue

        pFieldMgr.GetFieldSectorIndices(texelCnt * texelCnt - 1 - i, curFieldSecIdx)
        _vecPVSAreaSectorArray.push_back(curFieldSecIdx[0])
        _vecPVSAreaSectorArray.push_back(curFieldSecIdx[1])
        _vecPVSAreaSectorArray.push_back(curFieldSecIdx[2])
        _vecPVSAreaSectorArray.push_back(curFieldSecIdx[3])

    return True

def RenderLockingGuideLine(self) -> "VOID":
    if not CNtlWorldObjVisionAnalyzer.GetInstance().GetCheck(eNWOVA_PVS_LOCKING) or GetSceneManager().GetActiveWorldType() != AW_HEGITHFIELD:
        return

    pFMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()


    BeginD3DLineState()
    RwD3D9SetFVF(D3DFVF_LINE3D)

    mIdentity: "D3DXMATRIXA16" = None
    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_WORLD, mIdentity)

    midPos = pFMgr.m_pSectors[m_LockedPVSSector].DatumPoint
    midPosRw: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(midPosRw, midPos.x, midPos.y, midPos.z)
    midPos.y = pFMgr.GetWorldSectorHeight(midPosRw)

    brushLine = [None] * 2  # was sLINE3D[2]
    halfSize = dGET_WORLD_PARAM().WorldSectorSize / 2.0
    farPlaneHeight = dGET_WORLD_PARAM().WorldFarPlane

    # Draw corner lines (blue)
    offsets = [  # initializer list, now a list
        ,  # Bottom-left
        ,  # Bottom-right
        ,  # Top-right
        ,  # Top-left
        ]

    for i in range(0, 4):
        brushLine[0].Col = 0xff0000ff  # Blue
        brushLine[1].Col = 0xff0000ff
        brushLine[0].Pos = midPos
        brushLine[0].Pos.x += offsets[i].x
        brushLine[0].Pos.z += offsets[i].z
        temp = [ brushLine[0].Pos.x, 0.0, brushLine[0].Pos.z ]
        brushLine[0].Pos.y = pFMgr.GetWorldSectorHeight(temp)
        brushLine[1].Pos = brushLine[0].Pos
        brushLine[1].Pos.y += farPlaneHeight
        RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, brushLine, len(sLINE3D))

    # Draw center line (red)
    brushLine[0].Col = 0xffff0000  # Red
    brushLine[1].Col = 0xffff0000
    brushLine[0].Pos = midPos
    brushLine[1].Pos = brushLine[0].Pos
    brushLine[1].Pos.y += farPlaneHeight
    RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, brushLine, len(sLINE3D))

    EndD3DLineState()
