# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlSpecularManager.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlSpecularManager.h` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from NtlWorldCommon import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)

class CNtlSpecularManager(RWS.CEventHandler):
    # private:  (we are all consenting adults here)
    self.g_pSpecularManager: "CNtlSpecularManager" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CNtlSpecularManager":
        return g_pSpecularManager
    def CreateInstance(self) -> None: ...
    def DestroyInstance(self) -> None: ...
    def HandleEvents(self, pMsg) -> None: ...

    def OnDeviceRestore(self) -> "int": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> None: ...
    def Update(self, fElapsed) -> None: ...

    def GetTexture(self) -> "RwTexture": ...
    def GetMatrixTexture(self) -> "RwMatrix": ...

    def IsInSpecualr(self, pSphere) -> "RwBool": ...
    def SetSpecular(self, sNtlSpecular, bCompareCheck=True, bActive=False) -> None: ...

    # private:  (we are all consenting adults here)
    def CreateCamera(self) -> "RwBool": ...
    def DestoryCamera(self) -> None: ...

    def CreateCameraFilter(self) -> "RwBool": ...
    def DestroyCameraFilter(self) -> None: ...

    def UpdateCamera(self, fElapsed) -> None: ...
    def CalcCameraFrustum(self) -> None: ...
    def CalcMatrixTexture(self) -> None: ...

    def RenderToTexture(self) -> None: ...

    def SetIm2DVertexRect(self, fLeft, fTop, fRight, fBottom, pCamera) -> None: ...
    def SetIm2DVertexRGBA(self, uiRed, uiGreen, uiBlue, uiAlpha) -> None: ...

    def RunableFade(self, UiAlpha, fTime=1.0) -> None: ...
    def UpdateFade(self, fElapsed) -> None: ...

    # private:  (we are all consenting adults here)
    self.m_hDeviceRestore: "DEVICE_RESTORE_HANDLE" = None

    self.m_pCamera: "RwCamera" = None
    self.m_pFrame: "RwFrame" = None

    self.m_pCameraFilter: "RwCamera" = None
    self.m_pFrameFilter: "RwFrame" = None
    self.m_pRasterFilter: "RwRaster" = None
    self.m_pTextureFilter: "RwTexture" = None
    self.m_pTextureReflection: "RwTexture" = None
    self.m_aIm2DBuffer = [None] * 4  # was RwIm2DVertex[4]

    self.m_matTexture: "RwMatrix" = None

    self.m_uiAlphaOrigin: "RwUInt8" = None
    self.m_uiAlphaPresent: "RwUInt8" = None
    self.m_uiAlphaFade: "RwUInt8" = None
    self.m_fFadeTime: "RwReal" = None
    self.m_fFadeElapsed: "RwReal" = None
    self.m_bFading: "RwBool" = None

    self.m_fOffsetY: "RwReal" = None
    self.m_fOffsetNear: "RwReal" = None
    self.m_vDirection: "RwV3d" = None

    self.m_sNtlSpecular: "sNTL_SPECULAR" = None  # 현재 스페큘라
    self.m_sNtlSpecularNew: "sNTL_SPECULAR" = None  # 이제 적용될 스페큘라

#
# class CNtlPLSun;
# class CNtlSpecularManager
# {
# public:
# CNtlSpecularManager();
# virtual ~CNtlSpecularManager();
#
# static CNtlSpecularManager* GetInstance() { static CNtlSpecularManager SpecularMananger; return &SpecularMananger; }
#
# RwBool		Create();
# void		Destroy();
# void		Update(RwReal fElapsed);
#
# RwTexture*	GetTexture();
# RwMatrix	GetMatrixTexture();
#
# RwBool		CanRenderSpecualr(const RwSphere* pSphere);
# RwBool		RenderSpecualr();
#
# private:
# RwBool		CreateCamera();
# void		DestoryCamera();
#
# RwBool		CreateCameraFilter();
# void		DestroyCameraFilter();
#
# void		UpdateCamera(RwReal fElapsed);
# void		CalcCameraFrustum();
# void		CalcMatrixTexture();
#
# void		RenderToTexture();
#
# void		SetIm2DVertexRect(RwReal fLeft, RwReal fTop, RwReal fRight, RwReal fBottom, RwCamera* pCamera);
# void		SetIm2DVertexRGBA(RwUInt8 uiRed, RwUInt8 uiGreen, RwUInt8 uiBlue, RwUInt8 uiAlpha);
#
# void		RunableFade(RwReal fDelta, RwReal fTime = 1.0f);
# void		UpdateFade(RwReal fElapsed);
#
# void		SetActiveSun(CNtlPLSun* pSun);
#
# private:
# RwCamera*			m_pCamera;
# RwFrame*			m_pFrame;
#
# RwCamera*			m_pCameraFilter;
# RwFrame*			m_pFrameFilter;
# RwRaster*			m_pRasterFilter;
# RwTexture*			m_pTextureFilter;
# RwTexture*			m_pTextureReflection;
# RwIm2DVertex		m_aIm2DBuffer[4];
#
# RwMatrix			m_matTexture;
#
# CNtlPLSun*			m_pActiveSun;
#
# RwReal				m_fWidth;
# RwReal				m_fHeight;
# RwV3d				m_vPosSun;
#
# RwUInt8				m_uiAlphaOrigin;
# RwUInt8				m_uiAlphaPresent;
# RwUInt8				m_uiAlphaFade;
# RwReal				m_fFadeTime;
# RwReal				m_fFadeElapsed;
# RwBool				m_bFading;
# };
