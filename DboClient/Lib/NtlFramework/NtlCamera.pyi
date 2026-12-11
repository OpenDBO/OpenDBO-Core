# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFramework/NtlCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlFramework/NtlCamera.h` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLCamera.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 7. 14
# Abstract		: NTl Camera
#
# Desc         :
#
# #ifndef __NTL_CAMERA__  (preprocessor? i barely know her)
__NTL_CAMERA__ = True

from NtlDebug import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

##define DEFAULT_ASPECTRATIO (4.0f/3.0f)
##define DEFAULT_VIEWWINDOW (0.5f)

#
# \ingroup Toolkit
# Renderware Camera Wrappler Class 이다.
#
#
class CNtlCamera:
    # protected:  (we are all consenting adults here)

    self.m_pCamera: "RwCamera" = None
    self.m_fViewWindow: "RwReal" = None
    self.m_fFov: "RwReal" = None

    # protected:  (we are all consenting adults here)

    def SetCalcFov(self, pCamera, fFov) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self, width, height, zBuffer, fNearClipPlane=100., fFarClipPlane=50000.) -> "RwCamera": ...

    def SetCameraSize(self, rect) -> None: ...  #/< 화면 Size를 변했을 경우 호출되는 함수(OnResize)

    def SetCameraResize(self, pCamera, rect) -> None: ...  #/< 화면 Size를 변했을 경우 실제 처리를 하는 함수

    def Destroy(self) -> None: ...
    def SetCalcFov(self, fFov) -> None: ...
    #/< Fov 적용을 하는 함수
    def CameraClear(self, rgba, uiClearMode) -> "RwCamera": ...
    def CameraShowRaster(self, hWnd, uiFlags) -> None: ...

    def PostCameraBeginUpdate(self, fElapsed) -> "RwCamera": ...
    def PostCameraEndUpdate(self) -> None: ...

    def MainCameraBeginUpdate(self, fElapsed) -> "RwCamera": ...
    def MainCameraEndUpdate(self) -> None: ...

    def UpdatePostEffectFilter(self) -> None:
        pass
    def UpdateHeatHaze(self, fElapsedTime) -> None:
        pass
    def UpdateMotionBlur(self, fElapsedTime) -> None:  #/< 모션 블러 텍스쳐를 갱신한다.
        pass
    def SetEnableBlur(self, bEnable, fFadeTime=0.0) -> None:  #/< 모션 블러 적용 유무를 설정한다.
        pass
    def GetEnableBlur(self) -> "RwBool":  #/< 모션 블러 적용 유무를 반환한다.
        return False

    def GetCamera(self) -> "RwCamera":
        return m_pCamera
    def SetCamera(self, pCamera) -> None:
        m_pCamera = pCamera

    def GetMainCamera(self) -> "RwCamera":
        return m_pCamera


    def GetNearPlane(self) -> "RwReal":  #/< Near Plane를 얻는다.
        NTL_ASSERTE(m_pCamera != None) return m_pCamera.nearPlane
    def GetFarPlane(self) -> "RwReal":  #/< Far Plane를 얻는다.
        NTL_ASSERTE(m_pCamera != None) return m_pCamera.farPlane

    def SetFov(self, fFov) -> None:  #/< Camera의 Fov를 설정한다.
        m_fFov = fFov
        m_fViewWindow = RwTan(NTL_DEG2RAD(fFov * 0.5))
    def GetFov(self) -> "RwReal":
        return m_fFov

    def SetProjection(self, rwCameraProjection) -> None: ...  #/< 카메라의 프로젝션을 설정한다.

def RpNtlCameraFrustumTestSphere(pCamera, pSphere, pfUserFarDist) -> "RwFrustumTestResult": ...
def RpNtlCameraFrustumTestSphere(pCamera, pSphere, pfUserFarPlane) -> "RwFrustumTestResult": ...
def RpNtlFarPlaneFrustumTestSphere(pCamera, pSphere, pfUserFarPlane) -> "RwFrustumTestResult": ...

def RpNtlActiveCameraSetFarDistance(fFarDistance) -> "RwCamera": ...
def RpNtlActiveCameraGetFarDistance() -> "RwReal": ...

def RpNtlCameraFrustumGetStandardBBox(pCamera, iStandardSize) -> "RwBBox": ...

# #endif
