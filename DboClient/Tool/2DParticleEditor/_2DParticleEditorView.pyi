# -*- coding: utf-8 -*-
"""
DboClient/Tool/2DParticleEditor/_2DParticleEditorView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/2DParticleEditor/2DParticleEditorView.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# 2DParticleEditorView.h : interface of the CMy2DParticleEditorView class
#


# pragma once: Python only imports a module once, so this is now a feature


class CMy2DParticleEditorView(CView):
    # protected:  (we are all consenting adults here)  # create from serialization only
    def __init__(self): ...
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Attributes
        # public:  (we are all consenting adults here)
    def GetDocument(self) -> "CMy2DParticleEditorDoc": ...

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

    # public:  (we are all consenting adults here)
    def SetViewCenterPbOffset(self) -> None: ...

    self.m_pInstance: "CMy2DParticleEditorView" = None
    def GetInstance(self) -> "CMy2DParticleEditorView":
        return m_pInstance

    # Generated message map functions
    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnMouseMove(self, nFlags, point) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...

# #ifndef _DEBUG  // debug version in 2DParticleEditorView.cpp
def GetDocument(self) -> "CMy2DParticleEditorDoc":
    pass  # TODO(snake): port the rest of this
# #endif

def GetEditorView() -> "CMy2DParticleEditorView":
    return CMy2DParticleEditorView.GetInstance()
