# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/LightPropDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/LightPropDlg.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

from colourpicker import *  # noqa: F403 (it is fine)

class CLightPropDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    # Dialog Data
    class AnonymousEnum351(IntEnum):
        IDD = IDD_ATTR_LIGHT_NEW

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_ColorAmbient: "COLORREF" = None
    self.m_PickerAmbient: "CColourPicker" = None

    self.m_strColorRAmbient: "CString" = None
    self.m_strColorGAmbient: "CString" = None
    self.m_strColorBAmbient: "CString" = None

    self.m_btnCheckAmbient: "CButton" = None

    self.m_ColorDirectional = [None] * 3  # was COLORREF[3]
    self.m_PickerDirectional = [None] * 3  # was CColourPicker[3]

    self.m_strColorRDirectional = [None] * 3  # was CString[3]
    self.m_strColorGDirectional = [None] * 3  # was CString[3]
    self.m_strColorBDirectional = [None] * 3  # was CString[3]

    self.m_strAngleXDirectional = [None] * 3  # was CString[3]
    self.m_strAngleYDirectional = [None] * 3  # was CString[3]
    self.m_strAngleZDirectional = [None] * 3  # was CString[3]

    self.m_btnCheckDirectional = [None] * 3  # was CButton[3]

    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    def SetAmbient(self, rgbafColor) -> None: ...
    def SetDirectional(self, iIdx, rgbafColor) -> None: ...
    def SetDirectional(self, iIdx, vAngle) -> None: ...


    # public:  (we are all consenting adults here)
    def OnBnClickedOk(self) -> "afx_msg void": ...
