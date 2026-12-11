# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleEditorDoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleEditorDoc.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# 2DParticleEditorDoc.h : interface of the CMy2DParticleEditorDoc class
#

# Gui Library

# pragma once: Python only imports a module once, so this is now a feature


class CMy2DParticleEditorDoc(CDocument):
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

    def NewAttr(self) -> None: ...  #/< an empty document
    def LoadAttr(self, lpszPathName) -> None: ...
    def ClearAttr(self) -> None: ...  #/< deletes the groups and particles of the document

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    g_Doc: "CMy2DParticleEditorDoc" = None
