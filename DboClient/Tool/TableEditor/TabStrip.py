# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TabStrip.py

Python module, lovingly hand-ported from `DboClient/Tool/TableEditor/TabStrip.cpp` (387 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from pch import *  # noqa: F403 (it is fine)
from TabStrip import *  # noqa: F403 (it is fine)
from Theme import *  # noqa: F403 (it is fine)

class Anonymous:  # namespace (namespaces are just classes if you squint)
    kArrowWidth = 24
    kTabPadding = 32
    kTabMinWidth = 70
    kTabMaxWidth = 220

def BEGIN_MESSAGE_MAP(arg0, arg1):
    def ON_WM_PAINT():
        def ON_WM_ERASEBKGND():
            def ON_WM_SIZE():
                def ON_WM_LBUTTONDOWN():
                    def ON_WM_RBUTTONDOWN():
                        def ON_WM_MOUSEMOVE():
                            def ON_WM_MOUSELEAVE():
                                def ON_WM_MOUSEWHEEL():
                                    def END_MESSAGE_MAP():

                                        def __init__(self):
                                            super().__init__()  # was a C++ initializer list: m_nCurSel(-1)
                                            def m_nHotIndex() -> ",":
                                                def m_nScrollOffset() -> ",":
                                                    def m_bTrackingMouse(false) -> ",":
                                                        pass  # TODO(snake): port the rest of this

def Create(self, pParentWnd, nID) -> "BOOL":
    strClass = AfxRegisterWndClass(CS_HREDRAW | CS_VREDRAW, .LoadCursor(None, IDC_ARROW), None, None)

    return CWnd.Create(strClass, _T(""), WS_CHILD | WS_VISIBLE, CRect(0, 0, 0, 0), pParentWnd, nID)

def AddTab(self, strText) -> "int":
    CClientDC dc(self)
    pOldFont = dc.SelectObject(afxGlobalData.fontRegular)
    sz = dc.GetTextExtent(strText)
    dc.SelectObject(pOldFont)

    item: "STabItem" = None
    item.strText = strText
    item.nWidth = sz.cx + kTabPadding
    if item.nWidth < kTabMinWidth:
        item.nWidth = kTabMinWidth
    if item.nWidth > kTabMaxWidth:
        item.nWidth = kTabMaxWidth

    m_aTabs.push_back(item)
    Invalidate()
    return m_aTabs.size() - 1

def DeleteAllTabs(self) -> None:
    m_aTabs.clear()
    m_nCurSel = -1
    m_nHotIndex = -1
    m_nScrollOffset = 0
    Invalidate()

def SetCurSel(self, nIndex) -> None:
    if nIndex < 0 or nIndex >= m_aTabs.size():
        return

    m_nCurSel = nIndex
    EnsureVisible(nIndex)
    Invalidate()

def NeedsScrolling(self) -> "bool":
    rc: "CRect" = None
    GetClientRect(rc)
    return GetContentWidth() > rc.Width()

def GetContentWidth(self) -> "int":
    nWidth = 0
    for i in range(0, m_aTabs.size()):
        nWidth += m_aTabs[i].nWidth
    return nWidth

def GetContentRect(self) -> "CRect":
    rc: "CRect" = None
    GetClientRect(rc)
    if NeedsScrolling():
        rc.left += kArrowWidth
        rc.right -= kArrowWidth
    return rc

def GetTabRect(self, nIndex) -> "CRect":
    contentRect = GetContentRect()

    x = contentRect.left - m_nScrollOffset
    for i in range(0, nIndex):
        x += m_aTabs[i].nWidth

    return CRect(x, contentRect.top, x + m_aTabs[nIndex].nWidth, contentRect.bottom)

def HitTest(self, ptClient) -> "int":
    contentRect = GetContentRect()
    if not contentRect.PtInRect(ptClient):
        return -1

    for i in range(0, m_aTabs.size()):
        if GetTabRect(i).PtInRect(ptClient):
            return i
    return -1

def ScrollBy(self, nDelta) -> None:
    contentRect = GetContentRect()
    nMaxScroll = GetContentWidth() - contentRect.Width()
    if nMaxScroll < 0:
        nMaxScroll = 0

    m_nScrollOffset += nDelta
    if m_nScrollOffset < 0:
        m_nScrollOffset = 0
    if m_nScrollOffset > nMaxScroll:
        m_nScrollOffset = nMaxScroll

    Invalidate()

def EnsureVisible(self, nIndex) -> None:
    if nIndex < 0 or nIndex >= m_aTabs.size():
        return

    contentRect = GetContentRect()

    x = 0
    for i in range(0, nIndex):
        x += m_aTabs[i].nWidth
    w = m_aTabs[nIndex].nWidth

    if x < m_nScrollOffset:
        m_nScrollOffset = x
    elif x + w > m_nScrollOffset + contentRect.Width():
        m_nScrollOffset = x + w - contentRect.Width()

    nMaxScroll = GetContentWidth() - contentRect.Width()
    if nMaxScroll < 0:
        nMaxScroll = 0
    if m_nScrollOffset < 0:
        m_nScrollOffset = 0
    if m_nScrollOffset > nMaxScroll:
        m_nScrollOffset = nMaxScroll

def OnEraseBkgnd(self, pDC) -> "BOOL":
    UNREFERENCED_PARAMETER(pDC)
    return True

def OnPaint(self) -> None:
    CPaintDC dc(self)

    rectClient: "CRect" = None
    GetClientRect(rectClient)
    dc.FillSolidRect(rectClient, Theme.Bg1)

    contentRect = GetContentRect()

    dc.SetBkMode(TRANSPARENT)
    pOldFont = dc.SelectObject(afxGlobalData.fontRegular)

    nClip = dc.SaveDC()
    dc.IntersectClipRect(contentRect)

    for i in range(0, m_aTabs.size()):
        rectTab = GetTabRect(i)
        if rectTab.right < contentRect.left or rectTab.left > contentRect.right:
            continue

        bSelected = (i == m_nCurSel)
        bHot = (i == m_nHotIndex)

        dc.FillSolidRect(rectTab, (bSelected or bHot) ? Theme.Bg2 : Theme.Bg1)
        dc.SetTextColor((bSelected or bHot) ? Theme.Text : Theme.TextMuted)
        dc.DrawText(m_aTabs[i].strText, rectTab, DT_CENTER | DT_VCENTER | DT_SINGLELINE | DT_END_ELLIPSIS)

        if bSelected:
            CRect rectAccent(rectTab.left, rectTab.bottom - 2, rectTab.right, rectTab.bottom)
            dc.FillSolidRect(rectAccent, Theme.Accent)

    dc.RestoreDC(nClip)

    if NeedsScrolling():
        CRect rectLeft(0, 0, kArrowWidth, rectClient.Height())
        CRect rectRight(rectClient.right - kArrowWidth, 0, rectClient.right, rectClient.Height())

        bCanScrollLeft = (m_nScrollOffset > 0)
        bCanScrollRight = (m_nScrollOffset < GetContentWidth() - contentRect.Width())

        dc.FillSolidRect(rectLeft, Theme.Bg2)
        dc.FillSolidRect(rectRight, Theme.Bg2)

        dc.SetTextColor(bCanScrollLeft ? Theme.Text : Theme.TextDisabled)
        dc.DrawText(_T("<"), rectLeft, DT_CENTER | DT_VCENTER | DT_SINGLELINE)

        dc.SetTextColor(bCanScrollRight ? Theme.Text : Theme.TextDisabled)
        dc.DrawText(_T(">"), rectRight, DT_CENTER | DT_VCENTER | DT_SINGLELINE)

    dc.SelectObject(pOldFont)

def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)

    contentRect = GetContentRect()
    nMaxScroll = GetContentWidth() - contentRect.Width()
    if nMaxScroll < 0:
        nMaxScroll = 0
    if m_nScrollOffset > nMaxScroll:
        m_nScrollOffset = nMaxScroll

    Invalidate()

def OnLButtonDown(self, nFlags, point) -> None:
    nHit = HitTest(point)
    if nHit >= 0:
        if nHit != m_nCurSel:
            m_nCurSel = nHit
            EnsureVisible(nHit)
            Invalidate()

            pParent = GetParent()
            if pParent:
                pParent.SendMessage(TBSTN_SELCHANGE, nHit, 0)
        return

    if NeedsScrolling():
        rectClient: "CRect" = None
        GetClientRect(rectClient)
        CRect rectLeft(0, 0, kArrowWidth, rectClient.Height())
        CRect rectRight(rectClient.right - kArrowWidth, 0, rectClient.right, rectClient.Height())

        if rectLeft.PtInRect(point):
            ScrollBy(-120)
            return
        if rectRight.PtInRect(point):
            ScrollBy(120)
            return

    CWnd.OnLButtonDown(nFlags, point)

def OnRButtonDown(self, nFlags, point) -> None:
    pParent = GetParent()
    if pParent:
        pParent.SendMessage(TBSTN_RCLICK, 0, 0)

    CWnd.OnRButtonDown(nFlags, point)

def OnMouseMove(self, nFlags, point) -> None:
    if not m_bTrackingMouse:
        tme = [ len(TRACKMOUSEEVENT) ]
        tme.dwFlags = TME_LEAVE
        tme.hwndTrack = GetSafeHwnd()
        _TrackMouseEvent(tme)
        m_bTrackingMouse = True

    nHit = HitTest(point)
    if nHit != m_nHotIndex:
        m_nHotIndex = nHit
        Invalidate()

    CWnd.OnMouseMove(nFlags, point)

def OnMouseLeave(self) -> None:
    m_bTrackingMouse = False
    if m_nHotIndex != -1:
        m_nHotIndex = -1
        Invalidate()

def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    UNREFERENCED_PARAMETER(nFlags)
    UNREFERENCED_PARAMETER(pt)

    if NeedsScrolling():
        ScrollBy(-zDelta / 2)
    return True
