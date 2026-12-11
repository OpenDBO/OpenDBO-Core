# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/PropTreeItemCombo.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/PropTreeItemCombo.cpp` (211 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeItemCombo.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from PropTreeItemCombo import *  # noqa: F403 (it is fine)

from PropTree import *  # noqa: F403 (it is fine)
from ....Resource import *  # noqa: F403 (it is fine)


# CPropTreeItemCombo
DROPDOWN_HEIGHT = 100

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_lComboData(0),
m_nDropHeight(DROPDOWN_HEIGHT)
    m_ControlType = _XPTI_ControlType_Combo

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_CONTROL_REFLECT(arg0, arg1):
        def ON_CONTROL_REFLECT(arg0, arg1):
            def END_MESSAGE_MAP():



                # CPropTreeItemCombo 메시지 처리기입니다.


                def OnCbnSelchange(self) -> None:
                    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
                    CommitChanges()

def OnCbnKillfocus(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CommitChanges()

def DrawAttribute(self, pDC, rc) -> None:
    ASSERT(m_pProp!=None)

    # verify the window has been created
    if not IsWindow(m_hWnd):
        TRACE0("CPropTreeItemCombo::DrawAttribute() - The window has not been created\n")
        return

    pDC.SelectObject(IsReadOnly() ? m_pProp.GetNormalFont() : m_pProp.GetBoldFont())
    pDC.SetTextColor(RGB(0,0,0))
    pDC.SetBkMode(TRANSPARENT)

    r = rc
    s: "CString" = None
    idx: "LONG" = None

    if (idx = GetCurSel())!=CB_ERR:
        GetLBText(idx, s)
    else:
        s = _T("")

    pDC.DrawText(s, r, DT_SINGLELINE|DT_VCENTER)


def GetItemValue(self) -> "LPARAM":
    return m_lComboData


def SetItemValue(self, lParam) -> None:
    m_lComboData = lParam
    OnRefresh()


def OnMove(self) -> None:
    if IsWindow(m_hWnd) and IsWindowVisible():
        SetWindowPos(None, m_rc.left, m_rc.top, m_rc.Width() + 1, m_rc.Height(), SWP_NOZORDER|SWP_SHOWWINDOW)


def OnRefresh(self) -> None:
    idx = FindCBData(m_lComboData)

    if idx!=CB_ERR:
        SetCurSel(idx)


def OnCommit(self) -> None:
    idx: "LONG" = None

    # store combo box item data
    if (idx = GetCurSel())==CB_ERR:
        m_lComboData = 0
    else:
        m_lComboData = GetItemData(idx)

    ShowWindow(SW_HIDE)


def OnActivate(self) -> None:
    # activate the combo box
    SetWindowPos(None, m_rc.left, m_rc.top, m_rc.Width() + 1, m_rc.Height() + m_nDropHeight, SWP_NOZORDER|SWP_SHOWWINDOW)
    SetFocus()

    if GetCount():
        ShowDropDown(True)


def CreateComboBox(self, dwStyle) -> "BOOL":
    ASSERT(m_pProp!=None)

    if IsWindow(m_hWnd):
        DestroyWindow()

    # force as not visible child window
    dwStyle = (WS_CHILD|WS_VSCROLL|dwStyle) & ~WS_VISIBLE

    if not Create(dwStyle, CRect(0,0,0,0), m_pProp.GetCtrlParent(), GetCtrlID()):
        TRACE0("CPropTreeItemCombo::CreateComboBox() - failed to create combo box\n")
        return False

    SendMessage(WM_SETFONT, m_pProp.GetNormalFont().m_hObject)

    return True


def CreateComboBoxBool(self) -> "BOOL":
    ASSERT(m_pProp!=None)

    if IsWindow(m_hWnd):
        DestroyWindow()

    # force as a non-visible child window
    dwStyle = WS_CHILD|WS_VSCROLL|CBS_SORT|CBS_DROPDOWNLIST

    if not Create(dwStyle, CRect(0,0,0,0), m_pProp.GetCtrlParent(), GetCtrlID()):
        TRACE0("CPropTreeItemCombo::CreateComboBoxBool() - failed to create combo box\n")
        return False

    SendMessage(WM_SETFONT, m_pProp.GetNormalFont().m_hObject)

    # file the combo box
    idx: "LONG" = None
    s: "CString" = None

    s.LoadString(IDS_TRUE)
    idx = AddString(s)
    SetItemData(idx, True)

    s.LoadString(IDS_FALSE)
    idx = AddString(s)
    SetItemData(idx, False)

    return True


def FindCBData(self, lParam) -> "LONG":
    idx: "LONG" = None

    for idx in range(0, GetCount()):
        if idx==lParam:
            #		if (GetItemData(idx)==(DWORD)lParam)
            return idx

    return CB_ERR

def SetDropDownHeight(self, nDropHeight) -> None:
    m_nDropHeight = nDropHeight


def GetDropDownHeight(self) -> "LONG":
    return m_nDropHeight
