# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/property/PropTreeItemSlider.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/property/PropTreeItemSlider.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CPropTreeItemSlider
from N3Slider import *  # noqa: F403 (it is fine)
from PropTreeItem import *  # noqa: F403 (it is fine)

class CPropTreeItemSlider(CWnd, CPropTreeItem):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)

    self.m_FloatingPointMode: "BOOL" = None
    self.m_FloatingData: "FLOAT" = None

    self.m_ValueString: "CString" = None
    self.m_iMin: "int" = None
    self.m_iMax: "int" = None
    self.m_iPos: "int" = None
    self.m_clrFrom: "COLORREF" = None
    self.m_clrTo: "COLORREF" = None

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

    # public:  (we are all consenting adults here)
    def SetRange(self, iMin, iMax) -> None: ...
    def SetRange(self, fMin, fMax) -> None: ...
    def SetColors(self, From, To) -> None: ...
    def SetPos(self, nPos) -> None: ...
    def GetRangeMin(self) -> "int":
        return m_iMin
    def GetRangeMax(self) -> "int":
        return m_iMax
    def GetPos(self) -> "int":
        return m_iPos
    def GetValue(self) -> "int":
        return m_iMin+m_iPos
    def GetRangeSize(self) -> "int":
        return GetRangeMax()-GetRangeMin()
    def SetFloatingPointMode(self, mode) -> None:
        m_FloatingPointMode = mode

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
    def OnKillFocus(self, pNewWnd) -> "afx_msg void": ...
    def OnClose(self) -> "afx_msg void": ...
