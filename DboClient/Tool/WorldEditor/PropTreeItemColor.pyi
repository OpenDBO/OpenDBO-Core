# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/PropTreeItemColor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/PropTreeItemColor.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_PROPTREEITEMCOLOR_H__50C09AC0_1F02_4150_AA6A_5151345D87A2__INCLUDED_)  (preprocessor? i barely know her)
AFX_PROPTREEITEMCOLOR_H__50C09AC0_1F02_4150_AA6A_5151345D87A2__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# PropTreeItemColor.h : header file
#
#  Copyright (C) 1998-2001 Scott Ramsay
#	sramsay@gonavi.com
#	http://www.gonavi.com
#
#  This material is provided "as is", with absolutely no warranty expressed
#  or implied. Any use is at your own risk.
#
#  Permission to use or copy this software for any purpose is hereby granted
#  without fee, provided the above notices are retained on all copies.
#  Permission to modify the code and to distribute modified code is granted,
#  provided the above notices are retained, and a notice that the code was
#  modified is included with the above copyright notice.
#
#	If you use this code, drop me an email.  I'd like to know if you find the code
#	useful.

from PropTreeItem import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# CPropTreeItemColor window

class CPropTreeItemColor(CWnd, CPropTreeItem):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)
    # The attribute area needs drawing
    def DrawAttribute(self, pDC, rc) -> None: ...

    # Retrieve the item's attribute value
    def GetItemValue(self) -> "LPARAM": ...

    # Set the item's attribute value
    def SetItemValue(self, lParam) -> None: ...

    # Called when attribute area has changed size
    def OnMove(self) -> None: ...

    # Called when the item needs to refresh its data
    def OnRefresh(self) -> None: ...

    # Called when the item needs to commit its changes
    def OnCommit(self) -> None: ...

    # Called to activate the item
    def OnActivate(self) -> None: ...

    def SetDefaultColorsList(self, pColors) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_cColor: "COLORREF" = None
    self.m_cPrevColor: "COLORREF" = None
    self.m_rcButton: "CRect" = None
    self.m_nSpot: "LONG" = None
    self.m_bButton: "BOOL" = None
    self.m_bInDialog: "BOOL" = None

    self.s_pColors: "COLORREF" = None

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CPropTreeItemColor)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CPropTreeItemColor)
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnClose(self) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnSetCursor(self, pWnd, nHitTest, message) -> "afx_msg BOOL": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Visual C++ will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_PROPTREEITEMCOLOR_H__50C09AC0_1F02_4150_AA6A_5151345D87A2__INCLUDED_)
