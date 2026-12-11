# -*- coding: utf-8 -*-
"""
DboClient/Tool/PackEditor/UnPackSelectDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/PackEditor/UnPackSelectDlg.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from NtlPlResourcePack import *  # noqa: F403 (it is fine)


# CUnPackSelectDlg 대화 상자입니다.

class CUnPackSelectDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum4061(IntEnum):
        IDD = IDD_UNPACK_SELECT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_listPack: "CCheckListBox" = None

    self.m_LoadPackType = [None] * MAX_NTL_PACK_TYPE  # was int[MAX_NTL_PACK_TYPE]

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtAll(self) -> "afx_msg void": ...
