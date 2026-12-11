# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/control/RollupCtrl.py

Python module, lovingly hand-ported from `DboClient/Tool/Venus/control/RollupCtrl.cpp` (851 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////
#
# RollupCtrl.cpp
#
# Code Johann Nadalutti
# Mail: jnadalutti@worldonline.fr
#
#////////////////////////////////////////////////////////////////////////////
#
# This code is free for personal and commercial use, providing this
# notice remains intact in the source files and all eventual changes are
# clearly marked with comments.
#
# No warrantee of any kind, express or implied, is included with this
# software; use at your own risk, responsibility for damages (if any) to
# anyone resulting from the use of this software rests entirely with the
# user.
#
#////////////////////////////////////////////////////////////////////////////
#
# History
# --------
# #v1.0
#	31/03/01:	Created
#
# #v1.01
#	13/04/01:	Added ScrollToPage() method
#				Added automatic page visibility to ExpandPage() method
#				Added Mousewheel support
#	15/04/01:	Added mouse capture checking on WM_MOUSEMOVE dialog msg
#				Added SetCursor() on Dialog WM_SETCURSOR
#				Added MovePageAt() method
#	17/04/01:	Fixed Group Boxes displayed over Buttons
#	20/04/01:	Added IsPageExpanded() and IsPageExpanded() methods
#				Added PopupMenu
#				Added Button subclassing (now button's focus not drawn)
#
# Note
# -----
#	Dialog box width is
#		RollupCtrlClientRect.Width() - RC_SCROLLBARWIDTH - (RC_GRPBOXINDENT*2)
#
#
# Thanks to
# ----------
# PJ Arends, Ramon Smits, Uwe Keim, Daniel Madden, Do Quyet Tien,
# Ravi Bhavnani, Masaaki Onishi, ...
# and all others users for their comments.
#
#///////////////////////////////////////////////////////////////////////////

#///////////////////////////////////////////////////////////////////////////
# CRollupCtrl Includes
from stdafx import *  # noqa: F403 (it is fine)
from RollupCtrl import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# #ifdef _DEBUG  (preprocessor? i barely know her)
new = DEBUG_NEW
# #undef THIS_FILE
THIS_FILE = __FILE__
# #endif

#///////////////////////////////////////////////////////////////////////////
# CRollupCtrl Message Map

def BEGIN_MESSAGE_MAP(arg0, arg1):
    #{{AFX_MSG_MAP(CRollupCtrl)
    def ON_WM_PAINT():
        def ON_WM_SIZE():
            def ON_WM_LBUTTONDOWN():
                def ON_WM_LBUTTONUP():
                    def ON_WM_MOUSEMOVE():
                        def ON_WM_MOUSEWHEEL():
                            def ON_WM_MOUSEACTIVATE():
                                def ON_WM_CONTEXTMENU():
                                    #}}AFX_MSG_MAP
                                    def END_MESSAGE_MAP():

                                        #///////////////////////////////////////////////////////////////////////////
                                        # CRollupCtrl Implementation

                                        def IMPLEMENT_DYNCREATE(arg0, arg1):

                                            #---------------------------------------------------------------------------
                                            # Constructor
                                            #---------------------------------------------------------------------------
                                            def __init__(self):
                                                m_strMyClass = AfxRegisterWndClass( CS_VREDRAW | CS_HREDRAW, (HCURSOR).LoadCursor(None, IDC_ARROW), COLOR_WINDOW, None)

                                                m_nStartYPos = m_nPageHeight = 0

#---------------------------------------------------------------------------
# Destructor
#---------------------------------------------------------------------------
def __del__(self):
    #Remove all pages allocations
    for i in range(0, m_PageList.GetSize()):
        if m_PageList[i].pwndButton:
            del m_PageList[i].pwndButton
        if m_PageList[i].pwndGroupBox:
            del m_PageList[i].pwndGroupBox

        if m_PageList[i].pwndTemplate and m_PageList[i].bAutoDestroyTpl:
            m_PageList[i].pwndTemplate.DestroyWindow()
            del m_PageList[i].pwndTemplate

        del m_PageList[i]


#---------------------------------------------------------------------------
# Create
#---------------------------------------------------------------------------
def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL":
    return CWnd.Create(m_strMyClass, "RollupCtrl", dwStyle, rect, pParentWnd, nID)


#---------------------------------------------------------------------------
# Function name	: InsertPage
# Description		: Return -1 if an error occurs
#					  Make sure template had WS_CHILD style
#---------------------------------------------------------------------------
def InsertPage(self, caption, nIDTemplate, rtc, idx) -> "int":
    if idx>0 and idx>=m_PageList.GetSize():
        idx=-1

    #Create Template
    ASSERT(rtc!=None)
    pwndTemplate = rtc.CreateObject()
    b = pwndTemplate.Create(nIDTemplate, self)
    if not b:
        del pwndTemplate
        return -1

    #Insert Page
    return _InsertPage(caption, pwndTemplate, idx, True)


#---------------------------------------------------------------------------
# Function name	: InsertPage
# Description		: return -1 if an error occurs
#					  Make sure template had WS_CHILD style
#---------------------------------------------------------------------------
def InsertPage(self, caption, pwndTemplate, bAutoDestroyTpl, idx) -> "int":
    if not pwndTemplate:
        return -1

    if idx>0 and idx>=m_PageList.GetSize():
        idx=-1

    #Insert Page
    return _InsertPage(caption, pwndTemplate, idx, bAutoDestroyTpl)


#---------------------------------------------------------------------------
# Function name	: InsertPage
# Description		: Called by InsertPage(...) methods
#					  Return -1 if an error occurs
#					  Make sure template had WS_CHILD style
#---------------------------------------------------------------------------
def _InsertPage(self, caption, pwndTemplate, idx, bAutoDestroyTpl) -> "int":
    ASSERT(pwndTemplate!=None)
    ASSERT(pwndTemplate.m_hWnd!=None)

    #Get client rect
    CRect r; GetClientRect(r)

    #Create GroupBox
    groupbox = CButton
    groupbox.Create("", WS_CHILD|BS_GROUPBOX, r, self, 0 )

    #Create Button
    but = CButton
    but.Create(caption, WS_CHILD|BS_AUTOCHECKBOX|BS_PUSHLIKE|BS_FLAT, r, self, 0 )

    #Change Button's font
    hfont = (HFONT).GetStockObject(DEFAULT_GUI_FONT)
    font = CFont.FromHandle(hfont)
    but.SetFont(font)

    #Add page at pagelist
    pi = RC_PAGEINFO
    pi.bExpanded = False
    pi.bEnable = True
    pi.pwndTemplate = pwndTemplate
    pi.pwndButton = but
    pi.pwndGroupBox = groupbox
    pi.pOldDlgProc = (WNDPROC).GetWindowLongPtr(pwndTemplate.m_hWnd, DWLP_DLGPROC)
    pi.pOldButProc = (WNDPROC).GetWindowLongPtr(but.m_hWnd, GWLP_WNDPROC)
    pi.bAutoDestroyTpl = bAutoDestroyTpl

    newidx: "int" = None
    if idx<0:
        newidx = m_PageList.Add(pi)
    else:
        m_PageList.InsertAt(idx, pi)
        newidx=idx

    #Set Dlg Window datas
    .SetWindowLongPtr(pwndTemplate.m_hWnd, GWLP_USERDATA, m_PageList[newidx])
    .SetWindowLongPtr(pwndTemplate.m_hWnd, DWLP_USER, self)

    #Set But Window data
    .SetWindowLongPtr(but.m_hWnd, GWLP_USERDATA, m_PageList[newidx])

    #SubClass Template window proc
    .SetWindowLongPtr(pwndTemplate.m_hWnd, DWLP_DLGPROC, CRollupCtrl.DlgWindowProc)

    #SubClass Button window proc
    .SetWindowLongPtr(but.m_hWnd, GWLP_WNDPROC, CRollupCtrl.ButWindowProc)

    #Update
    m_nPageHeight+=RC_PGBUTTONHEIGHT+(RC_GRPBOXINDENT/2)
    RecalLayout()

    return newidx


#---------------------------------------------------------------------------
# Function name	: RemovePage
# Description		:
#---------------------------------------------------------------------------
def RemovePage(self, idx) -> None:
    if idx>=m_PageList.GetSize() or idx<0:
        return

    #Remove
    _RemovePage(idx)

    #Update
    RecalLayout()

#---------------------------------------------------------------------------
# Function name	: RemoveAllPages
# Description		:
#---------------------------------------------------------------------------
def RemoveAllPages(self) -> None:
    #Remove all
    while True:  # was: for(; m_PageList.GetSize();)  TODO(snake): figure out what this loop does
        _RemovePage(0)

    #Update
    RecalLayout()

#---------------------------------------------------------------------------
# Function name	: _RemovePage
# Description		: Called by RemovePage or RemoveAllPages methods
#---------------------------------------------------------------------------
def _RemovePage(self, idx) -> None:
    pi = m_PageList[idx]

    #Get Page Rect
    CRect tr; pi.pwndTemplate.GetWindowRect(tr)

    #Update PageHeight
    m_nPageHeight-=RC_PGBUTTONHEIGHT+(RC_GRPBOXINDENT/2)
    if pi.bExpanded:
        m_nPageHeight-=tr.Height()

    #Remove wnds
    if pi.pwndButton:
        del pi.pwndButton
    if pi.pwndGroupBox:
        del pi.pwndGroupBox

    if pi.pwndTemplate and pi.bAutoDestroyTpl:
        pi.pwndTemplate.DestroyWindow()
        del pi.pwndTemplate

    #Remove page from array
    m_PageList.RemoveAt(idx)

    #Delete pageinfo
    del pi

#---------------------------------------------------------------------------
# Function name	: ExpandPage
# Description		:
#---------------------------------------------------------------------------
def ExpandPage(self, idx, bExpand) -> None:
    if idx>=m_PageList.GetSize() or idx<0:
        return

    #Expand-collapse
    _ExpandPage(m_PageList[idx], bExpand)

    #Update
    RecalLayout()

    #Scroll to this page (Automatic page visibility)
    if bExpand:
        ScrollToPage(idx, False)


#---------------------------------------------------------------------------
# Function name	: ExpandAllPages
# Description		:
#---------------------------------------------------------------------------
def ExpandAllPages(self, bExpand) -> None:
    #Expand-collapse All
    for i in range(0, m_PageList.GetSize()):
        _ExpandPage(m_PageList[i], bExpand)

    #Update
    RecalLayout()

#---------------------------------------------------------------------------
# Function name	: _ExpandPage
# Description		: Called by ExpandPage or ExpandAllPages methods
#---------------------------------------------------------------------------
def _ExpandPage(self, pi, bExpand) -> None:
    #Check if we need to change state
    if pi.bExpanded==bExpand:
        return
    if not pi.bEnable:
        return

    #Get Page Rect
    CRect tr; pi.pwndTemplate.GetWindowRect(tr)

    #Expand-collapse
    pi.bExpanded = bExpand

    if bExpand:
        m_nPageHeight+=tr.Height()
    else:
        m_nPageHeight-=tr.Height()



#---------------------------------------------------------------------------
# Function name	: EnablePage
# Description		:
#---------------------------------------------------------------------------
def EnablePage(self, idx, bEnable) -> None:
    if idx>=m_PageList.GetSize() or idx<0:
        return

    #Enable-Disable
    _EnablePage(m_PageList[idx], bEnable)

    #Update
    RecalLayout()


#---------------------------------------------------------------------------
# Function name	: EnableAllPages
# Description		:
#---------------------------------------------------------------------------
def EnableAllPages(self, bEnable) -> None:
    #Enable-disable All
    for i in range(0, m_PageList.GetSize()):
        _EnablePage(m_PageList[i], bEnable)

    #Update
    RecalLayout()

#---------------------------------------------------------------------------
# Function name	: _EnablePage
# Description		: Called by EnablePage or EnableAllPages methods
#---------------------------------------------------------------------------
def _EnablePage(self, pi, bEnable) -> None:
    #Check if we need to change state
    if pi.bEnable==bEnable:
        return

    #Get Page Rect
    CRect tr; pi.pwndTemplate.GetWindowRect(tr)

    #Change state
    pi.bEnable = bEnable

    if pi.bExpanded:
        m_nPageHeight-=tr.Height()
        pi.bExpanded=False


#---------------------------------------------------------------------------
# Function name	: ScrollToPage
# Description		: Scroll a page at the top of the RollupCtrl if bAtTheTop=TRUE
#					  or just ensure page visibility into view if bAtTheTop=FALSE
#---------------------------------------------------------------------------
def ScrollToPage(self, idx, bAtTheTop) -> None:
    if idx>=m_PageList.GetSize() or idx<0:
        return

    #Get page infos
    pi = m_PageList[idx]

    #Get windows rect
    CRect r; GetWindowRect(r)
    CRect tr; pi.pwndTemplate.GetWindowRect(tr)

    #Check page visibility
    if bAtTheTop or ((tr.bottom>r.bottom) or (tr.top<r.top)):
        #Compute new m_nStartYPos
        pi.pwndButton.GetWindowRect(tr)
        m_nStartYPos-= (tr.top-r.top)

        #Update
        RecalLayout()



#---------------------------------------------------------------------------
# Function name	: MovePageAt
# Description		: newidx can be equal to -1 (move at end)
#					  Return -1 if an error occurs
#---------------------------------------------------------------------------
def MovePageAt(self, idx, newidx) -> "int":
    if idx==newidx:
        return -1
    if idx>=m_PageList.GetSize() or idx<0:
        return -1

    if newidx>0 and newidx>=m_PageList.GetSize():
        newidx=-1

    #Remove page from its old position
    pi = m_PageList[idx]
    m_PageList.RemoveAt(idx)

    #Insert at its new position
    retidx: "int" = None
    if newidx<0:
        retidx = m_PageList.Add(pi)
    else:
        m_PageList.InsertAt(newidx, pi)
        retidx=newidx


    #Update
    RecalLayout()

    return retidx


#---------------------------------------------------------------------------
# Function name	: IsPageExpanded
# Description		:
#---------------------------------------------------------------------------
def IsPageExpanded(self, idx) -> "BOOL":
    if idx>=m_PageList.GetSize() or idx<0:
        return False
    return m_PageList[idx].bExpanded

#---------------------------------------------------------------------------
# Function name	: IsPageEnabled
# Description		:
#---------------------------------------------------------------------------
def IsPageEnabled(self, idx) -> "BOOL":
    if idx>=m_PageList.GetSize() or idx<0:
        return False
    return m_PageList[idx].bEnable


#---------------------------------------------------------------------------
# Function name	: RecalLayout
# Description		:
#---------------------------------------------------------------------------
def RecalLayout(self) -> None:
    #Check StartPosY
    CRect r; GetClientRect(r)
    BottomPagePos = m_nStartYPos+m_nPageHeight

    if BottomPagePos<r.Height():
        m_nStartYPos = r.Height()-m_nPageHeight
    if m_nStartYPos>0:
        m_nStartYPos = 0


    #Update layout
    hdwp = BeginDeferWindowPos(m_PageList.GetSize()*3)  #*3 for pwndButton+pwndTemplate+pwndGroupBox

    posy = m_nStartYPos

    for i in range(0, m_PageList.GetSize()):
        pi = m_PageList[i]

        #Enable-Disable Button
        pi.pwndButton.SetCheck(pi.bEnable&pi.bExpanded)
        pi.pwndButton.EnableWindow(pi.bEnable)

        #Expanded
        if pi.bExpanded and pi.bEnable:
            CRect tr; pi.pwndTemplate.GetWindowRect(tr)

            #Update GroupBox position and size
            DeferWindowPos(hdwp, pi.pwndGroupBox.m_hWnd, 0, 2, posy, r.Width()-3-RC_SCROLLBARWIDTH, tr.Height()+RC_PGBUTTONHEIGHT+RC_GRPBOXINDENT-4, SWP_NOZORDER|SWP_SHOWWINDOW)

            #Update Template position and size
            DeferWindowPos(hdwp, pi.pwndTemplate.m_hWnd, 0, RC_GRPBOXINDENT, posy+RC_PGBUTTONHEIGHT, r.Width()-RC_SCROLLBARWIDTH-(RC_GRPBOXINDENT*2), tr.Height(), SWP_NOZORDER|SWP_SHOWWINDOW)

            #Update Button's position and size
            DeferWindowPos(hdwp, pi.pwndButton.m_hWnd, 0, RC_GRPBOXINDENT, posy, r.Width()-RC_SCROLLBARWIDTH-(RC_GRPBOXINDENT*2), RC_PGBUTTONHEIGHT, SWP_NOZORDER|SWP_SHOWWINDOW)

            posy+=tr.Height()+RC_PGBUTTONHEIGHT

            #Collapsed
        else:

            #Update GroupBox position and size
            DeferWindowPos(hdwp, pi.pwndGroupBox.m_hWnd, 0, 2, posy, r.Width()-3-RC_SCROLLBARWIDTH, 16,SWP_NOZORDER|SWP_SHOWWINDOW)

            #Update Template position and size
            DeferWindowPos(hdwp, pi.pwndTemplate.m_hWnd, 0, RC_GRPBOXINDENT, 0, 0, 0,SWP_NOZORDER|SWP_HIDEWINDOW|SWP_NOSIZE|SWP_NOMOVE)

            #Update Button's position and size
            DeferWindowPos(hdwp, pi.pwndButton.m_hWnd, 0, RC_GRPBOXINDENT, posy, r.Width()-RC_SCROLLBARWIDTH-(RC_GRPBOXINDENT*2), RC_PGBUTTONHEIGHT, SWP_NOZORDER|SWP_SHOWWINDOW)

            posy+=RC_PGBUTTONHEIGHT

        posy+=(RC_GRPBOXINDENT/2)

    EndDeferWindowPos(hdwp)


    #Update Scroll Bar
    br = CRect(r.right-RC_SCROLLBARWIDTH,r.top, r.right, r.bottom)
    InvalidateRect(br, False)
    UpdateWindow()

#---------------------------------------------------------------------------
# Function name	: GetPageIdxFromButtonHWND
# Description		: Return -1 if matching hwnd not found
#---------------------------------------------------------------------------
def GetPageIdxFromButtonHWND(self, hwnd) -> "int":
    #Search matching button's hwnd
    for i in range(0, m_PageList.GetSize()):
        if hwnd==m_PageList[i].pwndButton.m_hWnd:
            return i

    return -1

#---------------------------------------------------------------------------
# Function name	: GetPageInfo
# Description		: Return -1 if an error occurs
#---------------------------------------------------------------------------
def GetPageInfo(self, idx) -> "RC_PAGEINFO":
    if idx>=m_PageList.GetSize() or idx<0:
        return (RC_PAGEINFO*)-1

    return m_PageList[idx]


#---------------------------------------------------------------------------
# Dialog SubClasser
#---------------------------------------------------------------------------
def DlgWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT CALLBACK":
    pi = GetWindowLongPtr(hWnd, GWLP_USERDATA)
    _this = GetWindowLongPtr(hWnd, DWLP_USER)

    CRect r; _this.GetClientRect(r)
    if _this.m_nPageHeight>r.Height():  #Can Scroll ?

        match uMsg:

            case WM_LBUTTONDOWN:
                case WM_MBUTTONDOWN:
                    CPoint pos; GetCursorPos(pos)
                    _this.m_nOldMouseYPos = pos.y
                    .SetCapture(hWnd)
                    return 0

            case WM_LBUTTONUP:
                case WM_MBUTTONUP:
                    if .GetCapture() == hWnd:
                        .ReleaseCapture()
                        return 0
                    break

            case WM_MOUSEMOVE:
                if (.GetCapture() == hWnd) and (wParam==MK_LBUTTON or wParam==MK_MBUTTON):
                    CPoint pos; GetCursorPos(pos)
                    _this.m_nStartYPos+=(pos.y-_this.m_nOldMouseYPos)
                    _this.RecalLayout()
                    _this.m_nOldMouseYPos = pos.y
                    return 0

                break

            case WM_SETCURSOR:
                if wParam==hWnd:
                    .SetCursor(.LoadCursor(None, RC_ROLLCURSOR))
                    return True
                break

        #switch(uMsg)

    return .CallWindowProc(pi.pOldDlgProc, hWnd, uMsg, wParam, lParam)


#---------------------------------------------------------------------------
# Button SubClasser
#---------------------------------------------------------------------------
def ButWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT CALLBACK":
    if uMsg==WM_SETFOCUS:
        return False

    pi = GetWindowLongPtr(hWnd, GWLP_USERDATA)
    return .CallWindowProc(pi.pOldButProc, hWnd, uMsg, wParam, lParam)


#///////////////////////////////////////////////////////////////////////////
# CRollupCtrl message handlers

#---------------------------------------------------------------------------
# OnCommand
#---------------------------------------------------------------------------
def OnCommand(self, wParam, lParam) -> "BOOL":
    #PopupMenu command ExpandAllPages
    if LOWORD(wParam)==RC_IDM_EXPANDALL:
        ExpandAllPages(True)
    elif LOWORD(wParam)==RC_IDM_COLLAPSEALL:
        ExpandAllPages(False)

    #PopupMenu command ExpandPage
    elif LOWORD(wParam)>=RC_IDM_STARTPAGES and LOWORD(wParam)<RC_IDM_STARTPAGES+GetPagesCount():
        idx = LOWORD(wParam)-RC_IDM_STARTPAGES
        ExpandPage(idx, not IsPageExpanded(idx) )

    #Button command
    elif HIWORD(wParam)==BN_CLICKED:
        idx = GetPageIdxFromButtonHWND(lParam)
        if idx!=-1:
            pi = m_PageList[idx]
            ExpandPage(idx, not pi.bExpanded)
            return 0

    return CWnd.OnCommand(wParam, lParam)

#---------------------------------------------------------------------------
# OnPaint
#---------------------------------------------------------------------------
def OnPaint(self) -> None:
    CPaintDC dc(self)

    #Draw ScrollBar
    CRect r; GetClientRect(r)
    br = CRect(r.right-RC_SCROLLBARWIDTH,r.top, r.right, r.bottom)
    dc.DrawEdge(br, EDGE_RAISED, BF_RECT )

    SB_Pos = 0
    SB_Size = 0
    ClientHeight = r.Height()-4

    if m_nPageHeight>r.Height():
        SB_Size = ClientHeight-(((m_nPageHeight-r.Height())*ClientHeight)/m_nPageHeight)
        SB_Pos = -(m_nStartYPos*ClientHeight)/m_nPageHeight
    else:
        SB_Size = ClientHeight

    br.left +=2
    br.right -=1
    br.top = SB_Pos+2
    br.bottom = br.top+SB_Size

    dc.FillSolidRect(br, RC_SCROLLBARCOLOR)
    dc.FillSolidRect(CRect(br.left,2,br.right,br.top), RGB(0,0,0))
    dc.FillSolidRect(CRect(br.left,br.bottom,br.right,2+ClientHeight), RGB(0,0,0))

    # Do not call CWnd::OnPaint() for painting messages

#---------------------------------------------------------------------------
# OnSize
#---------------------------------------------------------------------------
def OnSize(self, nType, cx, cy) -> None:
    CWnd.OnSize(nType, cx, cy)
    RecalLayout()

#---------------------------------------------------------------------------
# OnLButtonDown
#---------------------------------------------------------------------------
def OnLButtonDown(self, nFlags, point) -> None:
    CRect r; GetClientRect(r)
    if m_nPageHeight<=r.Height():  #Can't Scroll
        return

    br = CRect(r.right-RC_SCROLLBARWIDTH,r.top, r.right, r.bottom)

    if (nFlags&MK_LBUTTON) and br.PtInRect(point):

        SetCapture()

        ClientHeight = r.Height()-4

        SB_Size = ClientHeight-(((m_nPageHeight-r.Height())*ClientHeight)/m_nPageHeight)
        SB_Pos = -(m_nStartYPos*ClientHeight)/m_nPageHeight

        #Click inside scrollbar cursor
        if (point.y<(SB_Pos+SB_Size)) and (point.y>SB_Pos):

            m_nSBOffset = SB_Pos-point.y+1

            #Click outside scrollbar cursor (2 cases => above or below cursor)
        else:
            distup = point.y-SB_Pos
            distdown = (SB_Pos+SB_Size)-point.y
            if distup<distdown:  #above
                m_nSBOffset = 0
            else:  #below
                m_nSBOffset = -SB_Size

        #Calc new m_nStartYPos from mouse pos
        TargetPos = point.y + m_nSBOffset
        m_nStartYPos=-(TargetPos*m_nPageHeight)/ClientHeight

        #Update
        RecalLayout()


    CWnd.OnLButtonDown(nFlags, point)

#---------------------------------------------------------------------------
# OnLButtonUp
#---------------------------------------------------------------------------
def OnLButtonUp(self, nFlags, point) -> None:
    if GetCapture()==self:
        ReleaseCapture()
    CWnd.OnLButtonUp(nFlags, point)


#---------------------------------------------------------------------------
# OnMouseMove
#---------------------------------------------------------------------------
def OnMouseMove(self, nFlags, point) -> None:
    CRect r; GetClientRect(r)
    if m_nPageHeight<=r.Height():  #Can't Scroll
        return

    br = CRect(r.right-RC_SCROLLBARWIDTH,r.top, r.right, r.bottom)

    if (nFlags&MK_LBUTTON) and (GetCapture()==self):

        #Calc new m_nStartYPos from mouse pos
        ClientHeight = r.Height()-4
        TargetPos = point.y + m_nSBOffset
        m_nStartYPos=-(TargetPos*m_nPageHeight)/ClientHeight

        #Update
        RecalLayout()

    CWnd.OnMouseMove(nFlags, point)


#---------------------------------------------------------------------------
# OnMouseWheel
#---------------------------------------------------------------------------
def OnMouseWheel(self, nFlags, zDelta, pt) -> "BOOL":
    #Calc new m_nStartYPos
    m_nStartYPos+=(zDelta/4)

    #Update
    RecalLayout()

    return CWnd.OnMouseWheel(nFlags, zDelta, pt)

#---------------------------------------------------------------------------
# OnMouseActivate
#---------------------------------------------------------------------------
def OnMouseActivate(self, pDesktopWnd, nHitTest, message) -> "int":
    #	SetFocus();
    return CWnd.OnMouseActivate(pDesktopWnd, nHitTest, message)


#---------------------------------------------------------------------------
# OnContextMenu
#---------------------------------------------------------------------------
def OnContextMenu(self, pWnd, point) -> None:
    CWnd.OnContextMenu(pWnd, point)

    for i in range(0, m_PageList.GetSize()):
        pi = m_PageList[i]

        btnrect: "RECT" = None
        pi.pwndButton.GetWindowRect( btnrect )

        if point.x >= btnrect.left and point.x <= btnrect.right and point.y >= btnrect.top and point.y <= btnrect.bottom:
            menu: "CMenu" = None
            if menu.CreatePopupMenu():
                menu.AppendMenu(MF_STRING, RC_IDM_EXPANDALL, "Expand all" )
                menu.AppendMenu(MF_STRING, RC_IDM_COLLAPSEALL, "Collapse all" )
                menu.AppendMenu(MF_SEPARATOR, 0, "" )

                #Add all pages with checked style for expanded ones
                for i in range(0, m_PageList.GetSize()):
                    cstrPageName: "CString" = None
                    m_PageList[i].pwndButton.GetWindowText(cstrPageName)
                    menu.AppendMenu(MF_STRING, RC_IDM_STARTPAGES+i, cstrPageName)
                    if m_PageList[i].bExpanded:
                        menu.CheckMenuItem(RC_IDM_STARTPAGES+i, MF_CHECKED)

                menu.TrackPopupMenu(TPM_LEFTALIGN|TPM_LEFTBUTTON, point.x, point.y, self)

            break
