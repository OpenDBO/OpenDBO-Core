# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/RollupCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/RollupCtrl.h` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#////////////////////////////////////////////////////////////////////////////
#
# RollupCtrl.h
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

# #if !defined(AFX_ROLLUPCTRL_H__23BA7472_F13A_11D4_AC77_0050BADF98BC__INCLUDED_)  (preprocessor? i barely know her)
AFX_ROLLUPCTRL_H__23BA7472_F13A_11D4_AC77_0050BADF98BC__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000

#///////////////////////////////////////////////////////////////////////////
# CRollupCtrl include
import afxtempl  # surely this is on PyPI

#///////////////////////////////////////////////////////////////////////////
# CRollupCtrl structure and defines

@dataclass  # was a struct
class RC_PAGEINFO:
    self.pwndTemplate: "CWnd" = None
    self.pwndButton: "CButton" = None
    self.pwndGroupBox: "CButton" = None
    self.bExpanded: "BOOL" = None
    self.bEnable: "BOOL" = None
    self.bAutoDestroyTpl: "BOOL" = None
    self.pOldDlgProc: "WNDPROC" = None  #Old wndTemplate(Dialog) window proc
    self.pOldButProc: "WNDPROC" = None  #Old wndTemplate(Dialog) window proc

RC_PGBUTTONHEIGHT = 18
RC_SCROLLBARWIDTH = 6
RC_GRPBOXINDENT = 6
RC_SCROLLBARCOLOR = RGB(128,128,128)//RGB(150,180,180)
RC_ROLLCURSOR = MAKEINTRESOURCE(32649) // see IDC_HAND (WINVER >= 0x0500)

#Popup Menu Ids
RC_IDM_EXPANDALL = 0x100
RC_IDM_COLLAPSEALL = 0x101
RC_IDM_STARTPAGES = 0x102

#///////////////////////////////////////////////////////////////////////////
# CRollupCtrl class definition

class CRollupCtrl(CWnd):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)

    # Constructor-Destructor
    def __init__(self): ...
    def __del__(self): ...

    # Methods
    def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL": ...

    def InsertPage(self, caption, pwndTemplate, bAutoDestroyTpl=True, idx=-1) -> "int": ...  #Return page zero-based index
    def InsertPage(self, caption, nIDTemplate, rtc, idx=-1) -> "int": ...  #Return page zero-based index

    def RemovePage(self, idx) -> None: ...  #idx is a zero-based index
    def RemoveAllPages(self) -> None: ...

    def ExpandPage(self, idx, bExpand=True) -> None: ...  #idx is a zero-based index
    def ExpandAllPages(self, bExpand=True) -> None: ...

    def EnablePage(self, idx, bEnable=True) -> None: ...  #idx is a zero-based index
    def EnableAllPages(self, bEnable=True) -> None: ...

    def GetPagesCount(self) -> "int":
        return int(m_PageList.GetSize())

    def GetPageInfo(self, idx) -> "RC_PAGEINFO": ...  #idx is a zero-based index

    # New v1.01 Methods
    def ScrollToPage(self, idx, bAtTheTop=True) -> None: ...
    def MovePageAt(self, idx, newidx) -> "int": ...  #newidx can be equal to -1 (move at end)
    def IsPageExpanded(self, idx) -> "BOOL": ...
    def IsPageEnabled(self, idx) -> "BOOL": ...

    # protected:  (we are all consenting adults here)

    # Internal methods
    def RecalLayout(self) -> None: ...
    def GetPageIdxFromButtonHWND(self, hwnd) -> "int": ...
    def _RemovePage(self, idx) -> None: ...
    def _ExpandPage(self, pi, bExpand) -> None: ...
    def _EnablePage(self, pi, bEnable) -> None: ...
    def _InsertPage(self, caption, dlg, idx, bAutoDestroyTpl) -> "int": ...

    # Datas
    self.m_strMyClass: "CString" = None
    CArray <RC_PAGEINFO*,RC_PAGEINFO*> m_PageList
    int m_nStartYPos, m_nPageHeight
    int m_nOldMouseYPos, m_nSBOffset


    # Window proc
    def DlgWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT CALLBACK": ...
    def ButWindowProc(self, hWnd, uMsg, wParam, lParam) -> "LRESULT CALLBACK": ...

    # public:  (we are all consenting adults here)

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CRollupCtrl)
    # protected:  (we are all consenting adults here)
    def OnCommand(self, wParam, lParam) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CRollupCtrl)
    def OnPaint(self) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    def OnMouseActivate(self, pDesktopWnd, nHitTest, message) -> "afx_msg int": ...
    def OnContextMenu(self, pWnd, point) -> "afx_msg void": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////


    # #endif // !defined(AFX_ROLLUPCTRL_H__23BA7472_F13A_11D4_AC77_0050BADF98BC__INCLUDED_)
