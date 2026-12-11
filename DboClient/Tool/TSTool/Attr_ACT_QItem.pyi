# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_QItem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_QItem.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_ACT_QItem 대화 상자입니다.

class CAttr_ACT_QItem(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1884(IntEnum):
        IDD = IDD_TS_ACT_QITEM_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_taID: "DWORD" = None
    self.m_ctrCreateBtn: "CButton" = None
    self.m_ctrDeleteBtn: "CButton" = None

    self.m_ctrDelAllBtn: "CButton" = None

    self.m_dwItemIdx0: "DWORD" = None
    self.m_nItemCnt0: "int" = None
    self.m_fItemProb0: "float" = None

    self.m_dwItemIdx1: "DWORD" = None
    self.m_nItemCnt1: "int" = None
    self.m_fItemProb1: "float" = None

    self.m_dwItemIdx2: "DWORD" = None
    self.m_nItemCnt2: "int" = None
    self.m_fItemProb2: "float" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrQitemCreateCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsActAttrQitemDeleteCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsActAttrQitemDeleteAllBtn(self) -> "afx_msg void": ...
