# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldColorPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/FieldColorPropDlg.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


# CFieldColorPropDlg 대화 상자입니다.

from colourpicker import *  # noqa: F403 (it is fine)

class CFieldColorPropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2260(IntEnum):
        IDD = IDD_ATTR_FIELDCOLOR

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...
    def SetColor(self, r, g, b) -> None: ...

    self.m_strColorR: "CString" = None
    self.m_strColorG: "CString" = None
    self.m_strColorB: "CString" = None
    self.m_clrDiffuser: "COLORREF" = None
    self.m_clrPicker: "CColourPicker" = None

    # protected:  (we are all consenting adults here)
    def ApplyData(self, pClr) -> None: ...

    # protected:  (we are all consenting adults here)
    self.m_clr: "RwRGBA" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCancel(self) -> "afx_msg void": ...
