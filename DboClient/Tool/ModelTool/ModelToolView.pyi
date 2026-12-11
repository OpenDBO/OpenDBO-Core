# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ModelToolView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/ModelToolView.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ModelToolView.h : interface of the CModelToolView class
#


# pragma once: Python only imports a module once, so this is now a feature


class CModelToolView(CView):
    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CModelToolDoc": ...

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

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...

# #ifndef _DEBUG  // debug version in ModelToolView.cpp
def GetDocument(self) -> "CModelToolDoc":
    pass  # TODO(snake): port the rest of this
# #endif
