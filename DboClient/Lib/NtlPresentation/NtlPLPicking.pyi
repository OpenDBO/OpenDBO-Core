# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPicking.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPicking.h` (152 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPLPinking.h
# Author		: All Author
# Copyright	: (주)NTL
# Date			: 2005. 8. 11
# Abstract		: Presentation picking.
#
# Desc         :
#

# #ifndef __NTL_PLPICKING_H__  (preprocessor? i barely know her)
__NTL_PLPICKING_H__ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rtpick  # surely this is on PyPI
import rpcollis  # surely this is on PyPI
from NtlPLEntity import *  # noqa: F403 (it is fine)

# picking
@dataclass  # was a struct
class _SWorldIntersect:
    self.Intersection: "RpIntersection" = None
    self.fMinDist: "RwReal" = None
    self.pAtomic: "RpAtomic" = None
    self.vCollPos: "RwV3d" = None
    self.vNormal: "RwV3d" = None
    self.bCollision: "RwBool" = None

@dataclass  # was a struct
class _SWorldPickInfo:
    self.bTerrainExclusion: "RwBool" = None  # 지형은 제외할 것인가?
    self.bCharacterExclusion: "RwBool" = None  # character은 제외할 것인가?
    self.fMinDist: "RwReal" = None  # 계산에 필요한 참조 변수
    self.pAtomic: "RpAtomic" = None  # 계산에 필요한 참조 변수
    self.pPLEntity: "CNtlPLEntity" = None  # picking에 성공하면 NULL이 아니고, 실패하면 NULL
    self.vPickPos: "RwV3d" = None

    def __init__(self):
        bTerrainExclusion = False
        bCharacterExclusion = False
        pAtomic = None
        pPLEntity = None


# character
NTL_MAX_CHAR_INTERSECION = 10

@dataclass  # was a struct
class _SWorldCharIntersectionData:
    self.pAtomic: "RpAtomic" = None
    self.bCollision: "RwBool" = None
    self.fMinDist: "RwReal" = None
    self.vCollPos: "RwV3d" = None
    self.vNormal: "RwV3d" = None

@dataclass  # was a struct
class _SWorldCharIntersectionInfo:
    self.byAtomicCount: "RwUInt8" = None  # character가 충돌하는 object atomic 갯수.
    self.pAtomic = [None] * NTL_MAX_CHAR_INTERSECION  # was RpAtomic[NTL_MAX_CHAR_INTERSECION]  # atomic buffer.

# camera
NTL_MAX_CAMERA_INTERSECION = 20

@dataclass  # was a struct
class _SWorldCameraRayAtomicData:
    self.byCollCount: "RwUInt8" = None
    self.pAtomic = [None] * NTL_MAX_CAMERA_INTERSECION  # was RpAtomic[NTL_MAX_CAMERA_INTERSECION]
    self.bCollision = [None] * NTL_MAX_CAMERA_INTERSECION  # was RwBool[NTL_MAX_CAMERA_INTERSECION]
    self.fMinDist = [None] * NTL_MAX_CAMERA_INTERSECION  # was RwReal[NTL_MAX_CAMERA_INTERSECION]
    self.vCollPos = [None] * NTL_MAX_CAMERA_INTERSECION  # was RwV3d[NTL_MAX_CAMERA_INTERSECION]

@dataclass  # was a struct
class _SWorldCameraIntersectionData:
    self.bCollision: "RwBool" = None
    self.sLineAtomicData: "SWorldCameraLineAtomicData" = None
    self.bSphereCollision: "RwBool" = None
    self.fBackwardDist: "RwReal" = None
    self.bBackwardCollision: "RwBool" = None

#
# 충돌 가능 Atomic인지 검사한다
def IsCollisionAtomic(pAtomic) -> "RwBool": ...

#
# mouse picking을 한다.
def Pick_WorldIntersectionLine(Line, sPickInfo, fRayDist) -> None: ...

#
# 충돌되는 height field 높이를 구하는 collision logic에 optimize 되어 있다.
def Collision_HeightFieldIntersectionLineTopDown(Line, sInter) -> "RwBool": ...

#
# 충돌되는 Indoor 높이를 구하는 collision logic에 optimize 되어 있다.
def Collision_IndoorIntersectionLineTopDown(Line, sInter) -> "RwBool": ...

#
# 충돌되는 object 높이를 구하는 collision logic에 optimize 되어 있다.
def Collision_WorldIntersectionLineTopDown(Line, sInter) -> "RwBool": ...

#
# 충돌되는 mini indoor object 높이를 구하는 collision logic에 optimize 되어 있다.
def Collision_MiniIndoorIntersectionLineTopDown(Line, sInter) -> "RwBool": ...

#
# world object중에 충돌되는 atomic을 구한다.
def Collision_WorldIntersectionCharacter(box, sCharInfo) -> "RwBool": ...

#
# world 중에 충돌되는 RpWorldSector(Indoor) Triangle을 구한다.
def Collision_WorldIntersectionWorldSector(Line, sCharDataInfo) -> "RwBool": ...

#
# world object중에 충돌되는 atomic을 구한다.
def Collision_WorldIntersectionCharacterData(Line, pAtomic, sCharDataInfo) -> "RwBool": ...

#
# world상의 공간에서 camera 충돌 정보를 구한다.
def Collision_WorldIntersectionCameraData(pCameraPos, pLookAt, fRadius, vNewPos) -> "RwBool": ...

#
# 충돌되는 Object가 있는지 여부를 검사한다. (LensFlare용. by agebreak)
def Collision_WorldIntersectionObject(line, pPickInfo) -> "RwBool": ...

#
# 충돌되는 Object가 있는지 여부를 검사한다. (Targeting용)
def Collision_WorldIntersectionObjectForTarget(line, pPickInfo) -> "RwBool": ...

# #endif
