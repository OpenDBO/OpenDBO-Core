# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/SplinePathListCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/SplinePathListCtrl.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CSplinePathListCtrl
from VenusGridCtrl import *  # noqa: F403 (it is fine)

class CSplinePathListCtrl(CVenusGridCtrl):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_image: "CImageList" = None  #Must provide an imagelist

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def InitializeGrid(self) -> None: ...

    def RebuildSplinePath(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    def OnContextMenu(self, pWnd, point) -> "afx_msg void": ...
    def OnCreatePath(self) -> "afx_msg void": ...
    def OnDeletePath(self) -> "afx_msg void": ...
    def OnLvnItemchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnNMDblclk(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnEditCopy(self) -> "afx_msg void": ...
    def OnEditCut(self) -> "afx_msg void": ...
    def OnEditPaste(self) -> "afx_msg void": ...
    def OnKeyDown(self, nChar, nRepCnt, nFlags) -> "afx_msg void": ...
