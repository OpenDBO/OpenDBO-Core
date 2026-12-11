# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePerformancePVS.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePerformancePVS.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CPalettePerformancePVS 대화 상자입니다.

class CPalettePerformancePVS(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8837(IntEnum):
        IDD = IDD_PERFORMANCE_PVS

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...
    # public:  (we are all consenting adults here)
    def OnBnClickedLosFullBuild(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedLosFullDestroy(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_PVSBMPName: "CString" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedLoadPvsBmp(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedReport(self) -> "afx_msg void": ...
