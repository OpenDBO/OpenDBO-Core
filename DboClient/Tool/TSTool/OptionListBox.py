# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/OptionListBox.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/OptionListBox.cpp` (456 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# OptionListBox.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from OptionListBox import *  # noqa: F403 (it is fine)
import mmsystem  # surely this is on PyPI

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

class COptionListBoxItem(CObject):
    def DECLARE_DYNAMIC(self, arg1): ...
    # public:  (we are all consenting adults here)
    def __init__(self):
        isGroup = False
        m_Page = None
        m_Group = None
        m_ImgIdx = -1

    self.isGroup: "BOOL" = None
    self.m_Page: "COptionPage" = None
    self.m_Group: "COptionPage" = None
    self.m_ImgIdx: "int" = None

def IMPLEMENT_DYNAMIC(arg0, arg1): ...


#///////////////////////////////////////////////////////////////////////////
# COptionListBox

def __init__(self):
    m_ImageList.Create(16, 16, ILC_COLOR | ILC_MASK, 0, 1)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(COptionListBox)
    def ON_CONTROL_REFLECT(arg0, arg1):
        def ON_WM_LBUTTONDOWN():
            def ON_WM_LBUTTONUP():
                def ON_WM_LBUTTONDBLCLK():
                    def ON_WM_MOUSEMOVE():
                        def ON_WM_DESTROY():
                            #}}AFX_MSG_MAP
                            def END_MESSAGE_MAP():

                                #///////////////////////////////////////////////////////////////////////////
                                # COptionListBox message handlers
                                def MeasureItem(self, lpMeasureItemStruct) -> None:
                                    if lpMeasureItemStruct.itemHeight < 18:
                                        lpMeasureItemStruct.itemHeight = 18

def DrawItem(self, lpDrawItemStruct) -> None:
    item: "COptionListBoxItem" = None

    item = lpDrawItemStruct.itemData
    ASSERT_KINDOF(COptionListBoxItem, item)

    pDC = CDC.FromHandle(lpDrawItemStruct.hDC)

    if lpDrawItemStruct.itemID < 0:
        # If there are no elements in the List Box
        # based on whether the list box has Focus or not
        # draw the Focus Rect or Erase it,
        if (lpDrawItemStruct.itemAction & ODA_FOCUS) and (lpDrawItemStruct.itemState & ODS_FOCUS):
            pDC.DrawFocusRect(lpDrawItemStruct.rcItem)
        elif (lpDrawItemStruct.itemAction & ODA_FOCUS) and not (lpDrawItemStruct.itemState & ODS_FOCUS):
            pDC.DrawFocusRect(lpDrawItemStruct.rcItem)
        return

    CRect rcItem(lpDrawItemStruct.rcItem)  # To draw the focus rect.
    CRect rClient(rcItem)  # Rect to highlight the Item
    CRect rText(rcItem)  # Rect To display the Text
    CPoint Pt( rcItem.left , rcItem.top )  # Point To draw the Image

    if -1 != item.m_ImgIdx:
        # if the page has an icon, adjust for it
        rText.left += 18

    if False == item.isGroup:
        Pt.x += 16
        rcItem.left += 16
        rClient.left += 16
        rText.left += 16

    rText.top += 2

    crText: "COLORREF" = None
    strText: "CString" = None

    # Image information in the item data.
    iImg = lpDrawItemStruct.itemData

    # If item selected, draw the highlight rectangle.
    # Or if item deselected, draw the rectangle using the window color.
    if (lpDrawItemStruct.itemState & ODS_SELECTED) and (lpDrawItemStruct.itemAction & (ODA_SELECT | ODA_DRAWENTIRE)):
        CBrush br(.GetSysColor(COLOR_HIGHLIGHT))
        pDC.FillRect(rClient, br)
    elif not (lpDrawItemStruct.itemState & ODS_SELECTED) and (lpDrawItemStruct.itemAction & ODA_SELECT):
        CBrush br(.GetSysColor(COLOR_WINDOW))
        pDC.FillRect(rClient, br)

    # If the item has focus, draw the focus rect.
    # If the item does not have focus, erase the focus rect.
    if (lpDrawItemStruct.itemAction & ODA_FOCUS) and (lpDrawItemStruct.itemState & ODS_FOCUS):
        pDC.DrawFocusRect(rcItem)
    elif (lpDrawItemStruct.itemAction & ODA_FOCUS) and not (lpDrawItemStruct.itemState & ODS_FOCUS):
        pDC.DrawFocusRect(rcItem)

    # To draw the Text set the background mode to Transparent.
    iBkMode = pDC.SetBkMode(TRANSPARENT)

    if lpDrawItemStruct.itemState & ODS_SELECTED:
        crText = pDC.SetTextColor(.GetSysColor(COLOR_HIGHLIGHTTEXT))
    elif lpDrawItemStruct.itemState & ODS_DISABLED:
        crText = pDC.SetTextColor(.GetSysColor(COLOR_GRAYTEXT))
    else:
        crText = pDC.SetTextColor(.GetSysColor(COLOR_WINDOWTEXT))

    # Get the item text.
    GetText(lpDrawItemStruct.itemID, strText)

    # Setup the text format.
    nFormat = DT_LEFT | DT_SINGLELINE | DT_VCENTER
    if GetStyle() & LBS_USETABSTOPS:
        nFormat |= DT_EXPANDTABS


    # if the ImageList is Existing and there is an associated Image
    # for the Item, draw the Image.
    if -1 != item.m_ImgIdx:
        m_ImageList.Draw(pDC, item.m_ImgIdx, Pt, ILD_TRANSPARENT)

    #Draw the Text
    pDC.DrawText(strText, -1, rText, nFormat | DT_CALCRECT)
    pDC.DrawText(strText, -1, rText, nFormat)

    pDC.SetTextColor(crText)
    pDC.SetBkMode(iBkMode)


def Create(self, pParentWnd, nID) -> "BOOL":
    ASSERT(pParentWnd != None)

    return CListBox.Create(LBS_OWNERDRAWFIXED | WS_BORDER | WS_TABSTOP | WS_CHILD | WS_VSCROLL | LBS_HASSTRINGS | LBS_NOTIFY, CRect(0,0,0,0), pParentWnd, nID)


def AddItem(self, pPage, pGroup, nIndex, bGroup) -> "BOOL":
    idx: "int" = None
    caption: "CString" = None

    ASSERT(None != pPage)
    ASSERT_KINDOF(COptionPage, pPage)

    pPage.GetCaption(caption)
    idx = InsertString(nIndex, caption)
    if idx >= 0:
        id: "UINT" = None
        item = COptionListBoxItem()

        id = pPage.GetIconID()

        item.isGroup = bGroup
        item.m_Page = pPage
        item.m_Group = pGroup

        if 0 != id:
            icon: "HICON" = None

            icon = LoadIcon(AfxGetInstanceHandle(), id)
            if None != icon:
                id = m_ImageList.Add(icon)
                item.m_ImgIdx = id

        SetItemData(idx, item)

        return True

    return False



def GetItemPage(self, nIndex) -> "COptionPage":
    item = GetItemData(nIndex)
    ASSERT(None != item)
    ASSERT_KINDOF(COptionListBoxItem, item)
    ASSERT_KINDOF(COptionPage, item.m_Page)

    return item.m_Page


def GetItemGroup(self, nIndex) -> "COptionPage":
    item = GetItemData(nIndex)
    ASSERT(None != item)
    ASSERT_KINDOF(COptionListBoxItem, item)
    ASSERT_KINDOF(COptionPage, item.m_Page)

    return item.m_Group



def AddGroup(self, pGroupPage) -> "BOOL":
    return AddItem(pGroupPage, None, -1, True)


def AddPage(self, page, pGroupPage) -> "BOOL":
    ASSERT(None != page)

    i: "int" = None
    count: "int" = None
    caption: "CString" = None

    if None != pGroupPage:
        # Find the group
        count = GetCount()
        if LB_ERR == count:
            return False
        ASSERT(count > 0)

        for i in range(0, count):

            itemPage = GetItemPage(i)

            if pGroupPage == itemPage:
                #	We found a group page, Skip past the last page associated with this
                #	group so the page may be inserted there.
                if i += 1 < count:
                    while i < count:
                        if pGroupPage != GetItemGroup(i):
                            break
                        i += 1
                return AddItem(page, pGroupPage, i, False)
    else:
        return AddItem(page)

    return False

def SetSelection(self, page) -> "BOOL":
    count: "int" = None
    i: "int" = None

    if None == page:
        SetCurSel(-1)

    count = GetCount()
    if LB_ERR == count:
        return False

    for i in range(0, count):
        itemPage = GetItemPage(i)

        if page == itemPage:
            SetCurSel(i)
            return True

    return False


def GetSelection(self) -> "COptionPage":
    idx = GetCurSel()
    if LB_ERR == idx:
        return None

    item = GetItemData(idx)
    ASSERT_KINDOF(COptionListBoxItem, item)
    ASSERT_KINDOF(COptionPage, item.m_Page)

    return item.m_Page


def GetControlWnd(self) -> "CWnd":
    ASSERT_VALID(self)
    return self


def OnSelectionChange(self) -> None:
    NotifyParentOfSelChange()


def DeleteItem(self, lpDeleteItemStruct) -> None:
    # TODO: Add your specialized code here and/or call the base class
    item = GetItemData(lpDeleteItemStruct.itemID)

    if None != item:
        if -1 != item.m_ImgIdx:
            m_ImageList.Remove(item.m_ImgIdx)

        del item

    CListBox.DeleteItem(lpDeleteItemStruct)


def OnLButtonDown(self, nFlags, point) -> None:
    idx: "int" = None
    curIdx: "int" = None
    bResult: "BOOL" = None


    curIdx = GetCurSel()

    idx = ItemFromPoint(point, bResult)
    if False == bResult:
        rect: "CRect" = None
        GetItemRect(idx, rect)
        if point.x >= rect.left and point.x < rect.right and point.y >= rect.top and point.y < rect.bottom:

            SetCurSel(idx)
            UpdateWindow()

            bResult = NotifyParentOfSelChanging()
            if False == bResult:
                #
                # ::PlaySound(MAKEINTRESOURCE(SND_ALIAS_SYSTEMDEFAULT), NULL, SND_ALIAS_ID | SND_ASYNC);
                MessageBox("Hello")
                SetCurSel(curIdx)

                return
            SetCapture()

    #CListBox::OnLButtonDown(nFlags, point);

def OnLButtonUp(self, nFlags, point) -> None:
    # TODO: Add your message handler code here and/or call default
    if self == GetCapture():
        ReleaseCapture()

    CListBox.OnLButtonUp(nFlags, point)

def OnLButtonDblClk(self, nFlags, point) -> None:
    # TODO: Add your message handler code here and/or call default
    OnLButtonDown(nFlags, point)
    #CListBox::OnLButtonDblClk(nFlags, point);

def OnMouseMove(self, nFlags, point) -> None:
    pass  # TODO(snake): port the rest of this
    # TODO: Add your message handler code here and/or call default

    #CListBox::OnMouseMove(nFlags, point);


def OnDestroy(self) -> None:
    CListBox.OnDestroy()

    # TODO: Add your message handler code here
    while 0 != GetCount():
        count = GetCount()

        for i in range(0, count):
            DeleteString(0)
