# -*- coding: utf-8 -*-
"""
DboClient/Tool/DTEditor/CreatePropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/DTEditor/CreatePropDlg.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)


# CCreatePropDlg 대화 상자입니다.

class eCreateType(IntEnum):
    CREATE_SPLINE = auto()
    CREATE_DIRECTION_NODE = auto()

    INVALID_CREATE_TYPE = auto()

class CCreatePropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum982(IntEnum):
        IDD = IDD_ADD_PROP

    # public:  (we are all consenting adults here)
    self.m_nIndex: "int" = None
    self.m_nCreateType: "int" = None
    self.m_strString: "CString" = None

    # public:  (we are all consenting adults here)
    def SetCreateType(self, byType) -> None: ...

    def GetSelectedIndex(self) -> "int": ...
    def GetSelectedString(self) -> "CString": ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_PropList: "CListBox" = None
    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnShowWindow(self, bShow, nStatus) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLbnSelchangeAddPropList(self) -> "afx_msg void": ...
