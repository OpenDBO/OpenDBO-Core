# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLApi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLApi.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLApi.h
# Author		: All Author
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation layer api function.
#
# Desc         :
#

# #ifndef __NTL_PLAPI_H__  (preprocessor? i barely know her)
__NTL_PLAPI_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

DISPATCHSIZE = (1000)

def API_PLInit() -> "RwBool": ...
def API_PLTerminate() -> None: ...

API_PL_CLAMP = lambda x, min, max: (x = (x < min ? min : x < max ? x : max))

E2I = lambda val: *((int*)&val) ///< Enum형을 Int형으로 변경한다.


def API_PL_LoadAtomic(filename, pTexturePath) -> "RpAtomic": ...
def API_PL_LoadClump(filename) -> "RpClump": ...

def API_PL_LoadUVAnimDict(strFullName) -> "RtDict": ...

def API_PL_PathnameDestroy(buffer) -> None: ...
def API_PL_PathnameCreate(srcBuffer) -> "RwChar": ...

def API_PL_DeleteAtomic(pAtomic) -> "RwBool": ...
def API_PL_DeleteTexture(pTexture) -> "RwBool": ...

def API_PL_TranslationAtomic(pAtomic, Pos, OpCombineType) -> "RwBool": ...
def API_PL_RotationAtomic(pAtomic, Rot, OpCombineType) -> "RwBool": ...

def API_PL_AtomicSetTexture(pAtomic, pTexture) -> "RwBool": ...
def API_PL_AtomicGetTexture(pAtomic) -> "RwTexture": ...
def API_PL_AtomicSetGeoFlags(pAtomic, arg1) -> None: ...
def API_PL_AtomicGetMaterial(pAtomic) -> "RpMaterial": ...
def API_PL_AtomicSetMaterialSetAlpha(pAtomic, AlphaValue) -> None: ...

def API_PL_8BColorClamp(pDst, Value) -> None: ...  # 8bits color clamping from the value
def API_PL_1BColorClamp(pDst, Value) -> None: ...  # 1.0f based color clamping from the value


def API_PL_RasterSaveImage(pRaster, pszFileName) -> None: ...  #/< Raster를 Image로 저장(.png, .bmp)
def API_PL_RasterSaveImage(pRaster, pszFileName, _Width, _Height) -> None: ...  #/< Raster를 Image로 저장(.png, .bmp)

def API_PL_CameraLookAt(pCamera, pSetCameraPos, pTarget, pSentInUp=None, fAtAxisRot=0.0) -> None: ...

def API_PL_CameraMatrixLookAt(pMat, pSetCameraPos, pTarget) -> None: ...

def API_PL_Calc3DPosTo2D(v3DPos, nWidth, nHeight, bOutSideReturn=False) -> "RwV2d": ...  #/< 3D좌표를 2D좌표로 변환한다

def API_PL_RenderWireMesh(atomic, data) -> "RpAtomic": ...  #/< Atomic을 Wireframe으로 표시한다.


# #endif
