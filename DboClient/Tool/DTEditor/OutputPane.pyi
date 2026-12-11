# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/OutputPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/OutputPane.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# COutputPane

class COutputPane(CWnd):
    def DECLARE_DYNAMIC(self, arg1):

        class COutputEdit(CEdit):
            def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # Attributes
    # public:  (we are all consenting adults here)

    self.m_wndEdit: "COutputEdit" = None

    #
    # void Build();
    # void BuildSuccess();
    # void BuildErrorReport(const char *pError);
    # void BuildError(BYTE byErrorCount);
    #
    # void Compile();
    # void CompileSuccess();
    # void CompileErrorReport(const char *pError);
    # void CompileError(BYTE byErrorCount);

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnCreate(self, lpCreateStruct) -> "afx_msg int": ...
    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
