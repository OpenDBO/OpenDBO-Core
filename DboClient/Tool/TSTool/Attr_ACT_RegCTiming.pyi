# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_RegCTiming.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_RegCTiming.h` (88 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_ACT_RegCTiming 대화 상자입니다.

class CAttr_ACT_RegCTiming(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    class eREG_TYPE(IntEnum):
        eREG_TYPE_UNREG = 0
        eREG_TYPE_REG = 1
        eREG_TYPE_INVALID = 0xff

    # public:  (we are all consenting adults here)
    vecdef_ControlList = list
    vecdef_MapList = dict

    # protected:  (we are all consenting adults here)
    self.m_defMapList: "vecdef_MapList" = None
    self.m_nCurSelIndex: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def InitData(self) -> None: ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum6692(IntEnum):
        IDD = IDD_TS_ACT_REG_C_TIMING_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_taID: "DWORD" = None

    self.m_ctrRegType: "CComboBox" = None

    self.m_ctrMobClick: "CButton" = None
    self.m_dwMobGTblIdx: "DWORD" = None

    self.m_ctrNpcClick: "CButton" = None
    self.m_dwNpcTblIdx: "DWORD" = None

    self.m_ctrObjClick: "CButton" = None
    self.m_dwOCWorldTblIdx: "DWORD" = None
    self.m_dwObjTblIdx: "DWORD" = None

    self.m_ctrEnterRgn: "CButton" = None
    self.m_dwERWorldTblIdx: "DWORD" = None
    FLOAT m_fMinX, m_fMinZ
    FLOAT m_fMaxX, m_fMaxZ

    self.m_ctrGetQItem: "CButton" = None
    self.m_dwQItemTblIdx: "DWORD" = None

    self.m_ctrQTitleClick: "CButton" = None

    self.m_ctrAcceptQuest: "CButton" = None

    self.m_ctrSuccessQuest: "CButton" = None

    self.m_ctrPreReward: "CButton" = None

    self.m_ctrPostReward: "CButton" = None

    self.m_ctrMiniNarration: "CButton" = None
    self.m_dwNarTblIdx: "DWORD" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeTsActAttrRegCTimingTypeCombo(self) -> "afx_msg void": ...
    def OnBnClickedTsActRegCTimingTimingExcMinnarrationBtn(self) -> "afx_msg void": ...
