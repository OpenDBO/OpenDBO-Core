# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnMacro.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnMacro.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CPaletteSpawnMacro 대화 상자입니다.

class CPaletteSpawnMacro(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8585(IntEnum):
        IDD = IDD_SPAWN_MACRO

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_CoolTime: "CString" = None
    self.m_MoveType: "CComboBox" = None
    self.m_WanderRange: "CString" = None
    self.m_MoveRange: "CString" = None
    self.m_DelayTime: "CString" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedCreate(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedDelete(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_SpawnMacro: "CListBox" = None
    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    # public:  (we are all consenting adults here)
    def OnLbnSelchangeSpawnMacro(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def RefreshSMIListCtrl(self) -> "VOID": ...
