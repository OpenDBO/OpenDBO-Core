# -*- coding: utf-8 -*-
"""
DboClient/Tool/TableEditor/TableEditorDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TableEditor/TableEditorDoc.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



# TableEditorDoc.h : interface of the CTableEditorDoc class
#


# pragma once: Python only imports a module once, so this is now a feature


class CTableEditorDoc(CDocument):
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
    # #ifdef SHARED_HANDLERS  (preprocessor? i barely know her)
    def InitializeSearchContent(self) -> None: ...
    def OnDrawThumbnail(self, dc, lprcBounds) -> None: ...
    # #endif // SHARED_HANDLERS

    # Implementation
    # public:  (we are all consenting adults here)
    def __del__(self): ...
    # #ifdef _DEBUG
    def AssertValid(self) -> None: ...
    def Dump(self, dc) -> None: ...
    # #endif

    # protected:  (we are all consenting adults here)

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):

        # #ifdef SHARED_HANDLERS
        # Helper function that sets search content for a Search Handler
        def SetSearchContent(self, value) -> None: ...
    # #endif // SHARED_HANDLERS
