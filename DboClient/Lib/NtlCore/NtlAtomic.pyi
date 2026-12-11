# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlAtomic.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlAtomic.h` (72 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlAtomicExt
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 11. 27
# Abstract		: NTl Atomic Extension
#
# Desc         :
#
# #ifndef _NTL_ATOMIC_EXT_H_  (preprocessor? i barely know her)
_NTL_ATOMIC_EXT_H_ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

# < !!!!!!!!!!!!!!!!!!!!!!Clump에 저장이 되므로 기존 값들을 절대 변경 하시면 안됩니다.!!!!!!!!!!!!!!!!!!!!!!!
class ENtlAtomicFlag(IntEnum):
    NTL_ATOMIC_FLAG_INVALID = 0x00000000

    NTL_TOON_NOT_EDGE = 0x00000001
    /**<Edge가 Rendering이 되지않음 */ = auto()
    NTL_TOON_DETAIL_EDGE = 0x00000002
    /**<Edge만 Vertex로 만든 Detail한 Edge가 찍힘*/ = auto()

    NTL_TWOSIDE = 0x00000010
    /**<TwoSide 공통 */ = auto()
    NTL_ALPHATEST = 0x00000020
    /**<AlphaTest 공통 */ = auto()
    NTL_ALPHA = 0x00000040
    /**<Alpha 공통 */ = auto()

    NTL_COLLISION = 0x00001000
    /**<Collision을 할건지 말건지 */ = auto()
    NTL_NOT_VISIBLE = 0x00002000
    /**<화면에 그릴지 안그릴지의 유무*/ = auto()
    NTL_DECAL_VISIBLE = 0x00004000
    /**<Decal을 표시할 건지 유무 */ = auto()
    NTL_CAMERA_COLLISION = 0x00020000
    /**<Not Visible 체크가 된것중에서 카메라 충돌을 할지의 유무 */ = auto()

    NTL_SHADOW_MAP = 0x00008000
    /**<ShadowMap을 생성할 건지(ShadowMap이 있는지 유무) */ = auto()

    NTL_RUNTIME_ALPHA = 0x00010000
    /**<RunTime에 Alpha가 적용이 되는 경우 */ = auto()
    NTL_TOON_EDGE_OFF = 0x00040000
    NTL_ENVMAP_TEX = 0x00080000
    /**<Enviroment map texture name */ = auto()
    NTL_EMBLEM_MARK = 0x00100000

    NTL_FINAL_SORT = (NTL_ALPHA | NTL_RUNTIME_ALPHA) /**<Alpha or RunTimeAlpha */


def RpNtlAtomicPluginAttach() -> "RwBool": ...
def RpNtlClumpSetData(pClump, pData) -> None: ...
def RpNtlAtomicSetData(pAtomic, pData) -> None: ...
def RpNtlAtomicGetData(pAtomic) -> None: ...

void RpNtlAtomicSetFlag(RpAtomic *pAtomic, RwUInt32 uiFlag); /**<ENtlAtomicFlag Option */
RwUInt32 RpNtlAtomicGetFlag(RpAtomic *pAtomic); /**<ENtlAtomicFlag Option */

def RpNtlAtomicGetUserDat4RwTex(_pAtomic) -> "RwTexture": ...
def RpNtlAtomicSetUserDat4RwTex(_pAtomic, _pUserDat) -> None: ...
def RpNtlAtomicSetUserDat(_pAtomic, _pUserDat) -> None: ...
def RpNtlAtomicGetUserDat(_pAtomic) -> None: ...
def RpNtlAtomicSetUserDatU16(pAtomic, uiSize) -> None: ...
def RpNtlAtomicGetUserDatU16(pAtomic) -> "RwUInt16": ...
def RpNtlAtomicSetUserDatReal(pAtomic, uiSize) -> None: ...
def RpNtlAtomicGetUserDatReal(pAtomic) -> "RwReal": ...
def RpNtlAtomicSetEnvTexName(_pAtomic, _EnvTexName) -> None: ...
def RpNtlAtomicGetEnvTexName(_pAtomic) -> "RwUInt16": ...

def RpNtlAtomicSetAlpha(pAtomic, alpha) -> None: ...
def RpNtlAtomicGetAlpha(pAtomic) -> "RwUInt8": ...

def RpNtlAtomicGetRenderCallBack(pAtomic) -> "RpAtomicCallBackRender": ...
def RpNtlAtomicSetRenderCallBack(pAtomic, atomicCallBackRender) -> None: ...

# #endif
