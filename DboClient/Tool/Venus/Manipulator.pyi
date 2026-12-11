# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/Manipulator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/Manipulator.h` (114 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	Manipulator.h
#	Desc		:
#	Begin		:	2005. 1.20
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import d3dx9  # surely this is on PyPI
import rwcore  # surely this is on PyPI

N3_PI = 3.1415926535897932384626433832795028841971693993751
N3_RAD = lambda x: ((x)*(N3_PI/180.0))


#
# \ingroup Venus
# \brief 선택된 이펙트들의 이동,회전,크기변환등을 처리하는 클래스
# \date 2006-08-09
# \author agebreak
class CManipulator:
    # public:  (we are all consenting adults here)
    class AXIS_TYPE(IntEnum):
        AXIS_TYPE_X = 0x00
        AXIS_TYPE_Y = auto()
        AXIS_TYPE_Z = auto()
        AXIS_TYPE_XY = auto()
        AXIS_TYPE_YZ = auto()
        AXIS_TYPE_ZX = auto()
        AXIS_TYPE_XYZ = auto()
        AXIS_TYPE_NONE = auto()

    self.m_fCylinderRadius: "FLOAT" = None
    self.m_fSize: "FLOAT" = None
    self.m_vPosition: "D3DXVECTOR3" = None

    self.m_matWorld: "D3DXMATRIX" = None

    # Arrow Mesh 의 위치 좌표
    self.m_ArrowmatWorld = [None] * 3  # was D3DXMATRIX[3]

    # Render 할때의 위치 행렬
    self.m_matAxisWorld: "D3DXMATRIX" = None
    self.m_matViewWorld = [None] * 3  # was D3DXMATRIX[3]

    self.m_matRotatePlane: "RwMatrix" = None

    self.m_nArrowType: "RwInt32" = None

    RwIm3DVertex m_CylinderVertex[3][10]

    self.m_LineVertex = [None] * 6  # was RwIm3DVertex[6]

    self.m_ScalePlaneVertex = [None] * 9  # was RwIm3DVertex[9]
    self.m_RotatePlaneVertex = [None] * 20  # was RwIm3DVertex[20]
    self.m_MovePlaneVertex = [None] * 18  # was RwIm3DVertex[18]

    self.m_RotateLineVertex = [None] * 19  # was RwIm3DVertex[19]


    RwIm3DVertex m_IntersectionPlaneVertex[3][4]

    self.m_vOldIntersectionPoint: "RwV3d" = None
    self.m_posOldIntersectionPoint: "POINT" = None
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CManipulator": ...

    def Render(self, pViewMatrix) -> None: ...

    def RenderLine(self, nType) -> None: ...
    def RenderAxis(self, nType) -> None: ...
    def RenderPlane(self, nType) -> None: ...

    def SetSize(self, size) -> None: ...
    def SetScale(self, scale) -> None: ...
    def SetPosition(self, x, y, z) -> None: ...

    def Intersection3dPoint(self, pIntersectionPoint, pRayPos, pRayDir) -> "RwBool": ...

    def IntersectionStart(self, point) -> "RwBool": ...
    def IntersectionEnd(self) -> None: ...
    def IntersectionMove(self, pEditMatrix, point) -> "RwBool": ...
    def IntersectionMove(self, pEditVector, point) -> "RwBool": ...

    def IntersectionArrow(self, pRayPos, pRayDir) -> "int": ...

    def GetDrawScaleFactor(self, pRayPos, x, y, z, factor=30.) -> "FLOAT": ...
    def ModulateCameraScaleMatrix(self, mat, pRayPos, x, y, z, factor=30.) -> "FLOAT": ...
    def BuildAxis(self) -> None: ...

    def GetEditMatrix(self, matResult, nEditMode, nArrarType, gap) -> None: ...
    def GetMoveDistance(self, matMove, nArrarType, gap, fSpeed) -> None: ...

    def GetRotateDistance(self, pRotateMatrix, nArrarType, gap, fSpeed) -> None: ...
    def GetRotateDistance(self, pRotateVector, nArrarType, gap, fSpeed) -> None: ...

    def GetScaleDistance(self, pScaleMatrix, nArrarType, gap, fSpeed) -> None: ...
    def GetScaleDistance(self, pScaleVector, nArrarType, gap, fSpeed) -> None: ...

    # public:  (we are all consenting adults here)
    def GetArrowType(self) -> "int":
        return m_nArrowType
    def SetArrowType(self, nType) -> None:
        m_nArrowType = nType
