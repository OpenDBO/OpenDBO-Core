# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/PropTreeList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/PropTreeList.h` (100 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #if !defined(AFX_PROPTREELIST_H__2E09E831_09F5_44AA_B41D_9C4BF495873C__INCLUDED_)  (preprocessor? i barely know her)
AFX_PROPTREELIST_H__2E09E831_09F5_44AA_B41D_9C4BF495873C__INCLUDED_ = True

# #if _MSC_VER > 1000
# pragma once: Python only imports a module once, so this is now a feature
# #endif // _MSC_VER > 1000
# PropTreeList.h : header file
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

CPropTree = object  # forward declaration (python: "what is a forward declaration")

#///////////////////////////////////////////////////////////////////////////
# CPropTreeList window

class CPropTreeList(CWnd):
    # Construction
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL": ...

    # Attributes
    # public:  (we are all consenting adults here)
    def SetPropOwner(self, pProp) -> None: ...

    # protected:  (we are all consenting adults here)
    # CPropTree class that this class belongs
    self.m_pProp: "CPropTree" = None

    # bitmap back buffer for flicker free drawing
    self.m_BackBuffer: "CBitmap" = None

    # current diminsions of the back buffer
    self.m_BackBufferSize: "CSize" = None

    # splitter pevious position
    self.m_nPrevCol: "LONG" = None

    # TRUE if we are dragging the splitter
    self.m_bColDrag: "BOOL" = None

    # Operations
    # public:  (we are all consenting adults here)
    def UpdateResize(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def RecreateBackBuffer(self, cx, cy) -> None: ...
    def CheckVisibleFocus(self) -> None: ...

    # Overrides
    # ClassWizard generated virtual function overrides
    #{{AFX_VIRTUAL(CPropTreeList)
    #}}AFX_VIRTUAL

    # Implementation
    # public:  (we are all consenting adults here)

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    #{{AFX_MSG(CPropTreeList)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnSetCursor(self, pWnd, nHitTest, message) -> "afx_msg BOOL": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnGetDlgCode(self) -> "afx_msg UINT": ...
    #}}AFX_MSG
    # public:  (we are all consenting adults here)
    def OnVScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    #///////////////////////////////////////////////////////////////////////////

    #{{AFX_INSERT_LOCATION}}
    # Microsoft Visual C++ will insert additional declarations immediately before the previous line.

    # #endif // !defined(AFX_PROPTREELIST_H__2E09E831_09F5_44AA_B41D_9C4BF495873C__INCLUDED_)
