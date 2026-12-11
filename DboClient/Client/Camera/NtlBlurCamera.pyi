# -*- coding: utf-8 -*-
"""
DboClient/Client/Camera/NtlBlurCamera.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Client/Camera/NtlBlurCamera.h` (197 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlBlurCamera.h
#	Desc		:
#	Begin		:	2006. 2.13
#	Copyright	:	占쏙옙 2006 by Mahwang CO., Ltd
#	Author		:	Mahwang
#	Update		:
#***********************************************************************************

# #ifndef _NTL_BLUR_CAMERA_  (preprocessor? i barely know her)
_NTL_BLUR_CAMERA_ = True


from rtcharse import *  # noqa: F403 (it is fine)
from NtlGameCamera import *  # noqa: F403 (it is fine)
from d3dx9 import *  # noqa: F403 (it is fine)

D3DFVF_VERTEX = (D3DFVF_XYZ|D3DFVF_TEX1)
@dataclass  # was a struct
class D3D_VERTEX:
    RwReal x, y, z
    RwReal u, v

D3DFVF_RHW_VERTEX = (D3DFVF_XYZRHW|D3DFVF_TEX1)
@dataclass  # was a struct
class D3D_RHW_VERTEX:
    RwReal x, y, z, w
    RwReal u, v

class CNtlBlurCamera(CNtlGameCamera):
    # private:  (we are all consenting adults here)
    self.m_nBlurTextureWidth: "RwInt32" = None
    self.m_nBlurTextureHeight: "RwInt32" = None

    self.m_pSourceTexture: "RwTexture" = None

    self.m_pTempCamera: "RwCamera" = None
    self.m_pTempTexture: "RwTexture" = None

    self.m_pGaussianCamera: "RwCamera" = None
    self.m_pGaussianTexture: "RwTexture" = None

    self.m_pPowerCamera: "RwCamera" = None
    self.m_pPowerTexture: "RwTexture" = None

    self.m_pReductionCamera: "RwCamera" = None
    self.m_pReductionTexture: "RwTexture" = None

    self.m_pFakeHDRCamera: "RwCamera" = None
    self.m_pFakeHDRTexture: "RwTexture" = None

    self.m_pTestTexture: "RwTexture" = None

    self.m_pBlurCamera: "RwCamera" = None

    self.m_Vertex = [None] * 4  # was D3D_VERTEX[4]

    self.m_RhwVertex = [None] * 4  # was D3D_RHW_VERTEX[4]
    self.m_ReductionVertex = [None] * 4  # was D3D_RHW_VERTEX[4]

    self.m_lpDevice: "LPDIRECT3DDEVICE9" = None

    class EFFECT_PASS(IntEnum):
        EFFECT_PASS_NONE = 0
        EFFECT_PASS_LASTDRAW = auto()
        EFFECT_PASS_BLOOM = auto()
        EFFECT_PASS_POWER = auto()
        EFFECT_PASS_MONO = auto()
        EFFECT_PASS_MONO_POWER = auto()
        EFFECT_PASS_GAUSSAIN_X = auto()
        EFFECT_PASS_GAUSSAIN_Y = auto()

        EFFECT_PASS_16BOX = auto()
        EFFECT_PASS_64BOX = auto()

        EFFECT_PASS_MAX_COUNT = auto()

    self.m_lpEffect: "LPD3DXEFFECT" = None  # Effect File Handler
    self.m_hTechnique: "D3DXHANDLE" = None

    self.m_hMapWidth: "D3DXHANDLE" = None
    self.m_hMapHeight: "D3DXHANDLE" = None

    self.m_hGaussainWeight: "D3DXHANDLE" = None

    self.m_hPowerHeight: "D3DXHANDLE" = None
    self.m_hBloomHeight: "D3DXHANDLE" = None

    class BLUR_FILLTER(IntEnum):
        BLUR_FILLTER_NONE = 0
        BLUR_FILLTER_GAUSSIAN = auto()
        BLUR_FILLTER_16BOX = auto()
        BLUR_FILLTER_64BOX = auto()
        BLUR_FILLTER_REDUCTION = auto()
        BLUR_FILLTER_FAKE_HDR = auto()

        BLUR_FILLTER_MAX_COUNT = auto()
    class POWER_FILLTER(IntEnum):
        POWER_FILLTER_NONE = 0
        POWER_FILLTER_BLOOM = auto()
        POWER_FILLTER_POWER = auto()
        POWER_FILLTER_MONO = auto()
        POWER_FILLTER_MONO_POWER = auto()

        POWER_FILLTER_MAX_COUNT = auto()
    class LAST_RENDER(IntEnum):
        LAST_RENDER_NONE = 0
        LAST_RENDER_POWER = auto()
        LAST_RENDER_FILLTER = auto()

        LAST_RENDER_MAX_COUNT = auto()

    self.m_bDrawTexture: "RwBool" = None

    self.m_nPowerType: "RwInt32" = None
    self.m_nBlurType: "RwInt32" = None

    self.m_nRenderType: "RwInt32" = None

    self.m_fPowerHeight: "RwReal" = None

    self.m_fBloomHeightLight: "RwReal" = None
    self.m_nTextureReductionSize: "RwInt32" = None

    self.m_nFakeHDRBlurCount: "RwInt32" = None


    # 가우시안
    class AnonymousEnum2699(IntEnum):  # 가중치 계산할 개수
        GAUSSION_WEIGHT_COUNT = 7
    self.m_fGaussainDispersion_sq: "RwReal" = None  # 占싻삼옙占쏙옙 占쏙옙占쏙옙
    self.m_fGaussainWeightTable = [None] * GAUSSION_WEIGHT_COUNT  # was RwReal[GAUSSION_WEIGHT_COUNT]  # ����ġ �迭


    self.m_handleKeyDown: "INPUT_HANDLE" = None

    # Help Draw Vertex
    self.m_SourceVertex = [None] * 4  # was D3D_RHW_VERTEX[4]
    self.m_PowerVertex = [None] * 4  # was D3D_RHW_VERTEX[4]
    self.m_FinalVertex = [None] * 4  # was D3D_RHW_VERTEX[4]


    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def DestroyBlurCamera(self, pCamera, pTexture) -> None: ...

    def KeyboardDownHandler(self, uiKeyData) -> "int": ...

    def CreateBlurCamera(self, pCamera, pTexture, nWidth, nHeight, fNearClipPlane, fFarClipPlane) -> "RwBool": ...
    def CreateEffect(self) -> "RwBool": ...

    def Create(self, width, height, zBuffer, fNearClipPlane, fFarClipPlane) -> "RwCamera": ...

    def Update(self, color, hWnd) -> None: ...

    def Update_Power_None(self, color, hWnd) -> None: ...
    def Update_Power_Bloom(self, color, hWnd) -> None: ...
    def Update_Power_Power(self, color, hWnd) -> None: ...
    def Update_Power_Mono(self, color, hWnd) -> None: ...
    def Update_Power_MonoPower(self, color, hWnd) -> None: ...

    def Update_GaussainFiltering(self, color, hWnd) -> None: ...
    def Update_ReductionFiltering(self, color, hWnd) -> None: ...
    def Update_FakeHDRFiltering(self, color, hWnd) -> None: ...
    def Update_16BoxFiltering(self, color, hWnd) -> None: ...
    def Update_64BoxFiltering(self, color, hWnd) -> None: ...

    def Update_Last(self, color, hWnd) -> None: ...

    def Update_Power(self, color, hWnd) -> None: ...

    def DrawTexture(self) -> None: ...
    def DrawInfo(self, pCharset, iIdx) -> None: ...

    def UpdateGaussainWeightTable(self, dispersion) -> None: ...

    def CreateReductionTexture(self, nTextureSize) -> None: ...

    # public:  (we are all consenting adults here)
    def GetBlurCamera(self) -> "RwCamera":
        return m_pBlurCamera

# #endif
