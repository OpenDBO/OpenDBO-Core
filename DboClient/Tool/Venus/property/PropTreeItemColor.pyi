# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/property/PropTreeItemColor.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/property/PropTreeItemColor.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CPropTreeItemColor
from PropTreeItem import *  # noqa: F403 (it is fine)

class CPropTreeItemColor(CWnd, CPropTreeItem):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this
        # protected:  (we are all consenting adults here)
    self.m_cColor: "COLORREF" = None
    self.m_cPrevColor: "COLORREF" = None
    self.m_rcButton: "CRect" = None
    self.m_nSpot: "LONG" = None
    self.m_bButton: "BOOL" = None
    self.m_bInDialog: "BOOL" = None

    self.s_pColors: "COLORREF" = None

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
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnClose(self) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnSetCursor(self, pWnd, nHitTest, message) -> "afx_msg BOOL": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
