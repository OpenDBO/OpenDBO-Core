# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/PropTreeItemCombo.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/PropTreeItemCombo.cpp` (231 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeItemCombo.cpp : implementation file
#
#  Copyright (C) 1998-2001 Scott Ramsay
#	sramsay@gonavi.com
#	http://www.gonavi.com
#
#  This material is provided "as is", with absolutely no warranty expressed
#  or implied. Any use is at your own risk.
#
#  Permission to use or copy this software for any purpose is hereby granted
#  without fee, provided the above notices are retained on all copies.
#  Permission to modify the code and to distribute modified code is granted,
#  provided the above notices are retained, and a notice that the code was
#  modified is included with the above copyright notice.
#
#	If you use this code, drop me an email.  I'd like to know if you find the code
#	useful.

from stdafx import *  # noqa: F403 (it is fine)
from PropTree import *  # noqa: F403 (it is fine)
from Resource import *  # noqa: F403 (it is fine)

from PropTreeItemCombo import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

DROPDOWN_HEIGHT = 100

#///////////////////////////////////////////////////////////////////////////
# CPropTreeItemCombo

def __init__(self):
    m_lComboData(0),
m_nDropHeight(DROPDOWN_HEIGHT)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CPropTreeItemCombo)
    def ON_CONTROL_REFLECT(arg0, arg1):
        def ON_CONTROL_REFLECT(arg0, arg1):
            #}}AFX_MSG_MAP
            def END_MESSAGE_MAP():

                #///////////////////////////////////////////////////////////////////////////
                # CPropTreeItemCombo message handlers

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
        if GetItemData(idx)==lParam:
            return idx

    return CB_ERR


def OnSelchange(self) -> None:
    CommitChanges()


def OnKillfocus(self) -> None:
    CommitChanges()


def SetDropDownHeight(self, nDropHeight) -> None:
    m_nDropHeight = nDropHeight


def GetDropDownHeight(self) -> "LONG":
    return m_nDropHeight
