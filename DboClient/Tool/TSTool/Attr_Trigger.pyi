# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_Trigger.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_Trigger.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_Trigger 대화 상자입니다.

class CAttr_Trigger(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2893(IntEnum):
        IDD = IDD_TS_TRIGGER_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_tID: "DWORD" = None
    self.m_ctrRepeat: "CButton" = None
    self.m_ctrCanShare: "CButton" = None
    self.m_ctrOutStateMsg: "CButton" = None
    self.m_uiTitle: "DWORD" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedTsTriggerAttrDefIndexBtn(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedTsTriggerAttrRwdApplyBtn(self) -> "afx_msg void": ...
