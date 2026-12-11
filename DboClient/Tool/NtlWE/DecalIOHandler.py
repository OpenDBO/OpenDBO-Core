# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/DecalIOHandler.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/DecalIOHandler.cpp` (751 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from DecalIOHandler import *  # noqa: F403 (it is fine)
from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlWe import *  # noqa: F403 (it is fine)
from PaletteDecalDlg import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlWorldBrush import *  # noqa: F403 (it is fine)
from NtlWorldBrushRectangleInDetail import *  # noqa: F403 (it is fine)
from NtlEffectDefine import *  # noqa: F403 (it is fine)
from NtlPLDecalVolume import *  # noqa: F403 (it is fine)
from NtlPLEntity import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)

using str
import string  # surely this is on PyPI


def __init__(self):
    m_Mode = eDEM_IDLE_MODE
    m_pNtlPLEntity = None
    m_pRectInDetailBrush = None
    m_pRectInDetailBrushSelecter = None

def __del__(self):
    if m_pNtlPLEntity:
        GetSceneManager().DeleteEntity(m_pNtlPLEntity)

    if m_pRectInDetailBrush:
        NTL_DELETE(m_pRectInDetailBrush)

    if m_pRectInDetailBrushSelecter:
        NTL_DELETE(m_pRectInDetailBrushSelecter)

def On_DEM_IDLE(self) -> "VOID":
    pMgr = dGETMGR()
    pFields = CNtlWorldField(pMgr.GetFields())

    if not dKEY(DIK_LCONTROL):
        # create dragging
        if dGET_MOUSE().GetLBUp():
            if m_pRectInDetailBrush:
                pCurBrush = reinterpret_cast<CNtlWB_RectangleInDetail<CNtlWorldFieldManager>*>(m_pRectInDetailBrush.GetController())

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

                if dKEY(DIK_SPACE) and m_pNtlPLEntity:
                    # get a decal user pointer
                    m_pRectInDetailBrush.SetUP(m_pNtlPLEntity)

                    # create a final decal entity
                    CurPos = m_pNtlPLEntity.GetPosition()
                    pMgr.m_pSectors[pMgr.GetSectorIdx(CurPos)].InsertIn2World(m_pNtlPLEntity, 4)

                    # feedback to the UI dialog
                    dGETFRM().m_pDecalPalette.Refresh(CNtlPLWorldDecal(m_pNtlPLEntity))

                    m_pNtlPLEntity = None

                    # create a selection brush from the dummy brush using pointer swapping
                    m_pRectInDetailBrushSelecter = m_pRectInDetailBrush
                    m_pRectInDetailBrush = None

                # cancel the current dummy entity
                if m_pNtlPLEntity:
                    GetSceneManager().DeleteEntity(m_pNtlPLEntity)
                    m_pNtlPLEntity = None

                # delete brush
                NTL_DELETE(m_pRectInDetailBrush)

                if dKEY(DIK_SPACE):
                    m_Mode = eDEM_EDIT_MODE

                    return

        if dGET_MOUSE().GetLBOnce():
            if not m_pRectInDetailBrush:
                m_pRectInDetailBrush = NTL_NEW CNtlWorldBrush
                pController = NTL_NEW CNtlWB_RectangleInDetail<CNtlWorldFieldManager>(eNBT_RECTANGLE_IN_DETAIL, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
                m_pRectInDetailBrush.SetController(pController)

                pCurBrush = reinterpret_cast<CNtlWB_RectangleInDetail<CNtlWorldFieldManager>*>(m_pRectInDetailBrush.GetController())
                pCurBrush.SetPosS(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)

            if m_pRectInDetailBrushSelecter:
                NTL_DELETE(m_pRectInDetailBrushSelecter)

        if dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
            if m_pRectInDetailBrush:
                pCurBrush = reinterpret_cast<CNtlWB_RectangleInDetail<CNtlWorldFieldManager>*>(m_pRectInDetailBrush.GetController())
                pCurBrush.SetPosE(dGET_COLLISION_INFO().RayIntersectionPt4Terrain)

                if m_pNtlPLEntity:
                    GetSceneManager().DeleteEntity(m_pNtlPLEntity)
                    m_pNtlPLEntity = None

                # get a current decal prop. param.
                sDecalPropParam = dGETFRM().m_pDecalPalette.GetDecalParam()

                # run-time create decals
                PosS = pCurBrush.GetPosS()
                PosE = pCurBrush.GetPosE()

                Param: "SPLDecalCreateParam" = None
                Param.pTexName = sDecalPropParam._TexName
                Param.pTexPath = ".\\Texture\\NtlWe\\Decal\\"

                # should be different size
                Width = fabs((PosS.x - PosE.x) / 2.0)
                Height = fabs((PosS.z - PosE.z) / 2.0)
                if Width > Height:
                    Param.fIntersectionRadius = Width
                else:
                    Param.fIntersectionRadius = Height

                Param.vSize.x = fabs(PosS.x - PosE.x)
                Param.vSize.z = fabs(PosS.z - PosE.z)
                Param.fScale = sDecalPropParam._TexScale
                Param.fVisibleSquaredDist = sDecalPropParam._VisibilityDist * sDecalPropParam._VisibilityDist
                Param.eDecalType = DECAL_TERRAIN

                CurTexName = Param.pTexName
                string W_Prefix("w_")
                string C_Prefix("c_")

                if -1 == CurTexName.find_first_of(W_Prefix) and -1 == CurTexName.find_first_of(C_Prefix):
                    DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")
                else:
                    IdxWPrefix = CurTexName.find_first_of(W_Prefix)
                    IdxCPrefix = CurTexName.find_first_of(C_Prefix)

                    if not IdxWPrefix:
                        Param.rwWrapType = rwTEXTUREADDRESSWRAP
                    elif not IdxCPrefix:
                        Param.rwWrapType = rwTEXTUREADDRESSCLAMP
                    else:
                        DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")

                if sDecalPropParam._DecalMode == 0:
                    Param.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD
                elif sDecalPropParam._DecalMode == 1:
                    Param.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT
                elif sDecalPropParam._DecalMode == 2:
                    Param.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD | E_FLAG_DECAL_RENDER_OBJECT
                elif sDecalPropParam._DecalMode == 3:
                    Param.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT | E_FLAG_DECAL_WATER

                m_pNtlPLEntity = CNtlPLWorldDecal(GetSceneManager().CreateEntity(PLENTITY_DECAL, "NULL", Param))
                DBO_ASSERT(m_pNtlPLEntity, "Entity create failed.")

                pNtlPLWorldDecal = CNtlPLWorldDecal(m_pNtlPLEntity)
                pNtlPLWorldDecal.SetRotate(sDecalPropParam._TexAngle)
                pNtlPLWorldDecal.SetColor(sDecalPropParam._RGBA.red, sDecalPropParam._RGBA.green, sDecalPropParam._RGBA.blue)
                pNtlPLWorldDecal.SetAlpha(sDecalPropParam._RGBA.alpha)
                pNtlPLWorldDecal.SetAlphaBlend(True, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)
                pNtlPLWorldDecal.SetName(sDecalPropParam._TexName)

                if sDecalPropParam._UVAniCheck:
                    if sDecalPropParam._UVAniPatternIdx == 0:
                        EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
                        EmitterUVAnim.vDir.x = 0.0
                        EmitterUVAnim.vDir.y = 0.0
                        EmitterUVAnim.vDir.z = 1.0
                        EmitterUVAnim.fVelocity = sDecalPropParam._UVAniSpeed
                        EmitterUVAnim.fMaxOffset = 0.0
                        pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
                    elif sDecalPropParam._UVAniPatternIdx == 1:
                        EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
                        EmitterUVAnim.vDir.x = 0.0
                        EmitterUVAnim.vDir.y = 0.0
                        EmitterUVAnim.vDir.z = 1.0
                        EmitterUVAnim.fVelocity = sDecalPropParam._UVAniSpeed
                        EmitterUVAnim.fMaxOffset = sDecalPropParam._UVAniOffset
                        pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
                    elif sDecalPropParam._UVAniPatternIdx == 2:
                        pNtlPLWorldDecal.Set2DRoateAction(sDecalPropParam._UVAniOffset, sDecalPropParam._UVAniSpeed)
                    elif sDecalPropParam._UVAniPatternIdx == 3:
                        pNtlPLWorldDecal.SetSizeAction(sDecalPropParam._TexScale, sDecalPropParam._UVAniOffset, sDecalPropParam._UVAniSpeed)

                MidPos: "RwV3d" = None
                MidPos.x = (PosS.x - PosE.x) / 2.0 + PosE.x
                MidPos.z = (PosS.z - PosE.z) / 2.0 + PosE.z
                MidPos.y = pMgr.GetWorldSectorHeight(MidPos)

                pNtlPLWorldDecal.SetPosition(MidPos)
    else:
        # pick decals
        if dGET_MOUSE().GetLBOnce():
            for i in range(0, 49):
                CurFieldIdx = pMgr.m_Fields7x7[1][i]

                if CurFieldIdx == -1:
                    continue

                SPos = pFields[CurFieldIdx].GetSPos()
                SectorSPos: "RwV3d" = None
                SectorIdx: "RwInt32" = None
                int l, m
                k: "RwUInt32" = None
                pCurNtlWorldSector: "CNtlWorldSector" = None

                while True:  # was: for(l = (int)SPos.z; l < (int)SPos.z + dGET_WORLD_PARAM()->WorldFieldSize; l += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
                    while True:  # was: for(m = (int)SPos.x; m < (int)SPos.x + dGET_WORLD_PARAM()->WorldFieldSize; m += dGET_WORLD_PARAM()->WorldSectorSize)  TODO(snake): figure out what this loop does
                        SectorSPos.x = m
                        SectorSPos.z = l
                        SectorIdx = pMgr.GetSectorIdx(SectorSPos)
                        pCurNtlWorldSector = pMgr.m_pSectors[SectorIdx]

                        # collision test between a camera ray and decals
                        for k in range(0, pCurNtlWorldSector.m_vecNtlPLEntityDecal.size()):
                            pNtlPLWorldDecal = CNtlPLWorldDecal(pCurNtlWorldSector.m_vecNtlPLEntityDecal[k])
                            CurSize = pNtlPLWorldDecal.GetSize()
                            CurPos = pNtlPLWorldDecal.GetPosition()
                            RwV3d SPos, EPos, SBottom, ETop
                            RwV3d Poly0[3], Poly1[3]

                            CurHalfSize: "RwV3d" = None
                            CurHalfSize.x = CurSize.x / 2.0
                            CurHalfSize.z = CurSize.z / 2.0
                            SPos.x = CurPos.x + CurHalfSize.x
                            SPos.z = CurPos.z + CurHalfSize.z
                            SPos.y = pMgr.GetWorldSectorHeight(SPos)
                            EPos.x = CurPos.x - CurHalfSize.x
                            EPos.z = CurPos.z - CurHalfSize.z
                            EPos.y = pMgr.GetWorldSectorHeight(EPos)
                            SBottom.x = SPos.x
                            SBottom.z = EPos.z
                            SBottom.y = pMgr.GetWorldSectorHeight(SBottom)
                            ETop.x = EPos.x
                            ETop.z = SPos.z
                            ETop.y = pMgr.GetWorldSectorHeight(ETop)

                            #
                            # [S]
                            #  0----2
                            #  |  / |
                            #  | /  |
                            #  1----3
                            #      [E]
                            #
                            # (0, 1, 2), (2, 1, 3)
                            #
                            Poly0[0] = SPos
                            Poly0[1] = SBottom
                            Poly0[2] = ETop
                            Poly1[0] = ETop
                            Poly1[1] = SBottom
                            Poly1[2] = EPos

                            # Find unit ray vector
                            ScreenPos: "RwV2d" = None
                            ScreenPos.x = dGET_MOUSE().GetPosClicked().x
                            ScreenPos.y = dGET_MOUSE().GetPosClicked().y

                            cameraRay: "RwLine" = None
                            RwCameraCalcPixelRay(CNtlPLGlobal.m_RwCamera, cameraRay, ScreenPos)

                            RwV3d RwRayDir, RayDeltha
                            RwV3dSubMacro(RwRayDir, cameraRay.end, cameraRay.start)

                            IncIntersection = dGET_COLLISION_INFO().RayIntersectionPt4Terrain
                            RwV3dIncrementScaled(IncIntersection, RwRayDir, 1000.0)
                            RwV3dSubMacro(RayDeltha, IncIntersection, cameraRay.start)

                            ResultDist: "RwReal" = None
                            Picked = False
                            _CurDist = RwRealMAXVAL

                            if RtIntersectionLineTriangle(cameraRay.start, RayDeltha, Poly0[0], Poly0[1], Poly0[2], ResultDist) or RtIntersectionLineTriangle(cameraRay.start, RayDeltha, Poly1[0], Poly1[1], Poly1[2], ResultDist):
                                # picked results
                                if not m_pRectInDetailBrushSelecter:
                                    m_pRectInDetailBrushSelecter = NTL_NEW CNtlWorldBrush
                                    pController = NTL_NEW CNtlWB_RectangleInDetail<CNtlWorldFieldManager>(eNBT_RECTANGLE_IN_DETAIL, pMgr, CNtlWorldFieldManager.GetWorldSectorHeight)
                                    m_pRectInDetailBrushSelecter.SetController(pController)

                                m_pRectInDetailBrushSelecter.SetUP(pNtlPLWorldDecal)

                                pCurBrush = reinterpret_cast<CNtlWB_RectangleInDetail<CNtlWorldFieldManager>*>(m_pRectInDetailBrushSelecter.GetController())
                                pCurBrush.SetPosS(SPos)
                                pCurBrush.SetPosE(EPos)

                                # feedback to the UI dialog
                                dGETFRM().m_pDecalPalette.Refresh(pNtlPLWorldDecal)

                                m_Mode = eDEM_EDIT_MODE

                                return

def On_DEM_EDIT(self) -> "VOID":
    pMgr = dGETMGR()

    # idle mode
    if dGET_MOUSE().GetLBOnce() and not dKEY(DIK_LSHIFT) and not dKEY(DIK_RSHIFT) and not dKEY(DIK_V):
        On_DEM_IDLE()

        m_Mode = eDEM_IDLE_MODE

        return

    # cancel selecting
    if dKEY(DIK_ESCAPE):
        if m_pRectInDetailBrushSelecter:
            NTL_DELETE(m_pRectInDetailBrushSelecter)

            m_Mode = eDEM_IDLE_MODE

            return

    # delete
    if dOKEY(DIK_DELETE):
        if m_pRectInDetailBrushSelecter:
            pCurEntity = CNtlPLEntity(m_pRectInDetailBrushSelecter.GetUP())
            Pos = pCurEntity.GetPosition()
            SectorIdx = pMgr.GetSectorIdx(Pos)

            # delete entities
            pMgr.m_pSectors[SectorIdx].DeleteEntity(pCurEntity, 4)
            GetSceneManager().DeleteEntity(pCurEntity)
            pCurEntity = None

            # delete brushes
            NTL_DELETE(m_pRectInDetailBrushSelecter)

            # back to the idle handler
            m_Mode = eDEM_IDLE_MODE
            return

    # translate
    if dKEY(DIK_LSHIFT) and dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
        if m_pRectInDetailBrushSelecter:
            DistX = dGET_MOUSE().GetXMovementWithRate(10.0)
            DistY = dGET_MOUSE().GetYMovementWithRate(10.0)

            pCameraFrame = RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)
            pM = RwFrameGetMatrix(pCameraFrame)
            pRight = RwMatrixGetRight(pM)
            pUp = RwMatrixGetUp(pM)
            pAt = RwMatrixGetAt(pM)
            RwV3d vFront, vRight

            CNtlMath.MathRwV3dAssign(vFront, pAt.x, 0.0, pAt.z)
            CNtlMath.MathRwV3dAssign(vRight, pRight.x, 0.0, pRight.z)
            RwV3dNormalize(vFront, vFront)
            RwV3dNormalize(vRight, vRight)

            pNtlPLDecal = CNtlPLWorldDecal(m_pRectInDetailBrushSelecter.GetUP())
            PosCur = pNtlPLDecal.GetPosition()

            # delete from the previous field
            CurSectorIdx = pMgr.GetSectorIdx(PosCur)
            if CurSectorIdx != -1:
                pMgr.m_pSectors[CurSectorIdx].DeleteEntity(CNtlPLEntity(pNtlPLDecal), 4)

            # transform
            RwV3dIncrementScaled(PosCur, vFront, -DistY)
            RwV3dIncrementScaled(PosCur, vRight, -DistX)
            pNtlPLDecal.SetPosition(PosCur)

            # create into the new field
            CurSectorIdx = pMgr.GetSectorIdx(PosCur)
            pMgr.m_pSectors[CurSectorIdx].InsertIn2World(CNtlPLEntity(pNtlPLDecal), 4)

            # move brush
            RwV3d SPos, EPos
            CurHalfSize: "RwV3d" = None
            CurSize = pNtlPLDecal.GetSize()
            CurHalfSize.x = CurSize.x / 2.0
            CurHalfSize.z = CurSize.z / 2.0
            SPos.x = PosCur.x + CurHalfSize.x
            SPos.z = PosCur.z + CurHalfSize.z
            SPos.y = pMgr.GetWorldSectorHeight(SPos)
            EPos.x = PosCur.x - CurHalfSize.x
            EPos.z = PosCur.z - CurHalfSize.z
            EPos.y = pMgr.GetWorldSectorHeight(EPos)

            pCurBrush = reinterpret_cast<CNtlWB_RectangleInDetail<CNtlWorldFieldManager>*>(m_pRectInDetailBrushSelecter.GetController())
            pCurBrush.SetPosS(SPos)
            pCurBrush.SetPosE(EPos)

    # rotate
    if dKEY(DIK_V) and dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
        if m_pRectInDetailBrushSelecter:
            DistX = dGET_MOUSE().GetXMovementWithRate(10.0)
            DistY = dGET_MOUSE().GetYMovementWithRate(10.0)

            pNtlPLCurDecal = CNtlPLWorldDecal(m_pRectInDetailBrushSelecter.GetUP())
            Rotate = pNtlPLCurDecal.GetRotate()

            Rotate -= DistX
            pNtlPLCurDecal.SetRotate(Rotate)

    # scale
    if dKEY(DIK_RSHIFT) and dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
        if m_pRectInDetailBrushSelecter:
            DistX = dGET_MOUSE().GetXMovementWithRate(10.0)
            DistY = dGET_MOUSE().GetYMovementWithRate(10.0)

            pNtlPLCurDecal = CNtlPLWorldDecal(m_pRectInDetailBrushSelecter.GetUP())
            Scale = pNtlPLCurDecal.GetBaseScale()

            Scale -= DistY
            CLAMP(Scale, 0.0, 20.0)
            pNtlPLCurDecal.SetScale(Scale)

def ApplyDecalPropParam(self, _DecalPropParam) -> "VOID":
    if m_pRectInDetailBrushSelecter:
        pMgr = dGETMGR()
        pNtlPLCurDecal = CNtlPLWorldDecal(m_pRectInDetailBrushSelecter.GetUP())
        PosCur = pNtlPLCurDecal.GetPosition()
        Param: "SPLDecalCreateParam" = None

        # delete previous decals
        pMgr.m_pSectors[pMgr.GetSectorIdx(PosCur)].DeleteEntity(CNtlPLEntity(pNtlPLCurDecal), 4)
        GetSceneManager().DeleteEntity(CNtlPLEntity(pNtlPLCurDecal))
        pNtlPLCurDecal = None

        # create new decals
        Param.pTexName = _DecalPropParam._TexName
        Param.pTexPath = ".\\Texture\\NtlWe\\Decal\\"

        # should be different size
        Width = _DecalPropParam._SizeX
        Height = _DecalPropParam._SizeZ
        if Width > Height:
            Param.fIntersectionRadius = Width
        else:
            Param.fIntersectionRadius = Height

        Param.vSize.x = Width
        Param.vSize.z = Height
        Param.fScale = _DecalPropParam._TexScale
        Param.fVisibleSquaredDist = _DecalPropParam._VisibilityDist * _DecalPropParam._VisibilityDist
        Param.eDecalType = DECAL_TERRAIN

        CurTexName = _DecalPropParam._TexName
        string W_Prefix("w_")
        string C_Prefix("c_")

        if -1 == CurTexName.find_first_of(W_Prefix) and -1 == CurTexName.find_first_of(C_Prefix):
            DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")
        else:
            IdxWPrefix = CurTexName.find_first_of(W_Prefix)
            IdxCPrefix = CurTexName.find_first_of(C_Prefix)

            if not IdxWPrefix:
                Param.rwWrapType = rwTEXTUREADDRESSWRAP
            elif not IdxCPrefix:
                Param.rwWrapType = rwTEXTUREADDRESSCLAMP
            else:
                DBO_TRACE(False, "Decal textures should've got prefix; w_, c_")

        if _DecalPropParam._DecalMode == 0:
            Param.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD
        elif _DecalPropParam._DecalMode == 1:
            Param.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT
        elif _DecalPropParam._DecalMode == 2:
            Param.nFlagEffect = E_FLAG_DECAL_RENDER_WORLD | E_FLAG_DECAL_RENDER_OBJECT
        elif _DecalPropParam._DecalMode == 3:
            Param.nFlagEffect = E_FLAG_DECAL_RENDER_OBJECT | E_FLAG_DECAL_WATER

        pNewEntity = GetSceneManager().CreateEntity(PLENTITY_DECAL, "NULL", Param)
        DBO_ASSERT(pNewEntity, "Entity create failed.")

        m_pRectInDetailBrushSelecter.SetUP(VOID(pNewEntity))
        pMgr.m_pSectors[pMgr.GetSectorIdx(PosCur)].InsertIn2World(pNewEntity, 4)

        pNtlPLWorldDecal = CNtlPLWorldDecal(pNewEntity)
        pNtlPLWorldDecal.SetRotate(_DecalPropParam._TexAngle)
        pNtlPLWorldDecal.SetColor(_DecalPropParam._RGBA.red, _DecalPropParam._RGBA.green, _DecalPropParam._RGBA.blue)
        pNtlPLWorldDecal.SetAlpha(_DecalPropParam._RGBA.alpha)
        pNtlPLWorldDecal.SetAlphaBlend(True, rwBLENDSRCALPHA, rwBLENDINVSRCALPHA)
        pNtlPLWorldDecal.SetPosition(PosCur)
        pNtlPLWorldDecal.SetName(Param.pTexName)

        if _DecalPropParam._UVAniCheck:
            if _DecalPropParam._UVAniPatternIdx == 0:
                EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
                EmitterUVAnim.vDir.x = 0.0
                EmitterUVAnim.vDir.y = 0.0
                EmitterUVAnim.vDir.z = 1.0
                EmitterUVAnim.fVelocity = _DecalPropParam._UVAniSpeed
                EmitterUVAnim.fMaxOffset = 0.0
                pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
            elif _DecalPropParam._UVAniPatternIdx == 1:
                EmitterUVAnim: "SNtlPrtStdEmitterPrtUVAnim" = None
                EmitterUVAnim.vDir.x = 0.0
                EmitterUVAnim.vDir.y = 0.0
                EmitterUVAnim.vDir.z = 1.0
                EmitterUVAnim.fVelocity = _DecalPropParam._UVAniSpeed
                EmitterUVAnim.fMaxOffset = _DecalPropParam._UVAniOffset
                pNtlPLWorldDecal.SetUVAnimAction(EmitterUVAnim)
            elif _DecalPropParam._UVAniPatternIdx == 2:
                pNtlPLWorldDecal.Set2DRoateAction(_DecalPropParam._UVAniOffset, _DecalPropParam._UVAniSpeed)
            elif _DecalPropParam._UVAniPatternIdx == 3:
                pNtlPLWorldDecal.SetSizeAction(_DecalPropParam._TexScale, _DecalPropParam._UVAniOffset, _DecalPropParam._UVAniSpeed)

        # retain the selected rectangles
        pCurBrush = reinterpret_cast<CNtlWB_RectangleInDetail<CNtlWorldFieldManager>*>(m_pRectInDetailBrushSelecter.GetController())

        RwV3d SPos, EPos
        SPos.x = PosCur.x + _DecalPropParam._SizeX / 2.0
        SPos.z = PosCur.z + _DecalPropParam._SizeZ / 2.0
        EPos.x = PosCur.x - _DecalPropParam._SizeX / 2.0
        EPos.z = PosCur.z - _DecalPropParam._SizeZ / 2.0
        pCurBrush.SetPosS(SPos)
        pCurBrush.SetPosE(EPos)

        # retain the current picking mode
        m_Mode = eDEM_EDIT_MODE

        return

def Delete(self) -> "VOID":
    if m_pNtlPLEntity:
        GetSceneManager().DeleteEntity(m_pNtlPLEntity)
        m_pNtlPLEntity = None

    NTL_DELETE(m_pRectInDetailBrush)
    NTL_DELETE(m_pRectInDetailBrushSelecter)

    m_Mode = eDEM_IDLE_MODE

def Update(self) -> "VOID":
    match m_Mode:
        case eDEM_IDLE_MODE:
            On_DEM_IDLE()
            break
        case eDEM_EDIT_MODE:
            On_DEM_EDIT()
            break

def RenderText(self, _pCharset, LenWindowWidth, LenWindowHeight) -> "VOID":
    if m_pRectInDetailBrushSelecter:
        pCurEntity = CNtlPLEntity(m_pRectInDetailBrushSelecter.GetUP())
        Pos = pCurEntity.GetPosition()
        caption = [None] * 128  # was RwChar[128]

        v2dPoint: "RwV3d" = None
        pMatView = RwCameraGetViewMatrix(CNtlPLGlobal.m_RwCamera)
        RwV3dTransformPoints(v2dPoint, Pos, 1, pMatView)
        v2dPoint.x = (v2dPoint.x / v2dPoint.z) * LenWindowWidth + 10.0
        v2dPoint.y = (v2dPoint.y / v2dPoint.z) * LenWindowHeight + 10.0

        ClrFont: "RwRGBA" = None
        ClrFont.red = 255
        ClrFont.green = 255
        ClrFont.blue = 255
        RtCharsetSetColors(_pCharset, ClrFont, dGETAPP().m_BackgroundColor)
        RsSprintf(caption, RWSTRING("[ %s ]"), pCurEntity.GetName())
        RsCharsetPrint(_pCharset, caption, v2dPoint.x, v2dPoint.y)

def Render(self) -> "VOID":
    if m_pRectInDetailBrush:
        m_pRectInDetailBrush.Render()

    if m_pRectInDetailBrushSelecter:
        m_pRectInDetailBrushSelecter.Render()
