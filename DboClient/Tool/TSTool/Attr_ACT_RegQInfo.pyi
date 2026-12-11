# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_RegQInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_RegQInfo.h` (77 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_ACT_RegQInfo 대화 상자입니다.

class CAttr_ACT_RegQInfo(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum5531(IntEnum):
        IDD = IDD_TS_ACT_REGQINFO_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_taID: "DWORD" = None
    self.m_uiTitle: "DWORD" = None
    self.m_uiArea: "DWORD" = None
    self.m_uiGoal: "DWORD" = None
    self.m_uiGrade: "DWORD" = None
    self.m_ctrGradeType: "CComboBox" = None
    self.m_uiSort: "DWORD" = None
    self.m_uiContents: "DWORD" = None
    self.m_tcRewardID: "DWORD" = None

    self.m_ctrTaskBtn: "CButton" = None
    self.m_ctrScenBtn: "CButton" = None
    self.m_ctrTimeMachineBtn: "CButton" = None
    self.m_ctrChangJobBtn: "CButton" = None
    self.m_ctrDragonBallBtn: "CButton" = None
    self.m_ctrTLQBtn: "CButton" = None

    self.m_dwWId0: "DWORD" = None
    self.m_dwTTip0: "DWORD" = None
    self.m_fX0: "float" = None
    self.m_fY0: "float" = None
    self.m_fZ0: "float" = None

    self.m_dwWId1: "DWORD" = None
    self.m_dwTTip1: "DWORD" = None
    self.m_fX1: "float" = None
    self.m_fY1: "float" = None
    self.m_fZ1: "float" = None

    self.m_dwWId2: "DWORD" = None
    self.m_dwTTip2: "DWORD" = None
    self.m_fX2: "float" = None
    self.m_fY2: "float" = None
    self.m_fZ2: "float" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrRegqinfoStTaskCheck(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrRegqinfoStScenarioCheck(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrRegqinfoStTimemachineCheck(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrRegqinfoStDragonballCheck(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrRegqinfoStChangejopCheck(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
