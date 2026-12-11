# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/MainMenuTreeCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/MainMenuTreeCtrl.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from TSToolDefine import *  # noqa: F403 (it is fine)


# CMainMenuTreeCtrl 뷰입니다.

class CMainMenuTreeCtrl(CTreeCtrl):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def ClearAll(self) -> None: ...

    def AddMainGroup(self) -> None: ...
    def DelMainGroup(self) -> None: ...

    def AddExceptionGroup(self, tgID) -> None: ...
    def DelExceptionGroup(self, tgID) -> None: ...

    # public:  (we are all consenting adults here)
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnTvnSelchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
