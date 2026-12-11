# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/property/PropTreeList.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/property/PropTreeList.cpp` (612 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# PropTreeList.cpp : 구현 파일입니다.
#

from stdafx import *  # noqa: F403 (it is fine)
from Venus import *  # noqa: F403 (it is fine)
from PropTreeList import *  # noqa: F403 (it is fine)

from PropTree import *  # noqa: F403 (it is fine)


# CPropTreeList
PROPTREEITEM_EXPANDCOLUMN = 16 // width of the expand column
PROPTREEITEM_COLRNG = 5 // width of splitter
PROPTREEITEM_DEFHEIGHT = 21 // default heigt of an item

BOOL CPropTreeList.ApplyPropTreeSetFocus = True

def IMPLEMENT_DYNAMIC(arg0, arg1):
    def __init__(self):
        m_pProp(None),
m_BackBufferSize(0,0),
m_bColDrag(False),
m_nPrevCol(0)

def __del__(self):
    pass  # TODO(snake): port the rest of this


def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_SIZE():
        def ON_WM_PAINT():
            def ON_WM_SETCURSOR():
                def ON_WM_LBUTTONDOWN():
                    def ON_WM_LBUTTONUP():
                        def ON_WM_MOUSEMOVE():
                            def ON_WM_MOUSEWHEEL():
                                def ON_WM_KEYDOWN():
                                    def ON_WM_MBUTTONDOWN():
                                        def ON_WM_GETDLGCODE():
                                            def ON_WM_LBUTTONDBLCLK():
                                                def ON_WM_VSCROLL():
                                                    def END_MESSAGE_MAP():



                                                        # CPropTreeList 메시지 처리기입니다.


                                                        def OnSize(self, nType, cx, cy) -> None:
                                                            CWnd.OnSize(nType, cx, cy)

                                                            # TODO: 여기에 메시지 처리기 코드를 추가합니다.
                                                            RecreateBackBuffer(cx, cy)

                                                            if m_pProp:
                                                                UpdateResize()
                                                                Invalidate()
                                                                UpdateWindow()

                                                                # inform all items that a resize has been made
                                                                m_pProp.UpdateMoveAllItems()

def OnPaint(self) -> None:
    CPaintDC dc(self)  # device context for painting
    # TODO: 여기에 메시지 처리기 코드를 추가합니다.
    # 그리기 메시지에 대해서는 CWnd::OnPaint()을(를) 호출하지 마십시오.
    memdc: "CDC" = None
    pOldBitmap: "CBitmap" = None

    ASSERT(m_pProp!=None)

    m_pProp.ClearVisibleList()

    memdc.CreateCompatibleDC(dc)
    pOldBitmap = memdc.SelectObject(m_BackBuffer)

    rc: "CRect" = None
    GetClientRect(rc)

    # draw control background
    memdc.SelectObject(GetSysColorBrush(COLOR_BTNFACE))
    memdc.PatBlt(rc.left, rc.top, rc.Width(), rc.Height(), PATCOPY)

    # draw control inside fill color
    rc.DeflateRect(2,2)
    memdc.PatBlt(rc.left, rc.top, rc.Width(), rc.Height(), m_pProp.IsWindowEnabled() ? WHITENESS : PATCOPY)
    rc.InflateRect(2,2)

    # draw expand column
    memdc.SelectObject(GetSysColorBrush(COLOR_BTNFACE))
    memdc.PatBlt(0, 0, PROPTREEITEM_EXPANDCOLUMN, rc.Height(), PATCOPY)

    # draw edge
    memdc.DrawEdge(rc, BDR_SUNKENOUTER, BF_RECT)

    pItem: "CPropTreeItem" = None
    nTotal = 0

    ASSERT(m_pProp.GetRootItem()!=None)

    rc.DeflateRect(2,2)

    # create clip region
    hRgn = CreateRectRgn(rc.left, rc.top, rc.right, rc.bottom)
    SelectClipRgn(memdc.m_hDC, hRgn)

    # draw all items
    while True:  # was: for(pItem = m_pProp->GetRootItem()->GetChild(); pItem; pItem = pItem->GetSibling())  TODO(snake): figure out what this loop does
        nHeight = pItem.DrawItem(memdc, rc, 0, nTotal)
        nTotal += nHeight

    # remove clip region
    SelectClipRgn(memdc.m_hDC, None)
    DeleteObject(hRgn)

    # copy back buffer to the display
    dc.GetClipBox(rc)
    dc.BitBlt(rc.left, rc.top, rc.Width(), rc.Height(), memdc, rc.left, rc.top, SRCCOPY)
    memdc.DeleteDC()

def OnSetCursor(self, pWnd, nHitTest, message) -> "BOOL":
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if nHitTest==HTCLIENT:
        pt: "CPoint" = None

        ASSERT(m_pProp!=None)

        GetCursorPos(pt)
        ScreenToClient(pt)

        match m_pProp.HitTest(pt):
            case HTCOLUMN:
                SetCursor(AfxGetApp().LoadCursor(MAKEINTRESOURCE(IDC_SPLITER)))
            return True

            case HTCHECKBOX:
                case HTEXPAND:
                    SetCursor(AfxGetApp().LoadCursor(MAKEINTRESOURCE(IDC_FPOINT)))
            return True

    return CWnd.OnSetCursor(pWnd, nHitTest, message)

def OnLButtonDown(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    ASSERT(m_pProp!=None)

    if m_pProp.IsDisableInput():
        return

    m_pProp.SendNotify(NM_CLICK)

    if not m_pProp.IsWindowEnabled():
        return

    SetFocus()

    nHit = m_pProp.HitTest(point)

    pItem: "CPropTreeItem" = None
    rc: "CRect" = None
    pDC: "CDC" = None

    match nHit:
        case HTCOLUMN:
            if m_pProp.SendNotify(PTN_COLUMNCLICK):
                break

        m_bColDrag = True
        SetCapture()

        m_nPrevCol = m_pProp.GetOrigin().x

        # paint drag line
        pDC = GetDC()
        GetClientRect(rc)
        pDC.PatBlt(m_nPrevCol - PROPTREEITEM_COLRNG/2, 0, PROPTREEITEM_COLRNG, rc.bottom, PATINVERT)
        ReleaseDC(pDC)
        break

        case HTCHECKBOX:
            if (pItem = m_pProp.FindItem(point))!=None:
                pItem.Check(not pItem.IsChecked())
                m_pProp.SendNotify(PTN_CHECKCLICK, pItem)
                Invalidate()
        break

        case HTEXPAND:
            if (pItem = m_pProp.FindItem(point))!=None:
                if pItem.GetChild() and not m_pProp.SendNotify(PTN_ITEMEXPANDING, pItem):
                    pItem.Expand(not pItem.IsExpanded())

                    UpdateResize()
                    Invalidate()
                    UpdateWindow()
                    CheckVisibleFocus()
        break

        case _:
            if (pItem = m_pProp.FindItem(point))!=None:
                pOldFocus = m_pProp.GetFocusedItem()

                m_pProp.SelectItems(None, False)
                m_pProp.SetFocusedItem(pItem)

                pItem.Select()

                Invalidate()

                if pItem!=pOldFocus:
                    m_pProp.SendNotify(PTN_SELCHANGE, pItem)

                if nHit==HTATTRIBUTE and not pItem.IsRootLevel():
                    if not m_pProp.SendNotify(PTN_PROPCLICK, pItem) and not pItem.IsReadOnly():
                        pItem.Activate()
        else:
            m_pProp.SelectItems(None, False)
            m_pProp.SetFocusedItem(None)
            m_pProp.SendNotify(PTN_SELCHANGE)
            Invalidate()
        break

    # 이유는 확실하지 않으나 여기서 OnLButtonDown 을 처리해 버리기 때문에 CPropTreeItemSlider 에
    # OnLButtonDown을 전달하지 못한다. 그래서 여기서 강제로 OnLButtonDown을 넣어준다.
    if m_pProp.GetFocusedItem() != None and m_pProp.GetFocusedItem().m_ControlType == _XPTI_ControlType_Slider:
        pItemSlider = m_pProp.GetFocusedItem()
        #pItemSlider->OnLButtonDown(nFlags, point);

    #	CWnd::OnLButtonDown(nFlags, point);

def OnLButtonUp(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if m_bColDrag:
        pDC = GetDC()
        rc: "CRect" = None

        GetClientRect(rc)
        pDC.PatBlt(m_nPrevCol - PROPTREEITEM_COLRNG/2, 0, PROPTREEITEM_COLRNG, rc.bottom, PATINVERT)
        ReleaseDC(pDC)

        m_bColDrag = False
        ReleaseCapture()

        m_pProp.SetColumn(point.x)
        m_pProp.UpdateMoveAllItems()
        Invalidate()
    #	CWnd::OnLButtonUp(nFlags, point);

def OnLButtonDblClk(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    ASSERT(m_pProp!=None)

    m_pProp.SendNotify(NM_DBLCLK)

    pItem: "CPropTreeItem" = None
    pOldFocus: "CPropTreeItem" = None

    if (pItem = m_pProp.FindItem(point))!=None and pItem.GetChild():
        match m_pProp.HitTest(point):
            case HTCOLUMN:
                break

            case HTCHECKBOX:
                pItem.Check(not pItem.IsChecked())
            m_pProp.SendNotify(PTN_CHECKCLICK, pItem)
            Invalidate()
            break

            case HTATTRIBUTE:
                if not pItem.IsRootLevel():
                    break

            # pass thru to default

            case _:
                pOldFocus = m_pProp.GetFocusedItem()
            m_pProp.SelectItems(None, False)
            m_pProp.SetFocusedItem(pItem)
            pItem.Select()

            if pItem!=pOldFocus:
                m_pProp.SendNotify(PTN_SELCHANGE, pItem)

            # pass thru to HTEXPAND

            case HTEXPAND:
                if not m_pProp.SendNotify(PTN_ITEMEXPANDING, pItem):
                    pItem.Expand(not pItem.IsExpanded())

                    UpdateResize()
                    Invalidate()
                    UpdateWindow()
                    CheckVisibleFocus()
            break
    #	CWnd::OnLButtonDblClk(nFlags, point);

def OnMouseMove(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    if m_bColDrag:
        pDC = GetDC()
        rc: "CRect" = None

        GetClientRect(rc)
        pDC.PatBlt(m_nPrevCol - PROPTREEITEM_COLRNG/2, 0, PROPTREEITEM_COLRNG, rc.bottom, PATINVERT)
        pDC.PatBlt(point.x - PROPTREEITEM_COLRNG/2, 0, PROPTREEITEM_COLRNG, rc.bottom, PATINVERT)
        m_nPrevCol = point.x
        ReleaseDC(pDC)
    #	CWnd::OnMouseMove(nFlags, point);

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    si: "SCROLLINFO" = None

    ZeroMemory(si, len(SCROLLINFO))
    si.cbSize = len(SCROLLINFO)
    si.fMask = SIF_RANGE

    GetScrollInfo(SB_VERT, si)

    rc: "CRect" = None
    GetClientRect(rc)

    if si.nMax - si.nMin < rc.Height():
        return True

    OnVScroll(zDelta < 0 ? SB_LINEDOWN : SB_LINEUP, 0, None)

    return True
    #	return CWnd::OnMouseWheel(nFlags, zDelta, pt);

def OnKeyDown(self, nChar, nRepCnt, nFlags) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    pItem: "CPropTreeItem" = None

    ASSERT(m_pProp!=None)

    if m_pProp.IsDisableInput() or not m_pProp.IsWindowEnabled():
        return

    match nChar:
        case VK_RETURN:
            if (pItem = m_pProp.GetFocusedItem())!=None and not pItem.IsRootLevel() and not pItem.IsReadOnly():
                pItem.Activate()
        break

        case VK_HOME:
            if m_pProp.FocusFirst():
                Invalidate()
        break

        case VK_END:
            if m_pProp.FocusLast():
                Invalidate()
        break

        case VK_LEFT:
            if (pItem = m_pProp.GetFocusedItem())!=None:
                if not m_pProp.SendNotify(PTN_ITEMEXPANDING, pItem):
                    if pItem.GetChild() and pItem.IsExpanded():
                        pItem.Expand(False)
                        UpdateResize()
                        Invalidate()
                        UpdateWindow()
                        CheckVisibleFocus()
                        break
        else:
            break
        # pass thru to next case VK_UP
        case VK_UP:
            if m_pProp.FocusPrev():
                Invalidate()
        break

        case VK_RIGHT:
            if (pItem = m_pProp.GetFocusedItem())!=None:
                if not m_pProp.SendNotify(PTN_ITEMEXPANDING, pItem):
                    if pItem.GetChild() and not pItem.IsExpanded():
                        pItem.Expand()
                        UpdateResize()
                        Invalidate()
                        UpdateWindow()
                        CheckVisibleFocus()
                        break
        else:
            break
        # pass thru to next case VK_DOWN
        case VK_DOWN:
            if m_pProp.FocusNext():
                Invalidate()
        break

def OnMButtonDown(self, nFlags, point) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.

    CWnd.OnMButtonDown(nFlags, point)

def OnGetDlgCode(self) -> "UINT":
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    return DLGC_WANTARROWS|DLGC_WANTCHARS|DLGC_WANTALLKEYS
    #	return CWnd::OnGetDlgCode();


def OnVScroll(self, nSBCode, nPos, pScrollBar) -> None:
    # TODO: 여기에 메시지 처리기 코드를 추가 및/또는 기본값을 호출합니다.
    si: "SCROLLINFO" = None
    rc: "CRect" = None
    nHeight: "LONG" = None

    if CPropTreeList.ApplyPropTreeSetFocus:
        SetFocus()
    GetClientRect(rc)
    nHeight = rc.Height() + 1

    ZeroMemory(si, len(SCROLLINFO))
    si.cbSize = len(SCROLLINFO)
    si.fMask = SIF_RANGE

    GetScrollInfo(SB_VERT, si)

    ny = m_pProp.GetOrigin().y

    match nSBCode:
        case SB_LINEDOWN:
            ny += PROPTREEITEM_DEFHEIGHT
        break

        case SB_LINEUP:
            ny -= PROPTREEITEM_DEFHEIGHT
        break

        case SB_PAGEDOWN:
            ny += nHeight
        break

        case SB_PAGEUP:
            ny -= nHeight
        break

        case SB_THUMBTRACK:
            ny = nPos
        break

    ny = __min(__max(ny, si.nMin), si.nMax - nHeight)

    m_pProp.SetOriginOffset(ny)
    si.fMask = SIF_POS
    si.nPos = ny

    SetScrollInfo(SB_VERT, si, True)
    Invalidate()
    #	CWnd::OnVScroll(nSBCode, nPos, pScrollBar);

def SetPropOwner(self, pProp) -> None:
    m_pProp = pProp


def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL":
    pWnd = self

    pszCreateClass = AfxRegisterWndClass(CS_HREDRAW|CS_VREDRAW|CS_DBLCLKS, .LoadCursor(None, IDC_ARROW))

    return pWnd.Create(pszCreateClass, _T(""), dwStyle, rect, pParentWnd, nID)

def RecreateBackBuffer(self, cx, cy) -> None:
    if m_BackBufferSize.cx<cx or m_BackBufferSize.cy<cy:
        m_BackBufferSize = CSize(cx, cy)

        CWindowDC dc(None)

        nPlanes = dc.GetDeviceCaps(PLANES)
        nBitCount = dc.GetDeviceCaps(BITSPIXEL)

        m_BackBuffer.DeleteObject()
        if not m_BackBuffer.CreateBitmap(cx, cy, nPlanes, nBitCount, None):
            m_BackBufferSize.cx = 0
            m_BackBufferSize.cy = 0
def CheckVisibleFocus(self) -> None:
    ASSERT(m_pProp!=None)

    pItem: "CPropTreeItem" = None

    if (pItem = m_pProp.GetFocusedItem())==None:
        return

    if not m_pProp.IsItemVisible(pItem):
        if m_pProp.IsSingleSelection():
            pItem.Select(False)

        m_pProp.SetFocusedItem(None)
        m_pProp.SendNotify(PTN_SELCHANGE, None)

        Invalidate()


def UpdateResize(self) -> None:
    si: "SCROLLINFO" = None
    nHeight: "LONG" = None
    rc: "CRect" = None

    ASSERT(m_pProp!=None)

    GetClientRect(rc)
    nHeight = rc.Height() + 1

    ZeroMemory(si, len(SCROLLINFO))
    si.cbSize = len(SCROLLINFO)
    si.fMask = SIF_RANGE|SIF_PAGE
    si.nMin = 0
    si.nMax = m_pProp.GetRootItem().GetTotalHeight()
    si.nPage = nHeight

    if si.nPage>si.nMax:
        m_pProp.SetOriginOffset(0)

    SetScrollInfo(SB_VERT, si, True)

    # force set column for clipping
    m_pProp.SetColumn(m_pProp.GetColumn())
