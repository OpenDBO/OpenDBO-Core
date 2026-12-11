# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PalettePerformance.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PalettePerformance.h` (51 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CPalettePerformance 대화 상자입니다.

class CPalettePerformance(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum3090(IntEnum):
        IDD = IDD_PERFORMANCE
    class ETAB_ID(IntEnum):
        ETAB_ID_NONE = -1
        ETAB_ID_SECTOR_CULL = 0
        ETAB_ID_OCCLUSION = auto()
        ETAB_ID_PVS = auto()
        ETAB_ID_IMPOSTER = auto()

        ETAB_ID_NUM = auto()
    # protected:  (we are all consenting adults here)
    self.m_eTabID = [None] * ETAB_ID_NUM  # was ETAB_ID[ETAB_ID_NUM]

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
    def OnTcnSelchangePerformaceTab(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnTcnSelchangingPerformaceTab(self, pNMHDR, pResult) -> "afx_msg void": ...
