# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/ControlPane.py

Python module, lovingly hand-ported from `DboClient/Tool/DTEditor/ControlPane.cpp` (543 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ControlPane.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from PaneHost import *  # noqa: F403 (it is fine)
from DTEditor import *  # noqa: F403 (it is fine)
from ControlPane import *  # noqa: F403 (it is fine)
from MainFrm import *  # noqa: F403 (it is fine)

from DTEditorGlobal import *  # noqa: F403 (it is fine)
from PropertyPane import *  # noqa: F403 (it is fine)
#

# simulation
from precomp_ntlsimulation import *  # noqa: F403 (it is fine)
from NtlDTProp import *  # noqa: F403 (it is fine)
from NtlCameraManager import *  # noqa: F403 (it is fine)


CONTROL_PANE_INFOEDIT_ID = AFX_IDW_PANE_FIRST + 3
CONTROL_PANE_AXIS_COMBO_ID = AFX_IDW_PANE_FIRST + 100

def WindowProc(self, message, wParam, lParam) -> "LRESULT":
    match message:
        case WM_NCPAINT:
            CEdit.WindowProc(message, wParam, lParam)

            rc: "CRect" = None
            GetWindowRect(rc)
            CWindowDC dc(self)
            rc.OffsetRect(-rc.TopLeft())
            clr = .GetSysColor(COLOR_3DSHADOW)
            dc.Draw3dRect(rc, clr, clr)
            return True
    return CEdit.WindowProc(message, wParam, lParam)

# CControlPane 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CControlPane::IDD, pParent)
        def m_pCtrlPointSheet(arg0) -> ",":
            m_pDTSpline = None
            m_pSplineProp = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)
    DDX_Control(pDX, IDC_BORDER_TAB, m_staticBorder)

def CalcTabRect(self) -> None:
    rcBorder: "CRect" = None
    m_staticBorder.GetWindowRect(rcBorder)
    ScreenToClient(rcBorder)

    # get the size of the thumb box in a horizontal scroll bar.
    cy = .GetSystemMetrics(SM_CXHTHUMB)  # SM_CYHSCROLL

    rtTabCtrl = rcBorder
    rtTabCtrl.DeflateRect(2, 2)

    rcCtrl = rcBorder
    rcCtrl.DeflateRect(2, 1, 2, cy + 1)

    # Create  the flat tab control.
    m_rtTabCtrl = rtTabCtrl

def CreateExcelTab(self) -> "BOOL":
    # the control point sheet was the one tab of a tab control, it fills the area of the tab control
    if not CreateControlPointSheet():
        return False

    RedrawWindow(0,0, RDW_INVALIDATE | RDW_UPDATENOW | RDW_ERASE | RDW_ALLCHILDREN)

    return True

def CreateControlPointSheet(self) -> "BOOL":
    # views must be created dynamically because they are destroyed during
    # window destruction
    cc: "CCreateContext" = None
    .ZeroMemory(cc, len(cc))
    cc.m_pCurrentDoc = None

    m_pCtrlPointSheet = RUNTIME_CLASS(CControlPointView).CreateObject()
    if not m_pCtrlPointSheet or not (m_pCtrlPointSheet).Create( None, None, WS_CHILD | WS_VISIBLE, m_rtTabCtrl, self, IDC_CONTROL_POINT_SHEET, cc):
        TRACE0( "Failed to create control point sheet.\n" )
        return False

    m_pCtrlPointSheet.m_pEditDlg = m_EditDlg
    m_pCtrlPointSheet.m_pAttrtDlg = m_AttrDlg

    return True

def Render(self, fElapsed) -> None:
    m_PointRotateDlg.Render(fElapsed)


def ActiveSplineProp(self, pDTProp, pPropData) -> None:
    m_pDTSpline = pDTProp
    m_pSplineProp = pPropData

    m_GraphDlg.ActiveSplineProp(pDTProp, pPropData)
    m_pCtrlPointSheet.ActiveSplineProp(pDTProp, pPropData)
    m_EditDlg.OnPropUpdate()
    m_AttrDlg.OnPropUpdate()

def DeActiveSplineProp(self) -> None:
    m_GraphDlg.DeActiveSplineProp()
    m_pCtrlPointSheet.DeActiveSplineProp()
    m_EditDlg.OnPropUpdate()
    m_AttrDlg.OnPropUpdate()

def DeleteSplineProp(self, pDTProp) -> None:
    if m_pDTSpline == pDTProp:
        m_GraphDlg.DeleteSplineProp(pDTProp)
        m_pCtrlPointSheet.DeleteSplineProp(pDTProp)

        m_pDTSpline = None
        m_pSplineProp = None

    m_EditDlg.OnPropUpdate()
    m_AttrDlg.OnPropUpdate()

def RefreshSplineProp(self) -> None:
    m_EditDlg.OnPropUpdate()
    m_AttrDlg.OnPropUpdate()

def RebuildProp(self) -> None:
    m_GraphDlg.RebuildProp()
    m_pCtrlPointSheet.RebuildProp()

    m_EditDlg.OnPropUpdate()
    m_AttrDlg.OnPropUpdate()

def SplinePropUpdate(self) -> None:
    m_EditDlg.OnPropUpdate()
    m_AttrDlg.OnPropUpdate()


def PointClick(self, nSx, nEx) -> None:
    m_pCtrlPointSheet.PointClick(nSx, nEx)
    m_EditDlg.OnPropSelectUpdate(nSx, nEx)
    m_AttrDlg.OnPropSelectUpdate(nSx, nEx)

def SetInfoText(self, strInfo) -> None:
    SetDlgItemText(CONTROL_PANE_INFOEDIT_ID, strInfo.GetBuffer())

def ShowHideControlView(self) -> None:
    m_GraphDlg.ShowWindow(False)
    m_ShapeDlg.ShowWindow(False)
    m_EditDlg.ShowWindow(False)
    m_AttrDlg.ShowWindow(False)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_DESTROY():
                def ON_WM_PAINT():
                    def ON_COMMAND(arg0, arg1):
                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                            def ON_COMMAND(arg0, arg1):
                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                    def ON_COMMAND(arg0, arg1):
                                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                            def ON_COMMAND(arg0, arg1):
                                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                    def ON_COMMAND(arg0, arg1):
                                                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                            def ON_COMMAND(arg0, arg1):
                                                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                                    def ON_COMMAND(arg0, arg1):
                                                                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                                            def ON_COMMAND(arg0, arg1):
                                                                                def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                                                    def ON_COMMAND(arg0, arg1):
                                                                                        def ON_UPDATE_COMMAND_UI(arg0, arg1):
                                                                                            def ON_COMMAND(arg0, arg1):
                                                                                                def ON_UPDATE_COMMAND_UI(arg0, arg1):


                                                                                                    def END_MESSAGE_MAP():


                                                                                                        # CControlPane 메시지 처리기입니다.

                                                                                                        def OnCreate(self, lpCreateStruct) -> "int":
                                                                                                            if CDialog.OnCreate(lpCreateStruct) == -1:
                                                                                                                return -1

                                                                                                            # TODO:  여기에 특수화된 작성 코드를 추가합니다.



                                                                                                            return 0

def OnInitDialog(self) -> "BOOL":
    CDialog.OnInitDialog()

    # TODO:  여기에 추가 초기화 작업을 추가합니다.

    VERIFY(CreatePaneToolBar(m_wndToolBar, self, IDR_CONTROL_PANE_TOOLBAR))
    m_wndToolBar.SetToolBarBtnText(0)
    m_wndToolBar.SetToolBarBtnText(1)
    m_wndToolBar.SetToolBarBtnText(2)
    m_wndToolBar.SetToolBarBtnText(3)
    m_wndToolBar.SetToolBarBtnText(4)
    m_wndToolBar.SetToolBarBtnText(5)
    m_wndToolBar.SetToolBarBtnText(6)
    m_wndToolBar.SetToolBarBtnText(7)
    m_wndToolBar.SetToolBarBtnText(8)
    m_wndToolBar.SetToolBarBtnText(9)


    lf = [len(LOGFONT)]
    .GetObject(.GetStockObject(DEFAULT_GUI_FONT), len(lf), lf)
    m_fntRegular.CreateFontIndirect(lf)

    m_wndEdit.Create(WS_CLIPCHILDREN | WS_CLIPSIBLINGS | WS_VISIBLE | ES_READONLY, CRect(0, 0,200, 120), self, CONTROL_PANE_INFOEDIT_ID)
    m_wndEdit.ModifyStyleEx(0, WS_EX_STATICEDGE)
    m_wndEdit.SetFont(m_fntRegular)



    # Create  the flat tab control.
    CalcTabRect()
    CreateExcelTab()

    m_GraphDlg.Create(IDD_SEQUENCE_GRAPH, None)
    m_GraphDlg.ShowWindow(SW_HIDE)

    m_ShapeDlg.Create(IDD_POINTSHAPE, None)
    m_ShapeDlg.ShowWindow(SW_HIDE)

    m_EditDlg.Create(IDD_POINTEDIT, None)
    m_EditDlg.ShowWindow(SW_HIDE)

    m_AttrDlg.Create(IDD_POINTATTRIBUTE, None)
    m_AttrDlg.m_pEditDlg = m_EditDlg
    m_AttrDlg.ShowWindow(SW_HIDE)

    m_PointRotateDlg.Create(IDD_POINTROTATEEDIT, None)
    m_PointRotateDlg.ShowWindow(SW_HIDE)

    return True  # return TRUE unless you set the focus to a control
    # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.



def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    CSize sz(0)
    if m_wndToolBar.GetSafeHwnd():
        sz.cy = LayoutPaneToolBar(m_wndToolBar, cx-100)

    if m_wndEdit.GetSafeHwnd():
        m_wndEdit.MoveWindow(cx - 195 , 2, 190, sz.cy - 7)

    if m_staticBorder.GetSafeHwnd():
        m_staticBorder.MoveWindow(0, sz.cy, cx, cy - sz.cy)

        CalcTabRect()

        if m_pCtrlPointSheet and m_pCtrlPointSheet.GetSafeHwnd():
            m_pCtrlPointSheet.MoveWindow(m_rtTabCtrl.left, m_rtTabCtrl.top, m_rtTabCtrl.Width(), m_rtTabCtrl.Height())

def OnDestroy(self) -> None:
    CDialog.OnDestroy()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.

    if m_pCtrlPointSheet and .IsWindow(m_pCtrlPointSheet.GetSafeHwnd()):
        m_pCtrlPointSheet.DestroyWindow()

    m_pCtrlPointSheet = None

def OnPaint(self) -> None:
    if IsIconic():
        CPaintDC dc(self)  # device context for painting

        #
        # SendMessage(WM_ICONERASEBKGND, (WPARAM) dc.GetSafeHdc(), 0);
        #
        # // Center icon in client rectangle
        # int cxIcon = GetSystemMetrics(SM_CXICON);
        # int cyIcon = GetSystemMetrics(SM_CYICON);
        # CRect rect;
        # GetClientRect(&rect);
        # int x = (rect.Width() - cxIcon + 1) / 2;
        # int y = (rect.Height() - cyIcon + 1) / 2;
        #
        # // Draw the icon
        # dc.DrawIcon(x, y, m_hIcon);
    else:
        CDialog.OnPaint()

    #
    # CPaintDC dc(this); // device context for painting
    # // TODO: 여기에 메시지 처리기 코드를 추가합니다.
    # // 그리기 메시지에 대해서는 CDialog::OnPaint()을(를) 호출하지 마십시오.

def OnControlPaneTimeChange(self) -> None:
    m_pCtrlPointSheet.ChangeControlPointTime()
    m_GraphDlg.ChangeControlPointTime()


def OnUpdateControlPaneTimeChange(self, pCmdUI) -> None:
    #
    # if(m_pCtrlPointSheet)
    # {
    # if(m_pCtrlPointSheet->PossibleControlPointTime())
    # pCmdUI->Enable(TRUE);
    # else
    # pCmdUI->Enable(FALSE);
    # }
    # else
    # pCmdUI->Enable(FALSE);

    pCmdUI.Enable(False)


def OnControlPaneTimeGraph(self) -> None:
    m_GraphDlg.ShowWindow(SW_SHOW)

def OnUpdateControlPaneTimeGraph(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this


def OnControlPaneShape(self) -> None:
    m_ShapeDlg.ShowWindow(SW_SHOW)

def OnUpdateControlPaneShape(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this

def OnControlPanePointEdit(self) -> None:
    m_EditDlg.ShowWindow(SW_SHOW)

def OnUpdateControlPanePointEdit(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this

def OnControlPanePointRotateEdit(self) -> None:
    m_PointRotateDlg.CreateResouce()
    m_PointRotateDlg.ShowWindow(SW_SHOW)

def OnUpdateControlPanePointRotateEdit(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this

def OnControlPanePointAttributeEdit(self) -> None:
    m_AttrDlg.ShowWindow(SW_SHOW)

def OnUpdateControlPanePointAttributeEdit(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this


def OnControlPaneResetTrans(self) -> None:
    if m_pDTSpline:
        m_pDTSpline.ResetTransform()

def OnUpdateControlPaneResetTrans(self, pCmdUI) -> None:
    pass  # TODO(snake): port the rest of this


def OnControlPaneResetCamera(self) -> None:
    GetNtlGameCameraManager().ResetAttribute()

def OnUpdateControlPaneResetCamera(self, pCmdUI) -> None:
    if GetEditModeType() == EDIT_MODE_FREE_CAMERA:
        pCmdUI.Enable(False)
    else:
        pCmdUI.Enable(True)


def OnControlPaneRemovePoint(self) -> None:
    if AfxMessageBox("Remove control point ?", MB_YESNO) == IDYES:
        if m_pDTSpline:
            int nSelSx, nSelEx
            GetActiveSelectControlPoint(nSelSx, nSelEx)

            m_pDTSpline.RemoveControlPoint(nSelSx)
            m_pCtrlPointSheet.RebuildProp()
            m_GraphDlg.RebuildProp()
            pMainFrame = AfxGetMainWnd()
            pPropertyPane = pMainFrame.GetPropertyPane()
            pPropertyPane.RefreshSplineProp()

def OnUpdateControlPaneRemovePoint(self, pCmdUI) -> None:
    if m_pDTSpline:
        pCmdUI.Enable(True)
    else:
        pCmdUI.Enable(False)

def OnControlPaneAddPoint(self) -> None:
    if AfxMessageBox("Add control point ?", MB_YESNO) == IDYES:
        if m_pDTSpline:
            int nSelSx, nSelEx
            GetActiveSelectControlPoint(nSelSx, nSelEx)
            pSplineProp = m_pDTSpline.GetSplineProp()

            if nSelSx < 0:
                nSelSx = pSplineProp.iCtrlNum

            bUseWorldPos = m_pDTSpline.IsUseWorldPosition()

            vPointPos: "RwV3d" = None

            if bUseWorldPos:
                RwV3dAssign(vPointPos, GetNtlGameCameraManager().GetCameraPos())
            else:
                vPos = GetSplineStandardPosition()
                RwV3dSubMacro(vPointPos, GetNtlGameCameraManager().GetCameraPos(), vPos)

            m_pDTSpline.InsertControlPoint(nSelSx, vPointPos, GetNtlGameCameraManager().GetCameraDir())
            m_pCtrlPointSheet.RebuildProp()
            m_GraphDlg.RebuildProp()
            pMainFrame = AfxGetMainWnd()
            pPropertyPane = pMainFrame.GetPropertyPane()
            pPropertyPane.RefreshSplineProp()

def OnUpdateControlPaneAddPoint(self, pCmdUI) -> None:
    if m_pDTSpline:
        pCmdUI.Enable(True)
    else:
        pCmdUI.Enable(False)
