# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/src/ctrl/CheckComboBox.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/src/ctrl/CheckComboBox.cpp` (425 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# CheckComboBox.cpp
#
# Written by Magnus Egelberg (magnus.egelberg@lundalogik.se)
#
# Copyright (C) 1999, Lundalogik AB, Sweden. All rights reserved.
#
#

from stdafx import *  # noqa: F403 (it is fine)
from CheckComboBox import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

m_pWndProc = 0
m_pComboBox = 0


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CCheckComboBox)
    def ON_MESSAGE(arg0, arg1):
        def ON_MESSAGE(arg0, arg1):
            def ON_MESSAGE(arg0, arg1):
                def ON_CONTROL_REFLECT(arg0, arg1):
                    #}}AFX_MSG_MAP
                    def END_MESSAGE_MAP():


                        #
                        # The subclassed COMBOLBOX message handler
                        #
                        if True:  # extern "C" (python is written in C, so this is basically a no-op)

                            match nMsg:


                                case WM_RBUTTONDOWN:
                                    # If you want to select all/unselect all using the
                                    # right button, remove this ifdef. Personally, I don't really like it
                                    # #if FALSE

                                    if m_pComboBox != 0:
                                        nCount = m_pComboBox.GetCount()
                                        nSelCount = 0

                                        for i in range(0, nCount):
                                            if m_pComboBox.GetCheck(i):
                                                nSelCount += 1


                                        m_pComboBox.SelectAll(nSelCount != nCount)

                                        # Make sure to invalidate this window as well
                                        InvalidateRect(hWnd, 0, False)
                                        m_pComboBox.GetParent().SendMessage(WM_COMMAND, MAKELONG(GetWindowLong(m_pComboBox.m_hWnd, GWL_ID), CBN_SELCHANGE), m_pComboBox.m_hWnd)

                                    # #endif

                                    break

                                # Make the combobox always return -1 as the current selection. This
                                # causes the lpDrawItemStruct->itemID in DrawItem() to be -1
                                # when the always-visible-portion of the combo is drawn
                                case LB_GETCURSEL:
                                    return -1


                                case WM_CHAR:
                                    if wParam == VK_SPACE:
                                        # Get the current selection
                                        nIndex = CallWindowProcA(m_pWndProc, hWnd, LB_GETCURSEL, wParam, lParam)

                                        rcItem: "CRect" = None
                                        SendMessage(hWnd, LB_GETITEMRECT, nIndex, (VOID *)&rcItem)
                                        InvalidateRect(hWnd, rcItem, False)

                                        # Invert the check mark
                                        m_pComboBox.SetCheck(nIndex, not m_pComboBox.GetCheck(nIndex))

                                        # Notify that selection has changed
                                        m_pComboBox.GetParent().SendMessage(WM_COMMAND, MAKELONG(GetWindowLong(m_pComboBox.m_hWnd, GWL_ID), CBN_SELCHANGE), m_pComboBox.m_hWnd)
                                        return 0

                                    break


                                case WM_LBUTTONDOWN:

                                    rcClient: "CRect" = None
                                    GetClientRect(hWnd, rcClient)

                                    pt: "CPoint" = None
                                    pt.x = LOWORD(lParam)
                                    pt.y = HIWORD(lParam)


                                    if PtInRect(rcClient, pt):
                                        nItemHeight = SendMessage(hWnd, LB_GETITEMHEIGHT, 0, 0)
                                        nTopIndex = SendMessage(hWnd, LB_GETTOPINDEX, 0, 0)

                                        # Compute which index to check/uncheck
                                        nIndex = nTopIndex + pt.y / nItemHeight

                                        rcItem: "CRect" = None
                                        SendMessage(hWnd, LB_GETITEMRECT, nIndex, (VOID *)&rcItem)

                                        if PtInRect(rcItem, pt):
                                            # Invalidate this window
                                            InvalidateRect(hWnd, rcItem, False)
                                            m_pComboBox.SetCheck(nIndex, not m_pComboBox.GetCheck(nIndex))

                                            # Notify that selection has changed
                                            m_pComboBox.GetParent().SendMessage(WM_COMMAND, MAKELONG(GetWindowLong(m_pComboBox.m_hWnd, GWL_ID), CBN_SELCHANGE), m_pComboBox.m_hWnd)



                                    # Do the default handling now (such as close the popup
                                    # window when clicked outside)
                                    break

                                case WM_LBUTTONUP:
                                    # Don't do anything here. This causes the combobox popup
                                    # windows to remain open after a selection has been made
                                    return 0

                            return CallWindowProc(m_pWndProc, hWnd, nMsg, wParam, lParam)





def __init__(self):
    m_hListBox = 0
    m_bTextUpdated = False
    m_bItemHeightSet = False


def __del__(self):
    pass  # TODO(snake): port the rest of this


def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL":

    # Remove the CBS_SIMPLE and CBS_DROPDOWN styles and add the one I'm designed for
    dwStyle &= ~0xF
    dwStyle |= CBS_DROPDOWNLIST

    # Make sure to use the CBS_OWNERDRAWVARIABLE style
    dwStyle |= CBS_OWNERDRAWVARIABLE

    # Use default strings. We need the itemdata to store checkmarks
    dwStyle |= CBS_HASSTRINGS

    return CComboBox.Create(dwStyle, rect, pParentWnd, nID)


def OnCtlColorListBox(self, wParam, lParam) -> "LRESULT":
    # If the listbox hasn't been subclassed yet, do so...
    if m_hListBox == 0:
        hWnd = lParam

        if hWnd != 0 and hWnd != m_hWnd:
            # Save the listbox handle
            m_hListBox = hWnd

            # Do the subclassing
            m_pWndProc = GetWindowLongPtr(m_hListBox, GWLP_WNDPROC)
            SetWindowLongPtr(m_hListBox, GWLP_WNDPROC, ComboBoxListBoxProc)


    return DefWindowProc(WM_CTLCOLORLISTBOX, wParam, lParam)


def DrawItem(self, lpDrawItemStruct) -> None:
    dc = lpDrawItemStruct.hDC

    rcBitmap = lpDrawItemStruct.rcItem
    rcText = lpDrawItemStruct.rcItem

    strText: "CString" = None

    # 0 - No check, 1 - Empty check, 2 - Checked
    nCheck = 0

    # Check if we are drawing the static portion of the combobox
    if lpDrawItemStruct.itemID < 0:
        # Make sure the m_strText member is updated
        RecalcText()

        # Get the text
        strText = m_strText

        # Don't draw any boxes on this item
        nCheck = 0

    # Otherwise it is one of the items
    else:
        GetLBText(lpDrawItemStruct.itemID, strText)
        nCheck = 1 + (GetItemData(lpDrawItemStruct.itemID) != 0)

        metrics: "TEXTMETRIC" = None
        GetTextMetrics(dc, metrics)

        rcBitmap.left = 0
        rcBitmap.right = rcBitmap.left + metrics.tmHeight + metrics.tmExternalLeading + 6
        rcBitmap.top += 1
        rcBitmap.bottom -= 1

        rcText.left = rcBitmap.right



    if nCheck > 0:
        SetBkColor(dc, GetSysColor(COLOR_WINDOW))
        SetTextColor(dc, GetSysColor(COLOR_WINDOWTEXT))

        nState = DFCS_BUTTONCHECK

        if nCheck > 1:
            nState |= DFCS_CHECKED

        # Draw the checkmark using DrawFrameControl
        DrawFrameControl(dc, rcBitmap, DFC_BUTTON, nState)

    if lpDrawItemStruct.itemState & ODS_SELECTED:
        SetBkColor(dc, GetSysColor(COLOR_HIGHLIGHT))
        SetTextColor(dc, GetSysColor(COLOR_HIGHLIGHTTEXT))
    else:
        SetBkColor(dc, GetSysColor(COLOR_WINDOW))
        SetTextColor(dc, GetSysColor(COLOR_WINDOWTEXT))

    # Erase and draw
    ExtTextOut(dc, 0, 0, ETO_OPAQUE, rcText, 0, 0, 0)
    DrawText(dc, ' ' + strText, strText.GetLength() + 1, rcText, DT_SINGLELINE|DT_VCENTER|DT_END_ELLIPSIS)

    if (lpDrawItemStruct.itemState & (ODS_FOCUS|ODS_SELECTED)) == (ODS_FOCUS|ODS_SELECTED):
        DrawFocusRect(dc, rcText)



def MeasureItem(self, lpMeasureItemStruct) -> None:
    CClientDC dc(self)
    pFont = dc.SelectObject(GetFont())

    if pFont != 0:

        metrics: "TEXTMETRIC" = None
        dc.GetTextMetrics(metrics)

        lpMeasureItemStruct.itemHeight = metrics.tmHeight + metrics.tmExternalLeading

        # An extra height of 2 looks good I think.
        # Otherwise the list looks a bit crowded...
        lpMeasureItemStruct.itemHeight += 2


        # This is needed since the WM_MEASUREITEM message is sent before
        # MFC hooks everything up if used in i dialog. So adjust the
        # static portion of the combo box now
        if not m_bItemHeightSet:
            m_bItemHeightSet = True
            SetItemHeight(-1, lpMeasureItemStruct.itemHeight)

        dc.SelectObject(pFont)


#
# Make sure the combobox window handle is updated since
# there may be many CCheckComboBox windows active
#
def OnDropDown(self) -> None:
    m_pComboBox = self



#
# Selects/unselects all items in the list
#
def SelectAll(self, bCheck) -> None:
    nCount = GetCount()

    for i in range(0, nCount):
        SetCheck(i, bCheck)



#
# By adding this message handler, we may use CWnd::GetText()
#
def OnGetText(self, wParam, lParam) -> "LRESULT":
    # Make sure the text is updated
    RecalcText()

    if lParam == 0:
        return 0

    # Copy the 'fake' window text
    lstrcpyn(lParam, m_strText, wParam)
    return m_strText.GetLength()


#
# By adding this message handler, we may use CWnd::GetTextLength()
#
def OnGetTextLength(self, arg1, arg2) -> "LRESULT":
    # Make sure the text is updated
    RecalcText()
    return m_strText.GetLength()


#
# This routine steps thru all the items and builds
# a string containing the checked items
#
def RecalcText(self) -> None:
    if not m_bTextUpdated:
        strText: "CString" = None

        # Get the list count
        nCount = GetCount()

        # Get the list separator
        szBuffer = [0]
        GetLocaleInfo(LOCALE_USER_DEFAULT, LOCALE_SLIST, szBuffer, len(szBuffer))

        strSeparator = szBuffer

        # If none found, the the ';'
        if strSeparator.GetLength() == 0:
            strSeparator = '
            '

        # Trim extra spaces
        strSeparator.TrimRight()

        # And one...
        strSeparator += ' '

        for i in range(0, nCount):

            if GetItemData(i):
                strItem: "CString" = None
                GetLBText(i, strItem)

                if not strText.IsEmpty():
                    strText += strSeparator

                strText += strItem

        # Set the text
        m_strText = strText

        m_bTextUpdated = True

def SetCheck(self, nIndex, bFlag) -> "INT":
    nResult = SetItemData(nIndex, bFlag)

    if nResult < 0:
        return nResult

    # Signal that the text need updating
    m_bTextUpdated = False

    # Redraw the window
    Invalidate(False)

    return nResult

def GetCheck(self, nIndex) -> "BOOL":
    return GetItemData(nIndex)
