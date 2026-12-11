# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/MainMenuListCtrl.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/MainMenuListCtrl.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from TSToolDefine import *  # noqa: F403 (it is fine)


# CMainMenuListCtrl 뷰입니다.

class CMainMenuListCtrl(CListCtrl):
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

        # protected:  (we are all consenting adults here)
    CArray< CString, const CString& > m_aStringList

    # public:  (we are all consenting adults here)
    def Init(self) -> None: ...
    def ClearAll(self) -> None: ...

    def AddList(self, strName) -> None: ...

    # public:  (we are all consenting adults here)
    def OnEraseBkgnd(self, pDC) -> "afx_msg BOOL": ...
    def OnNMDblclk(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnLvnItemchanged(self, pNMHDR, pResult) -> "afx_msg void": ...
