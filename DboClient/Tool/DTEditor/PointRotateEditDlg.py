# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/PointRotateEditDlg.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/PointRotateEditDlg.cpp` (1233 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PointRotateEditDlg.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from PointRotateEditDlg import *  # noqa: F403 (it is fine)
from DTEditorGlobal import *  # noqa: F403 (it is fine)

# renderware
import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rtintsec  # surely this is on PyPI
import rpcollis  # surely this is on PyPI
import rtquat  # surely this is on PyPI
import rtanim  # surely this is on PyPI
import rphanim  # surely this is on PyPI
import rptoon  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rpid  # surely this is on PyPI
import rpmatfx  # surely this is on PyPI

import rpuvanim  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI
import rpprtadv  # surely this is on PyPI

# framework
from NtlCamera import *  # noqa: F403 (it is fine)

# presentation
from NtlPLGlobal import *  # noqa: F403 (it is fine)
from NtlPLApi import *  # noqa: F403 (it is fine)

# simulation
from NtlDTProp import *  # noqa: F403 (it is fine)

EDIT_BOX_PLANE_NONE = -1
EDIT_BOX_PLANE_FRONT = 0
EDIT_BOX_PLANE_BACK = 1
EDIT_BOX_PLANE_LEFT = 2
EDIT_BOX_PLANE_RIGHT = 3
EDIT_BOX_PLANE_UP = 4
EDIT_BOX_PLANE_DOWN = 5


@dataclass  # was a struct
class SPickEditData:
    self.bSuccess: "RwBool" = None
    self.fDist: "RwReal" = None
    self.vPickPos: "RwV3d" = None

g_PickEditData: "SPickEditData" = None

def PickEdit_IntersectionLineTriangleCB(pIntersection, pRpCollisionTriangle, fRatio, pData) -> "RpCollisionTriangle":
    pLine = &pIntersection.t.line
    vCollPos = pLine.start + fRatio * (pLine.end - pLine.start)

    vSub: "RwV3d" = None
    RwV3dSubMacro( vSub, vCollPos, pLine.start)

    fDist = RwV3dLength( vSub )
    if fDist < g_PickEditData.fDist:
        g_PickEditData.fDist = fDist
        RwV3dAssign(g_PickEditData.vPickPos, vCollPos)

    g_PickEditData.bSuccess = True

    return pRpCollisionTriangle


def PickEdit_IntersectionLineAtomicCB(pIntersection, pWorldSector, pAtomic, fDistance, pData) -> "RpAtomic":
    RpAtomicForAllIntersections(pAtomic, pIntersection, PickEdit_IntersectionLineTriangleCB, None)

    return pAtomic


# CPointRotateEditDlg 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CPointRotateEditDlg::IDD, pParent)
        def m_nGridNum() -> ",":
            m_pWorld = None
            m_pCamera = None

            m_BackgroundColor.red = 200
            m_BackgroundColor.green = 200
            m_BackgroundColor.blue = 200
            m_BackgroundColor.alpha = 0

            m_fGridScale = 1.0
            m_fGridIntervalScale = 1.0
            m_nGridNum = 10
            m_fAxisOffset = 1.5

            m_bLBtnClick = False

            ResetCamera()

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Text(pDX, IDC_POINTROTATEEDIT_GRID_NUM, m_nGridNum)
    DDX_Control(pDX, IDC_POINTROTATEEDIT_SNAP, m_btnSnap)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_LBUTTONDOWN():
                def ON_WM_LBUTTONUP():
                    def ON_WM_MOUSEMOVE():
                        def ON_WM_MOUSEWHEEL():
                            def ON_BN_CLICKED(arg0, OnBnClickedPointrotateeditResetCamera):
                                def ON_EN_CHANGE(arg0, OnEnChangePointrotateeditGridNum):
                                    def ON_EN_KILLFOCUS(arg0, OnEnKillfocusPointrotateeditGridNum):
                                        def ON_BN_CLICKED(arg0, OnBnClickedPointrotateeditBack):
                                            def ON_BN_CLICKED(arg0, OnBnClickedPointrotateeditPointDirection):
                                                def ON_BN_CLICKED(arg0, OnBnClickedPointrotateeditInterpolation):
                                                    def END_MESSAGE_MAP():


                                                        # CPointRotateEditDlg 메시지 처리기입니다.


                                                        def CreateResouce(self) -> None:
                                                            if m_pWorld:
                                                                return

                                                            rtClinet: "CRect" = None
                                                            GetDlgItem(IDC_ROTATE_VIEW).GetClientRect(rtClinet)

                                                            CreateWorld()
                                                            CreateCamera(rtClinet.Width(), rtClinet.Height())
                                                            CreateBoxPlane()

def CreateWorld(self) -> None:
    bb: "RwBBox" = None

    bb.inf.x = -1000.0
    bb.inf.y = -1000.0
    bb.inf.z = -1000.0
    bb.sup.x = bb.sup.y = bb.sup.z = 1000.0

    m_pWorld = RpWorldCreate(bb)

def CreateCamera(self, nWidth, nHeight) -> None:
    m_pCamera = NTL_NEW CNtlCamera
    if not m_pCamera.Create(nWidth, nHeight, True, 0.1 , 500.0):
        return

    RwD3D9CameraAttachWindow(m_pCamera.GetCamera(), GetDlgItem(IDC_ROTATE_VIEW).GetSafeHwnd())

    m_pAmbient = RpLightCreate(rpLIGHTAMBIENT)

    RpWorldAddLight(m_pWorld, m_pAmbient)
    RpWorldAddCamera(m_pWorld, m_pCamera.GetCamera())

    # dummy box create

    strBox = ".\\Tool\\DTEditor\\cube.dff"
    fAxisBoxScale = 0.3
    fBoxScale = 2.0

    m_pMClump = CreateClump(strBox.c_str())
    if m_pMClump:
        vScale = [ fBoxScale, fBoxScale, fBoxScale ]
        pFrame = RpClumpGetFrame( m_pMClump )
        pMatrix = RwFrameGetMatrix( pFrame )
        RwMatrixScale( pMatrix, vScale, rwCOMBINEREPLACE )

        RwFrameUpdateObjects( pFrame )
        RpWorldAddClump(m_pWorld, m_pMClump)

    m_pAxisXClump = CreateClump(".\\Tool\\DTEditor\\X.dff")
    if m_pAxisXClump:
        fAxisScale = m_fGridScale * m_fAxisOffset

        vScale = [ fAxisBoxScale, fAxisBoxScale, fAxisBoxScale ]
        vPos = [ fAxisScale, 0.0, 0.0 ]

        pFrame = RpClumpGetFrame( m_pAxisXClump )
        pMatrix = RwFrameGetMatrix( pFrame )
        RwMatrixScale( pMatrix, vScale, rwCOMBINEREPLACE )
        RwMatrixTranslate( pMatrix, vPos, rwCOMBINEPOSTCONCAT )

        RwFrameUpdateObjects( pFrame )
        RpWorldAddClump(m_pWorld, m_pAxisXClump)

    m_pAxisYClump = CreateClump(".\\Tool\\DTEditor\\Y.dff")
    if m_pAxisYClump:
        fAxisScale = m_fGridScale * m_fAxisOffset

        vScale = [ fAxisBoxScale, fAxisBoxScale, fAxisBoxScale ]
        vPos = [ 0.0, fAxisScale, 0.0 ]

        pFrame = RpClumpGetFrame( m_pAxisYClump )
        pMatrix = RwFrameGetMatrix( pFrame )
        RwMatrixScale( pMatrix, vScale, rwCOMBINEREPLACE )
        RwMatrixTranslate( pMatrix, vPos, rwCOMBINEPOSTCONCAT )

        RwFrameUpdateObjects( pFrame )
        RpWorldAddClump(m_pWorld, m_pAxisYClump)

    m_pAxisZClump = CreateClump(".\\Tool\\DTEditor\\Z.dff")
    if m_pAxisZClump:
        fAxisScale = m_fGridScale * m_fAxisOffset

        vScale = [ fAxisBoxScale, fAxisBoxScale, fAxisBoxScale ]
        vPos = [ 0.0, 0.0, fAxisScale ]

        pFrame = RpClumpGetFrame( m_pAxisZClump )
        pMatrix = RwFrameGetMatrix( pFrame )
        RwMatrixScale( pMatrix, vScale, rwCOMBINEREPLACE )
        RwMatrixTranslate( pMatrix, vPos, rwCOMBINEPOSTCONCAT )

        RwFrameUpdateObjects( pFrame )
        RpWorldAddClump(m_pWorld, m_pAxisZClump)

    #
    #
    # if (Ambient)
    # {
    # RpWorldRemoveLight(World, Ambient);
    # RpLightDestroy(Ambient);
    # Ambient = NULL;
    # }

def CreateClump(self, filename) -> "RpClump":
    stream = None
    clump = None
    # Open stream

    stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, filename)
    if stream:
        # Find clump chunk
        if RwStreamFindChunk(stream, rwID_CLUMP, None, None):
            # Load clump
            clump = RpClumpStreamRead(stream)

        # close the stream
        RwStreamClose( stream, None )

    return (clump)

def CreateBoxPlane(self) -> None:
    # 앞뒤
    RwV3d vPoint, vNormal

    CNtlMath.MathRwV3dAssign(vPoint, 0.0, 0.0, -1.0)
    CNtlMath.MathRwV3dAssign(vNormal, 0.0, 0.0, 1.0)
    m_planeBox[EDIT_BOX_PLANE_FRONT].PlaneFromPointNormal(vPoint, vNormal)

    CNtlMath.MathRwV3dAssign(vPoint, 0.0, 0.0, 1.0)
    CNtlMath.MathRwV3dAssign(vNormal, 0.0, 0.0, -1.0)
    m_planeBox[EDIT_BOX_PLANE_BACK].PlaneFromPointNormal(vPoint, vNormal)

    CNtlMath.MathRwV3dAssign(vPoint, 1.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(vNormal, -1.0, 0.0, 0.0)
    m_planeBox[EDIT_BOX_PLANE_LEFT].PlaneFromPointNormal(vPoint, vNormal)

    CNtlMath.MathRwV3dAssign(vPoint, -1.0, 0.0, 0.0)
    CNtlMath.MathRwV3dAssign(vNormal, 1.0, 0.0, 0.0)
    m_planeBox[EDIT_BOX_PLANE_RIGHT].PlaneFromPointNormal(vPoint, vNormal)

    CNtlMath.MathRwV3dAssign(vPoint, 0.0, 1.0, 0.0)
    CNtlMath.MathRwV3dAssign(vNormal, 0.0, -1.0, 0.0)
    m_planeBox[EDIT_BOX_PLANE_UP].PlaneFromPointNormal(vPoint, vNormal)

    CNtlMath.MathRwV3dAssign(vPoint, 0.0, -1.0, 0.0)
    CNtlMath.MathRwV3dAssign(vNormal, 0.0, 1.0, 0.0)
    m_planeBox[EDIT_BOX_PLANE_DOWN].PlaneFromPointNormal(vPoint, vNormal)


def DestroyWorld(self) -> None:
    pass  # TODO(snake): port the rest of this

def DestroyCamera(self) -> None:
    pass  # TODO(snake): port the rest of this

def ResetCamera(self) -> None:
    m_fMinDist = 0.5
    m_fMaxDist = 8.0
    m_fDist = 8.0

    m_fPitch = 20.0
    m_fMinPitch = -89.0
    m_fMaxPitch = 75.0
    m_fYaw = 0.0
    m_fRoll = 0.0

    m_vUp.x = 0.0
    m_vUp.y = -1.0
    m_vUp.z = 0.0


def UpdateCamera(self) -> None:
    RwMatrixSetIdentity(m_matTrans)

    RwV3d vPos, vCamPos, vLookAt

    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, m_fDist)
    CNtlMath.MathRwV3dAssign(vLookAt, 0.0, 0.0, 0.0)

    RwMatrixTranslate (m_matTrans, vPos, rwCOMBINEREPLACE)  # Position
    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vXAxisV3, m_fPitch, rwCOMBINEPOSTCONCAT)  # Pitch
    RwMatrixRotate (m_matTrans, CNtlPLGlobal.m_vYAxisV3, m_fYaw, rwCOMBINEPOSTCONCAT)  # Yaw
    RwMatrixUpdate(m_matTrans)

    CNtlMath.MathRwV3dAssign(vCamPos, vLookAt.x - m_matTrans.pos.x, vLookAt.y - m_matTrans.pos.y, vLookAt.z - m_matTrans.pos.z)

    API_PL_CameraLookAt(m_pCamera.GetCamera(), vCamPos, vLookAt, m_vUp, m_fRoll)

def AddPitch(self, fDeltaPitch) -> None:
    m_fPitch += fDeltaPitch

    if m_fPitch < m_fMinPitch:
        m_fPitch = m_fMinPitch

    if m_fPitch > m_fMaxPitch:
        m_fPitch = m_fMaxPitch

def AddYaw(self, fDeltaYaw) -> None:
    m_fYaw += fDeltaYaw

    # 카메라 각도는 0 ~ 360 을 사용한다.
    if m_fYaw >= 360.0:
        m_fYaw -= 360.0

    if m_fYaw < 0.0:
        m_fYaw += 360.0

def ZoomInOut(self, fDelta) -> None:
    m_fDist += fDelta

    if m_fDist < m_fMinDist:
        m_fDist = m_fMinDist
    if m_fDist > m_fMaxDist:
        m_fDist = m_fMaxDist

def Picking(self, fScreenPosX, fScreenPosY) -> None:
    ROTATE_EDIT_RAY_DIST = 100.0

    g_PickEditData.bSuccess = False
    g_PickEditData.fDist = FLT_MAX

    vScreenPos: "RwV2d" = None
    vScreenPos.x = fScreenPosX
    vScreenPos.y = fScreenPosY

    CameraRay: "RwLine" = None
    RwCameraCalcPixelRay( m_pCamera.GetCamera(), CameraRay, vScreenPos )

    Intersection: "RpIntersection" = None

    Intersection.t.line = CameraRay
    Intersection.type = rpINTERSECTLINE

    vRayDir: "RwV3d" = None
    RwV3dSubMacro(vRayDir, Intersection.t.line.end, Intersection.t.line.start)
    RwV3dNormalize(vRayDir, vRayDir)

    Intersection.t.line.end.x = Intersection.t.line.start.x + vRayDir.x*ROTATE_EDIT_RAY_DIST
    Intersection.t.line.end.y = Intersection.t.line.start.y + vRayDir.y*ROTATE_EDIT_RAY_DIST
    Intersection.t.line.end.z = Intersection.t.line.start.z + vRayDir.z*ROTATE_EDIT_RAY_DIST

    RpWorldForAllAtomicIntersections( m_pWorld, Intersection, PickEdit_IntersectionLineAtomicCB, None)

    if g_PickEditData.bSuccess and m_btnSnap.GetCheck():
        RwV3d vAt, vSplit
        RwV3dNormalize(vAt, g_PickEditData.vPickPos)

        iPlaneId = FindRotatePlaneSplitPoint(vAt, vSplit)
        fInterval = 1.0 / m_nGridNum
        fHalfInterval = fInterval / 2.0

        int x, y, z
        RwReal fAx, fAy, fAz

        if iPlaneId == EDIT_BOX_PLANE_FRONT or iPlaneId == EDIT_BOX_PLANE_BACK:
            x = (g_PickEditData.vPickPos.x / fInterval)
            y = (g_PickEditData.vPickPos.y / fInterval)

            fAx = x * fInterval
            fAy = y * fInterval

            if fabs(g_PickEditData.vPickPos.x - fAx) > fHalfInterval:
                if g_PickEditData.vPickPos.x > 0:
                    x += 1
                else:
                    x -= 1
            if fabs(g_PickEditData.vPickPos.y - fAy) > fHalfInterval:
                if g_PickEditData.vPickPos.y > 0:
                    y += 1
                else:
                    y -= 1

            g_PickEditData.vPickPos.x = x * fInterval
            g_PickEditData.vPickPos.y = y * fInterval
        elif iPlaneId == EDIT_BOX_PLANE_LEFT or iPlaneId == EDIT_BOX_PLANE_RIGHT:
            y = (g_PickEditData.vPickPos.y / fInterval)
            z = (g_PickEditData.vPickPos.z / fInterval)

            fAy = y * fInterval
            fAz = z * fInterval

            if fabs(g_PickEditData.vPickPos.y - fAy) > fHalfInterval:
                if g_PickEditData.vPickPos.y > 0:
                    y += 1
                else:
                    y -= 1
            if fabs(g_PickEditData.vPickPos.z - fAz) > fHalfInterval:
                if g_PickEditData.vPickPos.z > 0:
                    z += 1
                else:
                    z -= 1

            g_PickEditData.vPickPos.y = y * fInterval
            g_PickEditData.vPickPos.z = z * fInterval
        else:
            x = (g_PickEditData.vPickPos.x / fInterval)
            z = (g_PickEditData.vPickPos.z / fInterval)

            fAx = x * fInterval
            fAz = z * fInterval

            if fabs(g_PickEditData.vPickPos.x - fAx) > fHalfInterval:
                if g_PickEditData.vPickPos.x > 0:
                    x += 1
                else:
                    x -= 1
            if fabs(g_PickEditData.vPickPos.z - fAz) > fHalfInterval:
                if g_PickEditData.vPickPos.z > 0:
                    z += 1
                else:
                    z -= 1

            g_PickEditData.vPickPos.x = x * fInterval
            g_PickEditData.vPickPos.z = z * fInterval

def FindRotatePlaneSplitPoint(self, vAt, vSplit) -> "RwInt32":
    iPlaneId = EDIT_BOX_PLANE_NONE

    fMin = FLT_MAX
    fDist: "RwReal" = None
    fDotValue: "RwReal" = None

    vDir = vAt
    vSplitPos: "RwV3d" = None
    vFrom = [ 0.0, 0.0, 0.0 ]
    CNtlMath.MathRwV3dAssign(vAt, vAt.x * 100.0, vAt.y * 100.0, vAt.z * 100.)

    for i in range(0, 6):
        vSplitPos = m_planeBox[i].SplitPoint(vFrom, vAt)
        fDotValue = RwV3dDotProduct(vDir, m_planeBox[i].n)
        fDist = RwV3dLength(vSplitPos)

        if fDotValue <= 0.0 and fDist < fMin:
            fMin = fDist
            vSplit = vSplitPos
            iPlaneId = i

    return iPlaneId

def AxisRender(self) -> None:
    fAxisScale = m_fGridScale * m_fAxisOffset

    AxisXVertex = [None] * 2  # was RwIm3DVertex[2]
    AxisYVertex = [None] * 2  # was RwIm3DVertex[2]
    AxisZVertex = [None] * 2  # was RwIm3DVertex[2]

    iIdx: "RwInt32" = None

    # x-axis
    iIdx = 0

    RwIm3DVertexSetPos(AxisXVertex[iIdx], -fAxisScale, 0.0, 0.0)
    RwIm3DVertexSetNormal(AxisXVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(AxisXVertex[iIdx], 255, 0, 0, 100)
    AxisXVertex[iIdx].u = 0.0
    AxisXVertex[iIdx].v = 0.0

    iIdx = 1

    RwIm3DVertexSetPos(AxisXVertex[iIdx], fAxisScale, 0.0, 0.0)
    RwIm3DVertexSetNormal(AxisXVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(AxisXVertex[iIdx], 255, 0, 0, 100)
    AxisXVertex[iIdx].u = 0.0
    AxisXVertex[iIdx].v = 0.0

    # x-axis
    iIdx = 0

    RwIm3DVertexSetPos(AxisYVertex[iIdx], 0.0, -fAxisScale, 0.0)
    RwIm3DVertexSetNormal(AxisYVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(AxisYVertex[iIdx], 0, 255, 0, 100)
    AxisYVertex[iIdx].u = 0.0
    AxisYVertex[iIdx].v = 0.0

    iIdx = 1

    RwIm3DVertexSetPos(AxisYVertex[iIdx], 0.0, fAxisScale, 0.0)
    RwIm3DVertexSetNormal(AxisYVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(AxisYVertex[iIdx], 0, 255, 0, 100)
    AxisYVertex[iIdx].u = 0.0
    AxisYVertex[iIdx].v = 0.0

    # z-axis
    iIdx = 0

    RwIm3DVertexSetPos(AxisZVertex[iIdx], 0.0, 0.0, -fAxisScale)
    RwIm3DVertexSetNormal(AxisZVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(AxisZVertex[iIdx], 0, 0, 255, 100)
    AxisZVertex[iIdx].u = 0.0
    AxisZVertex[iIdx].v = 0.0

    iIdx = 1

    RwIm3DVertexSetPos(AxisZVertex[iIdx], 0.0, 0.0, fAxisScale)
    RwIm3DVertexSetNormal(AxisZVertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(AxisZVertex[iIdx], 0, 0, 255, 100)
    AxisZVertex[iIdx].u = 0.0
    AxisZVertex[iIdx].v = 0.0


    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)
    RwMatrixTranslate( mat, vPos, rwCOMBINEPOSTCONCAT )

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    if RwIm3DTransform(AxisXVertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
        RwIm3DEnd()

    if RwIm3DTransform(AxisYVertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
        RwIm3DEnd()

    if RwIm3DTransform(AxisZVertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
        RwIm3DEnd()

def GridRender(self) -> None:
    iIdx = 0
    Vertex = [None] * 2  # was RwIm3DVertex[2]

    # x-axis
    iIdx = 0

    RwIm3DVertexSetPos(Vertex[iIdx], -1.0, 0.0, 0.0)
    RwIm3DVertexSetNormal(Vertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(Vertex[iIdx], 200, 200, 200, 255)
    Vertex[iIdx].u = 0.0
    Vertex[iIdx].v = 0.0

    iIdx = 1

    RwIm3DVertexSetPos(Vertex[iIdx], 1.0, 0.0, 0.0)
    RwIm3DVertexSetNormal(Vertex[iIdx], 0.0, 1.0, 0.0)
    RwIm3DVertexSetRGBA(Vertex[iIdx], 200, 200, 200, 255)
    Vertex[iIdx].u = 0.0
    Vertex[iIdx].v = 0.0

    fAxisScale = m_fGridScale + 0.01

    vPos: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)
    RwMatrixTranslate( mat, vPos, rwCOMBINEPOSTCONCAT )

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    for i in range(-m_nGridNum, m_nGridNum + 1):
        if i == 0:
            RwIm3DVertexSetRGBA(Vertex[0], 200, 200, 10, 255)
            RwIm3DVertexSetRGBA(Vertex[1], 200, 200, 10, 255)
        else:
            RwIm3DVertexSetRGBA(Vertex[0], 150, 150, 150, 255)
            RwIm3DVertexSetRGBA(Vertex[1], 150, 150, 150, 255)

        # 전후면 (가로)
        RwIm3DVertexSetPos(Vertex[0], -fAxisScale, fAxisScale*i/m_nGridNum, fAxisScale)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale, fAxisScale*i/m_nGridNum, fAxisScale)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        RwIm3DVertexSetPos(Vertex[0], -fAxisScale, fAxisScale*i/m_nGridNum, -fAxisScale)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale, fAxisScale*i/m_nGridNum, -fAxisScale)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        # 좌우면 (가로)

        RwIm3DVertexSetPos(Vertex[0], -fAxisScale, fAxisScale*i/m_nGridNum, -fAxisScale)
        RwIm3DVertexSetPos(Vertex[1], -fAxisScale, fAxisScale*i/m_nGridNum, fAxisScale)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        RwIm3DVertexSetPos(Vertex[0], fAxisScale, fAxisScale*i/m_nGridNum, -fAxisScale)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale, fAxisScale*i/m_nGridNum, fAxisScale)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        # 상하면 (가로)

        RwIm3DVertexSetPos(Vertex[0], -fAxisScale, fAxisScale, fAxisScale*i/m_nGridNum)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale, fAxisScale, fAxisScale*i/m_nGridNum)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        RwIm3DVertexSetPos(Vertex[0], -fAxisScale, -fAxisScale, fAxisScale*i/m_nGridNum)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale, -fAxisScale, fAxisScale*i/m_nGridNum)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        # 전후면 (세로)
        RwIm3DVertexSetPos(Vertex[0], fAxisScale*i/m_nGridNum, -fAxisScale, fAxisScale)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale*i/m_nGridNum, fAxisScale, fAxisScale)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        RwIm3DVertexSetPos(Vertex[0], fAxisScale*i/m_nGridNum, -fAxisScale, -fAxisScale)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale*i/m_nGridNum, fAxisScale, -fAxisScale)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        # 좌우면 (세로)
        RwIm3DVertexSetPos(Vertex[0], fAxisScale, -fAxisScale, fAxisScale*i/m_nGridNum)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale, fAxisScale, fAxisScale*i/m_nGridNum)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        RwIm3DVertexSetPos(Vertex[0], -fAxisScale, -fAxisScale, fAxisScale*i/m_nGridNum)
        RwIm3DVertexSetPos(Vertex[1], -fAxisScale, fAxisScale, fAxisScale*i/m_nGridNum)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        # 상하면 (세로)
        RwIm3DVertexSetPos(Vertex[0], fAxisScale*i/m_nGridNum, fAxisScale, -fAxisScale)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale*i/m_nGridNum, fAxisScale, fAxisScale)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

        RwIm3DVertexSetPos(Vertex[0], fAxisScale*i/m_nGridNum, -fAxisScale, -fAxisScale)
        RwIm3DVertexSetPos(Vertex[1], fAxisScale*i/m_nGridNum, -fAxisScale, fAxisScale)

        if RwIm3DTransform(Vertex, 2, mat, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
            RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
            RwIm3DEnd()

def PlaneRender(self) -> None:
    return

    RwD3D9SetTexture(None, 0)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)
    RwRenderStateSet(rwRENDERSTATESRCBLEND, rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND, rwBLENDINVSRCALPHA)

    Vertices = [None] * 4  # was RwIm3DVertex[4]

    RwIm3DVertexSetRGBA(Vertices[0], 200, 200, 200, 255)
    RwIm3DVertexSetRGBA(Vertices[1], 200, 200, 200, 255)
    RwIm3DVertexSetRGBA(Vertices[2], 200, 200, 200, 255)
    RwIm3DVertexSetRGBA(Vertices[3], 200, 200, 200, 255)

    RwIm3DVertexSetU (Vertices[0], 0.0)
    RwIm3DVertexSetV (Vertices[0], 0.0)

    RwIm3DVertexSetU (Vertices[1], 0.0)
    RwIm3DVertexSetV (Vertices[1], 1.0)

    RwIm3DVertexSetU (Vertices[2], 1.0)
    RwIm3DVertexSetV (Vertices[2], 0.0)

    RwIm3DVertexSetU (Vertices[3], 1.0)
    RwIm3DVertexSetV (Vertices[3], 1.0)

    # plane 1.
    RwIm3DVertexSetPos(Vertices[0], m_fGridScale, -m_fGridScale, 0.0)
    RwIm3DVertexSetPos(Vertices[1], m_fGridScale, m_fGridScale, 0.0)
    RwIm3DVertexSetPos(Vertices[2], -m_fGridScale, -m_fGridScale, 0.0)
    RwIm3DVertexSetPos(Vertices[3], -m_fGridScale, m_fGridScale, 0.0)

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)

    if RwIm3DTransform(Vertices, 4, mat, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXUV | rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)

        RwIm3DEnd()

    RwD3D9SetTexture(None, 0)
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)
    RwRenderStateSet(rwRENDERSTATESRCBLEND,rwBLENDSRCALPHA)
    RwRenderStateSet(rwRENDERSTATEDESTBLEND,rwBLENDINVSRCALPHA)

def SelectPointRender(self) -> None:
    pDTProp = GetActiveDTProp()

    if pDTProp == None:
        return

    int nSelSx, nSelEx

    GetActiveSelectControlPoint(nSelSx, nSelEx)

    if nSelSx < 0:
        return

    pDTSpline = pDTProp

    vAt = pDTSpline.GetSplineControlPointRotate(nSelSx)

    # 6개 plane

    vSplit: "RwV3d" = None
    FindRotatePlaneSplitPoint(vAt, vSplit)

    # select point rendering
    rgb: "RwRGBA" = None
    rgb.red = 50
    rgb.green = 255
    rgb.blue = 50
    rgb.alpha = 255

    mat: "RwMatrix" = None
    RwMatrixSetIdentity(mat)

    PointBoxRender(vSplit, rgb, mat, 0.04)


def PointBoxRender(self, pPos, pColor, pWorldMatrix, fOffset) -> None:
    LineVertex = [None] * 24  # was RwIm3DVertex[24]

    RwRenderStateSet(rwRENDERSTATETEXTURERASTER, None)

    # 박스 라인 1.
    RwIm3DVertexSetPos(LineVertex[0], pPos.x-fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[0], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[1], pPos.x+fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[1], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[2], pPos.x-fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[2], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[3], pPos.x+fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[3], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[4], pPos.x-fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[4], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[5], pPos.x-fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[5], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[6], pPos.x+fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[6], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[7], pPos.x+fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[7], pColor.red, pColor.green, pColor.blue, pColor.alpha)




    RwIm3DVertexSetPos(LineVertex[8], pPos.x-fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[8], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[9], pPos.x+fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[9], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[10], pPos.x-fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[10], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[11], pPos.x+fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[11], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[12], pPos.x-fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[12], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[13], pPos.x-fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[13], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[14], pPos.x+fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[14], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[15], pPos.x+fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[15], pColor.red, pColor.green, pColor.blue, pColor.alpha)



    RwIm3DVertexSetPos(LineVertex[16], pPos.x-fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[16], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[17], pPos.x-fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[17], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[18], pPos.x+fOffset, pPos.y+fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[18], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[19], pPos.x+fOffset, pPos.y-fOffset, pPos.z+fOffset)
    RwIm3DVertexSetRGBA(LineVertex[19], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[20], pPos.x-fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[20], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[21], pPos.x-fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[21], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[22], pPos.x+fOffset, pPos.y+fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[22], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    RwIm3DVertexSetPos(LineVertex[23], pPos.x+fOffset, pPos.y-fOffset, pPos.z-fOffset)
    RwIm3DVertexSetRGBA(LineVertex[23], pColor.red, pColor.green, pColor.blue, pColor.alpha)

    if RwIm3DTransform(LineVertex, 24, pWorldMatrix, rwIM3D_VERTEXXYZ|rwIM3D_VERTEXRGBA):
        RwIm3DRenderPrimitive(rwPRIMTYPELINELIST)
        RwIm3DEnd()


def Render(self, fElapsed) -> None:
    if m_pCamera == None:
        return

    # camear update

    UpdateCamera()

    # camera rendering

    if m_pCamera.CameraClear(m_BackgroundColor, rwCAMERACLEARZ|rwCAMERACLEARIMAGE):
        if m_pCamera.MainCameraBeginUpdate(fElapsed):
            RpWorldRender(m_pWorld)

            AxisRender()
            PlaneRender()
            GridRender()
            SelectPointRender()

            m_pCamera.MainCameraEndUpdate()

        m_pCamera.CameraShowRaster(GetDlgItem(IDC_ROTATE_VIEW).GetSafeHwnd(), 0)

def OnCreate(self, lpCreateStruct) -> "int":
    if CDialog.OnCreate(lpCreateStruct) == -1:
        return -1

    # TODO:  여기에 특수화된 작성 코드를 추가합니다.



    return 0

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    if m_pCamera:
        rt: "RwRect" = None
        rt.x = 0
        rt.y = 0
        rt.w = cx
        rt.h = cy
        m_pCamera.SetCameraSize(rt)

def OnLButtonDown(self, nFlags, point) -> None:
    if nFlags & MK_CONTROL:
        pDTProp = GetActiveDTProp()
        if pDTProp == None:
            return CDialog.OnLButtonDown(nFlags, point)

        int nSelSx, nSelEx
        GetActiveSelectControlPoint(nSelSx, nSelEx)

        if nSelSx < 0:
            return CDialog.OnLButtonDown(nFlags, point)

        rtClient: "CRect" = None
        GetDlgItem(IDC_ROTATE_VIEW).GetClientRect(rtClient)

        # 좌표 구하기.
        CPoint ptDlg, ptEdit
        ClientToScreen(ptDlg)
        GetDlgItem(IDC_ROTATE_VIEW).ClientToScreen(ptEdit)
        ptEdit = ptEdit - ptDlg

        Picking( point.x - ptEdit.x, point.y - ptEdit.y)

        if g_PickEditData.bSuccess:
            fLen = RwV3dLength(g_PickEditData.vPickPos)

            vLimit = [ 1.0, 1.0, 1.0 ]
            fLimitLen = RwV3dLength(vLimit)

            if fLen <= fLimitLen:
                pDTSpline = pDTProp

                pDTSpline.SetCurveRotate(nSelSx, nSelEx, g_PickEditData.vPickPos)
    else:
        m_bLBtnClick = True
        m_ptOldLBtnMouse = point

        SetCapture()

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    if m_bLBtnClick:
        ReleaseCapture()

    m_bLBtnClick = False

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnLButtonUp(nFlags, point)

def OnMouseMove(self, nFlags, point) -> None:
    NTL_MOUSE_SENSITIVITY_SCALE = 0.5

    if m_bLBtnClick:
        fDeltaYaw = ((m_ptOldLBtnMouse.x - point.x) * NTL_MOUSE_SENSITIVITY_SCALE)
        fDeltaPitch = ((m_ptOldLBtnMouse.y - point.y) * NTL_MOUSE_SENSITIVITY_SCALE)

        AddYaw(fDeltaYaw)
        AddPitch(-fDeltaPitch)

        m_ptOldLBtnMouse = point

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CDialog.OnMouseMove(nFlags, point)

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    NTL_ZOOM_INOUT_SENSITIVITY = 0.005

    fDelta = -zDelta * NTL_ZOOM_INOUT_SENSITIVITY

    ZoomInOut(fDelta)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    return CDialog.OnMouseWheel(nFlags, zDelta, pt)

def OnBnClickedPointrotateeditResetCamera(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    ResetCamera()

def OnEnChangePointrotateeditGridNum(self) -> None:
    # TODO:  RICHEDIT 컨트롤인 경우, 이 컨트롤은
    # CDialog::OnInitDialog() 함수를 재지정하고  마스크에 OR 연산하여 설정된
    # ENM_CHANGE 플래그를 지정하여 CRichEditCtrl().SetEventMask()를 호출해야만
    # 해당 알림 메시지를 보냅니다.

    # TODO:  여기에 컨트롤 알림 처리기 코드를 추가합니다.

    UpdateData(True)

def OnEnKillfocusPointrotateeditGridNum(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    UpdateData(True)

    if m_nGridNum < 0:
        m_nGridNum = 1

def OnBnClickedPointrotateeditBack(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    pDTProp = GetActiveDTProp()
    if pDTProp == None:
        return

    int nSelSx, nSelEx

    GetActiveSelectControlPoint(nSelSx, nSelEx)

    if nSelSx < 0:
        return

    vAt: "RwV3d" = None

    it: "list.iterator" = None
    list listRot, listNewRot

    pDTSpline = pDTProp

    for i in range(nSelSx, nSelEx):
        pDTSpline.GetSplineControlPointRotate(i, listRot)
        for it in range(listRot.begin(), listRot.end()):
            vAt = (*it)
            RwV3dScale(vAt, vAt, -1.0)
            listNewRot.push_back(vAt)
            pDTSpline.SetCurveRotate(i, listNewRot)

        listRot.clear()
        listNewRot.clear()

def OnBnClickedPointrotateeditPointDirection(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    pDTProp = GetActiveDTProp()
    if pDTProp == None:
        return

    int nSelSx, nSelEx

    GetActiveSelectControlPoint(nSelSx, nSelEx)

    if nSelSx < 0:
        return

    pDTSpline = pDTProp
    pDTSpline.SetCurvePointDirectRotate(nSelSx, nSelEx)

def OnBnClickedPointrotateeditInterpolation(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.

    pDTProp = GetActiveDTProp()
    if pDTProp == None:
        return

    int nSelSx, nSelEx

    GetActiveSelectControlPoint(nSelSx, nSelEx)

    if nSelSx < 0:
        return

    pDTSpline = pDTProp
    pDTSpline.SetCurveRotateInterpolation(nSelSx, nSelEx)
