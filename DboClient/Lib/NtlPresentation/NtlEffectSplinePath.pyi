# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlEffectSplinePath.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlEffectSplinePath.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	NtlEffectSplinePath.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from rwcore import *  # noqa: F403 (it is fine)

import string  # surely this is on PyPI

from NtlPLProperty import *  # noqa: F403 (it is fine)

from rtquat import *  # noqa: F403 (it is fine)
from rtslerp import *  # noqa: F403 (it is fine)

@dataclass  # was a struct
class SNTL_SPLINE_CONTROL_POINT:
    self.pos: "RwV3d" = None
    self.rotate: "RwV3d" = None
    self.fTime: "RwReal" = None

@dataclass  # was a struct
class SNTL_SPLINE_CURVE_POINT:
    self.pos: "RwV3d" = None
    self.quat: "RtQuat" = None
    self.fTime: "RwReal" = None


class CNtlEffectSplinePath(CNtlPLProperty):
    # public:  (we are all consenting adults here)
    @dataclass  # was a struct
    class INFO:
        self.nAxisType: "RwInt32" = None
        self.nSplineType: "RwInt32" = None
        self.nCurveType: "RwInt32" = None
        self.nControlCount: "RwInt32" = None
        self.nCurveSubDivision: "RwInt32" = None
        self.vForwardFactor: "RwV3d" = None
        self.fPointSpeed: "RwReal" = None

        self.nRotateCount: "RwInt32" = None
        self.fRadius: "RwReal" = None
        self.bRotateDirection: "RwBool" = None
        self.fTime: "RwReal" = None
    class AXIS_TYPE(IntEnum):
        AXIS_X = 0x00
        AXIS_Y = auto()
        AXIS_Z = auto()

        AXIS_TYPE_MAX_COUNT = auto()
    class SPLINE_TYPE(IntEnum):
        SPLINE_TYPE_B = 0x00
        SPLINE_TYPE_CATMULL = auto()
        SPLINE_TYPE_HERMITE = auto()
        SPLINE_TYPE_BEZIER = auto()
        SPLINE_TYPE_LINE = auto()

        SPLINE_TYPE_MAX_COUNT = auto()

    self.m_Info: "INFO" = None

    self.m_pControlPoint: "SNTL_SPLINE_CONTROL_POINT" = None

    self.m_pCurveData: "SNTL_SPLINE_CURVE_POINT" = None
    self.m_nTotalCurveCount: "RwInt32" = None
    # public:  (we are all consenting adults here)
    def __init__(self, strName): ...
    def __del__(self): ...

    def Destroy(self) -> None: ...
    def SetInfo(self, Info) -> "RwBool": ...
    def Load(self, pFile) -> "RwBool": ...

    def FrameAnimation(self, fAniFrame, matWorld, bLoop, bUseRotate, fScale=1.0) -> None: ...

    # public:  (we are all consenting adults here)
    def Load(self, pDoc, pNode) -> "RwBool":
        return False
    def Save(self, pDoc, pNode) -> "RwBool":
        return False
