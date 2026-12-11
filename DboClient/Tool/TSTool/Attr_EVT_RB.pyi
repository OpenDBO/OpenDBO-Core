# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_EVT_RB.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_EVT_RB.h` (35 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)


# CAttr_EVT_RB 대화 상자입니다.

class CAttr_EVT_RB(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1273(IntEnum):
        IDD = IDD_TS_EVT_RB_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_dwRBTblIdx: "DWORD" = None
    self.m_ctrPrivateEnter: "CButton" = None
    self.m_ctrPrivateWin: "CButton" = None
    self.m_ctrPartyEnter: "CButton" = None
    self.m_ctrPartyWin: "CButton" = None
