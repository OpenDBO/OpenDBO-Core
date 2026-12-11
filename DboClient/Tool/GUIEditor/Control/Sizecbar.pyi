# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/Sizecbar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/Sizecbar.h` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(SIZECBAR_H_INCLUDED)  (preprocessor? i barely know her)
SIZECBAR_H_INCLUDED = True

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000
# sizecbar.h : header file
#

from Dib import *  # noqa: F403 (it is fine)

#///////////////////////////////////////////////////////////////////////////
# CSizingControlBar control bar

class CSizingControlBar(CControlBar):
    # Construction / destruction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)
    def IsHorz(self) -> "BOOL": ...

    def ToggleDockingPalette(self) -> None: ...

    def SetFloatingSize(self, size) -> None:
        m_sizeFloat = size

    # Operations
    # public:  (we are all consenting adults here)

    # Overridables
    def OnUpdateCmdUI(self, pTarget, bDisableIfNoHndler) -> None: ...

    # Overrides
    # public:  (we are all consenting adults here)
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CSizingControlBar)
    # public:  (we are all consenting adults here)
    def Create(self, pParentWnd, sizeDefault, nID, dwStyle=WS_CHILD | WS_VISIBLE | CBRS_TOP) -> "BOOL": ...
    def CalcFixedLayout(self, bStretch, bHorz) -> "CSize": ...
    def CalcDynamicLayout(self, nLength, dwMode) -> "CSize": ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    def StartTracking(self) -> None: ...
    def StopTracking(self, bAccept) -> None: ...
    def OnInvertTracker(self, rect) -> None: ...

    # implementation helpers
    def ClientToWnd(self, point) -> "CPoint": ...

    def getDockBarID(self) -> "UINT":
        return m_nDockBarID



    # protected:  (we are all consenting adults here)
    self.m_sizeMin: "CSize" = None
    self.m_sizeMax: "CSize" = None
    self.m_sizeHorz: "CSize" = None
    self.m_sizeVert: "CSize" = None
    self.m_sizeFloat: "CSize" = None
    self.m_rectBorder: "CRect" = None
    self.m_rectTracker: "CRect" = None
    self.m_nDockBarID: "UINT" = None
    self.m_ptOld: "CPoint" = None
    self.m_bTracking: "BOOL" = None
    self.m_bInRecalcNC: "BOOL" = None
    self.m_cxEdge: "int" = None

    self.m_WndClassBrush: "HBRUSH" = None
    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CSizingControlBar)
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnSetCursor(self, pWnd, nHitTest, message) -> "afx_msg BOOL": ...
    def OnWindowPosChanged(self, lpwndpos) -> "afx_msg void": ...
    def OnNcPaint(self) -> "afx_msg void": ...
    def OnNcLButtonDown(self, nHitTest, point) -> "afx_msg void": ...
    def OnNcHitTest(self, point) -> "afx_msg LRESULT": ...
    def OnNcCalcSize(self, bCalcValidRects, lpncsp) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnCaptureChanged(self, pWnd) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnGetMinMaxInfo(self, lpMMI) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Developer Studio will insert additional declarations immediately before the previous line.

    # #endif // !defined(SIZECBAR_H_INCLUDED)
