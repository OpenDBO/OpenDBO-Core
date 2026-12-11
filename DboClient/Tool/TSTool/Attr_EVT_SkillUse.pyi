# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_EVT_SkillUse.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_EVT_SkillUse.h` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_EVT_SkillUse 대화 상자입니다.

class CAttr_EVT_SkillUse(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    vecdef_ControlList = list
    vecdef_MapList = dict

    # protected:  (we are all consenting adults here)
    self.m_defMapList: "vecdef_MapList" = None
    self.m_nCurSelIndex: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    def InitData(self) -> None: ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum4613(IntEnum):
        IDD = IDD_TS_EVT_SKILL_USE_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_ctrSkillTypeCombo: "CComboBox" = None
    self.m_dwSkillTblIdx: "DWORD" = None
    self.m_ctrSkillTargetTypeCombo: "CComboBox" = None
    self.m_dwSkillTargetIdx: "DWORD" = None
    self.m_dwSkillRPFlags: "DWORD" = None

    # public:  (we are all consenting adults here)
    self.m_crtRPKnockDown: "CButton" = None
    self.m_crtRPPower: "CButton" = None
    self.m_crtRPEP: "CButton" = None
    self.m_crtRPKeepTime: "CButton" = None
    self.m_crtRPCastingTime: "CButton" = None
    self.m_crtRPCoolTime: "CButton" = None
    self.m_crtRPGameGuard: "CButton" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedTsEvtAttrSkilluseRpAllBtn(self) -> "afx_msg void": ...
    def OnCbnSelchangeTsEvtAttrSkilluseSkilltypeCombo(self) -> "afx_msg void": ...
