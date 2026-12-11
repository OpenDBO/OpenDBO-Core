# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/SLPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/SLPropDlg.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from colourpicker import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)
from NtlWorldSLManger import *  # noqa: F403 (it is fine)


class CSLPropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    class AnonymousEnum5032(IntEnum):
        IDD = IDD_ATTR_SL

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_StrSoftness: "CString" = None
    self.m_StrSLClrR: "CString" = None
    self.m_StrSLClrG: "CString" = None
    self.m_StrSLClrB: "CString" = None
    self.m_StrBrightnessMin: "CString" = None
    self.m_StrBrightnessMax: "CString" = None

    self.m_SLClrPickeer: "CColourPicker" = None
    self.m_SLDirCombo: "CComboBox" = None
    self.m_ApplySlopeLighting: "CButton" = None
    self.m_ClrSL: "COLORREF" = None

    # public:  (we are all consenting adults here)
    def DestroyWindow(self) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def SetData(self, NtlWorldSL, IsMultipleSelected=False) -> None: ...
    def SetColor(self, r, g, b) -> None: ...
    def GetSLData(self, Pos, NtlWorldSL) -> "RwBool": ...
