# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusCamera.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusCamera.cpp` (486 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#	File		:	VenusFramework.h
#	Desc		:
#	Begin		:	2005. 7.28
#	Copyright	:	ⓒ 2005 by agebreak CO., Ltd
#	Author		:	agebreak
#	Update		:
#***********************************************************************************

from StdAfx import *  # noqa: F403 (it is fine)
from ..venuscamera import *  # noqa: F403 (it is fine)

from NtlPLGlobal import *  # noqa: F403 (it is fine)
from rtpick import *  # noqa: F403 (it is fine)

import d3dx9  # surely this is on PyPI

from NtlEffectDefine import *  # noqa: F403 (it is fine)

def __init__(self):
    m_vTargetPosition.x = 0.
    m_vTargetPosition.y = 0.
    m_vTargetPosition.z = 0.

    m_fViewDistance = 10.

    m_bRButtonDown = False
    m_RButtonDownPosition.x = 0
    m_RButtonDownPosition.y = 0

    m_bMButtonDown = False
    m_MButtonDownPosition.x = 0
    m_MButtonDownPosition.y = 0

    m_fMoveSpeed = 0.1
    m_fRotateSpeed = 0.1
    m_fWheelSpeed = 0.5

    SetPostEffectFilters(POST_EFFECT_FILTER_NONE)

    # 게임이 60.0f이기때문에 게임과 똑같이 맞춘다.
    SetFov(60.0)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetInstance(self) -> "CVenusCamera":
    camera: "CVenusCamera" = None
    return camera

#------------------------------------------------------------------
#	FuncName	: Destroy
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Destroy(self) -> None:
    RpWorldRemoveCamera (CNtlPLGlobal.m_pRpWorld, m_pCamera)
    CNtlPostEffectCamera.Destroy()

#------------------------------------------------------------------
#	FuncName	: Create
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Create(self, width, height, zBuffer, fNearClipPlane, fFarClipPlane) -> "RwCamera":
    CNtlPostEffectCamera.Create(width, height, zBuffer, fNearClipPlane, fFarClipPlane)

    CNtlPLGlobal.SetActiveCamera(m_pCamera)
    RpWorldAddCamera(CNtlPLGlobal.m_pRpWorld, m_pCamera)

    return m_pCamera


#------------------------------------------------------------------
#	FuncName	: InitViewMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def InitViewMatrix(self) -> None:
    InitViewMatrix(m_pCamera)
    InitViewMatrix(m_pFakeHDRCamera)

def InitViewMatrix(self, pCamera) -> None:
    pFrame = RwCameraGetFrame(pCamera)

    vViewPosition = [ 0., 0., -m_fViewDistance]

    RwFrameTranslate(pFrame, vViewPosition, rwCOMBINEREPLACE)
    RwFrameTranslate(pFrame, m_vTargetPosition, rwCOMBINEPOSTCONCAT)

    pMatrix = RwFrameGetMatrix(pFrame)
    vRight = *RwMatrixGetRight(pMatrix)
    RwFrameRotate(pFrame, vRight, 30, rwCOMBINEPOSTCONCAT)

#------------------------------------------------------------------
#	FuncName	: MouseMessages
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def MouseMessages(self, uMsg, point, zDelta, nFlags) -> None:
    match uMsg:
        case WM_MOUSEWHEEL:
            fWheelSpeed = m_fWheelSpeed
            if nFlags & MK_CONTROL:
                fWheelSpeed *= 0.1
            if nFlags & MK_SHIFT:
                fWheelSpeed *= 10.1
            m_fViewDistance -= (zDelta / 120) * fWheelSpeed
            UpdateViewMatrix()
        break
        case WM_RBUTTONDOWN:
            m_bRButtonDown = True
            m_RButtonDownPosition = point
        break
        case WM_RBUTTONUP:
            m_bRButtonDown = False
        break
        case WM_MBUTTONDOWN:
            m_bMButtonDown = True
            m_MButtonDownPosition = point
        break
        case WM_MBUTTONUP:
            m_bMButtonDown = False
        break
        case WM_MOUSEMOVE:
            if m_bRButtonDown and m_bMButtonDown:
                gap: "POINT" = None
                gap.x = point.x - m_RButtonDownPosition.x
                gap.y = point.y - m_RButtonDownPosition.y

                MoveViewMatrix(gap, m_pCamera)
                MoveViewMatrix(gap, m_pFakeHDRCamera)

                UpdateViewMatrix()
                m_RButtonDownPosition = point
            elif m_bRButtonDown:
                gap: "POINT" = None
                gap.x = point.x - m_RButtonDownPosition.x
                gap.y = point.y - m_RButtonDownPosition.y

                RotateViewMatrix(gap, m_pCamera)
                RotateViewMatrix(gap, m_pFakeHDRCamera)

                UpdateViewMatrix()

                m_RButtonDownPosition = point
            # else if (m_bMButtonDown)
            # {
            # POINT gap;
            # gap.x = point.x - m_MButtonDownPosition.x;
            # gap.y = point.y - m_MButtonDownPosition.y;
            #
            # RwFrame* pFrame = RwCameraGetFrame(m_pRwCamera);
            # RwMatrix* pMatrix = RwFrameGetMatrix(pFrame);
            #
            # RwV3d vFront = *RwMatrixGetAt(pMatrix);
            # vFront.y = 0.f;
            # RwV3dNormalize (&vFront, &vFront);
            #
            # RwV3d vRight = *RwMatrixGetRight(pMatrix);
            # RwV3dNormalize (&vRight, &vRight);
            #
            # if (gap.x != 0)
            # {
            # m_vTargetPosition.x += vRight.x * gap.x * 0.1f;
            # m_vTargetPosition.y += vRight.y * gap.x * 0.1f;
            # m_vTargetPosition.z += vRight.z * gap.x * 0.1f;
            # }
            # if (gap.y != 0)
            # {
            # m_vTargetPosition.x += vFront.x * gap.y * 0.1f;
            # m_vTargetPosition.y += vFront.y * gap.y * 0.1f;
            # m_vTargetPosition.z += vFront.z * gap.y * 0.1f;
            # }
            #
            # UpdateViewMatrix();
            #
            # m_MButtonDownPosition = point;
            # }
        break

#-------------------------------------------------	-----------------
#	FuncName	: RotateViewMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def RotateViewMatrix(self, gap, pCamera) -> None:
    pFrame = RwCameraGetFrame(pCamera)
    pMatrix = RwFrameGetMatrix(pFrame)
    vPosition = *RwMatrixGetPos(pMatrix)
    vPosition.x = -vPosition.x
    vPosition.y = -vPosition.y
    vPosition.z = -vPosition.z

    RwFrameTranslate(pFrame, vPosition, rwCOMBINEPOSTCONCAT)

    if gap.x != 0:
        RwFrameRotate(pFrame, VEC_Y, gap.x * -m_fRotateSpeed, rwCOMBINEPOSTCONCAT)
    if gap.y != 0:
        vRight = *RwMatrixGetRight(pMatrix)
        RwFrameRotate(pFrame, vRight, gap.y * m_fRotateSpeed, rwCOMBINEPOSTCONCAT)
#-------------------------------------------------	-----------------
#	FuncName	: RotateViewMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def MoveViewMatrix(self, gap, pCamera) -> None:
    pFrame = RwCameraGetFrame(pCamera)
    matView = *RwFrameGetMatrix(pFrame)

    vHeight = [ 0, 0, 0 ]
    if gap.y != 0:
        vHeight.y += gap.y * m_fMoveSpeed

    RwMatrixTranslate(matView, vHeight, rwCOMBINEPOSTCONCAT)

    vLength: "RwV3d" = None
    RwV3dSubMacro(vLength, m_vTargetPosition, RwMatrixGetPos(matView))
    m_fViewDistance = RwV3dLength(vLength)

    if RwV3dLength(vLength) != 0:
        RwV3dNormalize(vLength, vLength)

    *RwMatrixGetAt(matView) = vLength
    RwV3dCrossProduct(RwMatrixGetUp(matView), RwMatrixGetAt(matView), RwMatrixGetRight(matView))
    RwFrameTransform(pFrame, matView, rwCOMBINEREPLACE)

#-------------------------------------------------	-----------------
#	FuncName	: UpdateViewMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateViewMatrix(self, pMove) -> None:
    if m_bRButtonDown:
        return

    m_vTargetPosition.x += pMove.x
    m_vTargetPosition.y += pMove.y
    m_vTargetPosition.z += pMove.z
    UpdateViewMatrix()

#------------------------------------------------------------------
#	FuncName	: UpdateViewMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateViewMatrix(self) -> None:
    UpdateViewMatrix(m_pCamera)
    UpdateViewMatrix(m_pFakeHDRCamera)
#------------------------------------------------------------------
#	FuncName	: UpdateViewMatrix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def UpdateViewMatrix(self, pCamera) -> None:
    pFrame = RwCameraGetFrame(pCamera)
    pMatrix = RwFrameGetMatrix(pFrame)

    vPosition = *RwMatrixGetPos(pMatrix)
    vPosition.x = -vPosition.x
    vPosition.y = -vPosition.y
    vPosition.z = -vPosition.z

    RwFrameTranslate(pFrame, vPosition, rwCOMBINEPOSTCONCAT)

    vPosition.x = RwMatrixGetAt(pMatrix).x * -m_fViewDistance
    vPosition.y = RwMatrixGetAt(pMatrix).y * -m_fViewDistance
    vPosition.z = RwMatrixGetAt(pMatrix).z * -m_fViewDistance

    RwFrameTranslate(pFrame, vPosition, rwCOMBINEPOSTCONCAT)
    RwFrameTranslate(pFrame, m_vTargetPosition, rwCOMBINEPOSTCONCAT)

#------------------------------------------------------------------
#	FuncName	: GetMouseRay
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def GetMouseRay(self, point, vRayPos, vRayDir) -> None:
    lineCameraRay: "RwLine" = None
    v2dScreenPos: "RwV2d" = None
    v2dScreenPos.x = point.x
    v2dScreenPos.y = point.y

    RwCameraCalcPixelRay(m_pCamera, lineCameraRay, v2dScreenPos)
    vRayDir = lineCameraRay.end - lineCameraRay.start
    RwV3dNormalize(vRayDir, vRayDir)

    matViewInvert: "RwMatrix" = None
    RwMatrixInvert(matViewInvert, RwCameraGetViewMatrix(m_pCamera))
    vRayPos = *RwMatrixGetPos(matViewInvert)

#---------------------------------------------------------------------------
#Name		: GetArrowPos
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def GetArrowMatrix(self, matArrow) -> "RwBool":
    vPosition: "RwV3d" = None
    fNearPlane = RwCameraGetNearClipPlane(m_pCamera) + 1.

    vOffset = *RwCameraGetViewOffset(m_pCamera)
    vViewWindow = *RwCameraGetViewWindow(m_pCamera)

    vPosition.x = -vOffset.x + fNearPlane * ( vViewWindow.x + vOffset.x)
    vPosition.y = vOffset.y + fNearPlane * (-vViewWindow.y - vOffset.y)
    vPosition.z = fNearPlane

    vPosition.x -= 0.1
    vPosition.y += 0.1

    LTM = *RwFrameGetLTM(RwCameraGetFrame(m_pCamera))

    RwV3dTransformPoint(vPosition, vPosition, LTM)

    RwMatrixGetPos(LTM).x = RwMatrixGetPos(LTM).y = RwMatrixGetPos(LTM).z = 0.
    RwMatrixTransform(matArrow, LTM, rwCOMBINEREPLACE)

    RwMatrixTranslate(matArrow, vPosition, rwCOMBINEPOSTCONCAT)

    return True
#---------------------------------------------------------------------------
#Name		: GetClumpMatrix
#Desc		:
#Return	:
#Parameter	:
#---------------------------------------------------------------------------
def GetClumpMatrix(self, matClump) -> "RwBool":
    vPosition: "RwV3d" = None
    fNearPlane = RwCameraGetNearClipPlane(m_pCamera) + 1.

    vOffset = *RwCameraGetViewOffset(m_pCamera)
    vViewWindow = *RwCameraGetViewWindow(m_pCamera)

    vPosition.x = -vOffset.x + fNearPlane * (-vViewWindow.x + vOffset.x)
    vPosition.y = vOffset.y + fNearPlane * (-vViewWindow.y - vOffset.y)
    vPosition.z = fNearPlane

    vPosition.x += 0.1
    vPosition.y += 0.1

    LTM = *RwFrameGetLTM(RwCameraGetFrame(m_pCamera))

    RwV3dTransformPoint(vPosition, vPosition, LTM)

    RwMatrixGetPos(LTM).x = RwMatrixGetPos(LTM).y = RwMatrixGetPos(LTM).z = 0.
    RwMatrixTransform(matClump, LTM, rwCOMBINEREPLACE)

    RwMatrixTranslate(matClump, vPosition, rwCOMBINEPOSTCONCAT)

    return True

def GetViewMatrix(self) -> "RwMatrix":
    pFrame = RwCameraGetFrame(m_pCamera)
    return RwFrameGetMatrix(pFrame)

def GetViewPosition(self) -> "RwV3d":
    return RwMatrixGetPos(GetViewMatrix())

def SetStaticView(self, eStaticView) -> None:
    RwV3d vPos, vUp, vRight, vAt
    vUp = YAxis

    match eStaticView:
        case E_STATIC_VIEW_FRONT:
            vPos = ZAxis * -m_fViewDistance
        vRight = XAxis
        vAt = ZAxis
        break
        case E_STATIC_VIEW_BACK:
            vPos = ZAxis * m_fViewDistance
        vRight = XAxis * -1.0
        vAt = ZAxis * -1.0
        break
        case E_STATIC_VIEW_LEFT:
            vPos = XAxis * m_fViewDistance
        vRight = ZAxis
        vAt = XAxis * -1.0
        break
        case E_STATIC_VIEW_RIGHT:
            vPos = XAxis * -m_fViewDistance
        vRight = ZAxis * -1.0
        vAt = XAxis
        break
        case E_STATIC_VIEW_UP:
            vPos = YAxis * m_fViewDistance
        vUp = ZAxis * -1.0
        vRight = XAxis * -1.0
        vAt = YAxis * -1.0
        break
        case E_STATIC_VIEW_DOWN:
            vPos = YAxis * -m_fViewDistance
        vUp = ZAxis
        vRight = XAxis * -1.0
        vAt = YAxis
        break

    pmatCamera = GetViewMatrix()
    *RwMatrixGetRight(pmatCamera) = vRight
    *RwMatrixGetUp(pmatCamera) = vUp
    *RwMatrixGetAt(pmatCamera) = vAt
    *RwMatrixGetPos(pmatCamera) = vPos
    RwMatrixUpdate(pmatCamera)

    # FakeHDR 카메라도 업데이트 해줘야 한다.
    pFrame = RwCameraGetFrame(m_pFakeHDRCamera)
    pmatHDRCamera = RwFrameGetMatrix(pFrame)
    *pmatHDRCamera = *pmatCamera

    UpdateViewMatrix()
