# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/DTEditorView.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/DTEditorView.cpp` (836 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# DTEditorView.cpp : implementation of the CDTEditorView class
#

from stdafx import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from DTEditorDoc import *  # noqa: F403 (it is fine)
from DTEditorView import *  # noqa: F403 (it is fine)

# shared
from NtlMovement import *  # noqa: F403 (it is fine)

# core
from NtlMath import *  # noqa: F403 (it is fine)

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
from NtlSLApi import *  # noqa: F403 (it is fine)
from NtlSLPacketGenerator import *  # noqa: F403 (it is fine)
from NtlSobProxy import *  # noqa: F403 (it is fine)
from NtlSLLogic import *  # noqa: F403 (it is fine)

# DTEdit.h
from DTEditorGlobal import *  # noqa: F403 (it is fine)
from DirectApp import *  # noqa: F403 (it is fine)
from PointAttrDlg import *  # noqa: F403 (it is fine)
from DirectionPane import *  # noqa: F403 (it is fine)
from DirectionPropRefreeView import *  # noqa: F403 (it is fine)
from DirectionPropSound import *  # noqa: F403 (it is fine)


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CDTEditorView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        # Standard printing commands
        def ON_COMMAND(arg0, OnFilePrint):
            def ON_COMMAND(arg0, OnFilePrint):
                def ON_COMMAND(arg0, OnFilePrintPreview):
                    def ON_WM_MOUSEMOVE():
                        def ON_WM_MOUSEWHEEL():
                            def ON_WM_LBUTTONDBLCLK():
                                def ON_WM_LBUTTONUP():
                                    def ON_WM_LBUTTONDOWN():
                                        def ON_WM_MBUTTONUP():
                                            def ON_WM_RBUTTONUP():
                                                def ON_WM_SIZE():
                                                    def ON_WM_RBUTTONDOWN():
                                                        def ON_WM_KEYDOWN():
                                                            def ON_WM_KEYUP():
                                                                def END_MESSAGE_MAP():

                                                                    # CDTEditorView construction/destruction

                                                                    def __init__(self):
                                                                        # TODO: add construction code here

                                                                        m_bLButtonMoveFlag = False
                                                                        m_bRButtonMoveFlag = False
                                                                        m_bChangeHeadingFlag = False

                                                                        m_fMoveMarkTime = 0.0
                                                                        m_pMoveMark = None

                                                                        m_eRotFlag = CAMERA_ROTATE_FLAG_NONE

                                                                        m_iMouseX = 0
                                                                        m_iMouseY = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def Picking(self, point) -> None:
    pMainFrame = AfxGetMainWnd()

    fFocusDistance: "FLOAT" = None
    nSelIdx = GetFocusControlPointIndex(point, fFocusDistance)

    # picking 검출.
    sPickInfo: "SWorldPickInfo" = None
    sPickInfo.pPLEntity = None
    sPickInfo.bTerrainExclusion = False
    sPickInfo.bCharacterExclusion = False
    bPick = GetSceneManager().PickWorld(point.x, point.y, sPickInfo, 300.0, 100.0)

    if bPick:
        ePLType = sPickInfo.pPLEntity.GetClassType()
        hPickHandle = sPickInfo.pPLEntity.GetSerialID()

        if hPickHandle == INVALID_SERIAL_ID:
            if GetSelectTarget() != INVALID_SERIAL_ID:
                CNtlSLEventGenerator.SobTargetSelectRelease(GetSelectTarget())
                SetSelectTarget(INVALID_SERIAL_ID)

                API_GetSLPacketGenerator().SendCharTargetSelect(GetSelectTarget())

            if nSelIdx >= 0:
                SetActiveSelectControlPoint(nSelIdx, nSelIdx+1)
                pControlPane = pMainFrame.GetControlPane()
                pControlPane.PointClick(nSelIdx, nSelIdx+1)
        else:
            if GetSelectTarget() != INVALID_SERIAL_ID:
                CNtlSLEventGenerator.SobTargetSelectRelease(GetSelectTarget())
                SetSelectTarget(INVALID_SERIAL_ID)

                API_GetSLPacketGenerator().SendCharTargetSelect(GetSelectTarget())

            if nSelIdx < 0 or fFocusDistance > sPickInfo.fMinDist:
                SetSelectTarget(hPickHandle)

                CNtlSLEventGenerator.SobTargetSelect(GetSelectTarget())

                pActorPane = pMainFrame.GetActorPane()
                pActorPane.SetActiveActor(GetSelectTarget())

                API_GetSLPacketGenerator().SendCharTargetSelect(GetSelectTarget())
            else:
                SetActiveSelectControlPoint(nSelIdx, nSelIdx+1)
                pControlPane = pMainFrame.GetControlPane()
                pControlPane.PointClick(nSelIdx, nSelIdx+1)
    else:
        if GetSelectTarget() != INVALID_SERIAL_ID:
            CNtlSLEventGenerator.SobTargetSelectRelease(GetSelectTarget())

        SetSelectTarget(INVALID_SERIAL_ID)

        pActorPane = pMainFrame.GetActorPane()
        pActorPane.SetActiveActor(GetSelectTarget())

        API_GetSLPacketGenerator().SendCharTargetSelect(GetSelectTarget())

        # 선택한 control point
        if nSelIdx >= 0:
            SetActiveSelectControlPoint(nSelIdx, nSelIdx+1)
            pControlPane = pMainFrame.GetControlPane()
            pControlPane.PointClick(nSelIdx, nSelIdx+1)


def GetFocusControlPointIndex(self, point, fDistance) -> "INT":
    pDTSpline = CNtlDTSpline( GetActiveDTProp() )
    if pDTSpline == None:
        return -1

    vSplineEditPos = GetSplineEditPosition()

    pSplineProp = pDTSpline.GetSplineProp()

    for i in range(0, pSplineProp.iCtrlNum):
        Sphere: "RwSphere" = None
        Sphere.center = pDTSpline.GetSplineControlPointWorldPosition(i)
        Sphere.radius = (GetSplinePointBoxSize()*1.5)

        RwV3dAdd(Sphere.center, Sphere.center, vSplineEditPos)

        bResult = CNtlMath.LineSphereCollisionTestPixelRay(CNtlPLGlobal.m_RwCamera, Sphere, point.x, point.y, 300.0, fDistance)
        if bResult:
            return i

    return -1

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: Modify the Window class or styles here by modifying
    #  the CREATESTRUCT cs

    return CView.PreCreateWindow(cs)

# CDTEditorView drawing

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: add draw code for native data here


# CDTEditorView printing

def OnPreparePrinting(self, pInfo) -> "BOOL":
    # default preparation
    return DoPreparePrinting(pInfo)

def OnBeginPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: add extra initialization before printing

def OnEndPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: add cleanup after printing


# CDTEditorView diagnostics

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CDTEditorDoc":  # non-debug version is inline
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CDTEditorDoc)))
    return m_pDocument
# #endif //_DEBUG




# CDTEditorView message handlers

def OnMouseMove(self, nFlags, point) -> None:
    ViewerModeMouseMove(nFlags, point)

    if GetEditModeType() == EDIT_MODE_FREE_CAMERA:
        SplineModeMouseMove(nFlags, point)

    m_ptPrev = point


    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnMouseMove(nFlags, point)

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    if not (nFlags & MK_CONTROL) and not (nFlags & MK_SHIFT):
        #120.f (Wheel
        fDelta = -zDelta * NTL_ZOOM_INOUT_SENSITIVITY
        GetNtlGameCameraManager().ZoomInOut(fDelta)
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    return CView.OnMouseWheel(nFlags, zDelta, pt)

def OnLButtonDblClk(self, nFlags, point) -> None:

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnLButtonDblClk(nFlags, point)


def OnLButtonUp(self, nFlags, point) -> None:
    ViewerModeMouseLBtnUp(nFlags, point)

    if GetEditModeType() == EDIT_MODE_THIRD_CAMERA and nFlags & MK_CONTROL:
        SplineModeMouseLBtnUp(point)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnLButtonUp(nFlags, point)

def OnLButtonDown(self, nFlags, point) -> None:
    ViewerModeMouseLBtnDown(point)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnLButtonDown(nFlags, point)

def OnMButtonUp(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnMButtonUp(nFlags, point)

def OnRButtonDown(self, nFlags, point) -> None:
    ViewerModeMouseRBtnDown(point)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnRButtonDown(nFlags, point)


def OnRButtonUp(self, nFlags, point) -> None:
    ViewerModeMouseRBtnUp(point)

    if GetEditModeType() == EDIT_MODE_THIRD_CAMERA:
        if nFlags & MK_CONTROL:
            SplineModeMouseRBtnUp(point)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnRButtonUp(nFlags, point)

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    pApp = CNtlApplication.GetInstance()
    if pApp:
        pApp.OnResize(cx, cy, True)


def Update(self, fElapsed) -> None:
    CalcCameraRotateToCharBack()
    UpdateCameraRotateToCharBack(fElapsed)
    GetNtlGameCameraManager().Update(fElapsed)

    # for test
    pMainFrame = (AfxGetMainWnd())
    if pMainFrame:
        pDirectoinPane = pMainFrame.GetDirectionPane()
        if pDirectoinPane and pDirectoinPane.GetSafeHwnd():
            pDirectoinPane.Update(fElapsed)

    # update move mark
    #	UpdateMoveMark(fElapsed);

def CalcCameraRotateSensitivity(self, iPosX, iPosY, iMouseDeltaX, iMouseDeltaY) -> None:
    fDeltaYaw = (iMouseDeltaX * NTL_MOUSE_SENSITIVITY_SCALE)
    fDeltaPitch = (iMouseDeltaY * NTL_MOUSE_SENSITIVITY_SCALE)

    GetNtlGameCameraManager().AddYaw(fDeltaYaw)
    GetNtlGameCameraManager().AddPitch(-fDeltaPitch)



def ViewerModeMouseLBtnDown(self, point) -> None:
    m_iOldLButtonMouseX = point.x
    m_iOldLButtonMouseY = point.y

    CalcCameraRotateToCharBack()

    m_dwLBtnDownTime = timeGetTime()

def ViewerModeMouseLBtnUp(self, nFlags, point) -> None:
    m_bLButtonMoveFlag = False

    # mouse click
    if GetEditModeType() == EDIT_MODE_THIRD_CAMERA:
        if timeGetTime() - m_dwLBtnDownTime <= 300:
            # picking 검출.
            sPickInfo: "SWorldPickInfo" = None
            sPickInfo.bTerrainExclusion = False
            sPickInfo.bCharacterExclusion = False
            bPick = GetSceneManager().PickWorld(point.x, point.y, sPickInfo, 300.0, 300.0)

            if bPick:
                ePLType = sPickInfo.pPLEntity.GetClassType()

                if ePLType == PLENTITY_WORLD or (ePLType == PLENTITY_OBJECT and sPickInfo.pPLEntity.GetSerialID() == INVALID_SERIAL_ID):
                    pApp = CNtlApplication.GetInstance()
                    uiMoveFlags = pApp.GetMoveFlags()
                    if uiMoveFlags == 0:
                        # 사운드 출력.
                        pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
                        vPos = pSobAvatar.GetPosition()

                        CNtlSLEventGenerator.TerrainClick(sPickInfo.vPickPos)

                        if pSobAvatar.CanMove():
                            #Mark를 찍을 때마다 생성을 한다. 퍼포먼스의 하락이 있을것으로 예상
                            CreateMoveMark(sPickInfo.vPickPos)

                    pMainFrame = AfxGetMainWnd()

                    if pMainFrame.GetDirectionRefreePane():
                        pMainFrame.GetDirectionRefreePane().SetPickInfo(sPickInfo)

                    pMainFrame.GetDirectionSoundPane().SetPickInfo(sPickInfo)
    else:
        Picking(point)

def SplineModeMouseLBtnUp(self, point) -> None:
    pMainFrame = AfxGetMainWnd()

    ptDelta: "CPoint" = None
    ptDelta.x = m_iOldLButtonMouseX - point.x
    ptDelta.y = m_iOldLButtonMouseY - point.y

    if timeGetTime() - m_dwLBtnDownTime < 300 and abs(ptDelta.x) < 10 and abs(ptDelta.x) < 10:
        Picking(point)
    else:
        if GetSelectTarget() != INVALID_SERIAL_ID:
            CNtlSLEventGenerator.SobTargetSelectRelease(GetSelectTarget())

        SetSelectTarget(INVALID_SERIAL_ID)

        API_GetSLPacketGenerator().SendCharTargetSelect(GetSelectTarget())
        # pMainFrame->ActiveActorPane(FALSE);

def ViewerModeMouseRBtnDown(self, point) -> None:
    m_iOldRButtonMouseX = point.x
    m_iOldRButtonMouseY = point.y

    CalcCameraRotateToCharBack()

    m_dwRBtnDownTime = timeGetTime()


def ViewerModeMouseRBtnUp(self, point) -> None:
    iDeltaMouseX = abs(point.x - m_iOldRButtonMouseX)
    iDeltaMouseY = abs(point.y - m_iOldRButtonMouseY)

    m_bRButtonMoveFlag = False
    m_bChangeHeadingFlag = False

def SplineModeMouseRBtnUp(self, point) -> None:
    ptScreen = point
    ClientToScreen(ptScreen)

    menu: "CMenu" = None
    VERIFY(menu.LoadMenu(IDR_POPUP))

    pPopup = menu.GetSubMenu(1)
    ASSERT(pPopup != None)
    pWndPopupOwner = self

    while pWndPopupOwner.GetStyle() & WS_CHILD:
        pWndPopupOwner = pWndPopupOwner.GetParent()

    pPopup.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, ptScreen.x, ptScreen.y, pWndPopupOwner)


def ViewerModeMouseMove(self, nFlags, point) -> None:
    m_iMouseX = point.x
    m_iMouseY = point.y

    if nFlags & MK_LBUTTON:
        ViewerModeMouseMoveLBtn(point)
    elif nFlags & MK_RBUTTON:
        ViewerModeMouseMoveRBtn(point)
    else:
        ViewerModeMouseMoveNotBtn(point)

def SplineModeMouseMove(self, nFlags, point) -> None:
    pDTProp = GetActiveDTProp()
    if pDTProp:
        pDTSpline = pDTProp

        vDelta: "RwV3d" = None
        CNtlMath.MathRwV3dAssign(vDelta, 0.0, 0.0, 0.0)

        if nFlags & MK_LBUTTON:
            if nFlags & MK_CONTROL:
                RwV3d vPos, vDir

                RwV3dScale(vDelta, vDelta, 0.1)
                pDir = GetNtlGameCameraManager().GetCameraDir()
                CNtlMath.MathRwV3dAssign(vPos, 0.0, 0.0, 0.0)
                CNtlMath.MathRwV3dAssign(vDir, pDir.x, 0.0, pDir.z)
                RwV3dNormalize(vDir, vDir)
                mat: "RwMatrix" = None
                CNtlMath.MathRwMatrixAssign(mat, vPos, vDir)

                vDelta.x = (point.x-m_ptPrev.x)*mat.right.x+(m_ptPrev.y-point.y)*mat.right.z
                vDelta.z = (point.x-m_ptPrev.x)*mat.at.x+(m_ptPrev.y-point.y)*mat.at.z

            if nFlags & MK_SHIFT:
                vDelta.y = (m_ptPrev.y-point.y)

            if nFlags & MK_CONTROL or nFlags & MK_SHIFT:
                vDelta.x *= -0.01
                vDelta.y *= 0.01
                vDelta.z *= 0.01

                int nSelSx, nSelEx
                GetActiveSelectControlPoint(nSelSx, nSelEx)

                pDTSpline.AddControlPointPosition(nSelSx, nSelEx, vDelta)

        # focus control point
        fDistance: "FLOAT" = None
        nFocusIdx = GetFocusControlPointIndex(point, fDistance)
        SetFocusControlPoint(nFocusIdx)

    m_ptPrev = point


def ViewerModeMouseMoveLBtn(self, point) -> None:
    iDeltaX = (m_iOldLButtonMouseX - point.x)
    iDeltaY = (m_iOldLButtonMouseY - point.y)

    if GetEditModeType() != EDIT_MODE_FREE_CAMERA:
        CalcCameraRotateSensitivity(point.x, point.y, iDeltaX, iDeltaY)

    m_iOldLButtonMouseX = point.x
    m_iOldLButtonMouseY = point.y

    m_bLButtonMoveFlag = True

def ViewerModeMouseMoveRBtn(self, point) -> None:
    m_dwRBtnDownTime = timeGetTime()

    iDeltaX = (m_iOldRButtonMouseX - point.x)
    iDeltaY = (m_iOldRButtonMouseY - point.y)

    pApp = CNtlApplication.GetInstance()
    uiMoveFlags = pApp.GetMoveFlags()

    if uiMoveFlags == NTL_MOVE_F or uiMoveFlags == NTL_MOVE_B:
        if not m_bChangeHeadingFlag:
            m_bChangeHeadingFlag = True

        bSuccess = True
        CNtlSLEventGenerator.InputChagneHeading(False, iDeltaX *NTL_MOUSE_SENSITIVITY_SCALE, False, 0.0, bSuccess)
    else:
        if uiMoveFlags == NTL_MOVE_NONE:
            if GetEditModeType() != EDIT_MODE_FREE_CAMERA:
                bSuccess = True
                CNtlSLEventGenerator.InputChagneHeading(True, iDeltaX *NTL_MOUSE_SENSITIVITY_SCALE, False, 0.0, bSuccess)

                if bSuccess and not m_bChangeHeadingFlag:
                    # 카메라와 틀어진 target 방향을 맞춘다.
                    fYaw = GetNtlGameCameraManager().GetYaw()
                    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
                    pSobAvatar.SetAngleY(fYaw)

                    # flag setting
                    m_bChangeHeadingFlag = True
        else:
            if m_bChangeHeadingFlag:
                pass  # TODO(snake): port the rest of this

            m_bChangeHeadingFlag = False

    CalcCameraRotateSensitivity(point.x, point.y, iDeltaX, iDeltaY)

    m_bRButtonMoveFlag = True

    m_iOldRButtonMouseX = point.x
    m_iOldRButtonMouseY = point.y

def ViewerModeMouseMoveNotBtn(self, point) -> None:
    pass  # TODO(snake): port the rest of this



def CalcCameraRotateToCharBack(self) -> None:
    pApp = CNtlApplication.GetInstance()
    uiMoveFlags = pApp.GetMoveFlags()

    if uiMoveFlags == NTL_MOVE_NONE or m_bLButtonMoveFlag or m_bRButtonMoveFlag:
        m_eRotFlag = CAMERA_ROTATE_FLAG_NONE
    else:
        if m_eRotFlag == CAMERA_ROTATE_FLAG_NONE:
            m_eRotFlag = CAMERA_ROTATE_FLAG_ADJUST
        elif m_eRotFlag == CAMERA_ROTATE_FLAG_ACCORD:
            pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
            vDir = pSobAvatar.GetDirection()
            fAngleY = CNtlMath.LineToAngleY(vDir)

            GetNtlGameCameraManager().SetYaw(fAngleY)


def UpdateCameraRotateToCharBack(self, fElapsed) -> None:
    if m_eRotFlag != CAMERA_ROTATE_FLAG_ADJUST:
        return

    fDeltaAngleY = 180.0 * fElapsed

    pSobAvatar = GetNtlSLGlobal().GetSobAvatar()
    vDir = pSobAvatar.GetDirection()
    fAngleY = CNtlMath.LineToAngleY(vDir)
    fCovAngleY = GetNtlGameCameraManager().GetYaw()

    if fAngleY < 0.0:
        fAngleY += 360.0
    if fCovAngleY >= 360.0:
        fCovAngleY -= 360.0

    #  회전은 시계 반대 방향 회전이다.
    #  카메라 angle 에서 character angle 뺀다.
    fSubAngleY = fCovAngleY - fAngleY

    if fSubAngleY > 0.0:
        if fSubAngleY > 180.0:  # 각도를 증가시킨다.
            fSubAngleY = 360.0 - fSubAngleY
    else:  # 각도를 감소시킨다.
        fSubAngleY = -fSubAngleY  #(시계 반대 방향이므로 빼줘야 한다.)
    else:
        if fSubAngleY > -180.0:  # 각도를 증가시킨다.
            fSubAngleY = fabs(fSubAngleY)
    else:  # 각도를 감소시킨다.
        fSubAngleY = -(360.0 - fabs(fSubAngleY))  # 시계 반대 방향이므로 빼줘야 한다.

    if fabs(fSubAngleY) < fDeltaAngleY:
        m_eRotFlag = CAMERA_ROTATE_FLAG_ACCORD
    else:
        if fSubAngleY > 0.0:
            GetNtlGameCameraManager().AddYaw(fDeltaAngleY)
        else:
            GetNtlGameCameraManager().AddYaw(-fDeltaAngleY)


def CreateMoveMark(self, pPos) -> None:
    return

    #	DeleteMoveMark();

    if m_pMoveMark == None:
        m_pMoveMark = GetSceneManager().CreateEntity(PLENTITY_EFFECT, "GME_EFF_003")

    if m_pMoveMark:
        m_pMoveMark.SetPosition(pPos)

def DeleteMoveMark(self) -> None:
    if m_pMoveMark:
        GetSceneManager().DeleteEntity(m_pMoveMark)
        m_pMoveMark = None
        m_fMoveMarkTime = 0.0


def UpdateMoveMark(self, fElapsed) -> None:
    # move mark를 잠깐 띄웠다가 없앤다.
    if m_pMoveMark:
        m_fMoveMarkTime += fElapsed
        if m_fMoveMarkTime > 3.0:
            DeleteMoveMark()


def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    CInputHandler.GetInstance().KeyDownHandler(nChar, nRepCnt)

    if nChar == VK_SPACE:
        #
        # CMainFrame* pMainFrame = (CMainFrame*)AfxGetMainWnd();
        # CControlPane *pControlPane = pMainFrame->GetControlPane();
        # CPointAttrDlg *pAttrDlg = pControlPane->GetPointAttrDlg();
        #
        # pAttrDlg->OnBnClickedPointattrAddPointPos();

        hTargetSerialId = GetSelectTarget()

        pSobActor = Logic_FindNearEnemyFromAvatarActor()
        if pSobActor:
            if pSobActor.GetSerialID() != hTargetSerialId:
                if hTargetSerialId != INVALID_SERIAL_ID:
                    CNtlSLEventGenerator.SobTargetSelectRelease(hTargetSerialId)

            hTargetSerialId = pSobActor.GetSerialID()
            SetSelectTarget(hTargetSerialId)
            CNtlSLEventGenerator.SobTargetSelect(hTargetSerialId)
    elif nChar == 'c' or nChar == 'C':
        pMainFrame = AfxGetMainWnd()
        pControlPane = pMainFrame.GetControlPane()
        pAttrDlg = pControlPane.GetPointAttrDlg()

        pAttrDlg.OnBnClickedPointattrPointPos()

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnKeyDown(nChar, nRepCnt, nFlags)

def OnKeyUp(self, nChar, nRepCnt, nFlags) -> None:
    CInputHandler.GetInstance().KeyUpHandler(nChar, nRepCnt)

    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CView.OnKeyUp(nChar, nRepCnt, nFlags)
