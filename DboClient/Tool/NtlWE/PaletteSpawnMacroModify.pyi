# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteSpawnMacroModify.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteSpawnMacroModify.h` (39 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CPaletteSpawnMacroModify 대화 상자입니다.

class CPaletteSpawnMacroModify(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1424(IntEnum):
        IDD = IDD_SPAWN_MACRO_MODIFY

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    self.m_StrCoolTime: "CString" = None
    self.m_StrWanderRange: "CString" = None
    self.m_StrMoveRange: "CString" = None
    self.m_StrDelayTime: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_MoveTypeCombo: "CComboBox" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnCbnSelchangeMovetype(self) -> "afx_msg void": ...
