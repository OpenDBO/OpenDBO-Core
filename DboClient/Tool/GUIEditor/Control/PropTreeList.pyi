# -*- coding: utf-8 -*-
"""
DboClient/Tool/GUIEditor/Control/PropTreeList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/GUIEditor/Control/PropTreeList.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# pragma once: Python only imports a module once, so this is now a feature


CPropTree = object  # forward declaration (python: "what is a forward declaration")

# CPropTreeList

class CPropTreeList(CWnd):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.ApplyPropTreeSetFocus: "BOOL" = None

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

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def Create(self, dwStyle, rect, pParentWnd, nID) -> "BOOL": ...
    def SetPropOwner(self, pProp) -> None: ...

    # Operations
    # public:  (we are all consenting adults here)
    def UpdateResize(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def RecreateBackBuffer(self, cx, cy) -> None: ...
    def CheckVisibleFocus(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnSetCursor(self, pWnd, nHitTest, message) -> "afx_msg BOOL": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnMButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnGetDlgCode(self) -> "afx_msg UINT": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnVScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
