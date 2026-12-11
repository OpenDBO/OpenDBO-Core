# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusGrid.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusGrid.cpp` (308 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusGrid.cpp
#	Desc		:
#	Begin		:	2004.9.30
#	Copyright	:	ⓒ 2004 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venusgrid import *  # noqa: F403 (it is fine)

from NtlPLGlobal import *  # noqa: F403 (it is fine)

from VenusCamera import *  # noqa: F403 (it is fine)

from ..manipulator import *  # noqa: F403 (it is fine)

from VenusAPI import *  # noqa: F403 (it is fine)

from NtlDebug import *  # noqa: F403 (it is fine)

def __init__(self):
    m_nTileCount = 40
    m_fGridWidth = 1.
    m_nVertexCount = 0
    m_pVertex = None

    m_bIntersection = False

    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[0], 1000., 0., 1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[1], -1000., 0., 1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[2], -1000., 0., -1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[3], 1000., 0., -1000.)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def GetInstance(self) -> "CVenusGrid":
    grid: "CVenusGrid" = None
    return grid

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self) -> "RwBool":
    CreateGrid(m_nTileCount)

    return True


#------------------------------------------------------------------
#	FuncName	: CreateGrid
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def CreateGrid(self, nTileCount) -> "RwBool":
    if m_pVertex != None:
        NTL_ARRAY_DELETE(m_pVertex)
        m_pVertex = None

    m_nTileCount = nTileCount
    m_nVertexCount = (m_nTileCount + 1) * 2 * (m_nTileCount + 1) * 2

    nGap = (m_nTileCount / 2) % 5


    NTL_ASSERTE(m_pVertex == None)
    m_pVertex = NTL_NEW RwIm3DVertex[m_nVertexCount]

    pBufferVertices = m_pVertex

    # 가로
    for i in range(0, m_nTileCount + 1):
        if (i % 5) != nGap:
            RwIm3DVertexSetRGBA(pBufferVertices, 170, 170, 170, 255)
        else:
            RwIm3DVertexSetRGBA(pBufferVertices, 255, 255, 255, 255)
        if i == m_nTileCount / 2:
            RwIm3DVertexSetRGBA(pBufferVertices, 255, 0, 0, 255)
        pBufferVertices += 1

        if (i % 5) != nGap:
            RwIm3DVertexSetRGBA(pBufferVertices, 170, 170, 170, 255)
        else:
            RwIm3DVertexSetRGBA(pBufferVertices, 255, 255, 255, 255)
        if i == m_nTileCount / 2:
            RwIm3DVertexSetRGBA(pBufferVertices, 255, 0, 0, 255)
        pBufferVertices += 1
    # 세로
    for i in range(0, m_nTileCount + 1):
        if (i % 5) != nGap:
            RwIm3DVertexSetRGBA(pBufferVertices, 170, 170, 170, 255)
        else:
            RwIm3DVertexSetRGBA(pBufferVertices, 255, 255, 255, 255)
        if i == m_nTileCount / 2:
            RwIm3DVertexSetRGBA(pBufferVertices, 0, 0, 255, 255)
        pBufferVertices += 1

        if (i % 5) != nGap:
            RwIm3DVertexSetRGBA(pBufferVertices, 170, 170, 170, 2550)
        else:
            RwIm3DVertexSetRGBA(pBufferVertices, 255, 255, 255, 255)
        if i == m_nTileCount / 2:
            RwIm3DVertexSetRGBA(pBufferVertices, 0, 0, 255, 255)
        pBufferVertices += 1
    SetGridWidth(m_fGridWidth)
    return True

#------------------------------------------------------------------
#	FuncName	: SetGridWidth
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetGridWidth(self, fGridWidth) -> "RwBool":
    m_fGridWidth = fGridWidth

    # 아직 버텍스버퍼가 생성되지 않았으면 값만 설정한다.
    if not m_pVertex:
        return True

    fStart = (m_nTileCount / 2) * fGridWidth
    vStartPosition = [-fStart, 0, -fStart]

    # 가로
    pBufferVertices = m_pVertex
    for i in range(0, m_nTileCount + 1):
        RwIm3DVertexSetPos(pBufferVertices, vStartPosition.x, vStartPosition.y, vStartPosition.z + (fGridWidth*i))
        pBufferVertices += 1

        RwIm3DVertexSetPos(pBufferVertices, vStartPosition.x + (fGridWidth*m_nTileCount), vStartPosition.y, vStartPosition.z + (fGridWidth*i))
        pBufferVertices += 1
    # 세로
    for i in range(0, m_nTileCount + 1):
        RwIm3DVertexSetPos(pBufferVertices, vStartPosition.x + (fGridWidth*i), vStartPosition.y, vStartPosition.z)
        pBufferVertices += 1

        RwIm3DVertexSetPos(pBufferVertices, vStartPosition.x + (fGridWidth*i), vStartPosition.y, vStartPosition.z + (fGridWidth*m_nTileCount))
        pBufferVertices += 1

    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[0], fStart, 0., fStart)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[1], -fStart, 0., fStart)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[2], -fStart, 0., -fStart)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[3], fStart, 0., -fStart)

    return True


#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> "RwBool":
    if m_pVertex != None:
        NTL_ARRAY_DELETE(m_pVertex)
        m_pVertex = None

    return True


#------------------------------------------------------------------
#	FuncName	: Render
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Render(self) -> "RwBool":
    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    if RwIm3DTransform(m_pVertex, m_nVertexCount, None, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
        RwIm3DEnd()

    matArrow: "RwMatrix" = None
    CVenusCamera.GetInstance().GetArrowMatrix(matArrow)

    vViewMatrix = *CVenusCamera.GetInstance().GetViewMatrix()

    CManipulator.GetInstance().SetPosition(RwMatrixGetPos(matArrow).x, RwMatrixGetPos(matArrow).y, RwMatrixGetPos(matArrow).z)
    CManipulator.GetInstance().Render(vViewMatrix)

    return True

def Intersection3dPoint(self, pIntersectionPoint, pCenter, pRayPos, pRayDir) -> "RwBool":
    matWorld: "RwMatrix" = None
    RwMatrixSetIdentity(matWorld)

    RwV3d vLocalRayPos, vLocalRayDir
    API_GetLocalRay(vLocalRayPos, vLocalRayDir, matWorld, pRayPos, pRayDir)

    pos = [None] * 4  # was RwV3d[4]
    pos[0] = m_IntersectionPlaneVertex[0].objVertex
    pos[1] = m_IntersectionPlaneVertex[1].objVertex
    pos[2] = m_IntersectionPlaneVertex[2].objVertex
    pos[3] = m_IntersectionPlaneVertex[3].objVertex

    fDistance: "RwReal" = None
    if API_IntersectionPlane(vLocalRayPos, vLocalRayDir, pos[0], pos[1], pos[2], pos[3], fDistance, True):
        pIntersectionPoint.x = pRayPos.x + pRayDir.x * fDistance
        pIntersectionPoint.y = pRayPos.y + pRayDir.y * fDistance
        pIntersectionPoint.z = pRayPos.z + pRayDir.z * fDistance
        return True
    return False

#---------------------------------------------------------------------------
#Name		: IntersectionStart
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def IntersectionStart(self, point, pCenter) -> "RwBool":
    RwV3d vRayPos, vRayDir
    CVenusCamera.GetInstance().GetMouseRay(point, vRayPos, vRayDir)

    IntersectionPoint = [ 0., 0., 0. ]
    if Intersection3dPoint(IntersectionPoint, pCenter, vRayPos, vRayDir):
        m_vOldIntersectionPoint = IntersectionPoint

        m_bIntersection = True

        m_vOldCenter = *pCenter

        return True
    return False

#---------------------------------------------------------------------------
#Name		: IntersectionEnd
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def IntersectionEnd(self) -> None:
    m_bIntersection = False

#---------------------------------------------------------------------------
#Name		: IntersectionMove
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def IntersectionMove(self, pMove, point, pCenter) -> "RwBool":
    RwV3d vRayPos, vRayDir
    CVenusCamera.GetInstance().GetMouseRay(point, vRayPos, vRayDir)

    vIntersectionPoint = [ 0., 0., 0. ]

    if Intersection3dPoint(vIntersectionPoint, pCenter, vRayPos, vRayDir):
        vCenterMove: "RwV3d" = None
        RwV3dSubMacro(vCenterMove, pCenter, m_vOldCenter)

        RwV3dSubMacro(pMove, m_vOldIntersectionPoint, vIntersectionPoint)

        RwV3dAdd(pMove, pMove, vCenterMove)

        m_vOldCenter = *pCenter
        m_vOldIntersectionPoint = vIntersectionPoint

        return True
    return False
