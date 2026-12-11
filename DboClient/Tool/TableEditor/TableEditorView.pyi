# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TableEditorView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/TableEditorView.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# TableEditorView.h : interface of the CTableEditorView class
#

# pragma once: Python only imports a module once, so this is now a feature


class CTableEditorView(CView):
    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CTableEditorDoc": ...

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
    def OnFilePrintPreview(self) -> "afx_msg void": ...
    def OnRButtonUp(self, nFlags, point) -> "afx_msg void": ...
    def OnContextMenu(self, pWnd, point) -> "afx_msg void": ...
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    # #ifndef _DEBUG  // debug version in TableEditorView.cpp
    def GetDocument(self) -> "CTableEditorDoc":
        pass  # TODO(snake): port the rest of this
# #endif
