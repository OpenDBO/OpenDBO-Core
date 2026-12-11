# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_CONT_Proposal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_CONT_Proposal.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_CONT_Proposal 대화 상자입니다.

class CAttr_CONT_Proposal(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum9515(IntEnum):
        IDD = IDD_TS_CONT_PROPOSAL_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_tcID: "DWORD" = None
    self.m_ctrDisplaySummary: "CButton" = None
    self.m_uiTitle: "DWORD" = None
    self.m_uiArea: "DWORD" = None
    self.m_uiGoal: "DWORD" = None
    self.m_uiGrade: "DWORD" = None
    self.m_ctrGradeType: "CComboBox" = None
    self.m_uiSort: "DWORD" = None
    self.m_uiContents: "DWORD" = None
    self.m_tcRewardID: "DWORD" = None
