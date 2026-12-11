# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/ShoreLineIOHandler.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/ShoreLineIOHandler.cpp` (848 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from ShoreLineIOHandler import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from NtlWEDoc import *  # noqa: F403 (it is fine)
from NtlApplication import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlWorldSector import *  # noqa: F403 (it is fine)
from NtlWorldField import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldBrushCircle import *  # noqa: F403 (it is fine)
from NtlWorldBrushRectangle import *  # noqa: F403 (it is fine)
from NtlWorldBrushController import *  # noqa: F403 (it is fine)
from NtlWorldMouse import *  # noqa: F403 (it is fine)
from ProgressWnd import *  # noqa: F403 (it is fine)
from NtlWorldSLManger import *  # noqa: F403 (it is fine)
from PaletteTerrain import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from AppConfigManager import *  # noqa: F403 (it is fine)
from NtlCoreUtil import *  # noqa: F403 (it is fine)
from NtlWorldBrushTile import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from PaletteNMProp import *  # noqa: F403 (it is fine)
from NtlWorldEntityPreview import *  # noqa: F403 (it is fine)
from ntlsharedtype import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from ShoreLineAGenerator import *  # noqa: F403 (it is fine)
from ShoreLinePGenerator import *  # noqa: F403 (it is fine)
from ShoreLineCP import *  # noqa: F403 (it is fine)
from NtlPLShoreLineProp import *  # noqa: F403 (it is fine)
from NtlPLShoreLine import *  # noqa: F403 (it is fine)


def __init__(self):
    m_Mode = eSLM_IDLE_MODE
    m_pBrushSelector = None
    m_pSLAGen = None
    m_pSLPGen = None
    m_pSnapMarker = None

def __del__(self):
    Delete()

def Delete(self) -> "VOID":
    for i in range(0, m_vecSelectedSector.size()):
        GetSceneManager().DeleteEntity(m_vecSelectedSector[i])
    m_vecSelectedSector.clear()

    NTL_DELETE(m_pBrushSelector)
    NTL_DELETE(m_pSLAGen)
    NTL_DELETE(m_pSLPGen)
    NTL_DELETE(m_pSnapMarker)

    m_Mode = eSLM_IDLE_MODE

def IntersectionWaterTriCB(self, _pIntersection, _pCollTriangle, _Distance, _pData) -> "RpCollisionTriangle":
    pNtlWorldCollisionInfo = sNtlWorldCollisionInfo(_pData)

    if _Distance < pNtlWorldCollisionInfo.fDist:
        pNtlWorldCollisionInfo.fDist = _Distance
        pNtlWorldCollisionInfo.IsCollidedAtSectors = True
        pNtlWorldCollisionInfo.RayIntersectionPt4Terrain.x = _pIntersection.t.line.start.x + _Distance * (_pIntersection.t.line.end.x - _pIntersection.t.line.start.x)
        pNtlWorldCollisionInfo.RayIntersectionPt4Terrain.y = _pIntersection.t.line.start.y + _Distance * (_pIntersection.t.line.end.y - _pIntersection.t.line.start.y)
        pNtlWorldCollisionInfo.RayIntersectionPt4Terrain.z = _pIntersection.t.line.start.z + _Distance * (_pIntersection.t.line.end.z - _pIntersection.t.line.start.z)

    return _pCollTriangle

def PickWater(self, _PickPos) -> "RwBool":
    pMgr = dGETMGR()
    pFields = CNtlWorldField(pMgr.GetFields())
    SPos: "RwV3d" = None
    RwInt32 l, m
    SectorSPos: "RwV3d" = None
    SectorIdx: "RwInt32" = None

    # collision param. definition
    NtlWorldCollisionInfo: "sNtlWorldCollisionInfo" = None
    NtlWorldCollisionInfo.IsCollidedAtSectors = False
    NtlWorldCollisionInfo.fDist = RwRealMAXVAL

    ScreenPos: "RwV2d" = None
    ScreenPos.x = dGET_MOUSE().GetPosClicked().x
    ScreenPos.y = dGET_MOUSE().GetPosClicked().y

    cameraRay: "RwLine" = None
    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, cameraRay, ScreenPos)

    for i in range(0, 49):
        CurFieldIdx = pMgr.m_Fields7x7[1][i]
        if CurFieldIdx == -1:
            continue

        SPos = pFields[CurFieldIdx].GetSPos()

        while True:  # was: for(l = (int)SPos.z; l < (int)SPos.z + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(m = (int)SPos.x; m < (int)SPos.x + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
                SectorSPos.x = m
                SectorSPos.z = l
                SectorIdx = pMgr.GetSectorIdx(SectorSPos)

                if SectorIdx == -1:
                    continue

                pCurAtomic = pMgr.m_pSectors[SectorIdx].m_pWater ? pMgr.m_pSectors[SectorIdx].m_pWater._pAtom : None
                if pCurAtomic:
                    TempIS: "RpIntersection" = None
                    TempIS.t.line.start = cameraRay.start
                    TempIS.t.line.end = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
                    TempIS.type = rpINTERSECTLINE

                    RpAtomicForAllIntersections(pCurAtomic, TempIS, IntersectionWaterTriCB, NtlWorldCollisionInfo)

    if NtlWorldCollisionInfo.IsCollidedAtSectors:
        CamPt = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
        Cam2T = CNtlMath.MathRwV3dSquaredLength(&(dGET_COLLISION_INFO().RayIntersectionPt4Terrain - CamPt))
        Cam2W = CNtlMath.MathRwV3dSquaredLength(&(NtlWorldCollisionInfo.RayIntersectionPt4Terrain - CamPt))

        if Cam2W < Cam2T:
            _PickPos = NtlWorldCollisionInfo.RayIntersectionPt4Terrain
        else:
            _PickPos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

        return True

    return False

def OnSLM_IDLE(self) -> "VOID":
    pMgr = dGETMGR()

    if dGET_MOUSE().GetLBOnce():
        pSLProp = CNtlPLShoreLineProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE))
        if pSLProp.GetCurType() == eST_NOTHING:
            AfxMessageBox("please select scripts")
            return

        # select sectors
        if dKEY(DIK_LMENU):
            m_Mode = eSLM_PICK_MODE
            OnSLM_PICK()
        elif dKEY(DIK_LCONTROL):
            OnSLM_DSCM()
        else:
            m_Mode = eSLM_PGEN_MODE

            SCP: "sSHORELINE_CREATE_PARAM" = None

            if dKEY(DIK_LSHIFT):
                RwV3d SSnap, ESnap
                if m_pSLPGen.GetSnapVert(dGET_COLLISION_INFO().RayIntersectionPt4Terrain, SSnap, ESnap):
                    SCP._Snap = True
                    SCP._SSnap = SSnap
                    SCP._ESnap = ESnap
                    SCP._Pos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

                    # we don't need pick water here

                    CreateShoreLinePGenerator(SCP)
                else:
                    AfxMessageBox("There're no shoreline client meshes for snapping around here.", MB_OK)
                    m_Mode = eSLM_IDLE_MODE
            else:
                SCP._Snap = False
                SCP._Pos = dGET_COLLISION_INFO().RayIntersectionPt4Terrain

                PickPos: "RwV3d" = None
                if PickWater(PickPos):
                    PickPos.y += dHEIGHT_GAP
                    SCP._Pos = PickPos

                CreateShoreLinePGenerator(SCP)

            return

def OnSLM_PICK(self) -> "VOID":
    pMgr = dGETMGR()

    # handle height only for client meshes
    if dKEY(DIK_PGDN):
        SetHeightClientMesh(-dHEIGHT_MOVE_LEN)
    elif dKEY(DIK_PGUP):
        SetHeightClientMesh(dHEIGHT_MOVE_LEN)

    # delete client mesh
    if dOKEY(DIK_DELETE):
        if AfxMessageBox("Are you sure?", MB_YESNO) == IDNO:
            return

        if m_vecSelectedSector.size():
            while True:  # was: for(unsigned int p = 0; p < m_vecSelectedSector.size(); ++p)  TODO(snake): figure out what this loop does
                SectorIdx = pMgr.GetSectorIdx(m_vecSelectedSector[p].GetPosition())

                if pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine:
                    GetSceneManager().DeleteEntity(pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine)
                    pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine = None

                GetSceneManager().DeleteEntity(m_vecSelectedSector[p])
            m_vecSelectedSector.clear()

            m_Mode = eSLM_IDLE_MODE

        return

    # cancel selecting
    if dOKEY(DIK_SPACE):
        if m_vecSelectedSector.size():
            while True:  # was: for(unsigned int p = 0; p < m_vecSelectedSector.size(); ++p)  TODO(snake): figure out what this loop does
                SectorIdx = pMgr.GetSectorIdx(m_vecSelectedSector[p].GetPosition())
                GetSceneManager().DeleteEntity(m_vecSelectedSector[p])

            m_vecSelectedSector.clear()

            m_Mode = eSLM_IDLE_MODE

        return

    if dKEY(DIK_LMENU):
        # create
        if dGET_MOUSE().GetLBUp():
            if m_pBrushSelector:
                pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushSelector.GetController())

                OldPosS = pCurBrush.GetPosS()
                PosS = pCurBrush.GetPosS()
                PosE = pCurBrush.GetPosE()
                FPosS: "RwV3d" = None
                FPosE: "RwV3d" = None

                if PosS.x <= PosE.x:
                    FPosS.x = PosS.x
                    FPosE.x = PosE.x
                else:
                    FPosS.x = PosE.x
                    FPosE.x = PosS.x

                if PosS.z <= PosE.z:
                    FPosS.z = PosS.z
                    FPosE.z = PosE.z
                else:
                    FPosS.z = PosE.z
                    FPosE.z = PosS.z

                PosS = FPosS
                PosE = FPosE

                vecTmpSectorIdx: "vector<RwInt32>" = None

                while True:  # was: for(RwReal i = PosS.z; i < PosE.z; i += dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
                    while True:  # was: for(RwReal j = PosS.x; j < PosE.x; j += dGET_WORLD_PARAM()->WorldSectorTileSize)  TODO(snake): figure out what this loop does
                        TmpPos: "RwV3d" = None
                        TmpPos.x = j
                        TmpPos.z = i
                        TmpPos.y = pMgr.GetWorldSectorHeight(TmpPos)
                        Idx = int(pMgr.GetSectorIdx(TmpPos))

                        Flag = False
                        while True:  # was: for(unsigned int b = 0; b < vecTmpSectorIdx.size(); ++b)  TODO(snake): figure out what this loop does
                            if vecTmpSectorIdx[b] == Idx:
                                Flag = True
                                break

                        if not Flag:
                            vecTmpSectorIdx.push_back(Idx)

                while True:  # was: for(unsigned int k = 0; k < vecTmpSectorIdx.size(); ++k)  TODO(snake): figure out what this loop does
                    TmpPos: "RwV3d" = None
                    TmpPos.x = pMgr.CNtlWorldSectorManager.m_pSectors[vecTmpSectorIdx[k]].DatumPoint.x
                    TmpPos.z = pMgr.CNtlWorldSectorManager.m_pSectors[vecTmpSectorIdx[k]].DatumPoint.z
                    TmpPos.y = pMgr.GetWorldSectorHeight(TmpPos)

                    PLEntityCreateParam: "SPLEntityCreateParam" = None
                    PLEntityCreateParam.pPos = TmpPos

                    pNtlPLObject = CNtlPLObject(GetSceneManager().CreateEntity(PLENTITY_OBJECT, "TEXT_WAVE", PLEntityCreateParam))
                    DBO_ASSERT(pNtlPLObject, "Entity create failed.")

                    pNtlPLObject.SetFadeEnable(False)
                    m_vecSelectedSector.push_back(pNtlPLObject)

                vecTmpSectorIdx.clear()

                NTL_DELETE(m_pBrushSelector)

        # creating
        if dGET_MOUSE().GetLBOnce():
            if not m_pBrushSelector:
                while True:  # was: for(unsigned int p = 0; p < m_vecSelectedSector.size(); ++p)  TODO(snake): figure out what this loop does
                    GetSceneManager().DeleteEntity(m_vecSelectedSector[p])
                m_vecSelectedSector.clear()

                m_pBrushSelector = NTL_NEW CNtlWorldBrush

                pController = CNtlWB_Rectangle<CNtlWorldFieldManager>(eNBT_RECTANGLE, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
                m_pBrushSelector.SetController(pController)

                pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushSelector.GetController())
                pCurBrush.SetPosS(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)

        # dragging
        if dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
            pCurBrush = reinterpret_cast<CNtlWB_Rectangle<CNtlWorldFieldManager>*>(m_pBrushSelector.GetController())
            pCurBrush.SetPosE(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)

def OnSLM_AGEN(self) -> "VOID":
    pMgr = dGETMGR()

def OnSLM_PGEN(self) -> "VOID":
    pMgr = dGETMGR()

    # 1. create client mesh
    if dOKEY(DIK_RETURN):
        if AfxMessageBox("Would you like to create?", MB_YESNO) == IDYES:
            CreateClientMesh()

            m_Mode = eSLM_IDLE_MODE
            NTL_DELETE(m_pSLPGen)

            return

    if m_pSLPGen:
        m_pSLPGen.Update()

        if dOKEY(DIK_BACK):
            m_Mode = eSLM_IDLE_MODE
            NTL_DELETE(m_pSLPGen)

def DeleteClientMeshPoly(self, _pSLEntity) -> "VOID":
    ScreenPos: "RwV2d" = None
    ScreenPos.x = dGET_MOUSE().GetPosClicked().x
    ScreenPos.y = dGET_MOUSE().GetPosClicked().y

    cameraRay: "RwLine" = None
    RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, cameraRay, ScreenPos)

    RwV3d RwRayDir, RayDeltha
    RwV3dSubMacro(RwRayDir, cameraRay.end, cameraRay.start)
    RwV3dSubMacro(RayDeltha, dGET_COLLISION_INFO().RayIntersectionPt4Terrain, cameraRay.start)

    pVB = _pSLEntity.GetVB()
    nVN = _pSLEntity.GetVN()
    TmpDist: "RwReal" = None

    while True:  # was: for(RwInt32 i = 0; i < nVN; i += 6)  TODO(snake): figure out what this loop does
        if RtIntersectionLineTriangle(cameraRay.start, RayDeltha, pVB[i + 0].objVertex, pVB[i + 1].objVertex, pVB[i + 2].objVertex, TmpDist) or RtIntersectionLineTriangle(cameraRay.start, RayDeltha, pVB[i + 3].objVertex, pVB[i + 4].objVertex, pVB[i + 5].objVertex, TmpDist):
            _pSLEntity.Delete(i)

            return

def OnSLM_DSCM(self) -> "VOID":
    pMgr = dGETMGR()
    pFields = CNtlWorldField(pMgr.GetFields())
    SPos: "RwV3d" = None
    RwInt32 l, m
    SectorSPos: "RwV3d" = None
    SectorIdx: "RwInt32" = None

    for i in range(0, 49):
        CurFieldIdx = pMgr.m_Fields7x7[1][i]
        if CurFieldIdx == -1:
            continue

        SPos = pFields[CurFieldIdx].GetSPos()

        while True:  # was: for(l = (int)SPos.z; l < (int)SPos.z + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
            while True:  # was: for(m = (int)SPos.x; m < (int)SPos.x + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
                SectorSPos.x = m
                SectorSPos.z = l
                SectorIdx = pMgr.GetSectorIdx(SectorSPos)

                if SectorIdx == -1:
                    continue

                if pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine:
                    pSLEntity = CNtlPLShoreLine(pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine)

                    DeleteClientMeshPoly(pSLEntity)

                    if not pSLEntity.GetVN():
                        GetSceneManager().DeleteEntity(pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine)
                        pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine = None

def CreateShoreLinePGenerator(self, _sSCP) -> "VOID":
    NTL_DELETE(m_pSLAGen)

    if _sSCP._Snap:
        m_pSLPGen = NTL_NEW CShoreLinePGenerator(_sSCP._SSnap, _sSCP._ESnap)
    else:
        m_pSLPGen = NTL_NEW CShoreLinePGenerator(_sSCP._Pos)

def CreateShoreLineAGenerator(self) -> "VOID":
    pass  # TODO(snake): port the rest of this

def DeleteClientMesh(self, SectorIdx) -> "VOID":
    pass  # TODO(snake): port the rest of this


def InsertClientMesh(self, _SectorIdx, _pIm3DVertex, _Size) -> "RwBool":
    pMgr = dGETMGR()
    pNtlPLSL: "CNtlPLShoreLine" = None

    if not pMgr.m_pSectors[_SectorIdx].m_pNtlPLEntityShoreLine:
        PLEntityCreateParam: "SPLEntityCreateParam" = None
        Pos: "RwV3d" = None

        Pos.x = pMgr.m_pSectors[_SectorIdx].DatumPoint.x
        Pos.y = pMgr.m_pSectors[_SectorIdx].DatumPoint.y
        Pos.z = pMgr.m_pSectors[_SectorIdx].DatumPoint.z
        PLEntityCreateParam.pPos = Pos

        pMgr.m_pSectors[_SectorIdx].m_pNtlPLEntityShoreLine = CNtlPLShoreLine(GetSceneManager().CreateEntity(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE, PLEntityCreateParam))
        DBO_ASSERT(pMgr.m_pSectors[_SectorIdx].m_pNtlPLEntityShoreLine, "Entity create failed.")

    pNtlPLSL = CNtlPLShoreLine(pMgr.m_pSectors[_SectorIdx].m_pNtlPLEntityShoreLine)

    # get current script name
    pSLProp = CNtlPLShoreLineProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE))
    KeyName = [None] * 32  # was RwChar[32]

    match pSLProp.GetCurType():
        case eST_UV_SINGLE:
            strcpy_s(KeyName, 32, pSLProp.GetUVSContainer().m_KeyName)
        break

        case eST_UV_DUAL:
            strcpy_s(KeyName, 32, pSLProp.GetUVDContainer().m_KeyName)
        break

        case eST_SEQUENCE:
            strcpy_s(KeyName, 32, pSLProp.GetSeqContainer().m_KeyName)
        break

    return pNtlPLSL.Insert(_pIm3DVertex, _Size, KeyName)

def CreateClientMesh(self) -> "VOID":
    pMgr = dGETMGR()
    pFields = CNtlWorldField(pMgr.GetFields())
    pSLProp = CNtlPLShoreLineProp(CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_SHORELINE, NTL_PLEN_SHORELINE))
    Size = 0.0

    list.iterator The = m_pSLPGen.SLCP_BEGIN()
    list.iterator TheLast = m_pSLPGen.SLCP_END(); TheLast -= 1
    list.iterator SThe, EThe

    while The != m_pSLPGen.SLCP_END():
        SThe = The
        EThe = The
        EThe += 1

        if EThe == TheLast:
            break


        pCP = (*The)

        # set size, textures
        match pSLProp.GetCurType():
            case eST_UV_SINGLE:
                Size = pSLProp.GetUVSContainer().m_Size
            break

            case eST_UV_DUAL:
                Size = pSLProp.GetUVDContainer().m_Size
            break

            case eST_SEQUENCE:
                Size = pSLProp.GetSeqContainer().m_Size
            break

            case eST_NOTHING:
                DBO_TRACE(False, "CShoreLineIOHandler::CreateClientMesh, eST_NOTHING")
                return
            break

        # define vertices and create geometries
        Pos0: "RwV3d" = None
        Pos1: "RwV3d" = None
        Pos2: "RwV3d" = None
        Pos3: "RwV3d" = None

        Pos2 = CShoreLineCP(*SThe).m_pCPUIObj.GetPosition()
        Pos3 = Pos2
        RwV3dIncrementScaled(Pos3, CShoreLineCP(*SThe).m_Nml, Size)

        Pos0 = CShoreLineCP(*EThe).m_pCPUIObj.GetPosition()
        Pos1 = Pos0
        RwV3dIncrementScaled(Pos1, CShoreLineCP(*EThe).m_Nml, Size)


        # decide current sector index
        Mid = (Pos0 + Pos1 + Pos2 + Pos3) / 4.0
        SectorIdx = pMgr.CNtlWorldSectorManager.GetSectorIdx(Mid)

        if SectorIdx == -1:
            DBO_TRACE(False, "CShoreLineIOHandler::CreateClientMesh, invalid sector index.")
            return

        #
        # In case of the right
        #
        # 1----3
        # |  / |
        # | /  |
        # 0----2
        #
        # (1, 0, 3), (3, 0, 2)
        #
        #
        # In case of the left
        #
        # 0----2
        # |  / |
        # | /  |
        # 1----3
        #
        # (0, 1, 2), (2, 1, 3)
        #

        Vert = [None] * 6  # was RwIm3DVertex[6]

        if m_pSLPGen.m_IsLeft:
            RwIm3DVertexSetU(Vert[0], 0.0)
            RwIm3DVertexSetV(Vert[0], 1.0)
            RwIm3DVertexSetU(Vert[1], 0.0)
            RwIm3DVertexSetV(Vert[1], 0.0)
            RwIm3DVertexSetU(Vert[2], 1.0)
            RwIm3DVertexSetV(Vert[2], 1.0)
            RwIm3DVertexSetRGBA(Vert[0], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(Vert[1], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(Vert[2], 255, 255, 255, 255)
            RwIm3DVertexSetPos(Vert[0], Pos0.x, Pos0.y, Pos0.z)
            RwIm3DVertexSetPos(Vert[1], Pos1.x, Pos1.y, Pos1.z)
            RwIm3DVertexSetPos(Vert[2], Pos2.x, Pos2.y, Pos2.z)

            RwIm3DVertexSetU(Vert[3], 1.0)
            RwIm3DVertexSetV(Vert[3], 1.0)
            RwIm3DVertexSetU(Vert[4], 0.0)
            RwIm3DVertexSetV(Vert[4], 0.0)
            RwIm3DVertexSetU(Vert[5], 1.0)
            RwIm3DVertexSetV(Vert[5], 0.0)
            RwIm3DVertexSetRGBA(Vert[3], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(Vert[4], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(Vert[5], 255, 255, 255, 255)
            RwIm3DVertexSetPos(Vert[3], Pos2.x, Pos2.y, Pos2.z)
            RwIm3DVertexSetPos(Vert[4], Pos1.x, Pos1.y, Pos1.z)
            RwIm3DVertexSetPos(Vert[5], Pos3.x, Pos3.y, Pos3.z)

            # insert sector shoreline polygons
            if not InsertClientMesh(SectorIdx, Vert, 6):
                AfxMessageBox("different script type of shoreline already exists.", MB_OK)
                return
        else:
            RwIm3DVertexSetU(Vert[0], 0.0)
            RwIm3DVertexSetV(Vert[0], 0.0)
            RwIm3DVertexSetU(Vert[1], 0.0)
            RwIm3DVertexSetV(Vert[1], 1.0)
            RwIm3DVertexSetU(Vert[2], 1.0)
            RwIm3DVertexSetV(Vert[2], 0.0)
            RwIm3DVertexSetRGBA(Vert[0], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(Vert[1], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(Vert[2], 255, 255, 255, 255)
            RwIm3DVertexSetPos(Vert[0], Pos1.x, Pos1.y, Pos1.z)
            RwIm3DVertexSetPos(Vert[1], Pos0.x, Pos0.y, Pos0.z)
            RwIm3DVertexSetPos(Vert[2], Pos3.x, Pos3.y, Pos3.z)

            RwIm3DVertexSetU(Vert[3], 1.0)
            RwIm3DVertexSetV(Vert[3], 0.0)
            RwIm3DVertexSetU(Vert[4], 0.0)
            RwIm3DVertexSetV(Vert[4], 1.0)
            RwIm3DVertexSetU(Vert[5], 1.0)
            RwIm3DVertexSetV(Vert[5], 1.0)
            RwIm3DVertexSetRGBA(Vert[3], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(Vert[4], 255, 255, 255, 255)
            RwIm3DVertexSetRGBA(Vert[5], 255, 255, 255, 255)
            RwIm3DVertexSetPos(Vert[3], Pos3.x, Pos3.y, Pos3.z)
            RwIm3DVertexSetPos(Vert[4], Pos0.x, Pos0.y, Pos0.z)
            RwIm3DVertexSetPos(Vert[5], Pos2.x, Pos2.y, Pos2.z)

            # insert sector shoreline polygons
            if not InsertClientMesh(SectorIdx, Vert, 6):
                AfxMessageBox("different script type of shoreline already exists.", MB_OK)
                return

        The += 1

def SetHeightClientMesh(self, _Value, _AddFlag=True*/) -> "VOID":
    pMgr = dGETMGR()

    if m_vecSelectedSector.size():
        while True:  # was: for(unsigned int p = 0; p < m_vecSelectedSector.size(); ++p)  TODO(snake): figure out what this loop does
            SectorIdx = pMgr.GetSectorIdx(m_vecSelectedSector[p].GetPosition())

            if pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine:
                pVB = CNtlPLShoreLine(pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine).GetVB()
                nVN = CNtlPLShoreLine(pMgr.m_pSectors[SectorIdx].m_pNtlPLEntityShoreLine).GetVN()

                for i in range(0, nVN):
                    if _AddFlag:
                        pVB[i].objVertex.y += _Value
                    else:
                        pVB[i].objVertex.y = _Value

def SetHeight(self, _Value, _AddFlag=True*/) -> "VOID":
    if m_pSLPGen:
        m_pSLPGen.SetHeight(_Value, _AddFlag)

def Update(self) -> "VOID":
    match m_Mode:
        case eSLM_IDLE_MODE:
            OnSLM_IDLE()
            break
        case eSLM_PICK_MODE:
            OnSLM_PICK()
            break
        case eSLM_AGEN_MODE:
            OnSLM_AGEN()
            break
        case eSLM_PGEN_MODE:
            OnSLM_PGEN()
            break

def Render(self) -> "VOID":
    if m_pBrushSelector:
        m_pBrushSelector.Render()

    if m_pSLPGen:
        m_pSLPGen.Render()
