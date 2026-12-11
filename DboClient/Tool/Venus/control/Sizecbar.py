# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/Sizecbar.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/Sizecbar.cpp` (554 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# SizingControlBar.cpp : implementation file
#

from stdafx import *  # noqa: F403 (it is fine)
from afxpriv.h____.._for_CDockContext import *  # noqa: F403 (it is fine)
from sizecbar import *  # noqa: F403 (it is fine)
from resource import *  # noqa: F403 (it is fine)


##include "MainFrm.h"


# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CSizingControlBar

def __init__(self):
    m_sizeMin = CSize(220, 470)
    m_sizeMax = CSize(400, 1280)
    m_sizeHorz = CSize(220, 470)
    m_sizeVert = CSize(220, 470)
    m_sizeFloat = CSize(220, 600)
    m_bTracking = False
    m_bInRecalcNC = False
    m_cxEdge = 5
    m_WndClassBrush = None

def __del__(self):
    if m_WndClassBrush:
        DeleteObject( m_WndClassBrush )

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CSizingControlBar)
    def ON_WM_LBUTTONUP():
        def ON_WM_MOUSEMOVE():
            def ON_WM_SETCURSOR():
                def ON_WM_WINDOWPOSCHANGED():
                    def ON_WM_NCPAINT():
                        def ON_WM_NCLBUTTONDOWN():
                            def ON_WM_NCHITTEST():
                                def ON_WM_NCCALCSIZE():
                                    def ON_WM_LBUTTONDOWN():
                                        def ON_WM_CAPTURECHANGED():
                                            def ON_WM_LBUTTONDBLCLK():
                                                def ON_WM_PAINT():
                                                    def ON_WM_SIZE():
                                                        def ON_WM_GETMINMAXINFO():
                                                            #}}AFX_MSG_MAP
                                                            def END_MESSAGE_MAP():

                                                                #///////////////////////////////////////////////////////////////////////////
                                                                # CSizingControlBar message handlers

                                                                def OnUpdateCmdUI(self, pTarget, bDisableIfNoHndler) -> None:
                                                                    #UpdateDialogControls(pTarget, bDisableIfNoHndler);
                                                                    UpdateDialogControls(pTarget, 0)

def Create(self, pParentWnd, sizeDefault, nID, dwStyle) -> "BOOL":

    ASSERT_VALID(pParentWnd)  # must have a parent
    ASSERT (not ((dwStyle & CBRS_SIZE_FIXED) and (dwStyle & CBRS_SIZE_DYNAMIC)))
    # save the style
    m_dwStyle = dwStyle

    dwStyle &= ~CBRS_ALL

    dwStyle |= CCS_NOPARENTALIGN|CCS_NOMOVEY|CCS_NODIVIDER|CCS_NORESIZE

    if sizeDefault.cy < m_sizeMin.cy:
        sizeDefault.cy = m_sizeMin.cy

    m_sizeHorz = sizeDefault
    m_sizeVert = sizeDefault
    m_sizeFloat = sizeDefault

    SetBarStyle(dwStyle & CBRS_ALL)

    m_WndClassBrush = CreateSolidBrush(GetSysColor(COLOR_BTNFACE))
    wndclass = AfxRegisterWndClass(CS_DBLCLKS, LoadCursor(None, IDC_ARROW), m_WndClassBrush, 0)

    if not CWnd.Create(wndclass, _T("Terrain palette"), dwStyle , CRect(0,0,0,0), pParentWnd, nID):
        return False

    self.EnableToolTips()

    return True

def CalcFixedLayout(self, bStretch, bHorz) -> "CSize":
    rc: "CRect" = None

    m_pDockSite.GetControlBar(AFX_IDW_DOCKBAR_TOP).GetWindowRect(rc)
    nHorzDockBarWidth = bStretch ? 32767 : rc.Width() + 4
    m_pDockSite.GetControlBar(AFX_IDW_DOCKBAR_LEFT).GetWindowRect(rc)
    nVertDockBarHeight = bStretch ? 32767 : rc.Height() + 4

    if bHorz:
        return CSize(nHorzDockBarWidth, m_sizeHorz.cy)
    else:
        return CSize(m_sizeVert.cx, nVertDockBarHeight)

def CalcDynamicLayout(self, nLength, dwMode) -> "CSize":
    if dwMode & (LM_HORZDOCK | LM_VERTDOCK):
        return CControlBar.CalcDynamicLayout(nLength,dwMode)

    if dwMode & LM_MRUWIDTH:
        return m_sizeFloat

    if dwMode & LM_COMMIT:
        m_sizeFloat.cx = nLength
        return m_sizeFloat

    if dwMode & LM_LENGTHY:
        return CSize(m_sizeFloat.cx, m_sizeFloat.cy = max(m_sizeMin.cy, nLength))
    else:
        return CSize(max(m_sizeMin.cx, nLength), m_sizeFloat.cy)

def OnWindowPosChanged(self, lpwndpos) -> None:
    CControlBar.OnWindowPosChanged(lpwndpos)

    if m_bInRecalcNC:
        return

    # Find on which side are we docked
    nDockBarID = GetParent().GetDlgCtrlID()

    # Return if dropped at same location
    if nDockBarID == m_nDockBarID and (lpwndpos.flags & SWP_NOSIZE) and ((m_dwStyle & CBRS_BORDER_ANY) != CBRS_BORDER_ANY):
        return

    m_nDockBarID = nDockBarID

    # Force recalc the non-client area
    m_bInRecalcNC = True
    SetWindowPos(None, 0, 0, 0, 0, SWP_NOSIZE | SWP_NOMOVE | SWP_NOZORDER | SWP_NOACTIVATE | SWP_FRAMECHANGED)
    m_bInRecalcNC = False

def OnSetCursor(self, pWnd, nHitTest, message) -> "BOOL":
    if (nHitTest != HTSIZE) or m_bTracking:
        return CControlBar.OnSetCursor(pWnd, nHitTest, message)

    if IsHorz():
        SetCursor(LoadCursor(None, IDC_SIZENS))
    else:
        SetCursor(LoadCursor(None, IDC_SIZEWE))
    return True

#///////////////////////////////////////////////////////////////////////
# Mouse Handling
#
def OnLButtonUp(self, nFlags, point) -> None:
    if not m_bTracking:
        CControlBar.OnLButtonUp(nFlags, point)
    else:
        ClientToWnd(point)
        StopTracking(True)

def OnMouseMove(self, nFlags, point) -> None:
    if IsFloating() or not m_bTracking:
        CControlBar.OnMouseMove(nFlags, point)
        return

    cpt = m_rectTracker.CenterPoint()

    ClientToWnd(point)

    if IsHorz():
        if cpt.y != point.y:
            OnInvertTracker(m_rectTracker)
            m_rectTracker.OffsetRect(0, point.y - cpt.y)
            OnInvertTracker(m_rectTracker)
    else:
        if cpt.x != point.x:
            OnInvertTracker(m_rectTracker)
            m_rectTracker.OffsetRect(point.x - cpt.x, 0)
            OnInvertTracker(m_rectTracker)

def OnNcCalcSize(self, bCalcValidRects, lpncsp) -> None:
    # Compute the rectangle of the mobile edge
    GetWindowRect(m_rectBorder)
    m_rectBorder = CRect(0, 0, m_rectBorder.Width(), m_rectBorder.Height())

    dwBorderStyle = m_dwStyle | CBRS_BORDER_ANY

    match m_nDockBarID:
        case AFX_IDW_DOCKBAR_TOP:
            dwBorderStyle &= ~CBRS_BORDER_BOTTOM
        lpncsp.rgrc[0].bottom += -m_cxEdge
        m_rectBorder.top = m_rectBorder.bottom - m_cxEdge
        break
        case AFX_IDW_DOCKBAR_BOTTOM:
            dwBorderStyle &= ~CBRS_BORDER_TOP
        lpncsp.rgrc[0].top += m_cxEdge
        m_rectBorder.bottom = m_rectBorder.top + m_cxEdge
        break
        case AFX_IDW_DOCKBAR_LEFT:
            dwBorderStyle &= ~CBRS_BORDER_RIGHT
        lpncsp.rgrc[0].right += -m_cxEdge
        m_rectBorder.left = m_rectBorder.right - m_cxEdge
        break
        case AFX_IDW_DOCKBAR_RIGHT:
            dwBorderStyle &= ~CBRS_BORDER_LEFT
        lpncsp.rgrc[0].left += m_cxEdge
        m_rectBorder.right = m_rectBorder.left + m_cxEdge
        break
        case _:
            m_rectBorder.SetRectEmpty()
        break

    SetBarStyle(dwBorderStyle)

def OnNcPaint(self) -> None:
    EraseNonClient()

    pDC = GetWindowDC()
    pDC.Draw3dRect(m_rectBorder, GetSysColor(COLOR_BTNHIGHLIGHT), GetSysColor(COLOR_BTNSHADOW))

    ReleaseDC(pDC)

def OnNcLButtonDown(self, nHitTest, point) -> None:
    if m_bTracking:
        return

    if (nHitTest == HTSIZE) and not IsFloating():
        StartTracking()
    else:
        CControlBar.OnNcLButtonDown(nHitTest, point)

def OnNcHitTest(self, point) -> "LRESULT":
    if IsFloating():
        return CControlBar.OnNcHitTest(point)

    rc: "CRect" = None
    GetWindowRect(rc)
    point.Offset(-rc.left, -rc.top)
    if m_rectBorder.PtInRect(point):
        return HTSIZE
    else:
        return CControlBar.OnNcHitTest(point)

def OnLButtonDown(self, nFlags, point) -> None:
    # only start dragging if clicked in "void" space


    if m_pDockBar != None:
        # start the drag
        ASSERT(m_pDockContext != None)
        if point.y > 0 and point.y < 15:
            ClientToScreen(point)
            m_pDockContext.StartDrag(point)
    else:
        CWnd.OnLButtonDown(nFlags, point)
    #
    # if (IsFloating()) //is toolbar floating
    # {
    # CWnd* pMiniFrame;
    # CWnd* pDockBar;
    #
    # pDockBar = GetParent();
    # pMiniFrame = pDockBar->GetParent();
    #
    # //get rid of window menu
    # pMiniFrame->ModifyStyle(WS_SYSMENU, NULL);
    #
    # //extreme way of re-painting the toolbar
    # pMiniFrame->ShowWindow(SW_HIDE);
    # pMiniFrame->ShowWindow(SW_SHOW);
    # //pMiniFrame->ShowControlBar((CControlBar*)this,TRUE,FALSE);
    #
    # }

def OnLButtonDblClk(self, nFlags, point) -> None:

    # only toggle docking if clicked in "void" space
    if m_pDockBar != None:
        # toggle docking
        ASSERT(m_pDockContext != None)

        m_pDockContext.ToggleDocking()
    else:
        CWnd.OnLButtonDblClk(nFlags, point)

    # if (IsFloating()) //is toolbar floating
    # {
    # CWnd* pMiniFrame;
    # CWnd* pDockBar;
    #
    # pDockBar = GetParent();
    # pMiniFrame = pDockBar->GetParent();
    #
    # //get rid of window menu
    # pMiniFrame->ModifyStyle(WS_SYSMENU, NULL);
    #
    # //extreme way of re-painting the toolbar
    # pMiniFrame->ShowWindow(SW_HIDE);
    # pMiniFrame->ShowWindow(SW_SHOW);
    # //pMiniFrame->ShowControlBar((CControlBar*)this,TRUE,FALSE);
    #
    # }

def ToggleDockingPalette(self) -> None:
    if m_pDockBar != None:
        # toggle docking
        ASSERT(m_pDockContext != None)
        m_pDockContext.ToggleDocking()

def StartTracking(self) -> None:
    SetCapture()

    # make sure no updates are pending
    RedrawWindow(None, None, RDW_ALLCHILDREN | RDW_UPDATENOW)
    m_pDockSite.LockWindowUpdate()

    m_ptOld = m_rectBorder.CenterPoint()
    m_bTracking = True

    m_rectTracker = m_rectBorder
    if not IsHorz():
        m_rectTracker.bottom -= 4

    OnInvertTracker(m_rectTracker)

def OnCaptureChanged(self, pWnd) -> None:
    if m_bTracking and pWnd != self:
        StopTracking(False)  # cancel tracking

    CControlBar.OnCaptureChanged(pWnd)

def StopTracking(self, bAccept) -> None:
    OnInvertTracker(m_rectTracker)
    m_pDockSite.UnlockWindowUpdate()
    m_bTracking = False
    ReleaseCapture()

    if not bAccept:
        return

    int maxsize, minsize, newsize
    rcc: "CRect" = None
    m_pDockSite.GetClientRect(rcc)

    newsize = IsHorz() ? m_sizeHorz.cy : m_sizeVert.cx
    maxsize = newsize + (IsHorz() ? rcc.Height() : rcc.Width())
    minsize = IsHorz() ? m_sizeMin.cy : m_sizeMin.cx

    point = m_rectTracker.CenterPoint()
    match m_nDockBarID:
        case AFX_IDW_DOCKBAR_TOP:
            newsize += point.y - m_ptOld.y
            break
        case AFX_IDW_DOCKBAR_BOTTOM:
            newsize += -point.y + m_ptOld.y
            break
        case AFX_IDW_DOCKBAR_LEFT:
            newsize += point.x - m_ptOld.x
            break
        case AFX_IDW_DOCKBAR_RIGHT:
            newsize += -point.x + m_ptOld.x
            break

    newsize = max(minsize, min(maxsize, newsize))

    if IsHorz():
        m_sizeHorz.cy = newsize
    else:
        m_sizeVert.cx = newsize

    m_pDockSite.DelayRecalcLayout()

def OnInvertTracker(self, rect) -> None:
    ASSERT_VALID(self)
    ASSERT(not rect.IsRectEmpty())
    ASSERT(m_bTracking)

    rct = rect, rcc, rcf
    GetWindowRect(rcc)
    m_pDockSite.GetWindowRect(rcf)

    rct.OffsetRect(rcc.left - rcf.left, rcc.top - rcf.top)
    rct.DeflateRect(1, 1)

    pDC = m_pDockSite.GetDCEx(None, DCX_WINDOW|DCX_CACHE|DCX_LOCKWINDOWUPDATE)

    pBrush = CDC.GetHalftoneBrush()
    hOldBrush = None
    if pBrush != None:
        hOldBrush = SelectObject(pDC.m_hDC, pBrush.m_hObject)

    pDC.PatBlt(rct.left, rct.top, rct.Width(), rct.Height(), PATINVERT)

    if hOldBrush != None:
        SelectObject(pDC.m_hDC, hOldBrush)

    m_pDockSite.ReleaseDC(pDC)

def IsHorz(self) -> "BOOL":
    return (m_nDockBarID == AFX_IDW_DOCKBAR_TOP or m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM)

def ClientToWnd(self, point) -> "CPoint":
    if m_nDockBarID == AFX_IDW_DOCKBAR_BOTTOM:
        point.y += m_cxEdge
    elif m_nDockBarID == AFX_IDW_DOCKBAR_RIGHT:
        point.x += m_cxEdge

    return point

def OnPaint(self) -> None:
    CControlBar.OnPaint()

    pDC = self.GetDC()

    rect: "RECT" = None
    GetClientRect( rect )
    #
    # if( !IsFloating() )
    # {
    # // Drawing Docking dialog title line..
    # pDC->Draw3dRect( rect.left+5, rect.top+9, rect.right - 30, rect.top+2, GetSysColor(COLOR_BTNHIGHLIGHT),GetSysColor(COLOR_BTNSHADOW) );
    #
    # pDC->Draw3dRect( rect.left+5, rect.top+12, rect.right - 30, rect.top+2, GetSysColor(COLOR_BTNHIGHLIGHT),GetSysColor(COLOR_BTNSHADOW) );
    #
    # }


    gripper: "CRect" = None
    GetWindowRect( gripper )
    ScreenToClient( gripper )
    gripper.OffsetRect( -gripper.left, -gripper.top )

    # Draw it accordingly to the orientation of the toolbar.
    # =-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-
    clrBtnHilight = .GetSysColor(COLOR_BTNHILIGHT)
    clrBtnShadow = .GetSysColor(COLOR_BTNSHADOW)
    if not IsFloating() and (m_dwStyle & CBRS_ORIENT_VERT):
        # gripper at top
        gripper.DeflateRect( 2, 2 )
        gripper.bottom = gripper.top+2
        pDC.Draw3dRect( gripper, clrBtnHilight, clrBtnShadow )

        gripper.OffsetRect(0, 2)
        pDC.Draw3dRect( gripper, clrBtnHilight, clrBtnShadow )
    # else
    # {
    # // gripper at left
    # gripper.DeflateRect( 2, 2 );
    # gripper.right = gripper.left+2;
    # pDC->Draw3dRect( gripper, clrBtnHilight, clrBtnShadow );
    #
    # gripper.OffsetRect(2, 0);
    # pDC->Draw3dRect( gripper, clrBtnHilight, clrBtnShadow );
    # }
    ReleaseDC(pDC)



def OnGetMinMaxInfo(self, lpMMI) -> None:
    # TODO: Add your message handler code here and/or call default

    #lpMMI->ptMinTrackSize = CPoint( m_sizeMin.cx, m_sizeMin.cy );
    #lpMMI->ptMaxTrackSize = CPoint( m_sizeMax.cx, m_sizeMax.cy );

    CControlBar.OnGetMinMaxInfo(lpMMI)
