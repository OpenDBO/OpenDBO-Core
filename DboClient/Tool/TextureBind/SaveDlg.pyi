# -*- coding: utf-8 -*-
"""
DboClient/Tool/TextureBind/SaveDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TextureBind/SaveDlg.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CSaveDlg 대화 상자입니다.

class CSaveDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum175(IntEnum):
        IDD = IDD_DIALOG_SAVE

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_cbbSaveType: "CComboBox" = None
    self.m_szSavePath: "CString" = None
    self.m_nSaveType: "int" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedButtonSavePath(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnCbnSelchangeComboSaveType(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
