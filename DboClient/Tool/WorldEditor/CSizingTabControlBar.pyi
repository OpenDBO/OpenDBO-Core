# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CSizingTabControlBar.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/WorldEditor/CSizingTabControlBar.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef C_SIZING_TAB_CONTROL_BAR  (preprocessor? i barely know her)
C_SIZING_TAB_CONTROL_BAR = True

from CSizingControlBar import *  # noqa: F403 (it is fine)

class CSizingTabControlBar(CSizingControlBar):
    # protected:  (we are all consenting adults here)

    self.m_font: "CFont" = None
    self.m_tabctrl: "CTabCtrl" = None
    self.m_nActiveTab: "int" = None
    self.m_pActiveView: "CView" = None
    CList <TCB_ITEM *,TCB_ITEM *> m_views

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def SetActiveView(self, nNewTab) -> None: ...
    def SetActiveView(self, pViewClass) -> None: ...
    def GetActiveViewIndex(self) -> "int":
        return m_nActiveTab
    def AddViewes(self) -> "int": ...

    def GetActiveView(self) -> "CView": ...
    def GetView(self, nView) -> "CView": ...
    def GetView(self, pViewClass) -> "CView": ...
    def AddView(self, lpszLabel, pViewClass, pContext=None) -> "BOOL": ...
    def RemoveView(self, nView) -> None: ...

    # protected:  (we are all consenting adults here)

    #{{AFX_VIRTUAL(CSizingTabCtrlBar)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support
    #}}AFX_VIRTUAL

    # protected:  (we are all consenting adults here)

    #{{AFX_MSG(CSizingTabCtrlBar)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnTabSelChange(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnPaint(self) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDblClk(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnLButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnRButtonDown(self, nFlags, point) -> "afx_msg void": ...
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnWindowPosChanged(self, lpwndpos) -> "afx_msg void": ...
    #}}AFX_MSG

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this


    # #endif //C_SIZING_TAB_CONTROL_BAR
