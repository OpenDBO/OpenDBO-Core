# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/CreateSplinePathDialog.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/CreateSplinePathDialog.cpp` (558 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CreateSplinePathDialog.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from CreateSplinePathDialog import *  # noqa: F403 (it is fine)
from ..createsplinepathdialog import *  # noqa: F403 (it is fine)

from StringManager import *  # noqa: F403 (it is fine)
from VenusPropertyContainer import *  # noqa: F403 (it is fine)


# CCreateSplinePathDialog 대화 상자입니다.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, pParent=None*/):
        super().__init__()  # was a C++ initializer list: CDialog(CCreateSplinePathDialog::IDD, pParent)
        m_Initialized = False
        memset(m_Info, 0, len(CNtlEffectSplinePath.INFO))

        m_Info.nAxisType = CNtlEffectSplinePath.AXIS_Y
        m_Info.nControlCount = 10
        m_Info.nCurveSubDivision = 5
        m_Info.fTime = 1.
        m_Info.nRotateCount = 2
        m_Info.fRadius = 1.
        m_Info.vForwardFactor.x = 0.
        m_Info.vForwardFactor.y = 0.
        m_Info.vForwardFactor.z = 1.
        m_Info.fPointSpeed = 1.

        m_Info.bRotateDirection = True

        m_pSplinePath = None

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DoDataExchange(self, pDX) -> None:
    CDialog.DoDataExchange(pDX)


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_NOTIFY(arg0, arg1, arg2):
            def ON_WM_TIMER():
                def END_MESSAGE_MAP():


                    # CCreateSplinePathDialog 메시지 처리기입니다.

                    def OnInitDialog(self) -> "BOOL":
                        CDialog.OnInitDialog()

                        # TODO:  여기에 추가 초기화 작업을 추가합니다.
                        dwStyle: "DWORD" = None
                        rc: "CRect" = None

                        # PTS_NOTIFY - CPropTree will send notification messages to the parent window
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

                        SetProperties()

                        return True  # return TRUE unless you set the focus to a control
                        # 예외: OCX 속성 페이지는 FALSE를 반환해야 합니다.

def SetSplinePath(self, strName) -> None:
    m_strName = strName

def SetSplinePath(self, pSplinePath) -> None:
    m_pSplinePath = pSplinePath
    m_strName = pSplinePath.GetName()
    memcpy(m_Info, pSplinePath.m_Info, len(CNtlEffectSplinePath.INFO))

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


def OnItemChanged(self, pNotifyStruct, plResult) -> None:
    pNMPropTree = pNotifyStruct

    if pNMPropTree.pItem:
        ApplyProperties(pNMPropTree.pItem)
    *plResult = 0

def OnTimer(self, nIDEvent) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    KillTimer(nIDEvent)

    SetProperties()

    CDialog.OnTimer(nIDEvent)

#------------------------------------------------------------------
#	FuncName	: SetProperties
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetProperties(self) -> None:
    m_PropertyTree.DeleteAllItems()

    index: "RwInt32" = None
    strPropertiesTitle: "CString" = None

    pRoot = m_PropertyTree.InsertItem(CPropTreeItem())
    pRoot.Expand()
    strPropertiesTitle.Format( _T("[%s] Spline Path properties"), m_strName.c_str())
    pRoot.SetLabelText(strPropertiesTitle)

    # ============================================
    # Name
    # ============================================
    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Name"))
    pEdit.SetInfoText(_T("Spline Name"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatText)
    pEdit.SetItemValue(m_strName.c_str())
    pEdit.SetCtrlID(_PROPERTY_CONTROL_NAME)

    # ============================================
    # Spline Type
    # ============================================
    pCombo: "CPropTreeItemCombo" = None
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Form"))
    pCombo.SetInfoText(_T("Form Type"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)

    index = pCombo.AddString(_T("Line")); pCombo.SetItemData(index, 0)
    index = pCombo.AddString(_T("Circle")); pCombo.SetItemData(index, 1)
    index = pCombo.AddString(_T("Herix")); pCombo.SetItemData(index, 2)
    index = pCombo.AddString(_T("Sine curve"));pCombo.SetItemData(index, 3)

    pCombo.SetItemValue(m_Info.nSplineType)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_SPLINE_TYPE)

    # ============================================
    # Curve Type
    # ============================================
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Interpolation"))
    pCombo.SetInfoText(_T("Interpolation Type"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)

    index = pCombo.AddString(_T("B")); pCombo.SetItemData(index, 0)
    index = pCombo.AddString(_T("CATMULL")); pCombo.SetItemData(index, 1)
    index = pCombo.AddString(_T("HERMITE")); pCombo.SetItemData(index, 2)
    index = pCombo.AddString(_T("BEZIER")); pCombo.SetItemData(index, 3)
    index = pCombo.AddString(_T("LINE")); pCombo.SetItemData(index, 4)

    pCombo.SetItemValue(m_Info.nCurveType)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_CURVE_TYPE)

    # ============================================
    # Axis Type
    # ============================================
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("Axis"))
    pCombo.SetInfoText(_T("Axis Type"))
    pCombo.CreateComboBox(WS_CHILD|WS_VSCROLL|CBS_DROPDOWNLIST)

    index = pCombo.AddString(_T("X")); pCombo.SetItemData(index, 0)
    index = pCombo.AddString(_T("Y")); pCombo.SetItemData(index, 1)
    index = pCombo.AddString(_T("Z")); pCombo.SetItemData(index, 2)

    pCombo.SetItemValue(m_Info.nAxisType)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_AXIS_TYPE)

    # ============================================
    # Time
    # ============================================
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Time"))
    pEdit.SetInfoText(_T("Control Time"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetItemValue((LPARAM)&m_Info.fTime)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_TIME)

    # ============================================
    # Control Count
    # ============================================
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Control Count"))
    pEdit.SetInfoText(_T("Control Count"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatNumber)
    pEdit.SetItemValue(m_Info.nControlCount)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_CONTROL_COUNT)

    # ============================================
    # Curve Sub Division Count
    # ============================================
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Curve Count"))
    pEdit.SetInfoText(_T("Curve Sub Division Count"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatNumber)
    pEdit.SetItemValue(m_Info.nCurveSubDivision)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_CURVE_SUBDIVISION_COUNT)

    match m_Info.nSplineType:
        case 0:
            SetProperties_Line(pRoot)
            break
        case 1:
            SetProperties_Circle(pRoot)
            break
        case 2:
            SetProperties_Herix(pRoot)
            break
        case 3:
            SetProperties_SineCurve(pRoot)
            break

#------------------------------------------------------------------
#	FuncName	: SetProperties_Line
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetProperties_Line(self, pRoot) -> None:
    Properties_Forward(pRoot)

#------------------------------------------------------------------
#	FuncName	: SetProperties_Circle
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetProperties_Circle(self, pRoot) -> None:
    Properties_PointSpeed(pRoot)

    Properties_RotateCount(pRoot)
    Properties_UseRotateDirection(pRoot)
    Properties_Radius(pRoot)

#------------------------------------------------------------------
#	FuncName	: SetProperties_Herix
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetProperties_Herix(self, pRoot) -> None:
    Properties_PointSpeed(pRoot)
    Properties_RotateCount(pRoot)
    Properties_UseRotateDirection(pRoot)
    Properties_Radius(pRoot)

#------------------------------------------------------------------
#	FuncName	: SetProperties_SineCurve
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def SetProperties_SineCurve(self, pRoot) -> None:
    Properties_PointSpeed(pRoot)
    Properties_RotateCount(pRoot)
    Properties_UseRotateDirection(pRoot)
    Properties_Radius(pRoot)

#------------------------------------------------------------------
#	FuncName	: Properties_PointSpeed
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Properties_PointSpeed(self, pRoot) -> None:
    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetLabelText(_T("Point Speed"))
    pEdit.SetInfoText(_T("Point Speed"))
    pEdit.SetItemValue((LPARAM)&m_Info.fPointSpeed)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_POINT_SPEED)

#------------------------------------------------------------------
#	FuncName	: Properties_RotateCount
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Properties_Forward(self, pRoot) -> None:
    # ============================================
    # Forward List
    # ============================================
    strPropertiesTitle: "CString" = None
    pFarwordRoot = m_PropertyTree.InsertItem(CPropTreeItem(), pRoot)
    pFarwordRoot.Expand()
    strPropertiesTitle.Format(_T("Forward"))
    pFarwordRoot.SetLabelText(_T(strPropertiesTitle))

    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pFarwordRoot)
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetLabelText(_T("X"))
    pEdit.SetInfoText(_T("X"))
    pEdit.SetItemValue((LPARAM)&m_Info.vForwardFactor.x)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_FROWARD_X)

    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pFarwordRoot)
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetLabelText(_T("Y"))
    pEdit.SetInfoText(_T("Y"))
    pEdit.SetItemValue((LPARAM)&m_Info.vForwardFactor.y)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_FROWARD_Y)

    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pFarwordRoot)
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetLabelText(_T("Z"))
    pEdit.SetInfoText(_T("Z"))
    pEdit.SetItemValue((LPARAM)&m_Info.vForwardFactor.z)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_FROWARD_Z)

#------------------------------------------------------------------
#	FuncName	: Properties_RotateCount
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Properties_RotateCount(self, pRoot) -> None:
    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Rotate Count"))
    pEdit.SetInfoText(_T("Rotate Count"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatNumber)
    pEdit.SetItemValue(m_Info.nRotateCount)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_ROTATE_COUNT)


#------------------------------------------------------------------
#	FuncName	: Properties_RotateCount
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Properties_UseRotateDirection(self, pRoot) -> None:
    pCombo: "CPropTreeItemCombo" = None
    pCombo = m_PropertyTree.InsertItem(CPropTreeItemCombo(), pRoot)
    pCombo.SetLabelText(_T("use Direction"))
    pCombo.SetInfoText(_T("use Rotate Direction"))
    pCombo.CreateComboBoxBool()
    pCombo.SetItemValue(m_Info.bRotateDirection)
    pCombo.SetCtrlID(_PROPERTY_CONTROL_ROTATE_DIRECTION)

#------------------------------------------------------------------
#	FuncName	: Properties_RotateCount
#	Desc		:
#	Parameter	:
#	Return		:
#------------------------------------------------------------------
def Properties_Radius(self, pRoot) -> None:
    pEdit: "CPropTreeItemEdit" = None
    pEdit = m_PropertyTree.InsertItem(CPropTreeItemEdit(), pRoot)
    pEdit.SetLabelText(_T("Radius"))
    pEdit.SetInfoText(_T("Circle Radius"))
    pEdit.SetValueFormat(CPropTreeItemEdit.ValueFormatFloatPointer)
    pEdit.SetItemValue((LPARAM)&m_Info.fRadius)
    pEdit.SetCtrlID(_PROPERTY_CONTROL_RADIUS)


def ApplyProperties(self, pItem) -> None:
    match pItem.GetCtrlID():
        case _PROPERTY_CONTROL_NAME:
            strName = pItem.GetItemValue()
            if strName.empty():
                AfxMessageBox(CStringManager.GetInstance().GetString(STRING_NAME_ERROR), MB_OK)
                SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                return

            pSplinePath = CVenusPropertyContainer.GetInstance().GetProperty(PLENTITY_SPLINE, strName.c_str())
            if m_pSplinePath:
                if pSplinePath != m_pSplinePath and pSplinePath:
                    AfxMessageBox(CStringManager.GetInstance().GetString(STRING_NAME_ERROR), MB_OK)
                    SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                    return
            else:
                if pSplinePath:
                    AfxMessageBox(CStringManager.GetInstance().GetString(STRING_NAME_ERROR), MB_OK)
                    SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                    return
            m_strName = strName
        break
        case _PROPERTY_CONTROL_AXIS_TYPE:
            m_Info.nAxisType = pItem.GetItemValue()
        break
        case _PROPERTY_CONTROL_SPLINE_TYPE:
            m_Info.nSplineType= pItem.GetItemValue()
            match m_Info.nSplineType:
                case 0:
                    case 3:
                        m_Info.vForwardFactor.x = 0.
                m_Info.vForwardFactor.y = 0.
                m_Info.vForwardFactor.z = 1.
                break
                case 1:
                    case 2:
                        m_Info.vForwardFactor.x = 0.
                m_Info.vForwardFactor.y = 0.2
                m_Info.vForwardFactor.z = 0.
                break
            SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
        break
        case _PROPERTY_CONTROL_CURVE_TYPE:
            m_Info.nCurveType = pItem.GetItemValue()
        break

        case _PROPERTY_CONTROL_TIME:
            m_Info.fTime = *pItem.GetItemValue()
        break
        case _PROPERTY_CONTROL_CONTROL_COUNT:
            nControlCount = pItem.GetItemValue()
            if nControlCount < 5:
                AfxMessageBox("minimum 5", MB_OK)
                SetTimer(TIME_TYPE_RESET_PROPERTIES, 100, None)
                return
            m_Info.nControlCount = nControlCount
        break
        case _PROPERTY_CONTROL_CURVE_SUBDIVISION_COUNT:
            m_Info.nCurveSubDivision = pItem.GetItemValue()
        break

        case _PROPERTY_CONTROL_FROWARD_X:
            m_Info.vForwardFactor.x = *pItem.GetItemValue()
        break
        case _PROPERTY_CONTROL_FROWARD_Y:
            m_Info.vForwardFactor.y = *pItem.GetItemValue()
        break
        case _PROPERTY_CONTROL_FROWARD_Z:
            m_Info.vForwardFactor.z = *pItem.GetItemValue()
        break
        case _PROPERTY_CONTROL_POINT_SPEED:
            m_Info.fPointSpeed = *pItem.GetItemValue()
        break

        case _PROPERTY_CONTROL_ROTATE_COUNT:
            m_Info.nRotateCount = pItem.GetItemValue()
        break
        case _PROPERTY_CONTROL_RADIUS:
            m_Info.fRadius = *pItem.GetItemValue()
        break

        case _PROPERTY_CONTROL_ROTATE_DIRECTION:
            m_Info.bRotateDirection = pItem.GetItemValue()
        break
