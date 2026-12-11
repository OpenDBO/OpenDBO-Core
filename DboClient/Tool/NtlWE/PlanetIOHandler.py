# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PlanetIOHandler.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PlanetIOHandler.cpp` (309 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from PlanetIOHandler import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlWorldBrush3DCircle import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLSky import *  # noqa: F403 (it is fine)
from NtlWe import *  # noqa: F403 (it is fine)
from PaletteFieldUI import *  # noqa: F403 (it is fine)
from PaletteSkyFloatingEntityDlg import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)


def __init__(self):
    m_pPlanetGroup[0] = None
    m_pPlanetGroup[1] = None
    m_pPlanetGroup[2] = None
    m_pCurPlanet = None
    m_CurPlanetIdx = -999
    m_DistFromPos2Sky[0] = dNTLPL_PLANET_DIST2SKY_DEFAULT
    m_DistFromPos2Sky[1] = dNTLPL_PLANET_DIST2SKY_DEFAULT
    m_DistFromPos2Sky[2] = dNTLPL_PLANET_DIST2SKY_DEFAULT

def __del__(self):
    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        DestroyPlanet(i)

def DestroyAll(self) -> "VOID":
    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        DestroyPlanet(i)

def GetDistPlanet2Sky(self, _pPlanet) -> "RwReal":
    DistFromNewPlanet2Sky = -999.0
    _MidPos: "RwV3d" = None
    _Radius: "RwReal" = None
    _pPlanet.GetWorldPos(_MidPos, _Radius)

    RayCurLineDir: "RwV3d" = None
    LineCam2Planet: "RwLine" = None
    LineCam2Planet.start = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    LineCam2Planet.end = _MidPos

    RwV3dNormalize(RayCurLineDir, &(LineCam2Planet.end - LineCam2Planet.start))
    RwV3dIncrementScaled(LineCam2Planet.end, RayCurLineDir, 10000.0)

    Intersection: "RpIntersection" = None
    Intersection.t.line = LineCam2Planet
    Intersection.type = rpINTERSECTLINE

    CollisionParamInTri: "sNtlMapObjCollisionParam" = None
    .memset(CollisionParamInTri, 0, len(sNtlMapObjCollisionParam))
    CollisionParamInTri.DistFromCam = RwRealMAXVAL

    RpAtomicForAllIntersections(GetSceneManager().GetSky().GetAtomic(), Intersection, Line2SkyAtomicTriCB, CollisionParamInTri)
    if CollisionParamInTri.IsCollided:
        DistFromNewPlanet2Sky = RwReal(.sqrtf(CNtlMath.MathRwV3dSquaredLength(&(CollisionParamInTri.PtIntersection - _MidPos))))

        RaySunToSkyDir: "RwV3d" = None
        RwV3dNormalize(RaySunToSkyDir, &(CollisionParamInTri.PtIntersection - _MidPos))
        if RwInt32(RayCurLineDir.x * 1000.0) == RwInt32(RaySunToSkyDir.x * 1000.0) and RwInt32(RayCurLineDir.y * 1000.0) == RwInt32(RaySunToSkyDir.y * 1000.0) and RwInt32(RayCurLineDir.z * 1000.0) == RwInt32(RaySunToSkyDir.z * 1000.0):
            DistFromNewPlanet2Sky *= -1.0


    return DistFromNewPlanet2Sky

def CreatePlanet(self, _IdxPlanet, _Param) -> "RwBool":
    DestroyPlanet(_IdxPlanet)

    m_pPlanetGroup[_IdxPlanet] = CNtlPLPlanet(GetSceneManager().CreateEntity(PLENTITY_SUN, "", _Param))
    DBO_ASSERT(m_pPlanetGroup[_IdxPlanet], "Entity create failed.")

    m_pPlanetGroup[_IdxPlanet].SetPosition(_Param.pPos)
    m_pPlanetGroup[_IdxPlanet].SetScale(_Param.Scale)

    m_DistFromPos2Sky[_IdxPlanet] = GetDistPlanet2Sky(m_pPlanetGroup[_IdxPlanet])
    CLAMP(m_DistFromPos2Sky[_IdxPlanet], 1.0, 2048.0)
    if not ForcePlanetPosFromCam2Sky(m_pPlanetGroup[_IdxPlanet], m_DistFromPos2Sky[_IdxPlanet]):
        AfxMessageBox("can't make a planet on the ground.")
        DestroyPlanet(_IdxPlanet)

        return False

    return True

def DestroyPlanet(self, _IdxPlanet) -> "RwBool":
    if m_pPlanetGroup[_IdxPlanet]:
        GetSceneManager().DeleteEntity(m_pPlanetGroup[_IdxPlanet])
        m_pPlanetGroup[_IdxPlanet] = None
        m_pCurPlanet = None
        m_CurPlanetIdx = -999

    return True

def SetProp(self) -> "RwBool":
    return True

def GetProp(self, _CurFieldIdx) -> "RwBool":
    return True

def Line2SkyAtomicTriCB(self, pIntersection, pCollTriangle, Distance, pData) -> "RpCollisionTriangle":
    pCollisionParam = sNtlMapObjCollisionParam(pData)

    if pCollisionParam.DistFromCam > Distance:
        pCollisionParam.DistFromCam = Distance
        pCollisionParam.IsCollided = True
        pCollisionParam.PtIntersection.x = pIntersection.t.line.start.x + Distance * (pIntersection.t.line.end.x - pIntersection.t.line.start.x)
        pCollisionParam.PtIntersection.y = pIntersection.t.line.start.y + Distance * (pIntersection.t.line.end.y - pIntersection.t.line.start.y)
        pCollisionParam.PtIntersection.z = pIntersection.t.line.start.z + Distance * (pIntersection.t.line.end.z - pIntersection.t.line.start.z)

    return pCollTriangle

def ForcePlanetPosFromCam2Sky(self, _pPlanet, _Dist) -> "RwBool":
    NTL_ASSERTE(_pPlanet)
    NTL_ASSERTE(_Dist > 0.0)

    _MidPos: "RwV3d" = None
    _Radius: "RwReal" = None
    _pPlanet.GetWorldPos(_MidPos, _Radius)

    RayCurLineDir: "RwV3d" = None
    LineCam2Planet: "RwLine" = None
    LineCam2Planet.start = *RwMatrixGetPos(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
    LineCam2Planet.end = _MidPos

    RwV3dNormalize(RayCurLineDir, &(LineCam2Planet.end - LineCam2Planet.start))
    RwV3dIncrementScaled(LineCam2Planet.end, RayCurLineDir, 10000.0)

    Intersection: "RpIntersection" = None
    Intersection.t.line = LineCam2Planet
    Intersection.type = rpINTERSECTLINE

    CollisionParamInTri: "sNtlMapObjCollisionParam" = None
    .memset(CollisionParamInTri, 0, len(sNtlMapObjCollisionParam))
    CollisionParamInTri.DistFromCam = RwRealMAXVAL

    RpAtomicForAllIntersections(GetSceneManager().GetSky().GetAtomic(), Intersection, Line2SkyAtomicTriCB, CollisionParamInTri)
    if CollisionParamInTri.IsCollided:
        DistFromNewPlanet2Sky = RwReal(.sqrtf(CNtlMath.MathRwV3dSquaredLength(&(CollisionParamInTri.PtIntersection - _MidPos))))

        RayCurLineDir.x = -RayCurLineDir.x
        RayCurLineDir.y = -RayCurLineDir.y
        RayCurLineDir.z = -RayCurLineDir.z

        Result = CollisionParamInTri.PtIntersection
        RwV3dIncrementScaled(Result, RayCurLineDir, -_Dist)

        _pPlanet.SetRelativePos(Result)
    else:
        (AfxGetMainWnd()).m_pSkyFloatingDlg.Refresh()

        return False

    (AfxGetMainWnd()).m_pSkyFloatingDlg.Refresh()

    return True

def Update(self, ElapsedTime) -> "VOID":
    Picked = False

    # select a planet
    if dGET_MOUSE().GetLBOnce():
        for i in range(0, dNTLPL_PLANET_MAX_CNT):
            if m_pPlanetGroup[i] and m_pPlanetGroup[i].Pick():
                m_pCurPlanet = m_pPlanetGroup[i]
                m_CurPlanetIdx = i
                Picked = True

                break

        if not Picked:
            m_pCurPlanet = None
            m_CurPlanetIdx = -999

    # move the planet
    if m_pCurPlanet:
        if dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
            _WldPos: "RwV3d" = None
            _Radius: "RwReal" = None
            m_pCurPlanet.GetWorldPos(_WldPos, _Radius)

            vFront = [ 0.0, -1.0, 0.0 ]
            vRight = *RwMatrixGetRight(RwFrameGetMatrix(RwCameraGetFrame(CNtlPLGlobal.m_RwCamera)))
            RwV3dNormalize(vFront, vFront)
            RwV3dNormalize(vRight, vRight)

            DistX = dGET_MOUSE().GetXMovementWithRate(1.0)
            DistY = dGET_MOUSE().GetYMovementWithRate(1.0)
            RwV3dIncrementScaled(_WldPos, vRight, -DistX)
            RwV3dIncrementScaled(_WldPos, vFront, DistY)
            m_pCurPlanet.SetRelativePos(_WldPos)

            ForcePlanetPosFromCam2Sky(m_pCurPlanet, m_DistFromPos2Sky[m_CurPlanetIdx])
        elif dGET_MOUSE().GetWheelMovement():
            WheelVal = dGET_MOUSE().GetWheelMovement()
            if WheelVal:
                if WheelVal > 0:
                    m_DistFromPos2Sky[m_CurPlanetIdx] += 10.0
                else:
                    m_DistFromPos2Sky[m_CurPlanetIdx] -= 10.0

                CLAMP(m_DistFromPos2Sky[m_CurPlanetIdx], 1.0, 2048.0)

            ForcePlanetPosFromCam2Sky(m_pCurPlanet, m_DistFromPos2Sky[m_CurPlanetIdx])

def Render(self) -> "VOID":
    if m_pCurPlanet and m_pCurPlanet.GetVisibility():
        MidPos: "RwV3d" = None
        Radius = 0
        Sphere: "RwSphere" = None

        m_pCurPlanet.GetWorldPos(MidPos, Radius)
        Sphere.center = MidPos
        Sphere.radius = Radius

        CNtlWorldBrush3DCircle.Render(Sphere)

def RenderText(self, _pCharset, LenWindowWidth, LenWindowHeight) -> "VOID":
    MidPos: "RwV3d" = None
    Radius = 0
    caption = [0,]

    for i in range(0, dNTLPL_PLANET_MAX_CNT):
        if m_pPlanetGroup[i]:
            m_pPlanetGroup[i].GetWorldPos(MidPos, Radius)

            Pos = MidPos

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
            RsSprintf(caption, RWSTRING("%s"), m_pPlanetGroup[i].GetTexName())
            RsCharsetPrint(_pCharset, caption, v2dPoint.x, v2dPoint.y)
