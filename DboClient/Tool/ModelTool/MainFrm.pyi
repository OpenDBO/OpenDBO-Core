# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/MainFrm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/MainFrm.h` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MainFrm.h : interface of the CMainFrame class
#

# pragma once: Python only imports a module once, so this is now a feature



class CMainFrame(CFrameWnd):

    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # protected:  (we are all consenting adults here)
    self.m_wndColSplitter: "CSplitterWnd" = None
    self.m_wndRowSplitter: "CSplitterWnd" = None
    self.m_wndRowSplitter2: "CSplitterWnd" = None
    # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # public:  (we are all consenting adults here)
    def OnCreateClient(self, lpcs, pContext) -> "BOOL": ...
    def PreCreateWindow(self, cs) -> "BOOL": ...

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)  # control bar embedded members
    self.m_wndToolBar: "CToolBar" = None
    self.m_bCreate: "BOOL" = None

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def GetViewWindow(self) -> "HWND": ...  #/< 중앙의 Viewer Window의 핸들을 반환한다.
    def GetTabWindow(self) -> "HWND": ...  #/< 왼쪽 Tab Window의 핸들을 반환한다.
    def GetRightWindow(self) -> "HWND": ...  #/< 오른쪽 프로퍼티 Window의 핸들을 반환한다.
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
