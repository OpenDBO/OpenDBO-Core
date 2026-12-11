# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/Manipulator.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/Manipulator.cpp` (1015 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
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

from StdAfx import *  # noqa: F403 (it is fine)
from VenusConfig import *  # noqa: F403 (it is fine)
from VenusAPI import *  # noqa: F403 (it is fine)
from VenusCamera import *  # noqa: F403 (it is fine)
from NtlEffectDefine import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from ..manipulator import *  # noqa: F403 (it is fine)

def __init__(self):
    SetPosition(.0f, .0f, .0f)
    m_fSize = 1.5
    m_fCylinderRadius = 0.8
    m_nArrowType = AXIS_TYPE_NONE

    BuildAxis()

    RwIm3DVertexSetRGBA(m_LineVertex[0], 255, 0, 0, 255)
    RwIm3DVertexSetRGBA(m_LineVertex[1], 0, 0, 0, 255)
    RwIm3DVertexSetRGBA(m_LineVertex[2], 0, 255, 0, 255)
    RwIm3DVertexSetRGBA(m_LineVertex[3], 0, 0, 0, 255)
    RwIm3DVertexSetRGBA(m_LineVertex[4], 0, 0, 255, 255)
    RwIm3DVertexSetRGBA(m_LineVertex[5], 0, 0, 0, 255)

    RwIm3DVertexSetPos(m_LineVertex[0], m_fSize,0.0,0.0)
    RwIm3DVertexSetPos(m_LineVertex[1], 0.0 , 0.0,0.0)
    RwIm3DVertexSetPos(m_LineVertex[2], 0.0 ,m_fSize,0.0)
    RwIm3DVertexSetPos(m_LineVertex[3], 0.0 ,0.0,0.0)
    RwIm3DVertexSetPos(m_LineVertex[4], 0.0 ,0.0,m_fSize)
    RwIm3DVertexSetPos(m_LineVertex[5], 0.0 ,0.0,0.0)

    fPlaneSize = m_fSize * (3./4.)
    # ====================================================
    # Move Plane
    # ====================================================
    # AXIS_TYPE_XY,
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[0], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[1], 255, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[2], 255, 255, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[3], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[4], 255, 255, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[5], 0, 255, 0, 75)

    RwIm3DVertexSetPos(m_MovePlaneVertex[0], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[1], fPlaneSize, 0.0,0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[2], fPlaneSize, fPlaneSize, 0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[3], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[4], fPlaneSize, fPlaneSize, 0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[5], 0.0, fPlaneSize,0.0)


    # AXIS_TYPE_YZ,
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[6], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[7], 0, 255, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[8], 0, 255, 255, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[9], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[10], 0, 255, 255, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[11], 0, 0, 255, 75)

    RwIm3DVertexSetPos(m_MovePlaneVertex[6], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[7], 0.0, fPlaneSize,0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[8], 0.0, fPlaneSize, fPlaneSize)
    RwIm3DVertexSetPos(m_MovePlaneVertex[9], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[10], 0.0, fPlaneSize, fPlaneSize)
    RwIm3DVertexSetPos(m_MovePlaneVertex[11], 0.0, 0.0, fPlaneSize)

    # AXIS_TYPE_ZX,
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[12], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[13], 0, 0, 255, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[14], 255, 0, 255, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[15], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[16], 255, 0, 255, 75)
    RwIm3DVertexSetRGBA(m_MovePlaneVertex[17], 255, 0, 0, 75)

    RwIm3DVertexSetPos(m_MovePlaneVertex[12], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[13], 0.0, 0.0, fPlaneSize)
    RwIm3DVertexSetPos(m_MovePlaneVertex[14], fPlaneSize, 0.0, fPlaneSize)
    RwIm3DVertexSetPos(m_MovePlaneVertex[15], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_MovePlaneVertex[16], fPlaneSize, 0.0, fPlaneSize)
    RwIm3DVertexSetPos(m_MovePlaneVertex[17], fPlaneSize, 0.0, 0.0)


    # ====================================================
    # Rotate Plane
    # ====================================================
    RwIm3DVertexSetPos(m_RotatePlaneVertex[0], 0., 0., 0.)
    RwIm3DVertexSetRGBA(m_RotatePlaneVertex[0], 200, 200, 200, 75)

    ROTATE_POINTS = 18
    constant = 2.0 * rwPI / ROTATE_POINTS
    for i in range(0, ROTATE_POINTS + 1):
        RwIm3DVertexSetPos(m_RotatePlaneVertex[i+1], RwCos(i * constant) * fPlaneSize, RwSin(i * constant) * fPlaneSize, 0.0)
        RwIm3DVertexSetRGBA(m_RotatePlaneVertex[i+1], 200, 200, 200, 75)

        m_RotateLineVertex[i].objVertex = m_RotatePlaneVertex[i+1].objVertex
        RwIm3DVertexSetRGBA(m_RotateLineVertex[i], 230, 230, 230, 150)

    # ====================================================
    # Scale Plane
    # ====================================================
    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[0], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[1], 255, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[2], 0, 255, 0, 75)

    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[3], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[4], 0, 0, 255, 75)
    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[5], 0, 255, 0, 75)

    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[6], 0, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[7], 255, 0, 0, 75)
    RwIm3DVertexSetRGBA(m_ScalePlaneVertex[8], 0, 0, 255, 75)

    RwIm3DVertexSetPos(m_ScalePlaneVertex[0], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_ScalePlaneVertex[1], fPlaneSize, 0.0,0.0)
    RwIm3DVertexSetPos(m_ScalePlaneVertex[2], 0.0, fPlaneSize,0.0)

    RwIm3DVertexSetPos(m_ScalePlaneVertex[3], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_ScalePlaneVertex[4], 0.0, 0.0,fPlaneSize)
    RwIm3DVertexSetPos(m_ScalePlaneVertex[5], 0.0, fPlaneSize,0.0)

    RwIm3DVertexSetPos(m_ScalePlaneVertex[6], 0.0, 0.0,0.0)
    RwIm3DVertexSetPos(m_ScalePlaneVertex[7], fPlaneSize, 0.0,0.0)
    RwIm3DVertexSetPos(m_ScalePlaneVertex[8], 0.0, 0.0, fPlaneSize)


    # ====================================================
    # Cylinder Vertex
    # ====================================================
    RwIm3DVertexSetPos(m_CylinderVertex[0][0], 0., 0.0, -m_fCylinderRadius)
    RwIm3DVertexSetRGBA(m_CylinderVertex[0][0], 255, 0, 0, 75)

    RwIm3DVertexSetPos(m_CylinderVertex[1][0], 0., 0.0, -m_fCylinderRadius)
    RwIm3DVertexSetRGBA(m_CylinderVertex[1][0], 0, 255, 0, 75)

    RwIm3DVertexSetPos(m_CylinderVertex[2][0], 0., 0.0, -m_fCylinderRadius)
    RwIm3DVertexSetRGBA(m_CylinderVertex[2][0], 0, 0, 255, 75)

    NUMPOINTS = 8
    fCylinderConstant = 2.0 * rwPI / NUMPOINTS
    fCylinderRadius = 0.15
    for i in range(0, NUMPOINTS + 1):
        RwIm3DVertexSetPos(m_CylinderVertex[0][i+1], RwCos(i * fCylinderConstant) * fCylinderRadius, RwSin(i * fCylinderConstant) * fCylinderRadius, 0.0)
        RwIm3DVertexSetRGBA(m_CylinderVertex[0][i+1], 255, 0, 0, 75)

        RwIm3DVertexSetPos(m_CylinderVertex[1][i+1], RwCos(i * fCylinderConstant) * fCylinderRadius, RwSin(i * fCylinderConstant) * fCylinderRadius, 0.0)
        RwIm3DVertexSetRGBA(m_CylinderVertex[1][i+1], 0, 255, 0, 75)

        RwIm3DVertexSetPos(m_CylinderVertex[2][i+1], RwCos(i * fCylinderConstant) * fCylinderRadius, RwSin(i * fCylinderConstant) * fCylinderRadius, 0.0)
        RwIm3DVertexSetRGBA(m_CylinderVertex[2][i+1], 0, 0, 255, 75)

    # ====================================================
    # Intersection Plane
    # ====================================================
    # AXIS_TYPE_XY
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[0][0], 1000., 1000., 0.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[0][1], -1000., 1000., 0.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[0][2], -1000., -1000., 0.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[0][3], 1000., -1000., 0.)

    # AXIS_TYPE_YZ
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[1][0], 0., 1000., 1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[1][1], 0., -1000., 1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[1][2], 0., -1000., -1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[1][3], 0., 1000., -1000.)

    # AXIS_TYPE_ZX
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[2][0], 1000., 0., 1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[2][1], -1000., 0., 1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[2][2], -1000., 0., -1000.)
    RwIm3DVertexSetPos(m_IntersectionPlaneVertex[2][3], 1000., 0., -1000.)

def __del__(self):
    pass  # TODO(snake): port the rest of this



#------------------------------------------------------------------
#	FuncName	: GetInstance
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetInstance(self) -> "CManipulator":
    instance: "CManipulator" = None
    return instance

#---------------------------------------------------------------------------
#Name		: BuildAxis
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def Render(self, pViewMatrix) -> None:
    m_matRotatePlane = *pViewMatrix
    RwMatrixGetPos(m_matRotatePlane).x = RwMatrixGetPos(m_matRotatePlane).y = RwMatrixGetPos(m_matRotatePlane).z = 0.

    vViewPosition = *RwMatrixGetPos(pViewMatrix)

    # 카메라와 Manipulator 와의 거리 계산을 통해서 스케일 비율 조절
    D3DXMatrixIdentity(m_matAxisWorld)
    ModulateCameraScaleMatrix(m_matAxisWorld, (D3DXVECTOR3 *)&vViewPosition, m_vPosition.x, m_vPosition.y, m_vPosition.z)

    matRotatePlane = m_matRotatePlane
    RwMatrixMultiply(m_matRotatePlane, matRotatePlane, (RwMatrix*)&m_matAxisWorld)

    for i in range(0, 3):
        m_matViewWorld[i] = m_ArrowmatWorld[i]
        ModulateCameraScaleMatrix(m_matViewWorld[i], (D3DXVECTOR3 *)&vViewPosition, m_vPosition.x, m_vPosition.y, m_vPosition.z)

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, False)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

    RenderPlane(m_nArrowType)
    RenderLine(m_nArrowType)
    RenderAxis(m_nArrowType)
    RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)
    RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)

    matWorld: "RwMatrix" = None
    RwMatrixSetIdentity(matWorld)
    RwD3D9SetTransform(D3DTS_WORLD, matWorld)

def RenderLine(self, nType) -> None:
    match nType:
        case AXIS_TYPE_X:
            if RwIm3DTransform(m_LineVertex, 2, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
                RwIm3DEnd()
        break
        case AXIS_TYPE_Y:
            if RwIm3DTransform(m_LineVertex+2, 2, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
                RwIm3DEnd()
        break
        case AXIS_TYPE_Z:
            if RwIm3DTransform(m_LineVertex+4, 2, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
                RwIm3DEnd()
        break
        case AXIS_TYPE_XY:
            if RwIm3DTransform(m_LineVertex, 4, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
                RwIm3DEnd()
        break
        case AXIS_TYPE_YZ:
            if RwIm3DTransform(m_LineVertex+2, 4, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
                RwIm3DEnd()
        break
        case AXIS_TYPE_ZX:
            if RwIm3DTransform(m_LineVertex+4, 2, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
                RwIm3DEnd()
        if RwIm3DTransform(m_LineVertex, 2, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()
        break
        case AXIS_TYPE_NONE:
            if RwIm3DTransform(m_LineVertex, 6, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
                RwIm3DEnd()

def RenderAxis(self, nType) -> None:
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)
    for i in range(0, 3):
        if m_nArrowType == AXIS_TYPE_Y or m_nArrowType == AXIS_TYPE_Z or m_nArrowType == AXIS_TYPE_YZ:
            if (i == 0) continue
        if m_nArrowType == AXIS_TYPE_X or m_nArrowType == AXIS_TYPE_Z or m_nArrowType == AXIS_TYPE_ZX:
            if (i == 1) continue
        if m_nArrowType == AXIS_TYPE_X or m_nArrowType == AXIS_TYPE_Y or m_nArrowType == AXIS_TYPE_XY:
            if (i == 2) continue

        if RwIm3DTransform(m_CylinderVertex[i], 10, (RwMatrix *)&m_matViewWorld[i], rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPETRIFAN )
            RwIm3DEnd()
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

def RenderPlane(self, nType) -> None:
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    match CVenusConfig.GetInstance().m_nEditMode:
        case CVenusConfig::
            EDIT_MODE_MOVE:
                pass  # TODO(snake): port the rest of this
            match nType:
                case AXIS_TYPE_XY:
                    if RwIm3DTransform(m_MovePlaneVertex, 6, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                        RwIm3DEnd()
                break
                case AXIS_TYPE_YZ:
                    if RwIm3DTransform(m_MovePlaneVertex+6, 6, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                        RwIm3DEnd()
                break
                case AXIS_TYPE_ZX:
                    if RwIm3DTransform(m_MovePlaneVertex+12, 6, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                        RwIm3DEnd()
                break
                case AXIS_TYPE_NONE:
                    if RwIm3DTransform(m_MovePlaneVertex, 18, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                        RwIm3DEnd()
                break
        break
        case CVenusConfig::
            EDIT_MODE_ROTATE:
                pass  # TODO(snake): port the rest of this
            if RwIm3DTransform(m_RotatePlaneVertex, 20, (RwMatrix *)&m_matRotatePlane, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPETRIFAN)
                RwIm3DEnd()
            if RwIm3DTransform(m_RotateLineVertex, 19, (RwMatrix *)&m_matRotatePlane, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                RwIm3DRenderPrimitive(rwPRIMTYPEPOLYLINE)
                RwIm3DEnd()
        break
        case CVenusConfig::
            EDIT_MODE_SCALE:
                pass  # TODO(snake): port the rest of this
            match nType:
                case AXIS_TYPE_XY:
                    if RwIm3DTransform(m_ScalePlaneVertex, 3, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                        RwIm3DEnd()
                break
                case AXIS_TYPE_YZ:
                    if RwIm3DTransform(m_ScalePlaneVertex+3, 3, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                        RwIm3DEnd()
                break
                case AXIS_TYPE_ZX:
                    if RwIm3DTransform(m_ScalePlaneVertex+6, 3, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                        RwIm3DEnd()
                break
                case AXIS_TYPE_NONE:
                    if RwIm3DTransform(m_ScalePlaneVertex, 9, (RwMatrix *)&m_matAxisWorld, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
                        RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                        RwIm3DEnd()
                break
        break
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLBACK)

#---------------------------------------------------------------------------
#Name		: SetSize
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def SetSize(self, size) -> None:
    m_fSize = size
    if m_fSize < 0.0:
        m_fSize = 0.0001

    BuildAxis()

#---------------------------------------------------------------------------
#Name		: SetPosition
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def SetPosition(self, x, y, z) -> None:
    D3DXMatrixTranslation(m_matWorld, x, y, z)
    m_vPosition.x = x
    m_vPosition.y = y
    m_vPosition.z = z

    BuildAxis()

#---------------------------------------------------------------------------
#Name		: Intersection3dPoint
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def Intersection3dPoint(self, pIntersectionPoint, pRayPos, pRayDir) -> "RwBool":
    matArrowWorld = *(CVenusCamera.GetInstance().GetViewMatrix())
    RwMatrixGetPos(matArrowWorld).x = RwMatrixGetPos(matArrowWorld).y = RwMatrixGetPos(matArrowWorld).z = 0.
    RwMatrixTranslate(matArrowWorld, (RwV3d *)&m_vPosition, rwCOMBINEPOSTCONCAT)

    matPlaneWorld: "RwMatrix" = None
    RwMatrixTranslate(matPlaneWorld, (RwV3d *)&m_vPosition, rwCOMBINEREPLACE)

    fDistance = -10000.
    pos = [None] * 4  # was RwV3d[4]
    RwV3d vLocalRayPos, vLocalRayDir
    match m_nArrowType:
        case AXIS_TYPE_X:
            case AXIS_TYPE_Y:
                case AXIS_TYPE_Z:
                    API_GetLocalRay(vLocalRayPos, vLocalRayDir, matArrowWorld, pRayPos, pRayDir)
                    pos[0] = m_IntersectionPlaneVertex[AXIS_TYPE_X][0].objVertex
                    pos[1] = m_IntersectionPlaneVertex[AXIS_TYPE_X][1].objVertex
                    pos[2] = m_IntersectionPlaneVertex[AXIS_TYPE_X][2].objVertex
                    pos[3] = m_IntersectionPlaneVertex[AXIS_TYPE_X][3].objVertex

                    if API_IntersectionPlane(vLocalRayPos, vLocalRayDir, pos[0], pos[1], pos[2], pos[3], fDistance, True):
                        pIntersectionPoint.x = pIntersectionPoint.y = pIntersectionPoint.z = 0.
                        match m_nArrowType:
                            case AXIS_TYPE_X:
                                pIntersectionPoint.x = pRayPos.x + pRayDir.x * fDistance
                                break
                            case AXIS_TYPE_Y:
                                pIntersectionPoint.y = pRayPos.y + pRayDir.y * fDistance
                                break
                            case AXIS_TYPE_Z:
                                pIntersectionPoint.z = pRayPos.z + pRayDir.z * fDistance
                                break
        break
        case AXIS_TYPE_XY:
            case AXIS_TYPE_YZ:
                case AXIS_TYPE_ZX:
                    API_GetLocalRay(vLocalRayPos, vLocalRayDir, matPlaneWorld, pRayPos, pRayDir)

                    pos[0] = m_IntersectionPlaneVertex[m_nArrowType-AXIS_TYPE_XY][0].objVertex
                    pos[1] = m_IntersectionPlaneVertex[m_nArrowType-AXIS_TYPE_XY][1].objVertex
                    pos[2] = m_IntersectionPlaneVertex[m_nArrowType-AXIS_TYPE_XY][2].objVertex
                    pos[3] = m_IntersectionPlaneVertex[m_nArrowType-AXIS_TYPE_XY][3].objVertex

                    if API_IntersectionPlane(vLocalRayPos, vLocalRayDir, pos[0], pos[1], pos[2], pos[3], fDistance, True):
                        pIntersectionPoint.x = pRayPos.x + pRayDir.x * fDistance
                        pIntersectionPoint.y = pRayPos.y + pRayDir.y * fDistance
                        pIntersectionPoint.z = pRayPos.z + pRayDir.z * fDistance
        break

    if fDistance < 0.:
        return False

    return True

#---------------------------------------------------------------------------
#Name		: IntersectionStart
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def IntersectionStart(self, point) -> "RwBool":
    RwV3d vRayPos, vRayDir
    CVenusCamera.GetInstance().GetMouseRay(point, vRayPos, vRayDir)

    m_nArrowType = CManipulator.GetInstance().IntersectionArrow(vRayPos, vRayDir)
    if m_nArrowType == CManipulator.AXIS_TYPE_NONE:
        return False

    match CVenusConfig.GetInstance().m_nEditMode:
        case CVenusConfig::
            EDIT_MODE_MOVE:
                pass  # TODO(snake): port the rest of this
            IntersectionPoint = [ 0., 0., 0. ]
            if Intersection3dPoint(IntersectionPoint, vRayPos, vRayDir):
                m_vOldIntersectionPoint = IntersectionPoint
        break
        case CVenusConfig::
            EDIT_MODE_ROTATE:
                pass  # TODO(snake): port the rest of this
        case CVenusConfig::
            EDIT_MODE_SCALE:
                pass  # TODO(snake): port the rest of this
            m_posOldIntersectionPoint = point
        break
    return (m_nArrowType == AXIS_TYPE_NONE) ? False : True
#---------------------------------------------------------------------------
#Name		: IntersectionEnd
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def IntersectionEnd(self) -> None:
    m_nArrowType = AXIS_TYPE_NONE

#---------------------------------------------------------------------------
#Name		: IntersectionMove
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def IntersectionMove(self, pEditMatrix, point) -> "RwBool":
    match CVenusConfig.GetInstance().m_nEditMode:
        case CVenusConfig::
            EDIT_MODE_MOVE:
                pass  # TODO(snake): port the rest of this
            RwV3d vRayPos, vRayDir
            CVenusCamera.GetInstance().GetMouseRay(point, vRayPos, vRayDir)

            vIntersectionPoint: "RwV3d" = None
            if Intersection3dPoint(vIntersectionPoint, vRayPos, vRayDir):
                gap: "RwV3d" = None
                RwV3dSubMacro(gap, vIntersectionPoint, m_vOldIntersectionPoint)
                m_vOldIntersectionPoint = vIntersectionPoint

                RwMatrixTranslate(pEditMatrix, gap, rwCOMBINEREPLACE)
                return True
        break
        case CVenusConfig::
            EDIT_MODE_ROTATE:
                pass  # TODO(snake): port the rest of this
            gap: "POINT" = None
            gap.x = point.x - m_posOldIntersectionPoint.x
            gap.y = point.y - m_posOldIntersectionPoint.y
            m_posOldIntersectionPoint = point

            GetRotateDistance(pEditMatrix, m_nArrowType, gap, CVenusConfig.GetInstance().m_fEditRotateSpeed)
            return True
        break
        case CVenusConfig::
            EDIT_MODE_SCALE:
                pass  # TODO(snake): port the rest of this
            gap: "POINT" = None
            gap.x = point.x - m_posOldIntersectionPoint.x
            gap.y = point.y - m_posOldIntersectionPoint.y
            m_posOldIntersectionPoint = point

            GetScaleDistance(pEditMatrix, m_nArrowType, gap, CVenusConfig.GetInstance().m_fEditScaleSpeed)
            return True
        break
    return False

#---------------------------------------------------------------------------
#Name		: IntersectionMove
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def IntersectionMove(self, pEditVector, point) -> "RwBool":
    match CVenusConfig.GetInstance().m_nEditMode:
        case CVenusConfig::
            EDIT_MODE_MOVE:
                pass  # TODO(snake): port the rest of this
            RwV3d vRayPos, vRayDir
            CVenusCamera.GetInstance().GetMouseRay(point, vRayPos, vRayDir)

            vIntersectionPoint: "RwV3d" = None
            if Intersection3dPoint(vIntersectionPoint, vRayPos, vRayDir):
                RwV3dSubMacro(pEditVector, vIntersectionPoint, m_vOldIntersectionPoint)
                m_vOldIntersectionPoint = vIntersectionPoint
                return True
        break
        case CVenusConfig::
            EDIT_MODE_ROTATE:
                pass  # TODO(snake): port the rest of this
            gap: "POINT" = None
            gap.x = point.x - m_posOldIntersectionPoint.x
            gap.y = point.y - m_posOldIntersectionPoint.y
            m_posOldIntersectionPoint = point

            GetRotateDistance(pEditVector, m_nArrowType, gap, CVenusConfig.GetInstance().m_fEditRotateSpeed)
            return True
        break
        case CVenusConfig::
            EDIT_MODE_SCALE:
                pass  # TODO(snake): port the rest of this
            gap: "POINT" = None
            gap.x = point.x - m_posOldIntersectionPoint.x
            gap.y = point.y - m_posOldIntersectionPoint.y
            m_posOldIntersectionPoint = point

            GetScaleDistance(pEditVector, m_nArrowType, gap, CVenusConfig.GetInstance().m_fEditScaleSpeed)
            return True
        break
    return False

#---------------------------------------------------------------------------
#Name		: IntersectionArrow
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def IntersectionArrow(self, pRayPos, pRayDir) -> "int":
    nInsectionType = AXIS_TYPE_NONE

    # ===================================================
    # Plane 면 체크
    # ===================================================
    RwV3d vLocalRayPos, vLocalRayDir
    API_GetLocalRay(vLocalRayPos, vLocalRayDir, (RwMatrix*)&m_matAxisWorld, pRayPos, pRayDir)

    match CVenusConfig.GetInstance().m_nEditMode:
        case CVenusConfig::
            EDIT_MODE_MOVE:
                pass  # TODO(snake): port the rest of this
            fSize = 0.
            pos = [None] * 3  # was RwV3d[3]
            for i in range(0, 3):
                pos[0] = m_MovePlaneVertex[i * 6 + 0].objVertex
                pos[1] = m_MovePlaneVertex[i * 6 + 1].objVertex
                pos[2] = m_MovePlaneVertex[i * 6 + 2].objVertex

                if API_IntersectionPolygonFromRay(vLocalRayPos, vLocalRayDir, pos[0], pos[1], pos[2], fSize):
                    return nInsectionType = AXIS_TYPE_XY + i
                elif API_IntersectionPolygonFromRay(vLocalRayPos, vLocalRayDir, pos[0], pos[2], pos[1], fSize):
                    return nInsectionType = AXIS_TYPE_XY + i

                pos[0] = m_MovePlaneVertex[i * 6 + 3].objVertex
                pos[1] = m_MovePlaneVertex[i * 6 + 4].objVertex
                pos[2] = m_MovePlaneVertex[i * 6 + 5].objVertex

                if API_IntersectionPolygonFromRay(vLocalRayPos, vLocalRayDir, pos[0], pos[1], pos[2], fSize):
                    return nInsectionType = AXIS_TYPE_XY + i
                elif API_IntersectionPolygonFromRay(vLocalRayPos, vLocalRayDir, pos[0], pos[2], pos[1], fSize):
                    return nInsectionType = AXIS_TYPE_XY + i
        break
        case CVenusConfig::
            EDIT_MODE_ROTATE:
                pass  # TODO(snake): port the rest of this
            fPlaneSize = m_fSize * (3./4.)
            fPlaneSize *= RwV3dLength(RwMatrixGetUp(m_matRotatePlane))

            if API_IntersectionSphereFromRay(pRayPos, pRayDir, RwMatrixGetPos(m_matRotatePlane), fPlaneSize):
                return nInsectionType = AXIS_TYPE_XYZ
        break
        case CVenusConfig::
            EDIT_MODE_SCALE:
                pass  # TODO(snake): port the rest of this
            fSize = 0.
            pos = [None] * 3  # was RwV3d[3]
            for i in range(0, 3):
                pos[0] = m_ScalePlaneVertex[i * 3 + 0].objVertex
                pos[1] = m_ScalePlaneVertex[i * 3 + 1].objVertex
                pos[2] = m_ScalePlaneVertex[i * 3 + 2].objVertex

                if API_IntersectionPolygonFromRay(vLocalRayPos, vLocalRayDir, pos[0], pos[1], pos[2], fSize):
                    return nInsectionType = AXIS_TYPE_XY + i
                elif API_IntersectionPolygonFromRay(vLocalRayPos, vLocalRayDir, pos[0], pos[2], pos[1], fSize):
                    return nInsectionType = AXIS_TYPE_XY + i
        break

    # ===================================================
    # Mesh üũ
    # ===================================================
    for i in range(0, 3):
        RwV3d vLocalRayPos, vLocalRayDir
        API_GetLocalRay(vLocalRayPos, vLocalRayDir, (RwMatrix*)&m_matViewWorld[i], pRayPos, pRayDir)

        point = [ 0, 0, -m_fCylinderRadius/2. ]
        if API_IntersectionSphereFromRay(vLocalRayPos, vLocalRayDir, point, m_fCylinderRadius/2.):
            return nInsectionType = (AXIS_TYPE_X+i)

    return nInsectionType

#---------------------------------------------------------------------------
#Name		: BuildAxis
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def GetDrawScaleFactor(self, pRayPos, x, y, z, factor) -> "FLOAT":
    distance = sqrtf((pRayPos.x-x)*(pRayPos.x-x) + (pRayPos.y-y)*(pRayPos.y-y) + (pRayPos.z-z)*(pRayPos.z-z))
    return distance / factor

#---------------------------------------------------------------------------
#Name		: BuildAxis
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def ModulateCameraScaleMatrix(self, mat, pRayPos, x, y, z, factor) -> "FLOAT":
    distancefactor = GetDrawScaleFactor(pRayPos, x, y, z, factor)

    # a uniform scale (the D3DX header of the engine has no D3DXMatrixScaling)
    scalematrix: "D3DXMATRIX" = None
    D3DXMatrixIdentity(scalematrix)
    scalematrix._11 = scalematrix._22 = scalematrix._33 = distancefactor
    D3DXMatrixMultiply(mat, scalematrix, mat)

    mat._41 *= distancefactor
    mat._42 *= distancefactor
    mat._43 *= distancefactor

    D3DXMatrixMultiply(mat, mat, m_matWorld)

    return distancefactor


#---------------------------------------------------------------------------
#Name		: BuildAxis
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def BuildAxis(self) -> None:
    rot: "D3DXMATRIX" = None
    D3DXMatrixIdentity( rot )
    D3DXMatrixTranslation( m_ArrowmatWorld[0], m_fSize, 0, 0 )
    D3DXMatrixRotationY( rot, N3_RAD(-90) )
    D3DXMatrixMultiply( m_ArrowmatWorld[0], rot, m_ArrowmatWorld[0] )

    D3DXMatrixTranslation( m_ArrowmatWorld[1], 0, m_fSize, 0 )
    D3DXMatrixRotationX( rot, N3_RAD(90) )
    D3DXMatrixMultiply( m_ArrowmatWorld[1], rot, m_ArrowmatWorld[1] )

    D3DXMatrixTranslation( m_ArrowmatWorld[2], 0, 0, m_fSize )
    D3DXMatrixRotationY( rot, N3_RAD(180) )
    D3DXMatrixMultiply( m_ArrowmatWorld[2], rot, m_ArrowmatWorld[2] )

#---------------------------------------------------------------------------
#Name		: GetEditMatrix
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def GetEditMatrix(self, matResult, nEditMode, nArrarType, gap) -> None:
    match nEditMode:
        case CVenusConfig::
            EDIT_MODE_MOVE:
                pass  # TODO(snake): port the rest of this
            GetMoveDistance(matResult, nArrarType, gap, CVenusConfig.GetInstance().m_fEditMoveSpeed)
        break
        case CVenusConfig::
            EDIT_MODE_ROTATE:
                pass  # TODO(snake): port the rest of this
            GetRotateDistance(matResult, nArrarType, gap, CVenusConfig.GetInstance().m_fEditRotateSpeed)
        break
        case CVenusConfig::
            EDIT_MODE_SCALE:
                pass  # TODO(snake): port the rest of this
            GetScaleDistance(matResult, nArrarType, gap, CVenusConfig.GetInstance().m_fEditScaleSpeed)
        break

#---------------------------------------------------------------------------
#Name		: GetMoveDistance
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def GetMoveDistance(self, matMove, nArrarType, gap, fSpeed) -> None:
    vMoveDistance = [ 0., 0., 0. ]
    match nArrarType:
        case AXIS_TYPE_X:
            vMoveDistance.x = -gap.x * fSpeed
        break
        case AXIS_TYPE_Y:
            vMoveDistance.y = -gap.y * fSpeed
        break
        case AXIS_TYPE_Z:
            vMoveDistance.z = -gap.y * fSpeed
        break
        case AXIS_TYPE_XY:
            vMoveDistance.x = -gap.x * fSpeed
            vMoveDistance.y = -gap.y * fSpeed
        break
        case AXIS_TYPE_YZ:
            vMoveDistance.y = -gap.y * fSpeed
            vMoveDistance.z = -gap.x * fSpeed
        break
        case AXIS_TYPE_ZX:
            vMoveDistance.x = -gap.x * fSpeed
            vMoveDistance.z = -gap.y * fSpeed
        break
    RwMatrixTranslate(matMove, vMoveDistance, rwCOMBINEREPLACE)

#------------------------------------------------------------------
#	FuncName	: GetRotateDistance
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetRotateDistance(self, pRotateMatrix, nArrarType, gap, fSpeed) -> None:
    vRotate: "RwV3d" = None
    GetRotateDistance(vRotate, nArrarType, gap, fSpeed)

    RwMatrixRotate(pRotateMatrix, VEC_X, vRotate.x, rwCOMBINEREPLACE)
    RwMatrixRotate(pRotateMatrix, VEC_Y, vRotate.y, rwCOMBINEPRECONCAT)
    RwMatrixRotate(pRotateMatrix, VEC_Z, vRotate.z, rwCOMBINEPRECONCAT)

#------------------------------------------------------------------
#	FuncName	: GetRotateDistance
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetRotateDistance(self, pRotateVector, nArrarType, gap, fSpeed) -> None:
    pRotateVector.x = pRotateVector.y = pRotateVector.z = 0.
    match nArrarType:
        case AXIS_TYPE_X:
            pRotateVector.x = gap.x * fSpeed
        break
        case AXIS_TYPE_Y:
            pRotateVector.y = gap.x * fSpeed
        break
        case AXIS_TYPE_Z:
            pRotateVector.z = gap.y * fSpeed
        break
        case AXIS_TYPE_XYZ:
            pRotateVector.z = gap.x * fSpeed
            pRotateVector.x = gap.y * fSpeed
        break
        case _:
            NTL_ASSERTE(not "default")
        break

#------------------------------------------------------------------
#	FuncName	: GetScaleDistance
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetScaleDistance(self, pScaleMatrix, nArrarType, gap, fSpeed) -> None:
    vScale: "RwV3d" = None
    GetScaleDistance(vScale, nArrarType, gap, fSpeed)

    RwMatrixScale(pScaleMatrix, vScale, rwCOMBINEREPLACE)

#------------------------------------------------------------------
#	FuncName	: GetScaleDistance
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetScaleDistance(self, pScaleVector, nArrarType, gap, fSpeed) -> None:
    pScaleVector.x = pScaleVector.y = pScaleVector.z = 1.
    match nArrarType:
        case AXIS_TYPE_X:
            pScaleVector.x += gap.x * fSpeed
        break
        case AXIS_TYPE_Y:
            pScaleVector.y += gap.y * fSpeed
        break
        case AXIS_TYPE_Z:
            pScaleVector.z += gap.y * fSpeed
        break
        case AXIS_TYPE_XY:
            case AXIS_TYPE_YZ:
                case AXIS_TYPE_ZX:
                    pScaleVector.x += gap.y * fSpeed
                    pScaleVector.y += gap.y * fSpeed
                    pScaleVector.z += gap.y * fSpeed
        break
