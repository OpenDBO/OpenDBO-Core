# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/PropTree.py

Python module, lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/PropTree.cpp` (918 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTree.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
##include "Venus.h"
from PropTree import *  # noqa: F403 (it is fine)


# CPropTree

PROPTREEITEM_EXPANDCOLUMN = 16 // width of the expand column
PROPTREEITEM_COLRNG = 5 // width of splitter

#static AFX_EXTENSION_MODULE PropTreeDLL = {NULL, NULL};
strOfficeFontName = _T("Tahoma")
strDefaultFontName = _T("MS Sans Serif")

def FontFamilyProcFonts(lplf, FAR, arg2, arg3) -> "int CALLBACK":
    ASSERT(lplf != None)
    strFont = lplf.lfFaceName
    return strFont.CollateNoCase (strOfficeFontName) == 0 ? 0 : 1

UINT CPropTree.s_nInstanceCount
CFont* CPropTree.s_pNormalFont
CFont* CPropTree.s_pBoldFont
CPropTreeItem* CPropTree.s_pFound


def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_bShowInfo(True),
m_nInfoHeight(38),
m_pVisbleList(None),
m_Origin(120,0),
m_nLastUID(1),
m_pFocus(None),
m_bDisableInput(False)
    m_Root.Expand()

    # init global resources only once
    if not s_nInstanceCount:
        InitGlobalResources()
    s_nInstanceCount += 1
    m_pVisbleList = None

def __del__(self):
    DeleteAllItems()

    s_nInstanceCount -= 1

    # free global resource when ALL CPropTrees are destroyed
    if not s_nInstanceCount:
        FreeGlobalResources()


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_CREATE():
        def ON_WM_SIZE():
            def ON_WM_ENABLE():
                def ON_WM_SYSCOLORCHANGE():
                    def END_MESSAGE_MAP():



                        # CPropTree 메시지 처리기입니다.
                        def OnCreate(self, lpCreateStruct) -> "int":
                            if CWnd.OnCreate(lpCreateStruct) == -1:
                                return -1

                            # TODO:  여기에 특수화된 작성 코드를 추가합니다.
                            dwStyle: "DWORD" = None
                            rc: "CRect" = None

                            GetClientRect(rc)

                            # create CPropTreeList
                            #

                            dwStyle = WS_VISIBLE|WS_CHILD|WS_VSCROLL

                            if not m_List.Create(dwStyle, rc, self, 100):
                                TRACE0("Failed to create CPropTreeList\n")
                                return -1

                            m_List.SetPropOwner(self)

                            # create CPropTreeInfo
                            #

                            dwStyle &= ~WS_VSCROLL

                            if not m_Info.Create(_T(""), dwStyle, rc, self):
                                TRACE0("Failed to create CPropTreeInfo\n")
                                return -1

                            m_Info.SetPropOwner(self)

                            pDC = GetDC()
                            InitializeExpandIconImage( pDC )
                            ReleaseDC( pDC )

                            return 0

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    ResizeChildWindows(cx, cy)

def OnEnable(self, bEnable) -> None:
    CWnd.OnEnable(bEnable)

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    Invalidate()

def OnSysColorChange(self) -> None:
    CWnd.OnSysColorChange()

    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    Invalidate()

def GetOrigin(self) -> "POINT":
    return m_Origin


def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL":
    pWnd = self

    pszCreateClass = AfxRegisterWndClass(CS_HREDRAW|CS_VREDRAW, .LoadCursor(None, IDC_ARROW))

    return pWnd.Create(pszCreateClass, _T(""), dwStyle, rect, pParentWnd, nID)

def GetCtrlParent(self) -> "CWnd":
    return &m_List

def ResizeChildWindows(self, cx, cy) -> None:
    if m_bShowInfo:
        if IsWindow(m_List.m_hWnd):
            m_List.MoveWindow(0, 0, cx, cy - m_nInfoHeight)

        if IsWindow(m_Info.m_hWnd):
            m_Info.MoveWindow(0, cy - m_nInfoHeight, cx, m_nInfoHeight)
    else:
        if IsWindow(m_List.m_hWnd):
            m_List.MoveWindow(0, 0, cx, cy)


def InitGlobalResources(self) -> None:
    info: "NONCLIENTMETRICS" = None
    info.cbSize = len(info)

    .SystemParametersInfo(SPI_GETNONCLIENTMETRICS, len(info), info, 0)

    lf: "LOGFONT" = None
    memset(lf, 0, len(LOGFONT))

    CWindowDC dc(None)
    lf.lfCharSet = GetTextCharsetInfo(dc.GetSafeHdc(), None, 0)

    lf.lfHeight = info.lfMenuFont.lfHeight
    lf.lfWeight = info.lfMenuFont.lfWeight
    lf.lfItalic = info.lfMenuFont.lfItalic

    # check if we should use system font
    # #if defined(_MSC_VER) && (_MSC_VER >= 1400)  (preprocessor? i barely know her)
    strcpy_s(lf.lfFaceName, LF_FACESIZE, info.lfMenuFont.lfFaceName)
    # #else
    _tcscpy(lf.lfFaceName, info.lfMenuFont.lfFaceName)
    # #endif

    fUseSystemFont = (info.lfMenuFont.lfCharSet > SYMBOL_CHARSET)
    if not fUseSystemFont:
        # check for "Tahoma" font existance:
        if .EnumFontFamilies(dc.GetSafeHdc(), None, FontFamilyProcFonts, 0)==0:
            # Found! Use MS Office font!
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            strcpy_s(lf.lfFaceName, LF_FACESIZE, strOfficeFontName)
            # #else
            _tcscpy(lf.lfFaceName, strOfficeFontName)
            # #endif
        else:
            # Not found. Use default font:
            # #if defined(_MSC_VER) && (_MSC_VER >= 1400)
            strcpy_s(lf.lfFaceName, LF_FACESIZE, strDefaultFontName)
            # #else
            _tcscpy(lf.lfFaceName, strDefaultFontName)
            # #endif

    s_pNormalFont = CFont
    s_pNormalFont.CreateFontIndirect(lf)

    lf.lfWeight = FW_BOLD
    s_pBoldFont = CFont
    s_pBoldFont.CreateFontIndirect(lf)


def FreeGlobalResources(self) -> None:
    if s_pNormalFont:
        del s_pNormalFont
        s_pNormalFont = None

    if s_pBoldFont:
        del s_pBoldFont
        s_pBoldFont = None


def GetNormalFont(self) -> "CFont":
    return s_pNormalFont


def GetBoldFont(self) -> "CFont":
    return s_pBoldFont


def GetFocusedItem(self) -> "CPropTreeItem":
    return m_pFocus


def GetRootItem(self) -> "CPropTreeItem":
    return &m_Root


def ClearVisibleList(self) -> None:
    m_pVisbleList = None


def GetVisibleList(self) -> "CPropTreeItem":
    return m_pVisbleList


def AddToVisibleList(self, pItem) -> None:
    if not pItem:
        return

    # check for an empty visible list
    if not m_pVisbleList:
        m_pVisbleList = pItem
    else:
        # Add the new item to the end of the list
        pNext: "CPropTreeItem" = None

        pNext = m_pVisbleList
        while pNext.GetNextVisible():
            pNext = pNext.GetNextVisible()

        pNext.SetNextVisible(pItem)

    pItem.SetNextVisible(None)


def EnumItems(self, pItem, proc, lParam) -> "BOOL":
    if not pItem or not proc:
        return False

    pNext: "CPropTreeItem" = None

    # don't count the root item in any enumerations
    if pItem!=m_Root and not proc(self, pItem, lParam):
        return False

    # recurse thru all child items
    pNext = pItem.GetChild()

    while pNext:
        if not EnumItems(pNext, proc, lParam):
            return False

        pNext = pNext.GetSibling()

    return True


def SetOriginOffset(self, nOffset) -> None:
    m_Origin.y = nOffset


def UpdatedItems(self) -> None:
    if not IsWindow(m_hWnd):
        return

    Invalidate()

    m_List.UpdateResize()
    m_List.Invalidate()


def DeleteAllItems(self) -> None:
    ClearVisibleList()
    Delete(None)
    UpdatedItems()
    m_nLastUID = 1  # reset uid counter


def DeleteItem(self, pItem) -> None:
    Delete(pItem)
    UpdatedItems()


def GetColumn(self) -> "LONG":
    return m_Origin.x


def SetColumn(self, nColumn) -> None:
    rc: "CRect" = None

    GetClientRect(rc)

    if rc.IsRectEmpty():
        nColumn = __max(PROPTREEITEM_EXPANDCOLUMN, nColumn)
    else:
        nColumn = __min(__max(PROPTREEITEM_EXPANDCOLUMN, nColumn), rc.Width() - PROPTREEITEM_EXPANDCOLUMN)

    m_Origin.x = nColumn

    Invalidate()


def Delete(self, pItem) -> None:
    if pItem and pItem!=m_Root and SendNotify(PTN_DELETEITEM, pItem):
        return

    # passing in a NULL item is the same as calling DeleteAllItems
    if not pItem:
        pItem = m_Root

    # delete children

    pIter: "CPropTreeItem" = None
    pNext: "CPropTreeItem" = None

    pIter = pItem.GetChild()
    while pIter:
        pNext = pIter.GetSibling()
        DeleteItem(pIter)
        pIter = pNext

    # unlink from tree
    if pItem.GetParent():
        if pItem.GetParent().GetChild()==pItem:
            pItem.GetParent().SetChild(pItem.GetSibling())
        else:
            pIter = pItem.GetParent().GetChild()
            while pIter.GetSibling() and pIter.GetSibling()!=pItem:
                pIter = pIter.GetSibling()

            if pIter.GetSibling():
                pIter.SetSibling(pItem.GetSibling())

    if pItem!=m_Root:
        if pItem==GetFocusedItem():
            SetFocusedItem(None)
        del pItem


def SetFocusedItem(self, pItem) -> None:
    m_pFocus = pItem
    EnsureVisible(m_pFocus)

    if not IsWindow(m_hWnd):
        return

    Invalidate()


def ShowInfoText(self, bShow) -> None:
    m_bShowInfo = bShow

    rc: "CRect" = None

    GetClientRect(rc)
    ResizeChildWindows(rc.Width(), rc.Height())


def IsItemVisible(self, pItem) -> "BOOL":
    if not pItem:
        return False

    while True:  # was: for(CPropTreeItem* pNext = m_pVisbleList; pNext; pNext = pNext->GetNextVisible())  TODO(snake): figure out what this loop does
        if pNext==pItem:
            return True

    return False


def EnsureVisible(self, pItem) -> None:
    if not pItem:
        return

    # item is not scroll visible (expand all parents)
    if not IsItemVisible(pItem):
        pParent: "CPropTreeItem" = None

        pParent = pItem.GetParent()
        while pParent:
            pParent.Expand()
            pParent = pParent.GetParent()

        UpdatedItems()
        UpdateWindow()

    ASSERT(IsItemVisible(pItem))

    rc: "CRect" = None

    m_List.GetClientRect(rc)
    rc.OffsetRect(0, m_Origin.y)
    rc.bottom -= pItem.GetHeight()

    pt: "CPoint" = None

    pt = pItem.GetLocation()

    if not rc.PtInRect(pt):
        oy: "LONG" = None

        if pt.y < rc.top:
            oy = pt.y
        else:
            oy = pt.y - rc.Height() + pItem.GetHeight()

        m_List.OnVScroll(SB_THUMBTRACK, oy, None)

def GetListScrollPos(self) -> "int":
    return m_List.GetScrollPos( SB_VERT )

def SetListScrollPos(self, scrollpos) -> None:
    int minpos, maxpos
    m_List.GetScrollRange( SB_VERT, minpos, maxpos )
    if minpos > scrollpos:
        scrollpos = minpos
    if maxpos < scrollpos:
        scrollpos = maxpos
    m_List.OnVScroll(SB_THUMBTRACK, scrollpos, None)

    m_List.UpdateResize()

    # m_List.UpdateResize();
    #
    # SCROLLINFO si;
    # ZeroMemory(&si, sizeof(SCROLLINFO));
    # si.cbSize = sizeof(SCROLLINFO);
    # si.fMask = SIF_RANGE;
    # m_List.GetScrollInfo(SB_VERT, &si);
    #
    # CRect rc;
    # m_List.GetClientRect(rc);
    # if (si.nMax - si.nMin < rc.Height())
    # {
    # SetFocus();
    # m_List.OnVScroll(SB_THUMBTRACK, 0, NULL);
    # }
    # else
    # {
    # SetFocus();
    # m_List.OnVScroll(SB_THUMBTRACK, scrollpos, NULL);
    # }

def InsertItem(self, pItem, pParent) -> "CPropTreeItem":
    if not pItem:
        return None

    if not pParent:
        pParent = m_Root

    if not pParent.GetChild():
        pParent.SetChild(pItem)
    else:
        # add to end of the sibling list
        pNext: "CPropTreeItem" = None

        pNext = pParent.GetChild()
        while pNext.GetSibling():
            pNext = pNext.GetSibling()

        pNext.SetSibling(pItem)

    pItem.SetParent(pParent)
    pItem.SetPropOwner(self)

    # auto generate a default ID
    pItem.SetCtrlID(m_nLastUID += 1)

    SendNotify(PTN_INSERTITEM, pItem)

    UpdatedItems()

    return pItem



def HitTest(self, pt) -> "LONG":
    p = pt

    pItem = None

    # convert screen to tree coordinates
    p.y += m_Origin.y

    if (pItem = FindItem(pt))!=None:
        if not pItem.IsRootLevel() and pt.x >= m_Origin.x - PROPTREEITEM_COLRNG and pt.x <= m_Origin.x + PROPTREEITEM_COLRNG:
            return HTCOLUMN

        if pt.x > m_Origin.x + PROPTREEITEM_COLRNG:
            return HTATTRIBUTE

        if pItem.HitExpand(p):
            return HTEXPAND

        if pItem.HitCheckBox(p):
            return HTCHECKBOX

        return HTLABEL

    return HTCLIENT


def FindItem(self, pt) -> "CPropTreeItem":
    if not m_pVisbleList:
        return None
    pItem = None

    p = pt

    # convert screen to tree coordinates
    p.y += m_Origin.y

    # search the visible list for the item
    while True:  # was: for(pItem = m_pVisbleList; pItem; pItem = pItem->GetNextVisible())  TODO(snake): figure out what this loop does
        ipt = pItem.GetLocation()
        if p.y>=ipt.y and p.y<ipt.y + pItem.GetHeight():
            return pItem

    return None


def FindItem(self, nCtrlID) -> "CPropTreeItem":
    s_pFound = None

    EnumItems(m_Root, EnumFindItem, nCtrlID)

    return s_pFound


def EnumFindItem(self, arg1, pItem, lParam) -> "BOOL CALLBACK":
    ASSERT(pItem!=None)

    if pItem.GetCtrlID()==lParam:
        s_pFound = pItem
        return False

    return True


def IsDisableInput(self) -> "BOOL":
    return m_bDisableInput


def DisableInput(self, bDisable) -> None:
    m_bDisableInput = bDisable

    pWnd: "CWnd" = None

    if (pWnd = GetParent())!=None:
        pWnd.EnableWindow(not bDisable)


def SelectItems(self, pItem, bSelect) -> None:
    if not pItem:
        pItem = m_Root

    EnumItems(pItem, EnumSelectAll, bSelect)


def FocusFirst(self) -> "CPropTreeItem":
    pold: "CPropTreeItem" = None

    pold = m_pFocus

    SetFocusedItem(m_pVisbleList)

    if m_pFocus:
        SelectItems(None, False)
        m_pFocus.Select()

    #if (pold!=m_pFocus)
    SendNotify(PTN_SELCHANGE, m_pFocus)

    return m_pFocus


def FocusLast(self) -> "CPropTreeItem":
    pNext: "CPropTreeItem" = None
    pChange: "CPropTreeItem" = None

    pChange = m_pFocus

    pNext = m_pVisbleList

    if pNext:
        while pNext.GetNextVisible():
            pNext = pNext.GetNextVisible()

        SetFocusedItem(pNext)

        if m_pFocus:
            SelectItems(None, False)
            m_pFocus.Select()

    #if (pChange!=m_pFocus)
    SendNotify(PTN_SELCHANGE, m_pFocus)

    return pNext


def FocusPrev(self) -> "CPropTreeItem":
    pNext: "CPropTreeItem" = None
    pChange: "CPropTreeItem" = None

    pChange = m_pFocus

    if m_pFocus==None:
        # get the last visible item
        pNext = m_pVisbleList
        while pNext and pNext.GetNextVisible():
            pNext = pNext.GetNextVisible()
    else:
        pNext = m_pVisbleList
        while pNext and pNext.GetNextVisible()!=m_pFocus:
            pNext = pNext.GetNextVisible()

    if pNext:
        SetFocusedItem(pNext)

    if m_pFocus:
        SelectItems(None, False)
        m_pFocus.Select()

    #if (pChange!=m_pFocus)
    SendNotify(PTN_SELCHANGE, m_pFocus)

    return pNext


def FocusNext(self) -> "CPropTreeItem":
    pNext: "CPropTreeItem" = None
    pChange: "CPropTreeItem" = None

    pChange = m_pFocus

    if m_pFocus==None:
        pNext = m_pVisbleList
    else:
        if m_pFocus.GetNextVisible():
            pNext = m_pFocus.GetNextVisible()
    else:
        pNext = None

    if pNext:
        SetFocusedItem(pNext)

    if m_pFocus:
        SelectItems(None, False)
        m_pFocus.Select()

    #if (pChange!=m_pFocus)
    SendNotify(PTN_SELCHANGE, m_pFocus)

    return pNext


def UpdateMoveAllItems(self) -> None:
    EnumItems(m_Root, EnumMoveAll)


def RefreshItems(self, pItem) -> None:
    if not pItem:
        pItem = m_Root

    EnumItems(pItem, EnumRefreshAll)

    UpdatedItems()


def EnumSelectAll(self, arg1, pItem, lParam) -> "BOOL CALLBACK":
    if not pItem:
        return False

    pItem.Select(lParam)

    return True


def EnumRefreshAll(self, arg1, pItem, arg3) -> "BOOL CALLBACK":
    if not pItem:
        return False

    pItem.OnRefresh()

    return True


def EnumMoveAll(self, arg1, pItem, arg3) -> "BOOL CALLBACK":
    if not pItem:
        return False

    pItem.OnMove()

    return True


def SendNotify(self, nNotifyCode, pItem) -> "LRESULT":
    if not IsWindow(m_hWnd):
        return 0

    if not (GetStyle() & PTS_NOTIFY):
        return 0

    nmmp: "NMPROPTREE" = None
    lpnm: "LPNMHDR" = None

    lpnm = None

    match nNotifyCode:
        case PTN_INSERTITEM:
            case PTN_DELETEITEM:
                case PTN_DELETEALLITEMS:
                    case PTN_ITEMCHANGED:
                        case PTN_ITEMBUTTONCLICK:
                            case PTN_SELCHANGE:
                                case PTN_ITEMEXPANDING:
                                    case PTN_COLUMNCLICK:
                                        case PTN_PROPCLICK:
                                            case PTN_CHECKCLICK:
                                                lpnm = (LPNMHDR)&nmmp
        nmmp.pItem = pItem
        break

    if lpnm:
        id = (UINT).GetDlgCtrlID(m_hWnd)
        lpnm.code = nNotifyCode
        lpnm.hwndFrom = m_hWnd
        lpnm.idFrom = id

        return GetParent().SendMessage(WM_NOTIFY, id, lpnm)

    return 0

def IsSingleSelection(self) -> "BOOL":
    # right now only support single selection
    return True
