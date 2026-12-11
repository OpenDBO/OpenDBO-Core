# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusGrid.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/VenusGrid.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusGrid.h
#	Desc		:
#	Begin		:	2004.9.30
#	Copyright	:	ⓒ 2004 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

from rwcore import *  # noqa: F403 (it is fine)


#
# \ingroup Venus
# \brief 화면에 Grid를 그리는 클래스
# \date 2006-08-01
# \author agebreak
class CVenusGrid:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def GetInstance(self) -> "CVenusGrid": ...

    def Create(self) -> "RwBool": ...
    def Destroy(self) -> "RwBool": ...

    def CreateGrid(self, nTileCount) -> "RwBool": ...  #/< 그리드를 생성한다.


    def Render(self) -> "RwBool": ...  #/< 그리드를 화면에 렌더링 한다.

    #/ Intersection된 포인터를 찾는다.
    def Intersection3dPoint(self, pIntersectionPoint, pCenter, pRayPos, pRayDir) -> "RwBool": ...
    def IntersectionStart(self, point, pCenter) -> "RwBool": ...
    def IntersectionEnd(self) -> None: ...
    def IntersectionMove(self, pMove, point, pCenter) -> "RwBool": ...

    # Get/Set 메소드
    def SetTileCount(self, nTileCont) -> None:  #/< 타일 개수를 설정한다.
        m_nTileCount = nTileCont
    def GetTileCount(self) -> "RwInt32":  #/< 타일 개수를 반환한다.
        return m_nTileCount

    def SetGridWidth(self, fGridWidth) -> "RwBool": ...  #/< 그리드의 넓이를 설정한다.
    def GetGridWidth(self) -> "RwReal":  #/< 그리디의 넓이를 반환한다.
        return m_fGridWidth

    def GetIntersection(self) -> "RwBool":  #/< Intersection 유무를 반환한다.
        return m_bIntersection

    # protected:  (we are all consenting adults here)
    self.m_nTileCount: "RwInt32" = None  #/< 타일 개수
    self.m_nVertexCount: "RwInt32" = None  #/< 버텍스 개수
    self.m_fGridWidth: "RwReal" = None  #/< Grid 넓이
    self.m_pVertex: "RwIm3DVertex" = None  #/< 버텍스 버퍼의 포인터
    self.m_bIntersection: "RwBool" = None  #/< Intersection 유무
    self.m_vOldIntersectionPoint: "RwV3d" = None  #/< 이전 Intersection 위치
    self.m_IntersectionPlaneVertex = [None] * 4  # was RwIm3DVertex[4]  #/< Intersection된 Plane의 버텍스
    self.m_vOldCenter: "RwV3d" = None  #/< 이전 중심점
