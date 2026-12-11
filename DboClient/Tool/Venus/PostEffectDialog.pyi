# -*- coding: utf-8 -*-
"""
DboClient/Tool/Venus/PostEffectDialog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/Venus/PostEffectDialog.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from afxcmn import *  # noqa: F403 (it is fine)


# CPostEffectDialog dialog

from MacSliderCtrl import *  # noqa: F403 (it is fine)
from MacButtons import *  # noqa: F403 (it is fine)

class CPostEffectDialog(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # standard constructor
    def __del__(self): ...

    def GetInstance(self) -> "CPostEffectDialog": ...


    def InitSliderButton(self, pSlider, nStart, nEnd, nTic, color) -> None: ...

    # Dialog Data
    class AnonymousEnum5958(IntEnum):
        IDD = IDD_POST_EFFFECT

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV support

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    self.m_btnFilterEnable: "CButton" = None
    # public:  (we are all consenting adults here)
    self.m_sliderPowerHeight: "CMacSliderCtrl" = None
    # public:  (we are all consenting adults here)
    self.m_sliderSpaceHeight: "CMacSliderCtrl" = None
    # public:  (we are all consenting adults here)
    self.m_strPowerHeight: "CString" = None
    # public:  (we are all consenting adults here)
    self.m_strSpaceHeight: "CString" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedFilterEnable(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnHScroll(self, nSBCode, nPos, pScrollBar) -> "afx_msg void": ...
