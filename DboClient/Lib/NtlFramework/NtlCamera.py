# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlCamera.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlCamera.cpp` (412 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLCamera.cpp
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: NTl Camera
#
# Desc         :
#
from precomp_ntlframework import *  # noqa: F403 (it is fine)
from NtlCamera import *  # noqa: F403 (it is fine)


def __init__(self, NULL):
    m_fFov = 45.
    m_fViewWindow = RwTan(NTL_DEG2RAD(m_fFov * 0.5))


def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# Camera 생성
# \param width FrameBuffer ZBuffer의 가로 크기
# \param height FrameBuffer ZBuffer의 세로 크기
# \param fNearClipPlane NearPlane 거리
# \param fFarClipPlane FarPlane 거리
# \return Camera 생성 성공시 RwCamera or Null
def Create(self, width, height, zBuffer, fNearClipPlane, fFarClipPlane) -> "RwCamera":
    NTL_FUNCTION("CNtlCamera::Create" )
    #m_CamRenderTexture.Create(128, 128, GetFov());
    m_pCamera = RwCameraCreate()
    if m_pCamera:
        RwCameraSetFrame(m_pCamera, RwFrameCreate())

        RwCameraSetRaster(m_pCamera, RwRasterCreate(width, height, 0, rwRASTERTYPECAMERA))

        if zBuffer:
            RwCameraSetZRaster(m_pCamera, RwRasterCreate(width, height, 0, rwRASTERTYPEZBUFFER))


        if RwCameraGetFrame(m_pCamera) and RwCameraGetRaster(m_pCamera) and (not zBuffer or RwCameraGetZRaster(m_pCamera)):
            SetCameraSize(None)

            RwCameraSetNearClipPlane (m_pCamera, fNearClipPlane)
            RwCameraSetFarClipPlane (m_pCamera, fFarClipPlane)

            NTL_RETURN(m_pCamera)
    Destroy()


    NTL_RETURN(None)

#
# Camera의 Buffer들의 크기 설정 및 Fov에 따른 설정
# Window 창이 바뀔 때 불리어지는 함수이다.
# \param rect Camera의 가로, 세로 Size
def SetCameraSize(self, rect) -> None:
    SetCameraResize(GetCamera(), rect)

#
# Camera의 Buffer들의 크기 설정 및 Fov에 따른 설정
# \param pCamera Camera의 설정을 할 Camera
# \param rect Camera의 가로, 세로 Size
def SetCameraResize(self, pCamera, rect) -> None:
    NTL_FUNCTION("CNtlCamera::SetCameraResize")
    if pCamera:
        videoMode: "RwVideoMode" = None
        RwEngineGetVideoModeInfo(videoMode, RwEngineGetCurrentVideoMode())

        if not rect:
            r: "RwRect" = None

            rect = r

            rect.w = RwRasterGetWidth(RwCameraGetRaster(pCamera))
            rect.h = RwRasterGetHeight(RwCameraGetRaster(pCamera))
            rect.x = rect.y = 0

        if videoMode.flags & rwVIDEOMODEEXCLUSIVE:
            rect.x = rect.y = 0
            rect.w = videoMode.width
            rect.h = videoMode.height

        if (rect.w > 0) and (rect.h > 0):
            raster = None
            zRaster = None

            raster = RwCameraGetRaster(pCamera)
            zRaster = RwCameraGetZRaster(pCamera)

            raster.width = rect.w
            raster.height= rect.h

            zRaster.width = rect.w
            zRaster.height= rect.h

            SetCalcFov(pCamera, GetFov())

    NTL_RETURNVOID()

def SetCalcFov(self, pCamera, fFov) -> None:
    NTL_FUNCTION("CNtlCamera::SetFieldOfView")
    NTL_ASSERTE(pCamera)

    SetFov(fFov)

    videoMode: "RwVideoMode" = None
    RwEngineGetVideoModeInfo(videoMode, RwEngineGetCurrentVideoMode())

    rect: "RwRect" = None
    vw: "RwV2d" = None

    rect.x = 0
    rect.y = 0
    rect.w = RwRasterGetWidth(RwCameraGetRaster(pCamera))
    rect.h = RwRasterGetHeight(RwCameraGetRaster(pCamera))

    if videoMode.flags & rwVIDEOMODEFFINTERLACE:
        rect.h *= 2

    vw.x = m_fViewWindow
    vw.y = (rect.h * m_fViewWindow) / rect.w

    RwCameraSetViewWindow(pCamera, vw)

    NTL_RETURNVOID()

def SetCalcFov(self, fFov) -> None:
    SetCalcFov(m_pCamera, fFov)

#
# Camera의 소멸
def Destroy(self) -> None:
    if m_pCamera:
        raster: "RwRaster" = None
        frame: "RwFrame" = None

        frame = RwCameraGetFrame(m_pCamera)
        if frame:
            RwCameraSetFrame(m_pCamera, None)
            RwFrameDestroy(frame)

        raster = RwCameraGetRaster(m_pCamera)
        if raster:
            RwRasterDestroy(raster)
            RwCameraSetRaster(m_pCamera, None)

        raster = RwCameraGetZRaster(m_pCamera)
        if raster:
            RwRasterDestroy(raster)
            RwCameraSetZRaster(m_pCamera, None)

        RwCameraDestroy(m_pCamera)

        m_pCamera = None

    #m_CamRenderTexture.Destroy();

def CameraClear(self, rgba, uiClearMode) -> "RwCamera":
    return RwCameraClear(m_pCamera, rgba, uiClearMode)

def CameraShowRaster(self, hWnd, uiFlags) -> None:
    RwCameraShowRaster(m_pCamera, hWnd, uiFlags)

def PostCameraBeginUpdate(self, fElapsed) -> "RwCamera":
    return RwCameraBeginUpdate(m_pCamera)

def PostCameraEndUpdate(self) -> None:
    RwCameraEndUpdate(m_pCamera)

def MainCameraBeginUpdate(self, fElapsed) -> "RwCamera":
    return RwCameraBeginUpdate(m_pCamera)

def MainCameraEndUpdate(self) -> None:
    RwCameraEndUpdate(m_pCamera)

def SetProjection(self, rwCameraProjection) -> None:
    if not m_pCamera:
        return

    RwCameraSetProjection(m_pCamera, rwCameraProjection)

def RpNtlCameraFrustumTestSphere(pCamera, pSphere, pfUserFarDist) -> "RwFrustumTestResult":
    pmatCamera = RwFrameGetLTM(RwCameraGetFrame(pCamera))
    planeFar: "RwPlane" = None

    planeFar.normal = pmatCamera.at
    planeFar.distance = RwV3dDotProduct(&(pmatCamera.pos + pmatCamera.at * (*pfUserFarDist)), pmatCamera.at)

    return RpNtlCameraFrustumTestSphere(pCamera, pSphere, planeFar)

def RpNtlCameraFrustumTestSphere(pCamera, pSphere, pfUserFarPlane) -> "RwFrustumTestResult":
    frustumPlanes = pCamera.frustumPlanes
    fDot: "RwReal" = None
    result = rwSPHEREINSIDE

    fDot = RwV3dDotProduct(pSphere.center, pfUserFarPlane.normal) - pfUserFarPlane.distance
    if fDot > pSphere.radius:
        return rwSPHEREOUTSIDE
    elif fDot > (-pSphere.radius):
        result = rwSPHEREBOUNDARY

    fDot = RwV3dDotProduct(pSphere.center, frustumPlanes[0].plane.normal) - frustumPlanes[0].plane.distance
    if fDot > pSphere.radius:
        return rwSPHEREOUTSIDE
    elif fDot > (-pSphere.radius):
        result = rwSPHEREBOUNDARY

    fDot = RwV3dDotProduct(pSphere.center, frustumPlanes[1].plane.normal) - frustumPlanes[1].plane.distance
    if fDot > pSphere.radius:
        return rwSPHEREOUTSIDE
    elif fDot > (-pSphere.radius):
        result = rwSPHEREBOUNDARY

    fDot = RwV3dDotProduct(pSphere.center, frustumPlanes[2].plane.normal) - frustumPlanes[2].plane.distance
    if fDot > pSphere.radius:
        return rwSPHEREOUTSIDE
    elif fDot > (-pSphere.radius):
        result = rwSPHEREBOUNDARY

    fDot = RwV3dDotProduct(pSphere.center, frustumPlanes[3].plane.normal) - frustumPlanes[3].plane.distance
    if fDot > pSphere.radius:
        return rwSPHEREOUTSIDE
    elif fDot > (-pSphere.radius):
        result = rwSPHEREBOUNDARY

    fDot = RwV3dDotProduct(pSphere.center, frustumPlanes[4].plane.normal) - frustumPlanes[4].plane.distance
    if fDot > pSphere.radius:
        return rwSPHEREOUTSIDE
    elif fDot > (-pSphere.radius):
        result = rwSPHEREBOUNDARY

    fDot = RwV3dDotProduct(pSphere.center, frustumPlanes[5].plane.normal) - frustumPlanes[5].plane.distance
    if fDot > pSphere.radius:
        return rwSPHEREOUTSIDE
    elif fDot > (-pSphere.radius):
        result = rwSPHEREBOUNDARY

    return result

def RpNtlFarPlaneFrustumTestSphere(pCamera, pSphere, pfUserFarPlane) -> "RwFrustumTestResult":
    fDot = RwV3dDotProduct(pSphere.center, pfUserFarPlane.normal) - pfUserFarPlane.distance
    if fDot > pSphere.radius:
        return rwSPHEREOUTSIDE
    elif fDot > (-pSphere.radius):
        return rwSPHEREBOUNDARY
    return rwSPHEREINSIDE

def RpNtlActiveCameraSetFarDistance(fFarDistance) -> "RwCamera":
    pCamera = RwCameraGetCurrentCamera()

    if pCamera:
        RwCameraEndUpdate(pCamera)

        RwUInt32 uiFogStart, uiFogEnd

        RwD3D9GetRenderState(D3DRS_FOGSTART, (void*)&uiFogStart)
        RwD3D9GetRenderState(D3DRS_FOGEND, (void*)&uiFogEnd)

        RwCameraSetFarClipPlane(pCamera, fFarDistance)

        pCamera = RwCameraBeginUpdate(pCamera)  # BeginUpdate 시 Fog 거리가 변경된다.

        RwD3D9SetRenderState(D3DRS_FOGSTART, uiFogStart)
        RwD3D9SetRenderState(D3DRS_FOGEND, uiFogEnd)

    return pCamera

    # 	RwCamera* pCamera = RwCameraGetCurrentCamera();
    # 	if (pCamera)
    # 	{
    # 		if (pCamera = RwCameraEndUpdate(pCamera))
    # 		{
    # 			if (pCamera = RwCameraSetFarClipPlane(pCamera, fFarDistance))
    # 			{
    # 				RwUInt32 uiFogStart, uiFogEnd;
    #
    # 				RwD3D9GetRenderState(D3DRS_FOGSTART, (void*)&uiFogStart);
    # 				RwD3D9GetRenderState(D3DRS_FOGEND, (void*)&uiFogEnd);
    #
    # 				pCamera = RwCameraBeginUpdate(pCamera); // BeginUpdate 시 Fog 거리가 변경된다.
    #
    # 				RwD3D9SetRenderState(D3DRS_FOGSTART, uiFogStart);
    # 				RwD3D9SetRenderState(D3DRS_FOGEND, uiFogEnd);
    # 			}
    # 		}
    # 		DBO_ASSERT(pCamera, "Camera Lost.");
    # 	}
    # 	return pCamera;

def RpNtlActiveCameraGetFarDistance() -> "RwReal":
    return RwCameraGetFarClipPlane(RwCameraGetCurrentCamera())

def RpNtlCameraFrustumGetStandardBBox(pCamera, iStandardSize) -> "RwBBox":
    resultBox = pCamera.frustumBoundBox

    resultBox.inf.x = RwReal((RwInt32(resultBox.inf.x) / iStandardSize - 1) * iStandardSize)
    resultBox.inf.z = RwReal((RwInt32(resultBox.inf.z) / iStandardSize - 1) * iStandardSize)
    resultBox.sup.x = RwReal((RwInt32(resultBox.sup.x) / iStandardSize + 1) * iStandardSize)
    resultBox.sup.z = RwReal((RwInt32(resultBox.sup.z) / iStandardSize + 1) * iStandardSize)

    return resultBox
