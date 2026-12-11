# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MainFrm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/MainFrm.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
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
        # public:  (we are all consenting adults here)

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # public:  (we are all consenting adults here)
    def PreCreateWindow(self, cs) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def OnCreateClient(self, lpcs, pContext) -> "BOOL": ...

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)  # control bar embedded members
    self.m_wndStatusBar: "CStatusBar" = None
    self.m_wndSplitter: "CSplitterWnd" = None  #/< the pane tabs on top, the log view below

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
