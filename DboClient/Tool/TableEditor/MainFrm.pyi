# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/MainFrm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/MainFrm.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# MainFrm.h : interface of the CMainFrame class
#

# pragma once: Python only imports a module once, so this is now a feature

from FileView import *  # noqa: F403 (it is fine)
from Table import *  # noqa: F403 (it is fine)
from ActionBar import *  # noqa: F403 (it is fine)

# Fixed, flat layout: a thin action bar, the table tab strip below it, and
# the row list / property grid splitting the rest of the window. No
# dockable/floatable/auto-hide panes -- CMainFrame positions everything
# itself in RepositionPanels().
class CMainFrame(CFrameWndEx):

    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # public:  (we are all consenting adults here)
    def PreCreateWindow(self, cs) -> "BOOL": ...
    def LoadFrame(self, nIDResource, dwDefaultStyle=WS_OVERLAPPEDWINDOW | FWS_ADDTOTITLE, pParentWnd=None, pContext=None) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # The doc/view framework rebuilds the caption from the (unused, always
    # "Untitled") document title every time it thinks something relevant
    # changed -- a one-time SetWindowText would just get overwritten later.
    # Overriding this hook instead makes every such rebuild land on our
    # fixed title.
    def OnUpdateFrameTitle(self, bAddToTitle) -> None: ...

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    # No CMFCMenuBar/docking machinery at all -- a flat, self-drawn action
    # bar (see ActionBar.h) stands in for the traditional dropdown "File"
    # menu, and everything below it is a plain fixed child window.
    self.m_wndActionBar: "CActionBar" = None
    self.m_wndFileView: "CFileView" = None

    def RepositionPanels(self) -> None: ...
    def ApplyModernChrome(self) -> None: ...

    # Reloads the table container from strPath using eLoadingMethod and
    # refreshes the tab bar / row list / property grid to match. Returns
    # false (and shows a message box) if the reload failed.
    def ReloadTables(self, strPath, eLoadingMethod) -> "bool": ...

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnTableLoadRdf(self) -> "afx_msg void": ...
    def OnTableSaveRdf(self) -> "afx_msg void": ...
    def OnTableLoadXml(self) -> "afx_msg void": ...
    def OnTableSaveXml(self) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
