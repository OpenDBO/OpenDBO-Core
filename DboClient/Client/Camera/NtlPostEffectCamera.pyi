# -*- coding: utf-8 -*-
"""
DboClient/Client/Camera/NtlPostEffectCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Camera/NtlPostEffectCamera.h` (142 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlPostEffectCamera.h
#	Desc		:
#	Begin		:	2006. 2.13
#	Copyright	:	占쏙옙 2006 by Mahwang CO., Ltd
#	Author		:	Mahwang
#	Update		:
#***********************************************************************************

# #ifndef _NTL_POST_EFFECT_CAMERA_  (preprocessor? i barely know her)
_NTL_POST_EFFECT_CAMERA_ = True


from NtlCamera import *  # noqa: F403 (it is fine)
from InputHandler import *  # noqa: F403 (it is fine)
from NtlDeviceRestoreHandler import *  # noqa: F403 (it is fine)
from d3dx9 import *  # noqa: F403 (it is fine)

class CNtlPostEffectCamera(CNtlCamera):
    # private:  (we are all consenting adults here)
    self.m_pInstance: "CNtlPostEffectCamera" = None

    # public:  (we are all consenting adults here)
    self.m_bUsePostEffect: "RwBool" = None

    self.m_nBlurTextureWidth: "RwInt32" = None
    self.m_nBlurTextureHeight: "RwInt32" = None

    self.m_pSourceTexture: "RwTexture" = None

    self.m_pTempCamera: "RwCamera" = None
    self.m_pTempTexture: "RwTexture" = None

    self.m_pReductionCamera: "RwCamera" = None
    self.m_pReductionTexture: "RwTexture" = None

    self.m_pFakeHDRCamera: "RwCamera" = None
    self.m_pFakeHDRTexture: "RwTexture" = None

    self.m_pBlurCamera: "RwCamera" = None

    self.m_3dVertex = [None] * 4  # was RwIm3DVertex[4]
    self.m_RhwVertex = [None] * 4  # was RwIm2DVertex[4]
    self.m_RhwReductionVertex = [None] * 4  # was RwIm2DVertex[4]

    self.m_lpDevice: "LPDIRECT3DDEVICE9" = None

    class EFFECT_PASS(IntEnum):
        EFFECT_PASS_NONE = 0
        EFFECT_PASS_LASTDRAW = auto()
        EFFECT_PASS_MONO_POWER = auto()
        EFFECT_PASS_16BOX = auto()

        EFFECT_PASS_MAX_COUNT = auto()

    self.m_lpEffect: "LPD3DXEFFECT" = None  # Effect File Handler
    self.m_hTechnique: "D3DXHANDLE" = None

    self.m_hMapWidth: "D3DXHANDLE" = None
    self.m_hMapHeight: "D3DXHANDLE" = None

    self.m_hMonoPowerHeight: "D3DXHANDLE" = None
    self.m_hRGB2Y: "D3DXHANDLE" = None

    self.m_bUseBlurEffect: "RwBool" = None

    self.m_fMonoPowerHeight: "RwReal" = None
    self.m_vRGB2Y: "D3DXVECTOR4" = None
    self.m_nTextureReductionSize: "RwInt32" = None

    self.m_handleKeyDown: "INPUT_HANDLE" = None

    self.m_handleRestore: "DEVICE_RESTORE_HANDLE" = None
    # Help Draw Vertex
    self.m_SourceVertex = [None] * 4  # was RwIm2DVertex[4]
    self.m_PowerVertex = [None] * 4  # was RwIm2DVertex[4]
    self.m_FinalVertex = [None] * 4  # was RwIm2DVertex[4]

    # comic effect
    class COMIC_STATE(IntEnum):
        COMIC_STATE_IDLE = 0
        COMIC_STATE_FADE_OUT = auto()
        COMIC_STATE_FADE_IN = auto()

        COMIC_STATE_MAX_COUNT = auto()

    self.m_pCominTexture: "RwTexture" = None
    self.m_nComicState: "RwInt32" = None
    self.m_nComicAlpha: "RwInt32" = None
    self.m_ComicVertex = [None] * 18  # was RwIm2DVertex[18]

    self.m_ComicIndex = [None] * 24  # was RwImVertexIndex[24]
    self.m_ComicIndex2 = [None] * 48  # was RwImVertexIndex[48]
    self.m_ComicIndex3 = [None] * 4  # was RwImVertexIndex[4]

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def DestroyBlurCamera(self, pCamera, pTexture) -> None: ...

    def CreateBlurCamera(self, pCamera, pTexture, nWidth, nHeight, fNearClipPlane, fFarClipPlane) -> "RwBool": ...
    def CreateEffect(self) -> "RwBool": ...

    def Create(self, width, height, zBuffer, fNearClipPlane, fFarClipPlane) -> "RwCamera": ...

    def BuildVertex(self, width, height) -> None: ...
    def SetRhwVertex(self, pVertex, nStartX, nStartY, width, height) -> None: ...
    def SetComicVertex(self, width, height) -> None: ...

    def UpdateBlurFilter(self, color) -> None: ...

    def Update_Power_None(self, color) -> None: ...
    def Update_Power_MonoPower(self, color) -> None: ...
    def Update_FakeHDRFiltering(self, color) -> None: ...

    def BeginCameraUpdate(self, color) -> "RwBool": ...
    def EndCameraUpdate(self, color) -> None: ...

    def CreateReductionTexture(self, nTextureSize) -> None: ...

    def KeyboardDownHandler(self, uiKeyData) -> "int": ...

    def DrawTexture(self) -> None: ...

    def SetCameraSize(self, rect) -> None: ...

    def RestoreHandler(self) -> "int": ...

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CNtlPostEffectCamera": ...
    def GetBlurCamera(self) -> "RwCamera":
        return m_pBlurCamera

# #endif
