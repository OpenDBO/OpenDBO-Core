# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/PropTreeItemEdit.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/PropTreeItemEdit.cpp` (209 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeItemEdit.cpp : implementation file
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
from proptree import *  # noqa: F403 (it is fine)
from PropTreeItemEdit import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CPropTreeItemEdit

def __init__(self):
    m_sEdit(_T("")),
m_nFormat(ValueFormatText),
m_bPassword(False),
m_fValue(0.0)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CPropTreeItemEdit)
    def ON_WM_GETDLGCODE():
        def ON_WM_KEYDOWN():
            def ON_CONTROL_REFLECT(arg0, arg1):
                #}}AFX_MSG_MAP
                def END_MESSAGE_MAP():

                    #///////////////////////////////////////////////////////////////////////////
                    # CPropTreeItemEdit message handlers

                    def DrawAttribute(self, pDC, rc) -> None:
                        ASSERT(m_pProp!=None)

                        pDC.SelectObject(IsReadOnly() ? m_pProp.GetNormalFont() : m_pProp.GetBoldFont())
                        pDC.SetTextColor(RGB(0,0,0))
                        pDC.SetBkMode(TRANSPARENT)

                        r = rc

                        ch: "TCHAR" = None

                        # can't use GetPasswordChar(), because window may not be created yet
                        ch = (m_bPassword) ? '*' : '\0'

                        if ch:
                            s: "CString" = None

                            s = m_sEdit
                            for i in range(0, s.GetLength()):
                                s.SetAt(i, ch)

                            pDC.DrawText(s, r, DT_SINGLELINE|DT_VCENTER)
                        else:
                            pDC.DrawText(m_sEdit, r, DT_SINGLELINE|DT_VCENTER)



def SetAsPassword(self, bPassword) -> None:
    m_bPassword = bPassword


def SetValueFormat(self, nFormat) -> None:
    m_nFormat = nFormat


def GetItemValue(self) -> "LPARAM":
    match m_nFormat:
        case ValueFormatNumber:
            return _ttoi(m_sEdit)

        case ValueFormatFloatPointer:
            _stscanf(m_sEdit, _T("%f"), m_fValue)
        return (LPARAM)&m_fValue

    return m_sEdit


def SetItemValue(self, lParam) -> None:
    match m_nFormat:
        case ValueFormatNumber:
            m_sEdit.Format(_T("%d"), lParam)
        return

        case ValueFormatFloatPointer:
            tmp = [None] * MAX_PATH  # was TCHAR[MAX_PATH]
            m_fValue = *lParam
            _stprintf(tmp, _T("%f"), m_fValue)
            m_sEdit = tmp
        return

    if lParam==0:
        TRACE0("CPropTreeItemEdit::SetItemValue - Invalid lParam value\n")
        return

    m_sEdit = lParam


def OnMove(self) -> None:
    if IsWindow(m_hWnd):
        SetWindowPos(None, m_rc.left, m_rc.top, m_rc.Width(), m_rc.Height(), SWP_NOZORDER|SWP_NOACTIVATE)


def OnRefresh(self) -> None:
    if IsWindow(m_hWnd):
        SetWindowText(m_sEdit)


def OnCommit(self) -> None:
    # hide edit control
    ShowWindow(SW_HIDE)

    # store edit text for GetItemValue
    GetWindowText(m_sEdit)


def OnActivate(self) -> None:
    # Check if the edit control needs creation
    if not IsWindow(m_hWnd):
        dwStyle: "DWORD" = None

        dwStyle = WS_CHILD|ES_AUTOHSCROLL
        Create(dwStyle, m_rc, m_pProp.GetCtrlParent(), GetCtrlID())
        SendMessage(WM_SETFONT, m_pProp.GetNormalFont().m_hObject)

    SetPasswordChar((m_bPassword ? '*' : 0))
    SetWindowText(m_sEdit)
    SetSel(0, -1)

    SetWindowPos(None, m_rc.left, m_rc.top, m_rc.Width(), m_rc.Height(), SWP_NOZORDER|SWP_SHOWWINDOW)
    SetFocus()


def OnGetDlgCode(self) -> "UINT":
    return CEdit.OnGetDlgCode()|DLGC_WANTALLKEYS


def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    if nChar==VK_RETURN:
        CommitChanges()

    CEdit.OnKeyDown(nChar, nRepCnt, nFlags)


def OnKillfocus(self) -> None:
    CommitChanges()
