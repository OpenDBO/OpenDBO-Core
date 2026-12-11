# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PaletteShadow.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/PaletteShadow.h` (78 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from afxwin import *  # noqa: F403 (it is fine)
from colourpicker import *  # noqa: F403 (it is fine)
from NtlWorldShadow import *  # noqa: F403 (it is fine)
from NtlWorldShadowManager import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)


# CPaletteShadow dialog

class CPaletteShadow(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    # Dialog Data
    class AnonymousEnum7905(IntEnum):
        IDD = IDD_SHADOW

    # public:  (we are all consenting adults here)
    def InitializeWorldData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnBnClickedCreateWater(self) -> "afx_msg void": ...
    def OnBnClickedDeleteWater(self) -> "afx_msg void": ...
    def OnBnClickedCreateShadow(self) -> "afx_msg void": ...
    def OnBnClickedDeleteShadow(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def SetColor(self, r, g, b) -> None: ...

    # public:  (we are all consenting adults here)
    self.m_AntiAlias: "CButton" = None
    self.m_Fade: "CButton" = None
    self.m_Direction: "CComboBox" = None
    self.m_BlurPass: "CComboBox" = None
    self.m_MapSize: "CComboBox" = None
    self.m_PSColorR: "CString" = None
    self.m_PSColorG: "CString" = None
    self.m_PSColorB: "CString" = None
    self.m_clrDiffuser: "COLORREF" = None
    self.m_ShadowClrPicker: "CColourPicker" = None

    # public:  (we are all consenting adults here)
    def SetShadowAttr(self, pNtlWorldShadow) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def OnBnClickedPsModify(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_PSOpaSlider: "CSliderCtrl" = None
    # public:  (we are all consenting adults here)
    self.m_StrPSOpa: "CString" = None
    # public:  (we are all consenting adults here)
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
    # protected:  (we are all consenting adults here)
    def WindowProc(self, message, wParam, lParam) -> "LRESULT": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedCreateObjShadow(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedDeleteObjShadow(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_strDoodadPropInfo: "CString" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedCreateShadowProp(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedDeleteShadowProp(self) -> "afx_msg void": ...
    def OnBnClickedUpdateParam(self) -> "afx_msg void": ...
