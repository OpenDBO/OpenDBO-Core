# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPLogView.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPLogView.h` (41 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CMPPLogView 뷰입니다.
# read only log under the pane tabs

class CMPPLogView(CEditView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    self.m_pInstance: "CMPPLogView" = None

    # public:  (we are all consenting adults here)
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # public:  (we are all consenting adults here)
    def GetInstance(self) -> "CMPPLogView":
        return m_pInstance

    def AddLog(self, strLog) -> None: ...

    # protected:  (we are all consenting adults here)
    def PreCreateWindow(self, cs) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

    def AddLogView(strLog) -> None:
        if CMPPLogView.GetInstance():
            CMPPLogView.GetInstance().AddLog(strLog)
