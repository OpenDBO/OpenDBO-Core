# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_TSState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_TSState.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_ACT_TSState 대화 상자입니다.

class CAttr_ACT_TSState(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum6889(IntEnum):
        IDD = IDD_TS_ACT_TSSTATE_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_taID: "DWORD" = None
    self.m_ctrTypeAddBtn: "CButton" = None
    self.m_ctrTypeRemoveBtn: "CButton" = None
    self.m_ctrTSFailed: "CButton" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrTsstateTypeAddCheck(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrTsstateTypeRemoveCheck(self) -> "afx_msg void": ...
