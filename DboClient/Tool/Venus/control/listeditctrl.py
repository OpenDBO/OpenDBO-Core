# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/listeditctrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/listeditctrl.cpp` (133 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ListEditCtrl.cpp : implementation file
#

# The code contained in this file is based on the original
# CInPlaceEdit from http://www.codeguru.com/listview/edit_subitems.shtml

from stdafx import *  # noqa: F403 (it is fine)
from ListEditCtrl import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CListEditCtrl
def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CListEditCtrl)
    def ON_WM_KILLFOCUS():
        def ON_WM_NCDESTROY():
            def ON_WM_CHAR():
                def ON_WM_CREATE():
                    #}}AFX_MSG_MAP
                    def END_MESSAGE_MAP():

                        #///////////////////////////////////////////////////////////////////////////
                        # CListEditCtrl message handlers

                        def __init__(self, iItem, iSubItem, sInitText):
                            m_iItem = iItem
                            m_iSubItem = iSubItem
                            m_bVK_ESCAPE = 0

def OnCreate(self, lpCreateStruct) -> "int":
    if CEdit.OnCreate(lpCreateStruct) == -1:
        return -1

    font = GetParent().GetFont()
    SetFont(font)
    SetWindowText(m_strInitText)
    SetFocus()
    SetSel(0, 0)
    return 0

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN or pMsg.wParam == VK_DELETE or pMsg.wParam == VK_ESCAPE or GetKeyState( VK_CONTROL):
            .TranslateMessage(pMsg)
            .DispatchMessage(pMsg)
            return 1
    return CEdit.PreTranslateMessage(pMsg)


def OnKillFocus(self, pNewWnd) -> None:
    CEdit.OnKillFocus(pNewWnd)

    CString str; GetWindowText(str)

    # Send Notification to parent of ListView ctrl
    lvDispInfo: "LV_DISPINFO" = None
    lvDispInfo.hdr.hwndFrom = GetParent().m_hWnd
    lvDispInfo.hdr.idFrom = GetDlgCtrlID()
    lvDispInfo.hdr.code = LVN_ENDLABELEDIT
    lvDispInfo.item.mask = LVIF_TEXT
    lvDispInfo.item.iItem = m_iItem
    lvDispInfo.item.iSubItem = m_iSubItem
    lvDispInfo.item.pszText = m_bVK_ESCAPE ? None : LPTSTR(str)
    lvDispInfo.item.cchTextMax = str.GetLength()
    GetParent().GetParent().SendMessage( WM_NOTIFY, GetParent().GetDlgCtrlID(),(LPARAM)&lvDispInfo)
    DestroyWindow()


def OnNcDestroy(self) -> None:
    CEdit.OnNcDestroy()
    del self


def OnChar(self, nChar, nRepCnt, nFlags) -> None:
    if nChar == VK_ESCAPE or nChar == VK_RETURN:
        if nChar == VK_ESCAPE:
            m_bVK_ESCAPE = 1
        GetParent().SetFocus()
        return

    CEdit.OnChar(nChar, nRepCnt, nFlags)
    # Resize edit control if needed
    # Get text extent
    str: "CString" = None
    GetWindowText( str )
    CWindowDC dc(self)
    pFont = GetParent().GetFont()
    pFontDC = dc.SelectObject(pFont)
    size = dc.GetTextExtent(str)
    dc.SelectObject(pFontDC)
    size.cx += 5  # add some extra buffer
    # Get client rect
    CRect rect, rcParent
    GetClientRect(rect)
    GetParent().GetClientRect(rcParent)
    # Transform rect to parent coordinates
    ClientToScreen(rect)
    GetParent().ScreenToClient(rect)
    # Check whether control needs to be resized
    # and whether there is space to grow
    if size.cx > rect.Width():
        if size.cx + rect.left < rcParent.right:
            rect.right = rect.left + size.cx
        else:
            rect.right = rcParent.right
        MoveWindow(rect)
