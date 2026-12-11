# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MrPoPoView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/MrPoPoView.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# MrPoPoView.h : interface of the CMrPoPoView class
#


# pragma once: Python only imports a module once, so this is now a feature

import vector  # surely this is on PyPI

#
# \ingroup MrPoPo
# \brief Hosts the tool panes as tabs (config, test, client cheat, graphic)
class CMrPoPoView(CView):
    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CMrPoPoDoc": ...

    # Operations
    # public:  (we are all consenting adults here)

    # Overrides
    # public:  (we are all consenting adults here)
    def OnDraw(self, pDC) -> None: ...  # overridden to draw this view
    def PreCreateWindow(self, cs) -> "BOOL": ...
    # protected:  (we are all consenting adults here)

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)
    def AddPane(self, pViewClass, nCaptionID) -> None: ...  #/< creates a pane view and its tab
    def ShowPane(self, nIndex, bActivate=True) -> None: ...
    def LayoutPanes(self) -> None: ...

    self.m_tabPanes: "CTabCtrl" = None
    list m_vecPanes  #/< owned by their windows (views delete themselves)

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnTabSelChange(self, pNMHDR, pResult) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # #ifndef _DEBUG  // debug version in MrPoPoView.cpp
    def GetDocument(self) -> "CMrPoPoDoc":
        pass  # TODO(snake): port the rest of this
# #endif
