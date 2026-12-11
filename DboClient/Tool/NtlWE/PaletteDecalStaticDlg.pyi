# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteDecalStaticDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteDecalStaticDlg.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# PaletteDecalStaticDlg 대화 상자입니다.

class CPaletteDecalStaticDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2824(IntEnum):
        IDD = IDD_ORNAMENT_DECAL_STATIC

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...
