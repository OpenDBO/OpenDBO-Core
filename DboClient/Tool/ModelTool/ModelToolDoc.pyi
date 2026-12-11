# -*- coding: utf-8 -*-
"""
DboClient/Tool/ModelTool/ModelToolDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/ModelTool/ModelToolDoc.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ModelToolDoc.h : interface of the CModelToolDoc class
#


# pragma once: Python only imports a module once, so this is now a feature


class CModelToolDoc(CDocument):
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
    def OnNewDocument(self) -> "BOOL": ...
    def Serialize(self, ar) -> None: ...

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
    def OnOpenDocument(self, lpszPathName) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnFileNew(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnFileSave(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnFileSaveAs(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnViewViewhierarchy(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnViewViewworld(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnUpdateViewViewworld(self, pCmdUI) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnViewViewwireframe(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnUpdateViewViewhierarchy(self, pCmdUI) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnUpdateViewViewwireframe(self, pCmdUI) -> "afx_msg void": ...
