# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteWaterTab.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteWaterTab.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CPaletteWaterTab 대화 상자입니다.

class CPaletteWaterTab(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum5898(IntEnum):
        IDD = IDD_WATER_TAB

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...
    # public:  (we are all consenting adults here)
    self.m_TabCtrl: "CTabCtrl" = None
    # public:  (we are all consenting adults here)
    def OnTcnSelchangeWaterTab(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnTcnSelchangingWaterTab(self, pNMHDR, pResult) -> "afx_msg void": ...
