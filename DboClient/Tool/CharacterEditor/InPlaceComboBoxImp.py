# -*- coding: utf-8 -*-
"""
DboClient/Tool/CharacterEditor/InPlaceComboBoxImp.py

Python module, lovingly hand-ported from `DboClient/Tool/CharacterEditor/InPlaceComboBoxImp.cpp` (501 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# InPlaceComboBoxImp.cpp : implementation file
#
#///////////////////////////////////////////////////////////////////////////
#
# Copyright � 1999, Stefan Belopotocan, http://welcome.to/StefanBelopotocan
#
#///////////////////////////////////////////////////////////////////////////

from stdafx import *  # noqa: F403 (it is fine)
from InPlaceComboBoxImp import *  # noqa: F403 (it is fine)

from UserMessageID import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

DEFAULT_IPLISTBOX_HEIGHT = 16 * 8

#///////////////////////////////////////////////////////////////////////////
# CInPlaceCBEditImp

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        pOwner = GetOwner()
        nChar = pMsg.wParam

        match nChar:
            case VK_ESCAPE:
                case VK_RETURN:
                    case VK_TAB:
                        .PeekMessage(pMsg, None, None, None, PM_REMOVE)
            pOwner.GetParent().SetFocus()
            return True
            case VK_UP:
                case VK_DOWN:
                    pOwner.SendMessage(WM_USER_ON_NEW_SELECTION, nChar)
            return True
            case _:
                pass  # TODO(snake): port the rest of this

    return CEdit.PreTranslateMessage(pMsg)

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CInPlaceCBEditImp)
    def ON_WM_ERASEBKGND():
        #}}AFX_MSG_MAP
        def END_MESSAGE_MAP():

            #///////////////////////////////////////////////////////////////////////////
            # CInPlaceCBEditImp message handlers

            def OnEraseBkgnd(self, pDC) -> "BOOL":
                return True

#///////////////////////////////////////////////////////////////////////////
# CInPlaceCBListBoxImp

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CInPlaceCBListBoxImp)
    def ON_WM_LBUTTONUP():
        #}}AFX_MSG_MAP
        def END_MESSAGE_MAP():

            #///////////////////////////////////////////////////////////////////////////
            # CInPlaceCBListBoxImp message handlers

            def ProcessSelected(self, bProcess) -> None:
                ReleaseCapture()

                pOwner = GetOwner()

                if bProcess:
                    nSelectedItem = GetCurSel()
                    pOwner.SendMessage(WM_USER_ON_SELECTION_OK, nSelectedItem, GetItemData(nSelectedItem))
                else:
                    pOwner.SendMessage(WM_USER_ON_SELECTION_CANCEL)

def OnLButtonUp(self, nFlags, point) -> None:
    CListBox.OnLButtonUp(nFlags, point)

    rect: "CRect" = None
    GetClientRect(rect)

    if rect.PtInRect(point):
        ProcessSelected()
    #else
    #	ReleaseCapture();

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        match pMsg.wParam:
            case VK_RETURN:
                ProcessSelected()
            return True
            case VK_ESCAPE:
                case VK_TAB:
                    ProcessSelected(False)
            return True
            case _:
                pass  # TODO(snake): port the rest of this

    return CListBox.PreTranslateMessage(pMsg)

# #if 0
#///////////////////////////////////////////////////////////////////////////
# CInPlaceCBListCtrlImp

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def GetCount(self) -> "int":
    return GetItemCount()

def GetText(self, nIndex, strText) -> None:
    strText = GetItemText(nIndex, 0)

def SetCurSel(self, nSelect) -> "int":
    return SetItemState(nSelect, LVIS_SELECTED | LVIS_FOCUSED, LVIS_SELECTED | LVIS_FOCUSED) ? 0 : LB_ERR

def AddString(self, pStrText) -> "int":
    return InsertItem(GetItemCount(), pStrText)

def ResetContent(self) -> None:
    DeleteAllItems()

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CInPlaceCBListCtrlImp)
    def ON_WM_KILLFOCUS():
        def ON_WM_LBUTTONUP():
            #}}AFX_MSG_MAP
            def END_MESSAGE_MAP():

                #///////////////////////////////////////////////////////////////////////////
                # CInPlaceCBListCtrlImp message handlers

                def OnKillFocus(self, pNewWnd) -> None:
                    CListCtrl.OnKillFocus(pNewWnd)

                    GetOwner().SendMessage(WM_USER_ON_SELECTION_CANCEL)

def ProcessSelected(self) -> None:
    nSelectedItem = GetNextItem(-1, LVNI_ALL | LVNI_SELECTED)

    GetOwner().SendMessage(WM_USER_ON_SELECTION_OK, nSelectedItem, GetItemData(nSelectedItem))

def OnLButtonUp(self, nFlags, point) -> None:
    CListCtrl.OnLButtonUp(nFlags, point)

    ProcessSelected()

def PreTranslateMessage(self, pMsg) -> "BOOL":
    if pMsg.message == WM_KEYDOWN:
        if pMsg.wParam == VK_RETURN:
            ProcessSelected()
            return True

    return CListCtrl.PreTranslateMessage(pMsg)
# #endif


#///////////////////////////////////////////////////////////////////////////
# CInPlaceComboBoxImp

int CInPlaceComboBoxImp.m_nButtonDx = .GetSystemMetrics(SM_CXHSCROLL)

def IMPLEMENT_DYNAMIC(arg0, arg1):

    def __init__(self):
        m_nCurrentSelection = -1

def CreateInPlaceComboBox(self, pWndParent, rect) -> "CInPlaceComboBoxImp":
    pInPlaceComboBox = CInPlaceComboBoxImp

    pInPlaceComboBox.Create(None, "", WS_VISIBLE|WS_CHILD, rect, pWndParent, 1)

    return pInPlaceComboBox

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CInPlaceComboBoxImp)
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_ERASEBKGND():
                def ON_WM_PAINT():
                    def ON_WM_SETFOCUS():
                        def ON_WM_LBUTTONDOWN():
                            def ON_MESSAGE(arg0, arg1):
                                def ON_MESSAGE(arg0, arg1):
                                    def ON_MESSAGE(arg0, arg1):
                                        #}}AFX_MSG_MAP
                                        def END_MESSAGE_MAP():

                                            #///////////////////////////////////////////////////////////////////////////
                                            # CInPlaceComboBoxImp message handlers

                                            def OnCreate(self, lpCreateStruct) -> "int":
                                                if CWnd.OnCreate(lpCreateStruct) == -1:
                                                    return -1

                                                rect: "CRect" = None
                                                GetClientRect(rect)
                                                rect.DeflateRect(0, 1)
                                                rect.right -= m_nButtonDx

                                                pParent = GetParent()
                                                ASSERT(pParent != None)

                                                pFont = pParent.GetFont()

                                                # Vstupn� riadok
                                                m_wndEdit.Create(WS_CHILD|WS_VISIBLE|ES_AUTOHSCROLL, rect, self, 2)
                                                m_wndEdit.SetOwner(self)
                                                m_wndEdit.SetFont(pFont)

                                                # Zoznam polo엍ek
                                                rect.right += m_nButtonDx - 1
                                                rect.top = rect.bottom + 2
                                                rect.bottom += 100

                                                ClientToScreen(rect)
                                                pParent = pParent.GetParent()
                                                pParent.ScreenToClient(rect)

                                                m_wndList.Create(WS_BORDER|WS_CHILD|WS_VSCROLL, rect, pParent, 3)
                                                m_wndList.SetOwner(self)
                                                m_wndList.SetFont(pFont)

                                                return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    m_wndEdit.SetWindowPos(None, 0, 0, cx - m_nButtonDx, cy, SWP_NOZORDER|SWP_NOMOVE)

def MoveControl(self, rect) -> None:
    prevRect: "CRect" = None
    GetClientRect(prevRect)

    pParent = GetParent()

    # Prekresli predo�l� poz�ciu
    ClientToScreen(prevRect)
    pParent.ScreenToClient(prevRect)
    pParent.InvalidateRect(prevRect)

    # Nov� poz�cia
    MoveWindow(rect, False)

    pParent.ClientToScreen(rect)
    pParent = pParent.GetParent()
    pParent.ScreenToClient(rect)

    m_wndList.SetWindowPos(None, rect.left, rect.bottom + 1, 0, 0, SWP_NOZORDER|SWP_NOSIZE)

def ResetListBoxHeight(self) -> None:
    rect: "CRect" = None

    GetClientRect(rect)
    rect.right -= 1

    nItems = m_wndList.GetCount()
    nListBoxHeight = nItems > 0 ? nItems * m_nButtonDx : DEFAULT_IPLISTBOX_HEIGHT

    if nListBoxHeight > DEFAULT_IPLISTBOX_HEIGHT:
        nListBoxHeight = DEFAULT_IPLISTBOX_HEIGHT

    m_wndList.SetWindowPos(None, 0, 0, rect.Width(), nListBoxHeight, SWP_NOZORDER|SWP_NOMOVE)

def OnPaint(self) -> None:
    CPaintDC dc(self)

    # Nakresli tla妖tko
    rect: "CRect" = None

    GetClientRect(rect)
    rect.left = rect.right - m_nButtonDx

    # #if 1
    dc.DrawFrameControl(rect, DFC_SCROLL, m_wndList.IsWindowVisible() ? DFCS_SCROLLDOWN|DFCS_PUSHED : DFCS_SCROLLDOWN)
    # #else
    dc.DrawFrameControl(rect, DFC_SCROLL, m_wndList.IsWindowVisible() ? DFCS_SCROLLDOWN|DFCS_PUSHED|DFCS_FLAT : DFCS_SCROLLDOWN|DFCS_FLAT)
    # #endif

def OnEraseBkgnd(self, pDC) -> "BOOL":
    return True

def OnLButtonDown(self, nFlags, point) -> None:
    CWnd.OnLButtonDown(nFlags, point)

    rect: "CRect" = None
    GetClientRect(rect)

    CRect rectButton(rect)
    rectButton.left = rectButton.right - m_nButtonDx

    if rectButton.PtInRect(point):
        nDoAction = m_wndList.IsWindowVisible() ? SW_HIDE : SW_SHOW

        m_wndList.ShowWindow(nDoAction)
        InvalidateRect(rectButton, False)

        if nDoAction == SW_SHOW:
            m_wndList.SetFocus()
            m_wndList.SetCapture()

def OnSetFocus(self, pOldWnd) -> None:
    CWnd.OnSetFocus(pOldWnd)

    m_wndEdit.SetFocus()

def HideListBox(self) -> None:
    m_wndList.ShowWindow(SW_HIDE)

    rectButton: "CRect" = None

    GetClientRect(rectButton)
    rectButton.left = rectButton.right - m_nButtonDx

    InvalidateRect(rectButton, False)

    m_wndEdit.SetFocus()

def OnSelectionOk(self, wParam, lParam) -> "LRESULT":
    HideListBox()

    SetCurSelToEdit(m_nCurrentSelection = int(wParam))

    GetOwner().SendMessage(WM_USER_SET_DATA)

    return True

def OnSelectionCancel(self, wParam, lParam) -> "LRESULT":
    HideListBox()

    return True

def OnNewSelection(self, wParam, lParam) -> "LRESULT":
    nItems = m_wndList.GetCount()

    if nItems > 0:
        if wParam == VK_UP:
            if m_nCurrentSelection > 0:
                SetCurSel(m_nCurrentSelection - 1)
        else:
            if m_nCurrentSelection < nItems - 1:
                SetCurSel(m_nCurrentSelection + 1)

    return True

def SetCurSelToEdit(self, nSelect) -> None:
    strText: "CString" = None

    if nSelect != -1:
        m_wndList.GetText(nSelect, strText)

    m_wndEdit.SetWindowText(strText)
    m_wndEdit.SetSel(0, -1)

def SetCurSel(self, nSelect, bSendSetData) -> "int":
    if nSelect >= m_wndList.GetCount():
        return CB_ERR


    nRet = m_wndList.SetCurSel(nSelect)

    if nRet != -1:
        SetCurSelToEdit(nSelect)
        m_nCurrentSelection = nSelect

        if bSendSetData:
            GetOwner().SendMessage(WM_USER_SET_DATA)

    return nRet

def GetTextData(self) -> "CString":
    strText: "CString" = None

    if m_nCurrentSelection != -1:
        m_wndList.GetText(m_nCurrentSelection, strText)

    return strText

def AddString(self, pStrText, nData) -> "int":
    nIndex = m_wndList.AddString(pStrText)

    return m_wndList.SetItemData(nIndex, nData)

def ResetContent(self) -> None:
    m_wndList.ResetContent()

    m_nCurrentSelection = -1
