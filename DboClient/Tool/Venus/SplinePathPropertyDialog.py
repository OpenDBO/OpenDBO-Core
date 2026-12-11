# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/SplinePathPropertyDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/SplinePathPropertyDialog.cpp` (265 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SplinePathPropertyDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from VenusFrame import *  # noqa: F403 (it is fine)
from SplinePathPropertyDialog import *  # noqa: F403 (it is fine)
from ..splinepathpropertydialog import *  # noqa: F403 (it is fine)

from PathLayer import *  # noqa: F403 (it is fine)

from VenusPropertyContainer import *  # noqa: F403 (it is fine)
from StringManager import *  # noqa: F403 (it is fine)

# CSplinePathPropertyDialog 대화 상자입니다.

def IMPLEMENT_DYNCREATE(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CSplinePathPropertyDialog::IDD, pParent)
        m_Initialized = False
        m_nCurrentPoint = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_NOTIFY(arg0, arg1, arg2):
            def ON_WM_TIMER():
                def END_MESSAGE_MAP():


                    # CSplinePathPropertyDialog 메시지 처리기입니다.

                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        # TODO:  여기에 추가 초기화 작업을 추가합니다.
                        dwStyle: "DWORD" = None
                        rc: "CRect" = None
                        dwStyle = WS_CHILD|WS_VISIBLE|PTS_NOTIFY

                        # Init the control's size to cover the entire client area
                        pPropertyStaticWindow = GetDlgItem(IDC_PROPERTY_STATIC)
                        if pPropertyStaticWindow:
                            pPropertyStaticWindow.GetWindowRect(rc)
                            self.ScreenToClient( rc )

                        # Create CPropTree control
                        m_PropertyTree.Create(dwStyle, rc, self, IDC_PROPERTY_STATIC)

                        pRoot: "CPropTreeItem" = None
                        pRoot = m_PropertyTree.InsertItem(CPropTreeItem())
                        pRoot.SetLabelText(_T("No selected"))

                        m_Initialized = True
                        return True  # return TRUE unless you set the focus to a control
                        # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def OnSize(self, nType, cx, cy) -> None:
    CDialog.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    if m_Initialized:
        pPropertyStaticWindow = GetDlgItem(IDC_PROPERTY_STATIC)
        if pPropertyStaticWindow:
            rc: "CRect" = None
            pPropertyStaticWindow.GetWindowRect(rc)
            self.ScreenToClient( rc )
            rc.right = rc.left + cx - 10
            pPropertyStaticWindow.MoveWindow( rc.left, rc.top, cx-2,rc.bottom-rc.top )

            if .IsWindow(m_PropertyTree.GetSafeHwnd()):
                m_PropertyTree.MoveWindow( rc )

def OnTimer(self, nIDEvent) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    KillTimer(nIDEvent)

    match nIDEvent:
        case TIME_TYPE_RESET_PROPERTIES:
            ResetProperties(m_nCurrentPoint)
        break
        case TIME_TYPE_SPLINE_PATH_NAME:
            pEffectSplinePath = CVenusPropertyContainer.GetInstance().m_pEffectSplinePath
            if pEffectSplinePath != None:
                pView = gGetEditLayer(EDIT_LAYER_PATH)
                pView.ResetTreeItemName(pEffectSplinePath.GetName())
        break

    CDialog.OnTimer(nIDEvent)


def PreTranslateMessage(self, pMsg) -> "BOOL":
    # TODO: 여기에 특수화된 코드를 추가 및/또는 기본 클래스를 호출합니다.
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN:
            return False
        if pMsg.wParam == VK_ESCAPE:
            return False
    return CDialog.PreTranslateMessage(pMsg)



#------------------------------------------------------------------
#	FuncName	: SetProperties
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def ResetProperties(self, nCurrentPoint) -> None:
    m_nCurrentPoint = nCurrentPoint

    m_PropertyTree.DeleteAllItems()

    pEffectSplinePath = CVenusPropertyContainer.GetInstance().m_pEffectSplinePath
    if pEffectSplinePath == None:
        return

    pRoot = m_PropertyTree.InsertItem(CPropTreeItem())
    pRoot.Expand()
    pRoot.SetLabelText("Spline Path Properties")

    # ============================================
    # Name
    # ============================================
    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Name"))
    pEdit.SetInfoText(_T("Spline Path Name"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatText)
    pEdit.SetItemValue(pEffectSplinePath.GetName())
    pEdit.SetCtrlID(_PROPERTY_CONTROL_SPLINE_PATH_NAME)

    # ============================================
    # Current Index
    # ============================================
    strPropertiesTitle: "CString" = None
    pCombo: "CPropTreeItemCombo" = None
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Current Index"))
    pCombo.SetInfoText(_T("Current Index"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)
    for i in range(0, pEffectSplinePath.m_Info.nControlCount - 3):
        strPropertiesTitle.Format(_T("List %02d"), i)
        pCombo.AddString(_T(strPropertiesTitle))
        pCombo.SetItemData(i, i)
    pCombo.SetItemValue(m_nCurrentPoint)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_CURRENT_INDEX)
    NTL_ASSERTE(m_nCurrentPoint < pEffectSplinePath.m_Info.nControlCount)

    # ============================================
    # Time
    # ============================================
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Time"))
    pEdit.SetInfoText(_T("Control Point time"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetItemValue((LPARAM)&pEffectSplinePath.m_pControlPoint[m_nCurrentPoint].fTime)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_TIME)



#------------------------------------------------------------------
#	FuncName	: OnItemChanged
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def OnItemChanged(self, pNotifyStruct, plResult) -> None:
    pNMPropTree = pNotifyStruct

    if pNMPropTree.pItem:
        ApplyProperties(pNMPropTree.pItem)
    *plResult = 0
def ApplyProperties(self, pItem) -> None:
    pEffectSplinePath = CVenusPropertyContainer.GetInstance().m_pEffectSplinePath
    if pEffectSplinePath == None:
        return

    match pItem.GetCtrlID():
        case _PROPERTY_CONTROL_SPLINE_PATH_NAME:
            strName = pItem.GetItemValue()
            if strName.empty():
                AfxMessageBox(CStringManager.GetInstance().GetString(STRING_NAME_ERROR), MB_OK)
                SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                return

            pSrcEffectSplinePath = CVenusPropertyContainer.GetInstance().GetProperty(PLENTITY_SPLINE, strName.c_str())
            if pSrcEffectSplinePath != pEffectSplinePath and pSrcEffectSplinePath:
                AfxMessageBox(CStringManager.GetInstance().GetString(STRING_NAME_ERROR), MB_OK)
                SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                return

            CVenusPropertyContainer.GetInstance().ChangePropertyName(PLENTITY_SPLINE, pEffectSplinePath.GetName(), strName.c_str())

            pView = gGetEditLayer(EDIT_LAYER_PATH)
            pView.ResetTreeItemName(pEffectSplinePath.GetName())

            #			SetTimer(TIME_TYPE_SPLINE_PATH_NAME, 100, NULL);
        break
        case _PROPERTY_CONTROL_CURRENT_INDEX:
            m_nCurrentPoint = pItem.GetItemValue()
            SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)

            CVenusPropertyContainer.GetInstance().m_svSelectSplineControlPoint.clear()
            CVenusPropertyContainer.GetInstance().IntersectionSplineControlPoint(m_nCurrentPoint + 1, False, False)
        break
        case _PROPERTY_CONTROL_TIME:
            pEffectSplinePath.m_pControlPoint[m_nCurrentPoint].fTime = *pItem.GetItemValue()

            CVenusPropertyContainer.GetInstance().BuildSplineCurveTime(pEffectSplinePath)
        break
