# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/VenusView.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/VenusView.cpp` (529 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# VenusView.cpp : CVenusView 클래스의 구현
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)

from VenusDoc import *  # noqa: F403 (it is fine)
from VenusView import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)

from ..venusconfig import *  # noqa: F403 (it is fine)

from ..manipulator import *  # noqa: F403 (it is fine)
from VenusGrid import *  # noqa: F403 (it is fine)

from ..venuscamera import *  # noqa: F403 (it is fine)
from ..venusview import *  # noqa: F403 (it is fine)

from ..venuspropertycontainer import *  # noqa: F403 (it is fine)
from ..venusvisualmanager import *  # noqa: F403 (it is fine)

from ..stringmanager import *  # noqa: F403 (it is fine)

from VenusFramework import *  # noqa: F403 (it is fine)

from StatusBarDialog import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #endif


# CVenusView

def IMPLEMENT_DYNCREATE(arg0, arg1):

    def BEGIN_MESSAGE_MAP(arg0, arg1):
        # 표준 인쇄 명령입니다.
        def ON_COMMAND(arg0, OnFilePrint):
            def ON_COMMAND(arg0, OnFilePrint):
                def ON_COMMAND(arg0, OnFilePrintPreview):
                    def ON_WM_SIZE():
                        def ON_WM_RBUTTONDOWN():
                            def ON_WM_RBUTTONUP():
                                def ON_WM_MOUSEMOVE():
                                    def ON_WM_MBUTTONDOWN():
                                        def ON_WM_MBUTTONUP():
                                            def ON_WM_MOUSEWHEEL():
                                                def ON_WM_LBUTTONDOWN():
                                                    def ON_WM_LBUTTONUP():
                                                        def ON_WM_KEYDOWN():
                                                            def ON_WM_KEYUP():
                                                                def ON_WM_CONTEXTMENU():
                                                                    def ON_COMMAND(arg0, arg1):
                                                                        def ON_COMMAND(arg0, arg1):
                                                                            def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                                                def ON_COMMAND(arg0, arg1):
                                                                                    def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                                                        def ON_COMMAND(arg0, arg1):
                                                                                            def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                                                                def ON_COMMAND(arg0, OnCameraFrontcamera):
                                                                                                    def ON_COMMAND(arg0, OnCameraLeftcamera):
                                                                                                        def ON_COMMAND(arg0, OnCameraRightcamera):
                                                                                                            def ON_COMMAND(arg0, OnCameraviewpositionBackcamera):
                                                                                                                def ON_COMMAND(arg0, OnCameraviewpositionUpcamera):
                                                                                                                    def ON_COMMAND(arg0, OnCameraviewpositionDowncamera):
                                                                                                                        def ON_COMMAND(arg0, OnViewLowspeceffect):
                                                                                                                            def ON_UPDATE_COMMAND_UI(arg0, OnUpdateViewLowspeceffect):
                                                                                                                                def END_MESSAGE_MAP():

                                                                                                                                    # CVenusView 생성/소멸

                                                                                                                                    g_pMainView = None

def __init__(self):
    # TODO: 여기에 생성 코드를 추가합니다.
    g_pMainView = self


def __del__(self):
    g_pMainView = None

def PreCreateWindow(self, cs) -> "BOOL":
    # TODO: CREATESTRUCT cs를 수정하여 여기에서
    # Window 클래스 또는 스타일을 수정합니다.

    return CView.PreCreateWindow(cs)

# CVenusView 그리기

def OnDraw(self, pDC) -> None:
    pDoc = GetDocument()
    ASSERT_VALID(pDoc)
    if not pDoc:
        return

    # TODO: 여기에 원시 데이터에 대한 그리기 코드를 추가합니다.


# CVenusView 인쇄

def OnPreparePrinting(self, pInfo) -> "BOOL":
    # 기본적인 준비
    return DoPreparePrinting(pInfo)

def OnBeginPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄하기 전에 추가 초기화 작업을 추가합니다.

def OnEndPrinting(self, pDC, pInfo) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: 인쇄 후 정리 작업을 추가합니다.


# CVenusView 진단

# #ifdef _DEBUG
def AssertValid(self) -> None:
    CView.AssertValid()

def Dump(self, dc) -> None:
    CView.Dump(dc)

def GetDocument(self) -> "CVenusDoc":  # 디버그되지 않은 버전은 인라인으로 지정됩니다.
    ASSERT(m_pDocument.IsKindOf(RUNTIME_CLASS(CVenusDoc)))
    return m_pDocument
# #endif //_DEBUG


# CVenusView 메시지 처리기

def OnSize(self, nType, cx, cy) -> None:
    CView.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    rt: "RECT" = None
    GetClientRect(rt)
    CVenusCamera.GetInstance().SetCameraSize((RwRect*)&rt)

def OnRButtonDown(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    CVenusCamera.GetInstance().MouseMessages(WM_RBUTTONDOWN, point)
    SetCapture()

    CView.OnRButtonDown(nFlags, point)

def OnRButtonUp(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    CVenusCamera.GetInstance().MouseMessages(WM_RBUTTONUP, point)
    ReleaseCapture()

    CView.OnRButtonUp(nFlags, point)

def OnMouseMove(self, nFlags, point) -> None:
    CVenusCamera.GetInstance().MouseMessages(WM_MOUSEMOVE, point)

    # 이펙트를 선택하고, 화살표를 클릭했을대, (이펙트의 이동,회전,크기변환등)
    if CManipulator.GetInstance().m_nArrowType != CManipulator.AXIS_TYPE_NONE:
        if CVenusConfig.GetInstance().m_nCurrentLayer == EDIT_LAYER_PATH:
            vResult: "RwV3d" = None
            if CManipulator.GetInstance().IntersectionMove(vResult, point):
                CVenusPropertyContainer.GetInstance().AddSelectControlPoint(vResult)
        else:
            matResult: "RwMatrix" = None
            if CManipulator.GetInstance().IntersectionMove(matResult, point):
                CVenusVisualManager.GetInstance().EditInstanceEffect(matResult)

    if CVenusFramework.GetInstance().GetSelectMode():
        CVenusFramework.GetInstance().SetSelectRectangle(m_PointButtonDown, point)

    if CVenusGrid.GetInstance().GetIntersection():
        vMove: "RwV3d" = None
        if CVenusGrid.GetInstance().IntersectionMove(vMove, point, CVenusCamera.GetInstance().GetTargetPosition()):
            CVenusCamera.GetInstance().UpdateViewMatrix(vMove)

    CView.OnMouseMove(nFlags, point)

def OnMButtonDown(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    CVenusCamera.GetInstance().MouseMessages(WM_MBUTTONDOWN, point)

    CVenusGrid.GetInstance().IntersectionStart(point, CVenusCamera.GetInstance().GetTargetPosition())

    SetCapture()

    CView.OnMButtonDown(nFlags, point)

def OnMButtonUp(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    CVenusGrid.GetInstance().IntersectionEnd()

    CVenusCamera.GetInstance().MouseMessages(WM_MBUTTONUP, point)
    ReleaseCapture()

    CView.OnMButtonUp(nFlags, point)

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    CVenusCamera.GetInstance().MouseMessages(WM_MOUSEWHEEL, pt, zDelta, nFlags)

    return CView.OnMouseWheel(nFlags, zDelta, pt)

def OnLButtonDown(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    m_PointButtonDown = point
    if CVenusConfig.GetInstance().m_nCurrentLayer != EDIT_LAYER_PATH:
        if not CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.empty():
            CManipulator.GetInstance().IntersectionStart(point)
    else:
        if not CVenusPropertyContainer.GetInstance().m_svSelectSplineControlPoint.empty():
            CManipulator.GetInstance().IntersectionStart(point)

    if CManipulator.GetInstance().m_nArrowType == CManipulator.AXIS_TYPE_NONE:
        CVenusFramework.GetInstance().SetSelectRectangle(m_PointButtonDown, point)
        CVenusFramework.GetInstance().SetSelectMode(True)

    SetCapture()

    CView.OnLButtonDown(nFlags, point)

def OnLButtonUp(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    CManipulator.GetInstance().IntersectionEnd()

    if CVenusFramework.GetInstance().GetSelectMode():
        if CVenusConfig.GetInstance().m_nCurrentLayer != EDIT_LAYER_PATH:
            if m_PointButtonDown.x != point.x or m_PointButtonDown.y != point.y:
                CVenusVisualManager.GetInstance().IntersectionEffect(m_PointButtonDown, point, (nFlags & MK_SHIFT), (nFlags & MK_CONTROL))
            else:
                CVenusVisualManager.GetInstance().IntersectionEffect(point, (nFlags & MK_SHIFT), (nFlags & MK_CONTROL))
        else:
            CVenusPropertyContainer.GetInstance().IntersectionSplineControlPoint(point, (nFlags & MK_SHIFT), (nFlags & MK_CONTROL))
            if m_PointButtonDown.x != point.x or m_PointButtonDown.y != point.y:
                CVenusPropertyContainer.GetInstance().IntersectionSplineControlPoint(m_PointButtonDown, point, (nFlags & MK_SHIFT), (nFlags & MK_CONTROL))

        CVenusFramework.GetInstance().SetSelectMode(False)

    ReleaseCapture()
    CView.OnLButtonUp(nFlags, point)

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    match nChar:
        case '1':
            #// Scale 테스트용
            #CVenusVisualManager::svdef_InstanceEffect::iterator it;
            #for (it = CVenusVisualManager::GetInstance().m_svSelectInstanceEffect.begin(); it != CVenusVisualManager::GetInstance().m_svSelectInstanceEffect.end(); ++ it)
            #{
            #	(*it)->SetScale(2.0f);
            #}

            #CVenusCamera::GetInstance().SetProjection(rwPARALLEL);
            CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_FRONT)
        break
        case '2':
            #CVenusCamera::GetInstance().SetProjection(rwPERSPECTIVE);
            CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_BACK)
        break
        case VK_INSERT:
            pass  # TODO(snake): port the rest of this

        break
        case VK_DELETE:
            if not CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.empty():
                if AfxMessageBox(CStringManager.GetInstance().GetString(STRING_DELETE), MB_OKCANCEL) == IDOK:
                    it: "CVenusVisualManager.svdef_InstanceEffect.iterator" = None
                    for it in range(CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.begin(), CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.end()):
                        CVenusVisualManager.GetInstance().DeleteEntity(*it)
                    CVenusVisualManager.GetInstance().m_svSelectInstanceEffect.clear()

                CEditDialog.GetInstance().Reset()
        break
        case VK_SPACE:
            CVenusConfig.GetInstance().m_bTimePause = not CVenusConfig.GetInstance().m_bTimePause
            CStatusBarDialog.GetInstance().UpdateTimeButton()
        break
        case VK_HOME:
            OnInitCamera()
        break
        case VK_SHIFT:
            pass  # TODO(snake): port the rest of this
        break
        case VK_CONTROL:
            pass  # TODO(snake): port the rest of this
        break
        case 'W':
            CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_FRONT)
        break
        case 'A':
            CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_LEFT)
        break
        case 'S':
            CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_BACK)
        break
        case 'D':
            CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_RIGHT)
        break
        case 'Q':
            CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_UP)
        break
        case 'E':
            CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_DOWN)
        break

    CView.OnKeyDown(nChar, nRepCnt, nFlags)

def OnKeyUp(self, nChar, nRepCnt, nFlags) -> None:
    match nChar:
        case VK_SHIFT:
            pass  # TODO(snake): port the rest of this
        break
        case VK_CONTROL:
            pass  # TODO(snake): port the rest of this
        break
    CView.OnKeyUp(nChar, nRepCnt, nFlags)

def OnContextMenu(self, pWnd, point) -> None:
    if point.x == -1 and point.y == -1:
        #keystroke invocation
        rect: "CRect" = None
        GetClientRect(rect)
        ClientToScreen(rect)

        point = rect.TopLeft()
        point.Offset(5, 5)

    screenPoint = point
    ScreenToClient(screenPoint)
    if screenPoint.x < 50 and screenPoint.y < 50:
        menu: "CMenu" = None
        VERIFY(menu.LoadMenu(IDR_POPUP))

        pPopup = menu.GetSubMenu(2)
        ASSERT(pPopup != None)
        pWndPopupOwner = self

        while pWndPopupOwner.GetStyle() & WS_CHILD:
            pWndPopupOwner = pWndPopupOwner.GetParent()

        pPopup.TrackPopupMenu(TPM_LEFTALIGN | TPM_RIGHTBUTTON, point.x, point.y, pWndPopupOwner)

def OnInitCamera(self) -> None:
    CVenusCamera.GetInstance().SetViewDistance(10.0)
    vPosition = [0.0, 0.0, 0.0]
    CVenusCamera.GetInstance().SetTargetPosition(vPosition)
    CVenusCamera.GetInstance().InitViewMatrix()

def OnFillmodePoint(self) -> None:
    CVenusConfig.GetInstance().m_D3DFillMode = D3DFILL_POINT

def OnUpdateFillmodePoint(self, pCmdUI) -> None:
    pCmdUI.SetCheck(CVenusConfig.GetInstance().m_D3DFillMode == D3DFILL_POINT)

def OnFillmodeWireframe(self) -> None:
    CVenusConfig.GetInstance().m_D3DFillMode = D3DFILL_WIREFRAME

def OnUpdateFillmodeWireframe(self, pCmdUI) -> None:
    pCmdUI.SetCheck(CVenusConfig.GetInstance().m_D3DFillMode == D3DFILL_WIREFRAME)

def OnFillmodeSolid(self) -> None:
    CVenusConfig.GetInstance().m_D3DFillMode = D3DFILL_SOLID

def OnUpdateFillmodeSolid(self, pCmdUI) -> None:
    pCmdUI.SetCheck(CVenusConfig.GetInstance().m_D3DFillMode == D3DFILL_SOLID)

def OnCameraFrontcamera(self) -> None:
    CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_FRONT)

def OnCameraLeftcamera(self) -> None:
    CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_LEFT)

def OnCameraRightcamera(self) -> None:
    CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_RIGHT)

def OnCameraviewpositionBackcamera(self) -> None:
    CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_BACK)

def OnCameraviewpositionUpcamera(self) -> None:
    CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_UP)

def OnCameraviewpositionDowncamera(self) -> None:
    CVenusCamera.GetInstance().SetStaticView(E_STATIC_VIEW_DOWN)

def OnViewLowspeceffect(self) -> None:
    bEnable = CNtlInstanceEffect.GetLowSpecEnable()
    CNtlInstanceEffect.SetLowSpecEnable(not bEnable)

def OnUpdateViewLowspeceffect(self, pCmdUI) -> None:
    pCmdUI.SetCheck(CNtlInstanceEffect.GetLowSpecEnable())
