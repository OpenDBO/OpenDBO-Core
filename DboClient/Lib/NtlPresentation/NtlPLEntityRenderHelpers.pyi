# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLEntityRenderHelpers.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLEntityRenderHelpers.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __NTL_PL_ENTITY_HELPERS_H__  (preprocessor? i barely know her)
__NTL_PL_ENTITY_HELPERS_H__ = True

from rptoon import *  # noqa: F403 (it is fine)
from rphanim import *  # noqa: F403 (it is fine)

#/< Bone Data 용
FRAME_MAP = dict
FRAME_MAP_ITER = dict.iterator

DEFAULT_INK_THICKNESS = 1.
@dataclass  # was a struct
class SToonData:
    self.pToonInk: "RpToonInk" = None
    self.pToonPaint: "RpToonPaint" = None
    self.pTexture: "RwTexture" = None

    def __init__(self, NULL):
        pass

@dataclass  # was a struct
class SEntityAtomicData:
    self.pData: "RpAtomic" = None
    self.bClone: "RwBool" = None
    self.pFrame: "RwFrame" = None

    def __init__(self, NULL):
        pass

ENTITY_ATOMIC_VEC = list
ENTITY_ATOMIC_VEC_ITER = list.iterator

@dataclass  # was a struct
class SEntityMaterialData:
    self.pMaterial: "RpMaterial" = None

    def __init__(self, NULL):
        pass

def Helper_SetToonClump(pClump, pToonData) -> None: ...  #/< Toon Data 설정한다.
def Helper_SetToonAtomic(pAtomic, pToonData) -> None: ...  #/< Toon Data 설정한다.
def Helper_SetToonAtomicRender(pAtomic, pToonData) -> None: ...  #/< Rendering을 할때Toon Data(Ink, Paint)를 설정한다.
def Helper_IsToonClump(pClump) -> "RwBool": ...  #/< 툰이 적용된 클럼프인지 확인한다.

def Helper_GetEnvMapAtomic(pClump) -> "RpAtomic": ...  #/< 환경맵이 적용된 Atomic을 반환한다.


def Helper_RemoveClumpAllAtomics(pClump) -> None: ...  #/< Clump의 모든 Atomic들을 Remove 한다.
def Helper_SetAtomicAllMaterialSkinInfo(pAtomic) -> None: ...  #/< Skin Material이 존재 하는 경우 Material에 Skin 정보


def Helper_SetClumpAllAtomics(pClump, pVecAtomicList, bClone=False) -> None: ...
def Helper_DestroyAllAtomics(pVecAtomicList) -> None: ...  #/< Atomic List를 Destory를 한다.

def Helper_SetHierarchyClumpSkin(pClump, pHierarchy) -> None: ...  #/< Clump의 모든 Atomic의 Skin에 Hierarchy를 넣어준다.
def Helper_GetHierarchyClump(pClump) -> "RpHAnimHierarchy": ...  #/< Clump의 Hierarchy 얻는다.

def Helper_BoneName(pFrame) -> "RwChar": ...  #/< Bone의 이름을 Return을 한다.
def Helper_AtomicName(pAtomic) -> "RwChar": ...  #/< Atomic의 이름을 Return을 한다.
def Helper_MaterialName(pMaterial) -> "RwChar": ...  #/< Material의 이름을 Return을 한다.

def Helper_GetBoneList(pClump, pFrame) -> "RwBool": ...  #/< Bone List를 얻어 온다.
def Helper_AtomicTestAlpha(pAtomic) -> "RwBool": ...  #/< Atomic에 Alpha가 있는지 알아내는 함수
def Helper_IsArmorType(pClump) -> "RwBool": ...


def Helper_ClumpCalcBoundingSphere(pClump, pSphere) -> None: ...  #/< Clump의 Bounding Sphere를 구한다.(Object Space)
def Helper_ClumpBoundingSphereRender(pClump, pSphere) -> None: ...
def Helper_ClumpWorldBoundingSphereRender(pSphere, byR=196, byG=196, byB=0, byA=255) -> None: ...

def Helper_SetClumpAllAtomicsEMUV(pClump, _pTexMap, _pTexMat, _EMUVWorking) -> None: ...
def Helper_ResetClumpAllAtomicsEMUV(pClump) -> None: ...

def Helper_SetClumpAllAtomicsSimpleMaterial(pClump, _SimpleMaterial) -> None: ...

# #endif
