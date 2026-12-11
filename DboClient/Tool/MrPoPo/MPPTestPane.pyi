# -*- coding: utf-8 -*-
"""
DboClient/Tool/MrPoPo/MPPTestPane.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/MrPoPo/MPPTestPane.h` (65 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)

# CMPPTestPane 폼 뷰입니다.

class CMPPTestPane(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum6595(IntEnum):
        IDD = IDD_MPPTESTPANE
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnInitialUpdate(self) -> None: ...
    def OnBnClickedBtnCrowdChange(self) -> "afx_msg void": ...
    def OnBnClickedBtObserverIndex(self) -> "afx_msg void": ...
    def OnBnClickedBtObserverLua(self) -> "afx_msg void": ...
    def OnBnClickedBtTest1(self) -> "afx_msg void": ...
    def OnBnClickedBtTest2(self) -> "afx_msg void": ...
    def OnBnClickedBtTest3(self) -> "afx_msg void": ...
    def OnBnClickedBtFreecamera(self) -> "afx_msg void": ...
    def OnBnClickedBtRenderScouter(self) -> "afx_msg void": ...
    def OnCbnSelchangeTenkaichi(self) -> "afx_msg void": ...
    def OnCbnSelchangeColorchange(self) -> "afx_msg void": ...
    def OnCbnSelchangeStatechange(self) -> "afx_msg void": ...
    def OnCbnSelchangeTransform(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    self.m_cbCrowdTest: "CComboBox" = None
    self.m_edObserverIndex: "CEdit" = None
    self.m_edObserverLua: "CEdit" = None
    self.m_edTest1: "CEdit" = None
    self.m_edTest2: "CEdit" = None
    self.m_edTest3: "CEdit" = None
    self.m_cmbTenkaichi: "CComboBox" = None
    self.m_cbColorChange: "CComboBox" = None
    self.m_cbStateChange: "CComboBox" = None
    self.m_cbTransform: "CComboBox" = None
    # public:  (we are all consenting adults here)
    self.m_cbStunType: "CComboBox" = None
    # public:  (we are all consenting adults here)
    def OnCbnSelchangeStuntype(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtTargetMarking(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedBtPushing(self) -> "afx_msg void": ...
