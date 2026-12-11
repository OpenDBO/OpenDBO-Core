# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TabStrip.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/TabStrip.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI

# Flat, fully self-painted tab strip for CFileView. Standing in for a
# native CTabCtrl: even with TCS_OWNERDRAWFIXED, comctl32 still paints its
# own themed tab frame/edges underneath owner-drawn item content, and its
# built-in overflow (a spin-arrow cluster) looks dated -- with ~59
# registered tables needing a tab each, overflow isn't optional here. This
# control owns 100% of its own painting and scrolling instead, so there is
# no leftover comctl32 chrome at all.
class CTabStrip(CWnd):
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    def Create(self, pParentWnd, nID) -> "BOOL": ...

    def AddTab(self, strText) -> "int": ...
    def DeleteAllTabs(self) -> None: ...
    def GetTabCount(self) -> "int":
        return m_aTabs.size()

    def GetCurSel(self) -> "int":
        return m_nCurSel
    def SetCurSel(self, nIndex) -> None: ...

    # Client-coordinate hit test; returns -1 if the point isn't over a tab.
    def HitTest(self, ptClient) -> "int": ...

    # protected:  (we are all consenting adults here)
    @dataclass  # was a struct
    class STabItem:
        self.strText: "CString" = None
        self.nWidth: "int" = None

    self.m_aTabs: "list" = None
    self.m_nCurSel: "int" = None
    self.m_nHotIndex: "int" = None
    self.m_nScrollOffset: "int" = None
    self.m_bTrackingMouse: "bool" = None

    def NeedsScrolling(self) -> "bool": ...
    def GetContentWidth(self) -> "int": ...
    def GetContentRect(self) -> "CRect": ...
    def GetTabRect(self, nIndex) -> "CRect": ...
    def ScrollBy(self, nDelta) -> None: ...
    def EnsureVisible(self, nIndex) -> None: ...

    # protected:  (we are all consenting adults here)
    def OnPaint(self) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnMouseLeave(self) -> "afx_msg void": ...
    def OnMouseWheel(self, nFlags, zDelta, pt) -> "afx_msg BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # Sent to the parent window when the user clicks a tab. WPARAM is the new
    # selection index. Not sent for programmatic SetCurSel calls.
    TBSTN_SELCHANGE = (WM_APP + 600)
    # Sent to the parent window on a right-click anywhere in the strip, before
    # any selection change -- the parent hit-tests for itself (via HitTest) and
    # decides what, if anything, to select.
    TBSTN_RCLICK = (WM_APP + 601)
