# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteOrnamentTabDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteOrnamentTabDlg.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)


# CPaletteOrnamentTabDlg 대화 상자입니다.

class CPaletteOrnamentTabDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7286(IntEnum):
        IDD = IDD_ORNAMENT_TAB
    class ETAB_ID(IntEnum):
        ETAB_ID_NONE = -1
        ETAB_ID_ORNAMENT = 0
        ETAB_ID_DECAL = auto()
        ETAB_ID_DECAL_VOLUME = auto()
        ETAB_ID_PLANT = auto()
        ETAB_ID_HEATHAZE = auto()
        ETAB_ID_DOJO = auto()

        ETAB_ID_NUM = auto()
    # protected:  (we are all consenting adults here)
    self.m_eTabID = [None] * ETAB_ID_NUM  # was ETAB_ID[ETAB_ID_NUM]

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_TabCtrl: "CTabCtrl" = None

    # public:  (we are all consenting adults here)
    def OnTcnSelchangeWaterTab(self, pNMHDR, pResult) -> "afx_msg void": ...
    def OnTcnSelchangingWaterTab(self, pNMHDR, pResult) -> "afx_msg void": ...

    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def InitializeWorldData(self) -> "VOID": ...
