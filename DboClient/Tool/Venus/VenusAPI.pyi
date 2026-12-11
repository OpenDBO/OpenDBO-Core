# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusAPI.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusAPI.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusAPI.cpp
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# #ifndef _VENUS_API_  (preprocessor? i barely know her)
_VENUS_API_ = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

def VENUS_TRACE(fmt, *args) -> None: ...

def API_IntersectionPolygonFromRay(pRayPos, pRayDir, v0, v1, v2, pfSize) -> "RwBool": ...
def API_DistancePointFromRay(pRayPos, pRayDir, pPoint, pfParam=None) -> "RwReal": ...
def API_IntersectionSphereFromRay(pRayPos, pRayDir, pPoint, fSphrerRadius, pfParam=None) -> "RwBool": ...

def API_GetLocalRay(pLocalRayPos, pLocalRayDir, pLocalMatrix, pRayPos, pRayDir) -> None: ...
def API_IntersectionPlane(pRayPos, pRayDir, p0, p1, p2, p3, fDistance, b2Side=False) -> "RwBool": ...

def API_CalculationShpere(sphere, pClump) -> None: ...


def API_GetAtUpVecApplyAngle(outLookAtVec, outLookUpVec, vAngle) -> "RwBool": ...  #/< 주어진 각도로 LookAt,LookUp Vector를 구한다.
def API_GetAngle(vUpVec, vAtVec) -> "RwV3d": ...  #/< 주어진 vector로 Angle을 구한다.

# #endif
