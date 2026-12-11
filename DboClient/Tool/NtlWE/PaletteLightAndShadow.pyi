# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteLightAndShadow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteLightAndShadow.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CPaletteLightAndShadow 대화 상자입니다.

class CPaletteLightAndShadow(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7033(IntEnum):
        IDD = IDD_LIGHT_SHADOW
    class ETAB_ID(IntEnum):
        ETAB_ID_NONE = -1
        ETAB_ID_SHADOW = 0
        # CZ-SS
        #ETAB_ID_SOFT_SPOT,
        ETAB_ID_WORLD_LIGHT = auto()
        ETAB_ID_LIGHT = auto()
        ETAB_ID_LIGHT_MODE = auto()

        ETAB_ID_NUM = auto()
    # protected:  (we are all consenting adults here)
    self.m_eTabID = [None] * ETAB_ID_NUM  # was ETAB_ID[ETAB_ID_NUM]

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_TabCtrl: "CTabCtrl" = None

    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...
    def CreateWorldLightByLightObject(self, pPLEntity) -> None: ...

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnTcnSelchangeSalTab(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTcnSelchangingSalTab(self, pNMHDR, pResult) -> "afx_msg void": ...
