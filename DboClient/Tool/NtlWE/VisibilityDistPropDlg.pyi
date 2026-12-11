# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/VisibilityDistPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/VisibilityDistPropDlg.h` (34 lines of C++)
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


# CVisibilityDistPropDlg 대화 상자입니다.

class CVisibilityDistPropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum173(IntEnum):
        IDD = IDD_VISIBILITY_DIST

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_RangeMin: "CString" = None
    self.m_RangeMax: "CString" = None
    self.m_Dist: "CString" = None
    self.m_AllFields: "CButton" = None

    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...
    def OnBnClickedOk(self) -> "afx_msg void": ...
