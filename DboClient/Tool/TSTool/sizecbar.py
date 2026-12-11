# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/sizecbar.py

Python module, lovingly hand-ported from `DboClient/Tool/TSTool/sizecbar.cpp` (1367 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#///////////////////////////////////////////////////////////////////////
#
# CSizingControlBar            Version 2.42
#
# Created: Jan 24, 1998        Last Modified: Feb 10, 2000
#
# See the official site at www.datamekanix.com for documentation and
# the latest news.
#
#///////////////////////////////////////////////////////////////////////
# Copyright (C) 1998-2000 by Cristi Posea. All rights reserved.
#
# This code is free for personal and commercial use, providing this
# notice remains intact in the source files and all eventual changes are
# clearly marked with comments.
#
# You must obtain the author's consent before you can include this code
# in a software library.
#
# No warrantee of any kind, express or implied, is included with this
# software; use at your own risk, responsibility for damages (if any) to
# anyone resulting from the use of this software rests entirely with the
# user.
#
# Send bug reports, bug fixes, enhancements, requests, flames, etc. to
# cristi@datamekanix.com or post them at the message board at the site.
#
# The sources and a short version of the docs are also available at
# www.codeproject.com . Look for a "Docking Windows" section and check
# the version to be sure you get the latest one ;)
#
# Hint: These classes are intended to be used as base classes. Do not
# simply add your code to these file - instead create a new class
# derived from one of CSizingControlBarXX classes and put there what
# you need. See CMyBar classes in the demo projects for examples.
# Modify this file only to fix bugs, and don't forget to send me a copy.
#
#///////////////////////////////////////////////////////////////////////
#
# Acknowledgements:
#  o   Thanks to Harlan R. Seymour (harlan@harlanseymour.com) for his
#      continuous support during development of this code.
#  o   Thanks to Dundas Software (www.dundas.com) for the opportunity
#      to test this code on real-life applications.
#  o   Some ideas for the gripper came from the CToolBarEx flat toolbar
#      by Joerg Koenig (Joerg.Koenig@rhein-neckar.de). Thanks, Joerg!
#  o   Thanks to Robert Wolpow (wolpow@geocities.com) for the code on
#      which CDockContext based dialgonal resizing is based.
#  o   Thanks to the following people for various bug fixes and/or
#      enhancements: Chris Maunder, Jakawan Ratiwanich, Udo Schaefer,
#      Anatoly Ivasyuk.
#  o   And, of course, many thanks to all of you who used this code,
#      for the invaluable feedback I received.
#
#///////////////////////////////////////////////////////////////////////

# sizecbar.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from sizecbar import *  # noqa: F403 (it is fine)

# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////
# CSizingControlBar

def IMPLEMENT_DYNAMIC(arg0, baseCSizingControlBar): ...

def __init__(self):
    m_szMinHorz = CSize(33, 32)
    m_szMinVert = CSize(33, 32)
    m_szMinFloat = CSize(37, 32)
    m_szHorz = CSize(200, 200)
    m_szVert = CSize(200, 200)
    m_szFloat = CSize(200, 200)
    m_bTracking = False
    m_bKeepSize = False
    m_bParentSizing = False
    m_cxEdge = 5
    m_bDragShowContent = False
    m_nDockBarID = 0
    m_dwSCBStyle = 0

def __del__(self):
    pass  # TODO(snake): port the rest of this

def BEGIN_MESSAGE_MAP(arg0, baseCSizingControlBar):
    #{{AFX_MSG_MAP(CSizingControlBar)
    def ON_WM_CREATE():
        def ON_WM_PAINT():
            def ON_WM_NCPAINT():
                def ON_WM_NCCALCSIZE():
                    def ON_WM_WINDOWPOSCHANGING():
                        def ON_WM_CAPTURECHANGED():
                            def ON_WM_SETTINGCHANGE():
                                def ON_WM_LBUTTONUP():
                                    def ON_WM_MOUSEMOVE():
                                        def ON_WM_NCLBUTTONDOWN():
                                            def ON_WM_LBUTTONDOWN():
                                                def ON_WM_LBUTTONDBLCLK():
                                                    def ON_WM_RBUTTONDOWN():
                                                        def ON_WM_NCMOUSEMOVE():
                                                            def ON_WM_NCHITTEST():
                                                                def ON_WM_CLOSE():
                                                                    def ON_WM_SIZE():
                                                                        #}}AFX_MSG_MAP
                                                                        def ON_MESSAGE(arg0, arg1):
                                                                            def END_MESSAGE_MAP():

                                                                                # old creation method, still here for compatibility reasons
                                                                                def Create(self, lpszWindowName, pParentWnd, sizeDefault, bHasGripper, nID, dwStyle) -> "BOOL":
                                                                                    UNUSED_ALWAYS(bHasGripper)

                                                                                    m_szHorz = m_szVert = m_szFloat = sizeDefault
                                                                                    return Create(lpszWindowName, pParentWnd, nID, dwStyle)

# preffered creation method
def Create(self, lpszWindowName, pParentWnd, nID, dwStyle) -> "BOOL":
    # must have a parent
    ASSERT_VALID(pParentWnd)
    # cannot be both fixed and dynamic
    # (CBRS_SIZE_DYNAMIC is used for resizng when floating)
    ASSERT (not ((dwStyle & CBRS_SIZE_FIXED) and (dwStyle & CBRS_SIZE_DYNAMIC)))

    m_dwStyle = dwStyle & CBRS_ALL  # save the control bar styles

    # register and create the window - skip CControlBar::Create()
    wndclass = .AfxRegisterWndClass(CS_DBLCLKS, .LoadCursor(None, IDC_ARROW), .GetSysColorBrush(COLOR_BTNFACE), 0)

    dwStyle &= ~CBRS_ALL  # keep only the generic window styles
    dwStyle |= WS_CLIPCHILDREN  # prevents flashing
    if not CWnd.Create(wndclass, lpszWindowName, dwStyle, CRect(0, 0, 0, 0), pParentWnd, nID):
        return False

    return True

#///////////////////////////////////////////////////////////////////////
# CSizingControlBar operations
# #if defined(_SCB_REPLACE_MINIFRAME) && !defined(_SCB_MINIFRAME_CAPTION)
def EnableDocking(self, dwDockStyle) -> None:
    # must be CBRS_ALIGN_XXX or CBRS_FLOAT_MULTI only
    ASSERT((dwDockStyle & ~(CBRS_ALIGN_ANY|CBRS_FLOAT_MULTI)) == 0)
    # cannot have the CBRS_FLOAT_MULTI style
    ASSERT((dwDockStyle & CBRS_FLOAT_MULTI) == 0)
    # the bar must have CBRS_SIZE_DYNAMIC style
    ASSERT((m_dwStyle & CBRS_SIZE_DYNAMIC) != 0)

    m_dwDockStyle = dwDockStyle
    if m_pDockContext == None:
        m_pDockContext = CSCBDockContext(self)

    # permanently wire the bar's owner to its current parent
    if m_hWndOwner == None:
        m_hWndOwner = .GetParent(m_hWnd)
# #endif

#///////////////////////////////////////////////////////////////////////
# CSizingControlBar message handlers

def OnCreate(self, lpCreateStruct) -> "int":
    if baseCSizingControlBar.OnCreate(lpCreateStruct) == -1:
        return -1

    # query SPI_GETDRAGFULLWINDOWS system parameter
    # OnSettingChange() will update m_bDragShowContent
    m_bDragShowContent = False
    .SystemParametersInfo(SPI_GETDRAGFULLWINDOWS, 0, m_bDragShowContent, 0)

    # uncomment this line if you want raised borders
    #    m_dwSCBStyle |= SCBS_SHOWEDGES;

    return 0


def OnSetText(self, wParam, lParam) -> "LRESULT":
    UNUSED_ALWAYS(wParam)

    lResult = CWnd.Default()

    if IsFloating() and GetParentFrame().IsKindOf(RUNTIME_CLASS(CMiniDockFrameWnd)):
        m_pDockBar.SetWindowText(lParam)  # update dockbar
        GetParentFrame().DelayRecalcLayout()  # refresh miniframe

    return lResult

def IsFloating(self) -> "BOOL":
    return not IsHorzDocked() and not IsVertDocked()

def IsHorzDocked(self) -> "BOOL":
    return (m_nDockBarID == AFX_IDW_DOCKBAR_TOP or m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM)

def IsVertDocked(self) -> "BOOL":
    return (m_nDockBarID == AFX_IDW_DOCKBAR_LEFT or m_nDockBarID == AFX_IDW_DOCKBAR_RIGHT)

def IsSideTracking(self) -> "BOOL":
    # don't call this when not tracking
    ASSERT(m_bTracking and not IsFloating())

    return (m_htEdge == HTLEFT or m_htEdge == HTRIGHT) ?
    IsHorzDocked() : IsVertDocked()

def CalcFixedLayout(self, bStretch, bHorz) -> "CSize":
    if bStretch:  # the bar is stretched (is not the child of a dockbar)
        if bHorz:
            return CSize(32767, m_szHorz.cy)
    else:
        return CSize(m_szVert.cx, 32767)

    # dirty cast - we need access to protected CDockBar members
    pDockBar = m_pDockBar

    # force imediate RecalcDelayShow() for all sizing bars on the row
    # with delayShow/delayHide flags set to avoid IsVisible() problems
    arrSCBars: "CSCBArray" = None
    GetRowSizingBars(arrSCBars)
    layout: "AFX_SIZEPARENTPARAMS" = None
    layout.hDWP = pDockBar.m_bLayoutQuery ?
    None : .BeginDeferWindowPos(arrSCBars.GetSize())
    for i in range(0, arrSCBars.GetSize()):
        if arrSCBars[i].m_nStateFlags & (delayHide|delayShow):
            arrSCBars[i].RecalcDelayShow(layout)
    if layout.hDWP != None:
        .EndDeferWindowPos(layout.hDWP)

    # get available length
    rc = pDockBar.m_rectLayout
    if rc.IsRectEmpty():
        m_pDockSite.GetClientRect(rc)
    nLengthTotal = bHorz ? rc.Width() + 2 : rc.Height() - 2

    if IsVisible() and not IsFloating() and m_bParentSizing and arrSCBars[0] == self:
        if NegotiateSpace(nLengthTotal, (bHorz != False)):
            AlignControlBars()

    m_bParentSizing = False

    if bHorz:
        return CSize(max(m_szMinHorz.cx, m_szHorz.cx), max(m_szMinHorz.cy, m_szHorz.cy))

    return CSize(max(m_szMinVert.cx, m_szVert.cx), max(m_szMinVert.cy, m_szVert.cy))

def CalcDynamicLayout(self, nLength, dwMode) -> "CSize":
    if dwMode & (LM_HORZDOCK | LM_VERTDOCK):  # docked ?
        if nLength == -1:
            m_bParentSizing = True

        return baseCSizingControlBar.CalcDynamicLayout(nLength, dwMode)

    if dwMode & LM_MRUWIDTH:
        return m_szFloat
    if dwMode & LM_COMMIT:  # already committed
        return m_szFloat

    # #ifndef _SCB_REPLACE_MINIFRAME
    # check for dialgonal resizing hit test
    nHitTest = m_pDockContext.m_nHitTest
    if IsFloating() and (nHitTest == HTTOPLEFT or nHitTest == HTBOTTOMLEFT or nHitTest == HTTOPRIGHT or nHitTest == HTBOTTOMRIGHT):
        ptCursor: "CPoint" = None
        .GetCursorPos(ptCursor)

        CRect rFrame, rBar
        GetParentFrame().GetWindowRect(rFrame)
        GetWindowRect(rBar)

        if nHitTest == HTTOPLEFT or nHitTest == HTBOTTOMLEFT:
            m_szFloat.cx = rFrame.left + rBar.Width() - ptCursor.x
            m_pDockContext.m_rectFrameDragHorz.left =
            min(ptCursor.x, rFrame.left + rBar.Width() - m_szMinFloat.cx)

        if nHitTest == HTTOPLEFT or nHitTest == HTTOPRIGHT:
            m_szFloat.cy = rFrame.top + rBar.Height() - ptCursor.y
            m_pDockContext.m_rectFrameDragHorz.top =
            min(ptCursor.y, rFrame.top + rBar.Height() - m_szMinFloat.cy)

        if nHitTest == HTTOPRIGHT or nHitTest == HTBOTTOMRIGHT:
            m_szFloat.cx = rBar.Width() + ptCursor.x - rFrame.right

        if nHitTest == HTBOTTOMLEFT or nHitTest == HTBOTTOMRIGHT:
            m_szFloat.cy = rBar.Height() + ptCursor.y - rFrame.bottom
    else:
        # #endif //_SCB_REPLACE_MINIFRAME
        ((dwMode & LM_LENGTHY) ? m_szFloat.cy : m_szFloat.cx) = nLength

    m_szFloat.cx = max(m_szFloat.cx, m_szMinFloat.cx)
    m_szFloat.cy = max(m_szFloat.cy, m_szMinFloat.cy)

    return m_szFloat

def OnWindowPosChanging(self, lpwndpos) -> None:
    # force non-client recalc if moved or resized
    lpwndpos.flags |= SWP_FRAMECHANGED

    baseCSizingControlBar.OnWindowPosChanging(lpwndpos)

    # find on which side are we docked
    m_nDockBarID = GetParent().GetDlgCtrlID()

    if not IsFloating():
        if lpwndpos.flags & SWP_SHOWWINDOW:
            m_bKeepSize = True

#///////////////////////////////////////////////////////////////////////
# Mouse Handling
#
def OnLButtonDown(self, nFlags, point) -> None:
    if m_pDockBar != None:
        # start the drag
        ASSERT(m_pDockContext != None)
        ClientToScreen(point)
        m_pDockContext.StartDrag(point)
    else:
        CWnd.OnLButtonDown(nFlags, point)

def OnLButtonDblClk(self, nFlags, point) -> None:
    if m_pDockBar != None:
        # toggle docking
        ASSERT(m_pDockContext != None)
        m_pDockContext.ToggleDocking()
    else:
        CWnd.OnLButtonDblClk(nFlags, point)

def OnNcLButtonDown(self, nHitTest, point) -> None:
    UNUSED_ALWAYS(point)

    if m_bTracking or IsFloating():
        return

    if (nHitTest >= HTSIZEFIRST) and (nHitTest <= HTSIZELAST):
        StartTracking(nHitTest)  # sizing edge hit

def OnLButtonUp(self, nFlags, point) -> None:
    if m_bTracking:
        StopTracking()

    baseCSizingControlBar.OnLButtonUp(nFlags, point)

def OnRButtonDown(self, nFlags, point) -> None:
    if m_bTracking:
        StopTracking()

    baseCSizingControlBar.OnRButtonDown(nFlags, point)

def OnMouseMove(self, nFlags, point) -> None:
    if m_bTracking:
        OnTrackUpdateSize(point)

    baseCSizingControlBar.OnMouseMove(nFlags, point)

def OnCaptureChanged(self, pWnd) -> None:
    if m_bTracking and (pWnd != self):
        StopTracking()

    baseCSizingControlBar.OnCaptureChanged(pWnd)

def OnNcCalcSize(self, bCalcValidRects, lpncsp) -> None:
    UNUSED_ALWAYS(bCalcValidRects)

    # #ifndef _SCB_REPLACE_MINIFRAME
    # Enable diagonal resizing for floating miniframe
    if IsFloating():
        pFrame = GetParentFrame()
        if pFrame != None and pFrame.IsKindOf(RUNTIME_CLASS(CMiniFrameWnd)):
            dwStyle = .GetWindowLong(pFrame.m_hWnd, GWL_STYLE)
            if (dwStyle & MFS_4THICKFRAME) != 0:
                pFrame.ModifyStyle(MFS_4THICKFRAME, 0)  # clear
                GetParent().ModifyStyle(0, WS_CLIPCHILDREN)
    # #endif _SCB_REPLACE_MINIFRAME

    # compute the the client area
    m_dwSCBStyle &= ~SCBS_EDGEALL

    if not IsFloating() and m_pDockBar != None:
        arrSCBars: "CSCBArray" = None
        GetRowSizingBars(arrSCBars)

        for i in range(0, arrSCBars.GetSize()):
            if arrSCBars[i] == self:
                if i > 0:
                    m_dwSCBStyle |= IsHorzDocked() ?
                SCBS_EDGELEFT : SCBS_EDGETOP
                if i < arrSCBars.GetSize() - 1:
                    m_dwSCBStyle |= IsHorzDocked() ?
                SCBS_EDGERIGHT : SCBS_EDGEBOTTOM

    NcCalcClient(lpncsp.rgrc[0], m_nDockBarID)

def NcCalcClient(self, pRc, nDockBarID) -> None:
    CRect rc(pRc)

    rc.DeflateRect(3, 5, 3, 3)
    if nDockBarID != AFX_IDW_DOCKBAR_FLOAT:
        rc.DeflateRect(2, 0, 2, 2)

    match nDockBarID:
        case AFX_IDW_DOCKBAR_TOP:
            m_dwSCBStyle |= SCBS_EDGEBOTTOM
        break
        case AFX_IDW_DOCKBAR_BOTTOM:
            m_dwSCBStyle |= SCBS_EDGETOP
        break
        case AFX_IDW_DOCKBAR_LEFT:
            m_dwSCBStyle |= SCBS_EDGERIGHT
        break
        case AFX_IDW_DOCKBAR_RIGHT:
            m_dwSCBStyle |= SCBS_EDGELEFT
        break

    # make room for edges only if they will be painted
    if m_dwSCBStyle & SCBS_SHOWEDGES:
        rc.DeflateRect( (m_dwSCBStyle & SCBS_EDGELEFT) ? m_cxEdge : 0, (m_dwSCBStyle & SCBS_EDGETOP) ? m_cxEdge : 0, (m_dwSCBStyle & SCBS_EDGERIGHT) ? m_cxEdge : 0, (m_dwSCBStyle & SCBS_EDGEBOTTOM) ? m_cxEdge : 0)

    *pRc = rc

def OnNcPaint(self) -> None:
    # get window DC that is clipped to the non-client area
    CWindowDC dc(self)

    CRect rcClient, rcBar
    GetClientRect(rcClient)
    ClientToScreen(rcClient)
    GetWindowRect(rcBar)
    rcClient.OffsetRect(-rcBar.TopLeft())
    rcBar.OffsetRect(-rcBar.TopLeft())

    mdc: "CDC" = None
    mdc.CreateCompatibleDC(dc)

    bm: "CBitmap" = None
    bm.CreateCompatibleBitmap(dc, rcBar.Width(), rcBar.Height())
    pOldBm = mdc.SelectObject(bm)

    # client area is not our bussiness :)
    dc.ExcludeClipRect(rcClient)

    # draw borders in non-client area
    rcDraw = rcBar
    DrawBorders(mdc, rcDraw)

    # erase parts not drawn
    mdc.IntersectClipRect(rcDraw)

    # erase the NC background
    mdc.FillRect(rcDraw, CBrush.FromHandle(GetClassLongPtr(m_hWnd, GCLP_HBRBACKGROUND)))

    if m_dwSCBStyle & SCBS_SHOWEDGES:
        rcEdge: "CRect" = None  # paint the sizing edges
        for i in range(0, 4):
            if GetEdgeRect(rcBar, GetEdgeHTCode(i), rcEdge):
                mdc.Draw3dRect(rcEdge, .GetSysColor(COLOR_BTNHIGHLIGHT), .GetSysColor(COLOR_BTNSHADOW))

    NcPaintGripper(mdc, rcClient)

    dc.BitBlt(0, 0, rcBar.Width(), rcBar.Height(), mdc, 0, 0, SRCCOPY)

    ReleaseDC(dc)

    mdc.SelectObject(pOldBm)
    bm.DeleteObject()
    mdc.DeleteDC()

def NcPaintGripper(self, pDC, rcClient) -> None:
    UNUSED_ALWAYS(pDC)
    UNUSED_ALWAYS(rcClient)

def OnPaint(self) -> None:
    # overridden to skip border painting based on clientrect
    CPaintDC dc(self)

def OnNcHitTest(self, point) -> "LRESULT":
    CRect rcBar, rcEdge
    GetWindowRect(rcBar)

    if not IsFloating():
        for i in range(0, 4):
            if GetEdgeRect(rcBar, GetEdgeHTCode(i), rcEdge):
                if rcEdge.PtInRect(point):
                    return GetEdgeHTCode(i)

    return HTCLIENT

def OnSettingChange(self, uFlags, lpszSection) -> None:
    baseCSizingControlBar.OnSettingChange(uFlags, lpszSection)

    m_bDragShowContent = False
    .SystemParametersInfo(SPI_GETDRAGFULLWINDOWS, 0, m_bDragShowContent, 0)

def OnSize(self, nType, cx, cy) -> None:
    UNUSED_ALWAYS(nType)

    if (m_dwSCBStyle & SCBS_SIZECHILD) != 0:
        # automatic child resizing - only one child is allowed
        pWnd = GetWindow(GW_CHILD)
        if pWnd != None:
            pWnd.MoveWindow(0, 0, cx, cy)
            ASSERT(pWnd.GetWindow(GW_HWNDNEXT) == None)

def OnClose(self) -> None:
    pass  # TODO(snake): port the rest of this
    # do nothing: protection against accidentally destruction by the
    #   child control (i.e. if user hits Esc in a child editctrl)

#///////////////////////////////////////////////////////////////////////
# CSizingControlBar implementation helpers

def StartTracking(self, nHitTest) -> None:
    SetCapture()

    # make sure no updates are pending
    if not m_bDragShowContent:
        RedrawWindow(None, None, RDW_ALLCHILDREN | RDW_UPDATENOW)

    bHorz = IsHorzDocked()

    m_szOld = bHorz ? m_szHorz : m_szVert

    rc: "CRect" = None
    GetWindowRect(rc)
    rcEdge: "CRect" = None
    VERIFY(GetEdgeRect(rc, nHitTest, rcEdge))
    m_ptOld = rcEdge.CenterPoint()

    m_htEdge = nHitTest
    m_bTracking = True

    arrSCBars: "CSCBArray" = None
    GetRowSizingBars(arrSCBars)

    # compute the minsize as the max minsize of the sizing bars on row
    m_szMinT = bHorz ? m_szMinHorz : m_szMinVert
    for i in range(0, arrSCBars.GetSize()):
        if bHorz:
            m_szMinT.cy = max(m_szMinT.cy, arrSCBars[i].m_szMinHorz.cy)
    else:
        m_szMinT.cx = max(m_szMinT.cx, arrSCBars[i].m_szMinVert.cx)

    m_szMaxT = m_szOld
    if not IsSideTracking():
        # the control bar cannot grow with more than the size of
        # remaining client area of the mainframe
        m_pDockSite.RepositionBars(0, 0xFFFF, AFX_IDW_PANE_FIRST, reposQuery, rc, None, True)
        m_szMaxT += rc.Size() - CSize(4, 4)
    else:
        # side tracking: max size is the actual size plus the amount
        # the neighbour bar can be decreased to reach its minsize
        i: "int" = None
        for i in range(0, arrSCBars.GetSize()):
            if (arrSCBars[i] == self) break

        pBar = arrSCBars[i+((m_htEdge == HTTOP or m_htEdge == HTLEFT) ? -1 : 1)]

        m_szMaxT += (bHorz ? pBar.m_szHorz : pBar.m_szVert) -
        CSize(pBar.m_szMinHorz.cx, pBar.m_szMinVert.cy)

    OnTrackInvertTracker()  # draw tracker

def StopTracking(self) -> None:
    OnTrackInvertTracker()  # erase tracker

    m_bTracking = False
    ReleaseCapture()

    m_pDockSite.DelayRecalcLayout()

def OnTrackUpdateSize(self, point) -> None:
    ASSERT(not IsFloating())

    pt = point
    ClientToScreen(pt)
    szDelta = pt - m_ptOld

    sizeNew = m_szOld
    match m_htEdge:
        case HTLEFT:
            sizeNew -= CSize(szDelta.cx, 0)
            break
        case HTTOP:
            sizeNew -= CSize(0, szDelta.cy)
            break
        case HTRIGHT:
            sizeNew += CSize(szDelta.cx, 0)
            break
        case HTBOTTOM:
            sizeNew += CSize(0, szDelta.cy)
            break

    # enforce the limits
    sizeNew.cx = max(m_szMinT.cx, min(m_szMaxT.cx, sizeNew.cx))
    sizeNew.cy = max(m_szMinT.cy, min(m_szMaxT.cy, sizeNew.cy))

    bHorz = IsHorzDocked()
    szDelta = sizeNew - (bHorz ? m_szHorz : m_szVert)

    if szDelta == CSize(0, 0):
        return  # no size change

    OnTrackInvertTracker()  # erase tracker

    (bHorz ? m_szHorz : m_szVert) = sizeNew  # save the new size

    arrSCBars: "CSCBArray" = None
    GetRowSizingBars(arrSCBars)

    for i in range(0, arrSCBars.GetSize()):
        if not IsSideTracking():
            pBar = arrSCBars[i]
            (bHorz ? pBar.m_szHorz.cy : pBar.m_szVert.cx) =
            bHorz ? sizeNew.cy : sizeNew.cx
    else:
        if arrSCBars[i] != self:
            continue

        pBar = arrSCBars[i +
        ((m_htEdge == HTTOP or m_htEdge == HTLEFT) ? -1 : 1)]

        (bHorz ? pBar.m_szHorz.cx : pBar.m_szVert.cy) -=
        bHorz ? szDelta.cx : szDelta.cy

    OnTrackInvertTracker()  # redraw tracker at new pos

    if m_bDragShowContent:
        m_pDockSite.DelayRecalcLayout()

def OnTrackInvertTracker(self) -> None:
    ASSERT(m_bTracking)

    if m_bDragShowContent:
        return  # don't show tracker if DragFullWindows is on

    bHorz = IsHorzDocked()
    CRect rc, rcBar, rcDock, rcFrame
    GetWindowRect(rcBar)
    m_pDockBar.GetWindowRect(rcDock)
    m_pDockSite.GetWindowRect(rcFrame)
    VERIFY(GetEdgeRect(rcBar, m_htEdge, rc))
    if not IsSideTracking():
        rc = bHorz ?
    def CRect(left, top, right, bottom):
        CRect(rc.left, rcDock.top + 1, rc.right, rcDock.bottom - 1)

    rc.OffsetRect(-rcFrame.TopLeft())

    sizeNew = bHorz ? m_szHorz : m_szVert
    sizeDelta = sizeNew - m_szOld
    if m_nDockBarID == AFX_IDW_DOCKBAR_LEFT and m_htEdge == HTTOP or m_nDockBarID == AFX_IDW_DOCKBAR_RIGHT and m_htEdge != HTBOTTOM or m_nDockBarID == AFX_IDW_DOCKBAR_TOP and m_htEdge == HTLEFT or m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM and m_htEdge != HTRIGHT:
        sizeDelta = -sizeDelta
    rc.OffsetRect(sizeDelta)

    pDC = m_pDockSite.GetDCEx(None, DCX_WINDOW | DCX_CACHE | DCX_LOCKWINDOWUPDATE)
    pBrush = CDC.GetHalftoneBrush()
    pBrushOld = pDC.SelectObject(pBrush)

    pDC.PatBlt(rc.left, rc.top, rc.Width(), rc.Height(), PATINVERT)

    pDC.SelectObject(pBrushOld)
    m_pDockSite.ReleaseDC(pDC)

def GetEdgeRect(self, rcWnd, nHitTest, rcEdge) -> "BOOL":
    rcEdge = rcWnd
    if m_dwSCBStyle & SCBS_SHOWEDGES:
        rcEdge.DeflateRect(1, 1)
    bHorz = IsHorzDocked()

    match nHitTest:
        case HTLEFT:
            if not (m_dwSCBStyle & SCBS_EDGELEFT):
                return False
        rcEdge.right = rcEdge.left + m_cxEdge
        rcEdge.DeflateRect(0, bHorz ? m_cxEdge: 0)
        break
        case HTTOP:
            if not (m_dwSCBStyle & SCBS_EDGETOP):
                return False
        rcEdge.bottom = rcEdge.top + m_cxEdge
        rcEdge.DeflateRect(bHorz ? 0 : m_cxEdge, 0)
        break
        case HTRIGHT:
            if not (m_dwSCBStyle & SCBS_EDGERIGHT):
                return False
        rcEdge.left = rcEdge.right - m_cxEdge
        rcEdge.DeflateRect(0, bHorz ? m_cxEdge: 0)
        break
        case HTBOTTOM:
            if not (m_dwSCBStyle & SCBS_EDGEBOTTOM):
                return False
        rcEdge.top = rcEdge.bottom - m_cxEdge
        rcEdge.DeflateRect(bHorz ? 0 : m_cxEdge, 0)
        break
        case _:
            ASSERT(False)  # invalid hit test code
    return True

def GetEdgeHTCode(self, nEdge) -> "UINT":
    if nEdge == 0:
        return HTLEFT
    if nEdge == 1:
        return HTTOP
    if nEdge == 2:
        return HTRIGHT
    if nEdge == 3:
        return HTBOTTOM
    ASSERT(False)  # invalid edge code
    return HTNOWHERE

def GetRowInfo(self, nFirst, nLast, nThis) -> None:
    ASSERT_VALID(m_pDockBar)  # verify bounds

    nThis = m_pDockBar.FindBar(self)
    ASSERT(nThis != -1)

    int i, nBars = m_pDockBar.m_arrBars.GetSize()

    # find the first and the last bar in row
    while True:  # was: for(nFirst = -1, i = nThis - 1; i >= 0 && nFirst == -1; i--)  TODO(snake): figure out what this loop does
        if m_pDockBar.m_arrBars[i] == None:
            nFirst = i + 1
    while True:  # was: for(nLast = -1, i = nThis + 1; i < nBars && nLast == -1; i++)  TODO(snake): figure out what this loop does
        if m_pDockBar.m_arrBars[i] == None:
            nLast = i - 1

    ASSERT((nLast != -1) and (nFirst != -1))

def GetRowSizingBars(self, arrSCBars) -> None:
    arrSCBars.RemoveAll()

    int nFirst, nLast, nThis
    GetRowInfo(nFirst, nLast, nThis)

    for i in range(nFirst, nLast + 1):
        CSizingControlBar* pBar =
        m_pDockBar.m_arrBars[i]
        if HIWORD(pBar) == 0:  # placeholder
            continue
        if not pBar.IsVisible():
            continue
        if pBar.IsKindOf(RUNTIME_CLASS(CSizingControlBar)):
            arrSCBars.Add(pBar)

def NegotiateSpace(self, nLengthTotal, bHorz) -> "BOOL":
    ASSERT(bHorz == IsHorzDocked())

    i: "int" = None
    int nFirst, nLast, nThis
    GetRowInfo(nFirst, nLast, nThis)

    nLengthAvail = nLengthTotal
    nLengthActual = 0
    nLengthMin = 2
    nWidthMax = 0
    pBar: "CSizingControlBar" = None

    for i in range(nFirst, nLast + 1):
        pBar = m_pDockBar.m_arrBars[i]
        if HIWORD(pBar) == 0:  # placeholder
            continue
        if not pBar.IsVisible():
            continue
        BOOL bIsSizingBar =
        pBar.IsKindOf(RUNTIME_CLASS(CSizingControlBar))

        nLengthBar: "int" = None  # minimum length of the bar
        if bIsSizingBar:
            nLengthBar = bHorz ? pBar.m_szMinHorz.cx - 2 :
                pass  # TODO(snake): port the rest of this
        pBar.m_szMinVert.cy - 2
        else:
            rcBar: "CRect" = None
            pBar.GetWindowRect(rcBar)
            nLengthBar = bHorz ? rcBar.Width() - 2 : rcBar.Height() - 2

        nLengthMin += nLengthBar
        if nLengthMin > nLengthTotal:
            # split the row after fixed bar
            if i < nThis:
                m_pDockBar.m_arrBars.InsertAt(i + 1, None)
                return False

            # only this sizebar remains on the row, adjust it to minsize
            if i == nThis:
                if bHorz:
                    m_szHorz.cx = m_szMinHorz.cx
                else:
                    m_szVert.cy = m_szMinVert.cy

                return True  # the dockbar will split the row for us

            # we have enough bars - go negotiate with them
            m_pDockBar.m_arrBars.InsertAt(i, None)
            nLast = i - 1
            break

        if bIsSizingBar:
            nLengthActual += bHorz ? pBar.m_szHorz.cx - 2 :
                pass  # TODO(snake): port the rest of this
            pBar.m_szVert.cy - 2
            nWidthMax = max(nWidthMax, bHorz ? pBar.m_szHorz.cy : pBar.m_szVert.cx)
        else:
            nLengthAvail -= nLengthBar

    arrSCBars: "CSCBArray" = None
    GetRowSizingBars(arrSCBars)
    nNumBars = arrSCBars.GetSize()
    nDelta = nLengthAvail - nLengthActual

    # return faster when there is only one sizing bar per row (this one)
    if nNumBars == 1:
        ASSERT(arrSCBars[0] == self)

        if nDelta != 0:
            m_bKeepSize = False
            (bHorz ? m_szHorz.cx : m_szVert.cy) += nDelta

        return True

    # make all the bars the same width
    for i in range(0, nNumBars):
        if bHorz:
            arrSCBars[i].m_szHorz.cy = nWidthMax
    else:
        arrSCBars[i].m_szVert.cx = nWidthMax

    # distribute the difference between the bars,
    # but don't shrink them below their minsizes
    while nDelta != 0:
        nDeltaOld = nDelta
        for i in range(0, nNumBars):
            pBar = arrSCBars[i]
            nLMin = bHorz ?
            pBar.m_szMinHorz.cx : pBar.m_szMinVert.cy
            nL = bHorz ? pBar.m_szHorz.cx : pBar.m_szVert.cy

            if (nL == nLMin) and (nDelta < 0) or pBar.m_bKeepSize:
                continue

            # sign of nDelta
            nDelta2 = (nDelta == 0) ? 0 : ((nDelta < 0) ? -1 : 1)

            (bHorz ? pBar.m_szHorz.cx : pBar.m_szVert.cy) += nDelta2
            nDelta -= nDelta2
            if nDelta == 0:
                break
        # clear m_bKeepSize flags
        if (nDeltaOld == nDelta) or (nDelta == 0):
            for i in range(0, nNumBars):
                arrSCBars[i].m_bKeepSize = False

    return True

def AlignControlBars(self) -> None:
    int nFirst, nLast, nThis
    GetRowInfo(nFirst, nLast, nThis)

    bHorz = IsHorzDocked()
    bNeedRecalc = False
    nAlign = bHorz ? -2 : 0

    CRect rc, rcDock
    m_pDockBar.GetWindowRect(rcDock)

    for i in range(nFirst, nLast + 1):
        CSizingControlBar* pBar =
        m_pDockBar.m_arrBars[i]
        if HIWORD(pBar) == 0:  # placeholder
            continue
        if not pBar.IsVisible():
            continue

        pBar.GetWindowRect(rc)
        rc.OffsetRect(-rcDock.TopLeft())

        if pBar.IsKindOf(RUNTIME_CLASS(CSizingControlBar)):
            rc = CRect(rc.TopLeft(), bHorz ? pBar.m_szHorz : pBar.m_szVert)

        if (bHorz ? rc.left : rc.top) != nAlign:
            if not bHorz:
                rc.OffsetRect(0, nAlign - rc.top - 2)
            elif m_nDockBarID == AFX_IDW_DOCKBAR_TOP:
                rc.OffsetRect(nAlign - rc.left, -2)
            else:
                rc.OffsetRect(nAlign - rc.left, 0)
            pBar.MoveWindow(rc)
            bNeedRecalc = True
        nAlign += (bHorz ? rc.Width() : rc.Height()) - 2

    if bNeedRecalc:
        m_pDockSite.DelayRecalcLayout()

def OnUpdateCmdUI(self, pTarget, bDisableIfNoHndler) -> None:
    UNUSED_ALWAYS(bDisableIfNoHndler)
    UNUSED_ALWAYS(pTarget)

def LoadState(self, lpszProfileName) -> None:
    ASSERT_VALID(self)
    ASSERT(GetSafeHwnd())  # must be called after Create()

    # #if defined(_SCB_REPLACE_MINIFRAME) && !defined(_SCB_MINIFRAME_CAPTION)
    # compensate the caption miscalculation in CFrameWnd::SetDockState()
    state: "CDockState" = None
    state.LoadState(lpszProfileName)

    nID = GetDlgCtrlID()
    for i in range(0, state.m_arrBarInfo.GetSize()):
        pInfo = state.m_arrBarInfo[i]
        ASSERT(pInfo != None)
        if not pInfo.m_bFloating:
            continue

        # this is a floating dockbar - check the ID array
        for j in range(0, pInfo.m_arrBarID.GetSize()):
            if pInfo.m_arrBarID[j] == nID:
                # found this bar - offset origin and save settings
                pInfo.m_pointPos.x += 1
                pInfo.m_pointPos.y +=
                .GetSystemMetrics(SM_CYSMCAPTION) + 1
                pInfo.SaveState(lpszProfileName, i)
    # #endif //_SCB_REPLACE_MINIFRAME && !_SCB_MINIFRAME_CAPTION

    pApp = AfxGetApp()

    szSection = [None] * 256  # was TCHAR[256]
    wsprintf(szSection, _T("%s-SCBar-%d"), lpszProfileName, GetDlgCtrlID())

    m_szHorz.cx = max(m_szMinHorz.cx, pApp.GetProfileInt( szSection, _T("sizeHorzCX"), m_szHorz.cx))
    m_szHorz.cy = max(m_szMinHorz.cy, pApp.GetProfileInt( szSection, _T("sizeHorzCY"), m_szHorz.cy))

    m_szVert.cx = max(m_szMinVert.cx, pApp.GetProfileInt( szSection, _T("sizeVertCX"), m_szVert.cx))
    m_szVert.cy = max(m_szMinVert.cy, pApp.GetProfileInt( szSection, _T("sizeVertCY"), m_szVert.cy))

    m_szFloat.cx = max(m_szMinFloat.cx, pApp.GetProfileInt( szSection, _T("sizeFloatCX"), m_szFloat.cx))
    m_szFloat.cy = max(m_szMinFloat.cy, pApp.GetProfileInt( szSection, _T("sizeFloatCY"), m_szFloat.cy))

def SaveState(self, lpszProfileName) -> None:
    # place your SaveState or GlobalSaveState call in
    # CMainFrame's OnClose() or DestroyWindow(), not in OnDestroy()
    ASSERT_VALID(self)
    ASSERT(GetSafeHwnd())

    pApp = AfxGetApp()

    szSection = [None] * 256  # was TCHAR[256]
    wsprintf(szSection, _T("%s-SCBar-%d"), lpszProfileName, GetDlgCtrlID())

    pApp.WriteProfileInt(szSection, _T("sizeHorzCX"), m_szHorz.cx)
    pApp.WriteProfileInt(szSection, _T("sizeHorzCY"), m_szHorz.cy)

    pApp.WriteProfileInt(szSection, _T("sizeVertCX"), m_szVert.cx)
    pApp.WriteProfileInt(szSection, _T("sizeVertCY"), m_szVert.cy)

    pApp.WriteProfileInt(szSection, _T("sizeFloatCX"), m_szFloat.cx)
    pApp.WriteProfileInt(szSection, _T("sizeFloatCY"), m_szFloat.cy)

def GlobalLoadState(self, pFrame, lpszProfileName) -> None:
    pos = pFrame.m_listControlBars.GetHeadPosition()
    while pos != None:
        CSizingControlBar* pBar =
        pFrame.m_listControlBars.GetNext(pos)
        ASSERT(pBar != None)
        if pBar.IsKindOf(RUNTIME_CLASS(CSizingControlBar)):
            pBar.LoadState(lpszProfileName)

def GlobalSaveState(self, pFrame, lpszProfileName) -> None:
    pos = pFrame.m_listControlBars.GetHeadPosition()
    while pos != None:
        CSizingControlBar* pBar =
        pFrame.m_listControlBars.GetNext(pos)
        ASSERT(pBar != None)
        if pBar.IsKindOf(RUNTIME_CLASS(CSizingControlBar)):
            pBar.SaveState(lpszProfileName)

# #ifdef _SCB_REPLACE_MINIFRAME
# #ifndef _SCB_MINIFRAME_CAPTION
#///////////////////////////////////////////////////////////////////////////
# CSCBDockContext Drag Operations

def AdjustRectangle(rect, pt) -> None:
    nXOffset = (pt.x < rect.left) ? (pt.x - rect.left) :
        pass  # TODO(snake): port the rest of this
    (pt.x > rect.right) ? (pt.x - rect.right) : 0
    nYOffset = (pt.y < rect.top) ? (pt.y - rect.top) :
        pass  # TODO(snake): port the rest of this
    (pt.y > rect.bottom) ? (pt.y - rect.bottom) : 0
    rect.OffsetRect(nXOffset, nYOffset)

def StartDrag(self, pt) -> None:
    ASSERT_VALID(m_pBar)
    m_bDragging = True

    InitLoop()

    ASSERT((m_pBar.m_dwStyle & CBRS_SIZE_DYNAMIC) != 0)

    # get true bar size (including borders)
    rect: "CRect" = None
    m_pBar.GetWindowRect(rect)
    m_ptLast = pt
    sizeHorz = m_pBar.CalcDynamicLayout(0, LM_HORZ | LM_HORZDOCK)
    sizeVert = m_pBar.CalcDynamicLayout(0, LM_VERTDOCK)
    sizeFloat = m_pBar.CalcDynamicLayout(0, LM_HORZ | LM_MRUWIDTH)

    m_rectDragHorz = CRect(rect.TopLeft(), sizeHorz)
    m_rectDragVert = CRect(rect.TopLeft(), sizeVert)

    # calculate frame dragging rectangle
    m_rectFrameDragHorz = CRect(rect.TopLeft(), sizeFloat)

    # #ifdef _MAC
    CMiniFrameWnd.CalcBorders(m_rectFrameDragHorz, WS_THICKFRAME, WS_EX_FORCESIZEBOX)
    # #else
    CMiniFrameWnd.CalcBorders(m_rectFrameDragHorz, WS_THICKFRAME)
    # #endif
    m_rectFrameDragHorz.DeflateRect(2, 2)
    m_rectFrameDragVert = m_rectFrameDragHorz

    # adjust rectangles so that point is inside
    AdjustRectangle(m_rectDragHorz, pt)
    AdjustRectangle(m_rectDragVert, pt)
    AdjustRectangle(m_rectFrameDragHorz, pt)
    AdjustRectangle(m_rectFrameDragVert, pt)

    # initialize tracking state and enter tracking loop
    m_dwOverDockStyle = CanDock()
    Move(pt)  # call it here to handle special keys
    Track()
# #endif //_SCB_MINIFRAME_CAPTION

#///////////////////////////////////////////////////////////////////////////
# CSCBMiniDockFrameWnd

def IMPLEMENT_DYNCREATE(arg0, baseCSCBMiniDockFrameWnd): ...

def BEGIN_MESSAGE_MAP(arg0, baseCSCBMiniDockFrameWnd):
    #{{AFX_MSG_MAP(CSCBMiniDockFrameWnd)
    def ON_WM_NCLBUTTONDOWN():
        def ON_WM_GETMINMAXINFO():
            def ON_WM_WINDOWPOSCHANGING():
                def ON_WM_SIZE():
                    #}}AFX_MSG_MAP
                    def END_MESSAGE_MAP():

                        def Create(self, pParent, dwBarStyle) -> "BOOL":
                            # set m_bInRecalcLayout to avoid flashing during creation
                            # RecalcLayout will be called once something is docked
                            m_bInRecalcLayout = True

                            dwStyle = WS_POPUP|WS_CAPTION|WS_SYSMENU|MFS_MOVEFRAME|
                            MFS_4THICKFRAME|MFS_SYNCACTIVE|MFS_BLOCKSYSMENU|
                            FWS_SNAPTOBARS

                            if dwBarStyle & CBRS_SIZE_DYNAMIC:
                                dwStyle &= ~MFS_MOVEFRAME

                            dwExStyle = 0
                            # #ifdef _MAC
                            if dwBarStyle & CBRS_SIZE_DYNAMIC:
                                dwExStyle |= WS_EX_FORCESIZEBOX
                            else:
                                dwStyle &= ~(MFS_MOVEFRAME|MFS_4THICKFRAME)
                            # #endif

                            if not CMiniFrameWnd.CreateEx(dwExStyle, None, afxChNil, dwStyle, rectDefault, pParent):
                                m_bInRecalcLayout = False
                                return False
                            dwStyle = dwBarStyle & (CBRS_ALIGN_LEFT|CBRS_ALIGN_RIGHT) ?
                            CBRS_ALIGN_LEFT : CBRS_ALIGN_TOP
                            dwStyle |= dwBarStyle & CBRS_FLOAT_MULTI
                            pSysMenu = GetSystemMenu(False)
                            #pSysMenu->DeleteMenu(SC_SIZE, MF_BYCOMMAND);
                            strHide: "CString" = None
                            if strHide.LoadString(AFX_IDS_HIDE):
                                pSysMenu.DeleteMenu(SC_CLOSE, MF_BYCOMMAND)
                                pSysMenu.AppendMenu(MF_STRING|MF_ENABLED, SC_CLOSE, strHide)

                            # must initially create with parent frame as parent
                            if not m_wndDockBar.Create(pParent, WS_CHILD | WS_VISIBLE | dwStyle, AFX_IDW_DOCKBAR_FLOAT):
                                m_bInRecalcLayout = False
                                return False

                            # set parent to CMiniDockFrameWnd
                            m_wndDockBar.SetParent(self)
                            m_bInRecalcLayout = False

                            return True

def OnNcLButtonDown(self, nHitTest, point) -> None:
    if nHitTest == HTCAPTION or nHitTest == HTCLOSE:
        baseCSCBMiniDockFrameWnd.OnNcLButtonDown(nHitTest, point)
        return

    if GetSizingControlBar() != None:
        CMiniFrameWnd.OnNcLButtonDown(nHitTest, point)
    else:
        baseCSCBMiniDockFrameWnd.OnNcLButtonDown(nHitTest, point)

def GetSizingControlBar(self) -> "CSizingControlBar":
    pWnd = GetWindow(GW_CHILD)  # get the dockbar
    if pWnd == None:
        return None

    pWnd = pWnd.GetWindow(GW_CHILD)  # get the controlbar
    if pWnd == None:
        return None

    if not pWnd.IsKindOf(RUNTIME_CLASS(CSizingControlBar)):
        return None

    return pWnd

def OnSize(self, nType, cx, cy) -> None:
    pBar = GetSizingControlBar()
    if (pBar != None) and (GetStyle() & MFS_4THICKFRAME) == 0 and pBar.IsVisible():
        pBar.m_szFloat = CSize(cx + 4, cy + 4)

    baseCSCBMiniDockFrameWnd.OnSize(nType, cx, cy)

def OnGetMinMaxInfo(self, lpMMI) -> None:
    baseCSCBMiniDockFrameWnd.OnGetMinMaxInfo(lpMMI)

    pBar = GetSizingControlBar()
    if pBar != None:
        CRect r(CPoint(0, 0), pBar.m_szMinFloat - CSize(4, 4))
        # #ifndef _SCB_MINIFRAME_CAPTION
        CMiniFrameWnd.CalcBorders(r, WS_THICKFRAME)
        # #else
        CMiniFrameWnd.CalcBorders(r, WS_THICKFRAME|WS_CAPTION)
        # #endif //_SCB_MINIFRAME_CAPTION
        lpMMI.ptMinTrackSize.x = r.Width()
        lpMMI.ptMinTrackSize.y = r.Height()

def OnWindowPosChanging(self, lpwndpos) -> None:
    if (GetStyle() & MFS_4THICKFRAME) != 0:
        pBar = GetSizingControlBar()
        if pBar != None:
            lpwndpos.flags |= SWP_NOSIZE  # don't size this time
            # prevents flicker
            pBar.m_pDockBar.ModifyStyle(0, WS_CLIPCHILDREN)
            # enable diagonal resizing
            ModifyStyle(MFS_4THICKFRAME, 0)
            # #ifndef _SCB_MINIFRAME_CAPTION
            # remove caption
            ModifyStyle(WS_SYSMENU|WS_CAPTION, 0)
            # #endif
            DelayRecalcLayout()
            pBar.PostMessage(WM_NCPAINT)

    CMiniFrameWnd.OnWindowPosChanging(lpwndpos)

# #endif //_SCB_REPLACE_MINIFRAME
