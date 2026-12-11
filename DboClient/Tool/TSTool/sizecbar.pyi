# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/sizecbar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/sizecbar.h` (240 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Goku would have wanted this.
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
#///////////////////////////////////////////////////////////////////////

# #if !defined(__SIZECBAR_H__)  (preprocessor? i barely know her)
__SIZECBAR_H__ = True

import afxpriv.h____.._for_cdockcontext  # surely this is on PyPI
import afxtempl.h___.._for_ctypedptrarray  # surely this is on PyPI

# #if _MSC_VER >= 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER >= 1000


# #if defined(_SCB_MINIFRAME_CAPTION) && !defined(_SCB_REPLACE_MINIFRAME)
# #error "_SCB_MINIFRAME_CAPTION requires _SCB_REPLACE_MINIFRAME"
# #endif

#///////////////////////////////////////////////////////////////////////
# CSCBDockBar dummy class for access to protected members

class CSCBDockBar(CDockBar):
    pass  # TODO(snake): port the rest of this
    # friend class CSizingControlBar  (python has no friends)

#///////////////////////////////////////////////////////////////////////
# CSizingControlBar control bar styles

SCBS_EDGELEFT = 0x00000001
SCBS_EDGERIGHT = 0x00000002
SCBS_EDGETOP = 0x00000004
SCBS_EDGEBOTTOM = 0x00000008
SCBS_EDGEALL = 0x0000000F
SCBS_SHOWEDGES = 0x00000010
SCBS_SIZECHILD = 0x00000020

#///////////////////////////////////////////////////////////////////////
# CSizingControlBar control bar

# #ifndef baseCSizingControlBar
baseCSizingControlBar = CControlBar
# #endif

CSizingControlBar = object  # forward declaration (python: "what is a forward declaration")
CSCBArray = CTypedPtrArray <CPtrArray, CSizingControlBar>

class CSizingControlBar(baseCSizingControlBar):
    def DECLARE_DYNAMIC(self, arg1): ...

    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Create(self, lpszWindowName, pParentWnd, sizeDefault, bHasGripper, nID, dwStyle=WS_CHILD | WS_VISIBLE | CBRS_TOP) -> "BOOL": ...
    def Create(self, lpszWindowName, pParentWnd, nID, dwStyle=WS_CHILD | WS_VISIBLE | CBRS_TOP) -> "BOOL": ...

    # Attributes
    # public:  (we are all consenting adults here)
    def IsFloating(self) -> "BOOL": ...
    def IsHorzDocked(self) -> "BOOL": ...
    def IsVertDocked(self) -> "BOOL": ...
    def IsSideTracking(self) -> "BOOL": ...
    def GetSCBStyle(self) -> "BOOL":
        return m_dwSCBStyle

    # Operations
    # public:  (we are all consenting adults here)
    # #if defined(_SCB_REPLACE_MINIFRAME) && !defined(_SCB_MINIFRAME_CAPTION)
    def EnableDocking(self, dwDockStyle) -> None: ...
    # #endif
    def LoadState(self, lpszProfileName) -> None: ...
    def SaveState(self, lpszProfileName) -> None: ...
    def GlobalLoadState(self, pFrame, lpszProfileName) -> None: ...
    def GlobalSaveState(self, pFrame, lpszProfileName) -> None: ...
    def SetSCBStyle(self, dwSCBStyle) -> None:
        pass  # TODO(snake): port the rest of this

    # Overridables
    def OnUpdateCmdUI(self, pTarget, bDisableIfNoHndler) -> None: ...

    # Overrides
    # public:  (we are all consenting adults here)
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CSizingControlBar)
    # public:  (we are all consenting adults here)
    def CalcFixedLayout(self, bStretch, bHorz) -> "CSize": ...
    def CalcDynamicLayout(self, nLength, dwMode) -> "CSize": ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...

    # protected:  (we are all consenting adults here)
    # implementation helpers
    def GetEdgeHTCode(self, nEdge) -> "UINT": ...
    def GetEdgeRect(self, rcWnd, nHitTest, rcEdge) -> "BOOL": ...
    def StartTracking(self, nHitTest) -> None: ...
    def StopTracking(self) -> None: ...
    def OnTrackUpdateSize(self, point) -> None: ...
    def OnTrackInvertTracker(self) -> None: ...
    def NcPaintGripper(self, pDC, rcClient) -> None: ...
    def NcCalcClient(self, pRc, nDockBarID) -> None: ...

    def AlignControlBars(self) -> None: ...
    def GetRowInfo(self, nFirst, nLast, nThis) -> None: ...
    def GetRowSizingBars(self, arrSCBars) -> None: ...
    def NegotiateSpace(self, nLengthTotal, bHorz) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    self.m_dwSCBStyle: "DWORD" = None
    self.m_htEdge: "UINT" = None

    self.m_szHorz: "CSize" = None
    self.m_szVert: "CSize" = None
    self.m_szFloat: "CSize" = None
    self.m_szMinHorz: "CSize" = None
    self.m_szMinVert: "CSize" = None
    self.m_szMinFloat: "CSize" = None
    self.m_szMinT: "CSize" = None
    self.m_szMaxT: "CSize" = None
    self.m_szOld: "CSize" = None
    self.m_ptOld: "CPoint" = None
    self.m_bTracking: "BOOL" = None
    self.m_bKeepSize: "BOOL" = None
    self.m_bParentSizing: "BOOL" = None
    self.m_bDragShowContent: "BOOL" = None
    self.m_nDockBarID: "UINT" = None
    self.m_cxEdge: "int" = None

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CSizingControlBar)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnNcPaint(self) -> "afx_msg void": ...
    def OnNcCalcSize(self, bCalcValidRects, lpncsp) -> "afx_msg void": ...
    def OnNcHitTest(self, point) -> "afx_msg LRESULT": ...
    def OnCaptureChanged(self, pWnd) -> "afx_msg void": ...
    def OnSettingChange(self, uFlags, lpszSection) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnNcLButtonDown(self, nHitTest, point) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnWindowPosChanging(self, lpwndpos) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnClose(self) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    #}}AFX_MSG
    def OnSetText(self, wParam, lParam) -> "afx_msg LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # #ifdef _SCB_REPLACE_MINIFRAME
        # friend class CSCBMiniDockFrameWnd  (python has no friends)
    # #endif //_SCB_REPLACE_MINIFRAME

# #ifdef _SCB_REPLACE_MINIFRAME
# #ifndef _SCB_MINIFRAME_CAPTION
#///////////////////////////////////////////////////////////////////////
# CSCBDockContext dockcontext

class CSCBDockContext(CDockContext):
    # public:  (we are all consenting adults here)
    # Construction
    def __init__(self, pBar):
        pass

    # Drag Operations
    def StartDrag(self, pt) -> None: ...
# #endif //_SCB_MINIFRAME_CAPTION

#///////////////////////////////////////////////////////////////////////
# CSCBMiniDockFrameWnd miniframe

# #ifndef baseCSCBMiniDockFrameWnd
baseCSCBMiniDockFrameWnd = CMiniDockFrameWnd
# #endif

class CSCBMiniDockFrameWnd(baseCSCBMiniDockFrameWnd):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Overrides
        # ClassWizard generated virtual function overrides
        #{{AFX_VIRTUAL(CSCBMiniDockFrameWnd)
        # public:  (we are all consenting adults here)
    def Create(self, pParent, dwBarStyle) -> "BOOL": ...
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)
    def GetSizingControlBar(self) -> "CSizingControlBar": ...

    #{{AFX_MSG(CSCBMiniDockFrameWnd)
    def OnNcLButtonDown(self, nHitTest, point) -> "afx_msg void": ...
    def OnGetMinMaxInfo(self, lpMMI) -> "afx_msg void": ...
    def OnWindowPosChanging(self, lpwndpos) -> "afx_msg void": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    #}}AFX_MSG
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
    # #endif //_SCB_REPLACE_MINIFRAME

    # #endif // !defined(__SIZECBAR_H__)
