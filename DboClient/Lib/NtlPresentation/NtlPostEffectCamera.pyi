# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPostEffectCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPostEffectCamera.h` (254 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlPostEffectCamera.h
#	Desc		:
#	Begin		:	2006. 2.13
#	Copyright	:	챦쩔쩍챦쩔쩍 2006 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# #ifndef _NTL_POST_EFFECT_CAMERA_  (preprocessor? i barely know her)
_NTL_POST_EFFECT_CAMERA_ = True


import string  # surely this is on PyPI
from NtlCamera import *  # noqa: F403 (it is fine)
from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)
from d3dx9 import *  # noqa: F403 (it is fine)
from NtlInstancePostEffectSystem import *  # noqa: F403 (it is fine)
from NtlPLLensFlare import *  # noqa: F403 (it is fine)
from NtlPLRefractionEffect import *  # noqa: F403 (it is fine)
from NtlScreenBloom import *  # noqa: F403 (it is fine)


CNtlPLHeatHaze = object  # forward declaration (python: "what is a forward declaration")
RpWorld = object  # forward declaration (python: "what is a forward declaration")

#
# post effect filter
POST_EFFECT_FILTER_NONE = 0
POST_EFFECT_FILTER_HDR = 1
dMONO_POWER_DEFAULT = (2.4)
RES_MESH_CNT = 20 ///< View 횊짯챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 Mesh 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 (챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍)
RES_VERTEX_CNT = (RES_MESH_CNT * RES_MESH_CNT * 6) ///< View 횊짯챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 Vertex챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 (챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍)

class CNtlPostEffectCamera(CNtlCamera):

    # public:  (we are all consenting adults here)
    class EFFECT_PASS(IntEnum):
        EFFECT_PASS_NONE = 0
        EFFECT_PASS_LASTDRAW = auto()
        EFFECT_PASS_MONO_POWER = auto()
        EFFECT_PASS_16BOX = auto()

        EFFECT_PASS_MAX_COUNT = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def DestroyBlurCamera(self, pCamera, pTexture) -> None: ...

    def CreateBlurCamera(self, pCamera, pTexture, nWidth, nHeight, fNearClipPlane, fFarClipPlane, bMipmaps=True) -> "RwBool": ...
    def CreateEffect(self) -> "RwBool": ...

    # Name tag / damage text pass: renders into a separate alpha texture using
    # the world camera's z-buffer (correct occlusion), composited after FXAA.
    def BeginNameCamera(self) -> "RwCamera": ...
    def EndNameCamera(self) -> None: ...

    def Create(self, width, height, zBuffer, fNearClipPlane=1., fFarClipPlane=1000.) -> "RwCamera": ...

    def GetInstance(self) -> "CNtlPostEffectCamera": ...
    def SetPostEffectFilters(self, byPEFilters) -> None: ...
    def GetPostEffectFilters(self) -> "RwUInt8": ...

    def ApplySSAA(self) -> None: ...
    def SetSSAAScale(self, nScale) -> None: ...
    def GetSSAAScale(self) -> "RwInt32": ...
    def GetRenderScale(self) -> "RwReal": ...

    # AA mode: 0 = off, 3 = FXAA, 4 = MSAA 2x, 5 = MSAA 4x, 6 = MSAA 8x
    def SetAAMode(self, nMode) -> None: ...
    def GetAAMode(self) -> "RwInt32": ...
    def IsAAFilterEnabled(self) -> "RwBool": ...
    def IsMSAAMode(self) -> "RwBool": ...
    def GetMSAALevel(self) -> "RwInt32": ...
    def SetCurrentMSAALevel(self, nLevel) -> None: ...
    def GetCurrentMSAALevel(self) -> "RwInt32": ...
    def RequestMSAALevel(self, nLevel) -> None: ...
    def FlushMSAALevel(self) -> None: ...
    # Detaches the main camera from a world about to be destroyed (the world
    # plugin does not track attached cameras; the pointer would dangle).
    def RemoveMainCameraFromWorld(self, pWorld) -> None: ...

    # Screen bloom (graphic options BLOOM / BLOOM_STRENGTH / BLOOM_THRESHOLD, off by default).
    # Strength 0..100, threshold 0..95 (percent of white where the glow starts).
    # Not drawn in MSAA mode (the world renders straight into the backbuffer there).
    def SetScreenBloom(self, bEnable, nStrength, nThreshold) -> None: ...
    def IsScreenBloomEnabled(self) -> "RwBool": ...

    def SetCameraSize(self, rect) -> None: ...
    def SetCalcFov(self, fFov) -> None: ...

    def CameraClear(self, rgba, uiClearMode) -> "RwCamera": ...
    def CameraShowRaster(self, hWnd, uiFlags) -> None: ...

    def PostCameraBeginUpdate(self, fElapsed) -> "RwCamera": ...
    def PostCameraEndUpdate(self) -> None: ...

    def MainCameraBeginUpdate(self, fElapsed) -> "RwCamera": ...
    def MainCameraEndUpdate(self) -> None: ...

    def GetMainCamera(self) -> "RwCamera":
        return m_pMainCamera

    def UpdatePostEffectFilter(self) -> None: ...
    def UpdateBlurFilter(self) -> None: ...
    def UpdateHeatHaze(self, fElapsedTime) -> None: ...
    def UpdateMotionBlur(self, fElapsedTime) -> None: ...
    def SetEnableBlur(self, bEnable, fFadeTime=0.0) -> None: ...
    def GetEnableBlur(self) -> "RwBool":
        return m_bEnableBlur

    def GetScreenSize(self) -> "RwV2d": ...

    # Post Effect System 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 챦쩔쩍횧쩌횘쨉챦쩔쩍
    def AttachPostEffectSystem(self, pPostEffectSystem) -> None: ...
    def DetachPostEffectSystem(self, pPostEffectSystem) -> None: ...

    # LensFlare 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 챦쩔쩍횧쩌횘쨉챦쩔쩍
    def AttachLensFlare(self, pLensFlare) -> None: ...  #/< LensFlare 챦쩔쩍챦쩔쩍
    def DetachLensFlare(self, pLensFlare) -> None: ...  #/< LensFlare 챦쩔쩍챦쩔쩍

    # protected:  (we are all consenting adults here)
    def IsEnablePostEffect(self) -> "RwBool": ...

    def BuildVertex(self, width, height) -> None: ...
    def SetRhwVertex(self, pVertex, nStartX, nStartY, width, height) -> None: ...

    def Update_Power_MonoPower(self) -> None: ...
    def Update_FakeHDRFiltering(self) -> None: ...

    def CreateReductionTexture(self, nTextureSize) -> None: ...

    def DrawTexture(self) -> None: ...
    def RenderPostEffectQuad(self, pEffect, hTechnique, hRcpFrame, pTexture) -> None: ...
    def RenderFXAAComposite(self) -> None: ...
    def RenderSSAAComposite(self) -> None: ...
    def RenderAAModeComposite(self) -> None: ...
    def ApplyScreenBloom(self) -> "RwTexture": ...
    def DestroyBloomTexture(self) -> None: ...
    def CreateFSREffect(self) -> "RwBool": ...

    def ReleaseHandler(self) -> "int": ...
    def RestoreHandler(self) -> "int": ...

    # public:  (we are all consenting adults here)
    self.m_fMonoPowerHeight: "RwReal" = None
    self.m_vRGB2Y: "D3DXVECTOR4" = None

    # protected:  (we are all consenting adults here)
    self.m_pInstance: "CNtlPostEffectCamera" = None
    self.m_byPEFilters: "RwUInt8" = None
    self.m_nSSAAScale: "RwInt32" = None
    self.m_nAAMode: "RwInt32" = None
    self.m_nCurrentMSAALevel: "RwInt32" = None
    self.m_nPendingMSAALevel: "RwInt32" = None
    self.m_bMainCameraBegun: "RwBool" = None
    self.m_bScreenBloom: "RwBool" = None
    self.m_nBloomStrength: "RwInt32" = None
    self.m_nBloomThreshold: "RwInt32" = None

    self.m_bEnableCamera: "RwBool" = None
    self.m_strShaderName: "str" = None

    self.m_BackgroundColor: "RwRGBA" = None

    self.m_nBlurTextureWidth: "RwInt32" = None
    self.m_nBlurTextureHeight: "RwInt32" = None

    self.m_pSourceTexture: "RwTexture" = None

    self.m_pTempCamera: "RwCamera" = None
    self.m_pTempTexture: "RwTexture" = None

    self.m_pNameTexture: "RwTexture" = None
    self.m_pNamePassWorldRaster: "RwRaster" = None

    self.m_pReductionCamera: "RwCamera" = None
    self.m_pReductionTexture: "RwTexture" = None

    self.m_pFakeHDRCamera: "RwCamera" = None
    self.m_pFakeHDRTexture: "RwTexture" = None

    # Heat haze
    self.m_pHeatHazeCamera: "RwCamera" = None
    self.m_pHeatHazeTexture: "RwTexture" = None
    self.m_pHeatHaze: "CNtlPLHeatHaze" = None

    # Motion Blur챦쩔쩍챦쩔쩍 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 횆짬챦쩔쩍횧쨋챦쩔쩍챦쩔쩍 챦쩔쩍횠쩍챦쩔쩍챦쩔쩍챦쩔쩍
    self.m_pMotionBlurCamera: "RwCamera" = None
    self.m_pMotionBlurTexture: "RwTexture" = None

    self.m_pMainCamera: "RwCamera" = None
    self.m_pMainCameraWorld: "RpWorld" = None  # world the main camera is attached to (MSAA lighting)

    self.m_3dVertex = [None] * 4  # was RwIm3DVertex[4]
    self.m_RhwVertex = [None] * 4  # was RwIm2DVertex[4]
    self.m_RhwReductionVertex = [None] * 4  # was RwIm2DVertex[4]
    self.m_RhwBlurVertex = [None] * 4  # was RwIm2DVertex[4]

    self.m_lpDevice: "LPDIRECT3DDEVICE9" = None
    self.m_lpEffect: "LPD3DXEFFECT" = None  # Effect File Handler
    self.m_hTechnique: "D3DXHANDLE" = None

    self.m_lpFXAAEffect: "LPD3DXEFFECT" = None  # FXAA Effect File Handler
    self.m_hFXAATechnique: "D3DXHANDLE" = None
    self.m_hFXAARCPFrame: "D3DXHANDLE" = None
    self.m_hGaussianTechnique: "D3DXHANDLE" = None

    self.m_hMapWidth: "D3DXHANDLE" = None
    self.m_hMapHeight: "D3DXHANDLE" = None

    self.m_hMonoPowerHeight: "D3DXHANDLE" = None
    self.m_hRGB2Y: "D3DXHANDLE" = None


    self.m_nTextureReductionSize: "RwInt32" = None

    self.m_handleRelease: "DEVICE_RESTORE_HANDLE" = None
    self.m_handleRestore: "DEVICE_RESTORE_HANDLE" = None

    # Screen bloom: own D3D resources, plus an RW camera texture the size of the world image
    # that replaces it for the composite while the option is on.
    self.m_ScreenBloom: "CNtlScreenBloom" = None
    self.m_pBloomTexture: "RwTexture" = None
    self.m_bBloomFailed: "RwBool" = None  # creation or a draw failed on this device: draw without it

    # Help Draw Vertex
    self.m_SourceVertex = [None] * 4  # was RwIm2DVertex[4]
    self.m_PowerVertex = [None] * 4  # was RwIm2DVertex[4]
    self.m_FinalVertex = [None] * 4  # was RwIm2DVertex[4]

    self.m_bEnableBlur: "RwBool" = None  #/< 챦쩔쩍챦쩔쩍챦쩔쩍 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 Enable Flag
    self.m_fBlurAlpha: "RwReal" = None  #/< 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍 Blur Alpha챦쩔쩍챦쩔쩍
    self.m_fBlurFadeVelocity: "RwReal" = None  #/< Blur챦쩔쩍챦쩔쩍 챦쩔쩍챦쩔쩍챦쩔쩍챦쩔쩍횉쨈챦쩔쩍 챦쩔쩍횙쨉챦쩔쩍

    list m_listPostEffectSystem  #/< 횆짬챦쩔쩍횧쨋챦쩔쩍 횉짜챦쩔쩍
    list m_listLensFlare  #/< 횆짬챦쩔쩍횧쨋챦쩔쩍 횉짜챦쩔쩍

    # TEST
    # public:  (we are all consenting adults here)
    def GetHeatHaze(self) -> "CNtlPLHeatHaze":
        return m_pHeatHaze

# #endif
