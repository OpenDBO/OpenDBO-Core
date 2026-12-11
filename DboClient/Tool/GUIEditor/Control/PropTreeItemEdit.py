# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/PropTreeItemEdit.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/PropTreeItemEdit.cpp` (212 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeItemEdit.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
##include "Venus.h"
from PropTreeItemEdit import *  # noqa: F403 (it is fine)

from proptree import *  # noqa: F403 (it is fine)


# CPropTreeItemEdit

_N3_MAXFLOAT = 1.0e16 // Actually self must be < sqrtsince we store self value squared.

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self, f):
        pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_GETDLGCODE():
        def ON_WM_KEYDOWN():
            def ON_CONTROL_REFLECT(arg0, arg1):
                def END_MESSAGE_MAP():



                    # CPropTreeItemEdit 메시지 처리기입니다.


                    def OnGetDlgCode(self) -> "UINT":
                        # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
                        return CEdit.OnGetDlgCode()|DLGC_WANTALLKEYS

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if nChar==VK_RETURN:
        CommitChanges()

    CEdit.OnKeyDown(nChar, nRepCnt, nFlags)

def OnEnKillfocus(self) -> None:
    # TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
    CommitChanges()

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
        if m_nFormat == ValueFormatFloatPointer:
            if m_fValue == _N3_MAXFLOAT:
                valuestring = _T("Max")
                pDC.DrawText(valuestring, r, DT_SINGLELINE|DT_VCENTER)
            else:
                pDC.DrawText(m_sEdit, r, DT_SINGLELINE|DT_VCENTER)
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
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
            sscanf_s(m_sEdit, _T("%f"), m_fValue)
        # #else
        _stscanf(m_sEdit, _T("%f"), m_fValue)
        # #endif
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
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            sprintf_s(tmp, MAX_PATH, _T("%f"), m_fValue)
            # #else
            _stprintf(tmp, _T("%f"), m_fValue)
            # #endif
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
