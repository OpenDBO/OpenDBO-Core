# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/ComboInListView.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/ComboInListView.cpp` (129 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ComboInListView.cpp : implementation file
#

# The code contained in this file is based on the original
# CInPlaceList from http://www.codeguru.com/listview


from stdafx import *  # noqa: F403 (it is fine)
from ComboInListView import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CComboInListView
def __init__(self, iItem, iSubItem, plstItems):
    m_iItem = iItem
    m_iSubItem = iSubItem
    m_lstItems.AddTail(plstItems)
    m_bVK_ESCAPE = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CComboInListView)
    def ON_WM_CREATE():
        def ON_WM_KILLFOCUS():
            def ON_WM_CHAR():
                def ON_WM_NCDESTROY():
                    def ON_CONTROL_REFLECT(arg0, arg1):
                        def ON_WM_SIZE():
                            #}}AFX_MSG_MAP
                            def END_MESSAGE_MAP():

                                #///////////////////////////////////////////////////////////////////////////
                                #


                                def OnCreate(self, lpCreateStruct) -> "int":
                                    if CComboBox.OnCreate(lpCreateStruct) == -1:
                                        return -1
                                    font = GetParent().GetFont()
                                    SetFont(font)
                                    #add the items from CStringlist
                                    pos = m_lstItems.GetHeadPosition()
                                    while pos != None:
                                        AddString((m_lstItems.GetNext(pos)))
                                    SetFocus()
                                    return 0

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN or pMsg.wParam == VK_ESCAPE:
            .TranslateMessage(pMsg)
            .DispatchMessage(pMsg)
            return 1
    return CComboBox.PreTranslateMessage(pMsg)


def OnKillFocus(self, pNewWnd) -> None:
    nIndex = GetCurSel()

    CComboBox.OnKillFocus(pNewWnd)

    str: "CString" = None
    GetWindowText(str)
    # Send Notification to parent of ListView ctrl
    lvDispinfo: "LV_DISPINFO" = None
    lvDispinfo.hdr.hwndFrom = GetParent().m_hWnd
    lvDispinfo.hdr.idFrom = GetDlgCtrlID()  #that's us
    lvDispinfo.hdr.code = LVN_ENDLABELEDIT
    lvDispinfo.item.mask = LVIF_TEXT | LVIF_PARAM
    lvDispinfo.item.iItem = m_iItem
    lvDispinfo.item.iSubItem = m_iSubItem
    lvDispinfo.item.pszText = m_bVK_ESCAPE ? None : LPTSTR(str)
    lvDispinfo.item.cchTextMax = str.GetLength()
    lvDispinfo.item.lParam = GetItemData(GetCurSel())
    if nIndex!=CB_ERR:
        GetParent().GetParent().SendMessage(WM_NOTIFY, GetParent().GetDlgCtrlID(), (LPARAM)&lvDispinfo)
    PostMessage(WM_CLOSE)


#need to catch the VK_ESCAPE for the notification msg
def OnChar(self, nChar, nRepCnt, nFlags) -> None:
    if nChar == VK_ESCAPE or nChar == VK_RETURN:
        if nChar == VK_ESCAPE:
            m_bVK_ESCAPE = 1
        GetParent().SetFocus()
        return
    CComboBox.OnChar(nChar, nRepCnt, nFlags)

#doing this hence we are "modaless" and need to clean up me self
def OnNcDestroy(self) -> None:
    CComboBox.OnNcDestroy()
    del self

def OnCloseup(self) -> None:
    GetParent().SetFocus()

def OnSize(self, nType, cx, cy) -> None:
    CComboBox.OnSize(nType, cx, cy)
