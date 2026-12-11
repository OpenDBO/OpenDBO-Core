# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_CONT_Reward.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_CONT_Reward.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_CONT_Reward 대화 상자입니다.

class CAttr_CONT_Reward(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum4031(IntEnum):
        IDD = IDD_TS_CONT_REWARD_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_tcID: "DWORD" = None
    self.m_ctrRwdType: "CComboBox" = None
    self.m_dwLTime: "DWORD" = None
    self.m_uiDesc: "DWORD" = None

    self.m_ctrUseRewardTbl: "CButton" = None
    self.m_dwRewardTbl: "DWORD" = None

    self.m_ctrDefRwdType0: "CComboBox" = None
    self.m_dwDefIndex0: "DWORD" = None
    self.m_nDefValue0: "int" = None

    self.m_ctrDefRwdType1: "CComboBox" = None
    self.m_dwDefIndex1: "DWORD" = None
    self.m_nDefValue1: "int" = None

    self.m_ctrDefRwdType2: "CComboBox" = None
    self.m_dwDefIndex2: "DWORD" = None
    self.m_nDefValue2: "int" = None

    self.m_ctrDefRwdType3: "CComboBox" = None
    self.m_dwDefIndex3: "DWORD" = None
    self.m_nDefValue3: "int" = None

    self.m_ctrSelRwdType0: "CComboBox" = None
    self.m_dwSelIndex0: "DWORD" = None
    self.m_nSelValue0: "int" = None

    self.m_ctrSelRwdType1: "CComboBox" = None
    self.m_dwSelIndex1: "DWORD" = None
    self.m_nSelValue1: "int" = None

    self.m_ctrSelRwdType2: "CComboBox" = None
    self.m_dwSelIndex2: "DWORD" = None
    self.m_nSelValue2: "int" = None

    self.m_ctrSelRwdType3: "CComboBox" = None
    self.m_dwSelIndex3: "DWORD" = None
    self.m_nSelValue3: "int" = None
