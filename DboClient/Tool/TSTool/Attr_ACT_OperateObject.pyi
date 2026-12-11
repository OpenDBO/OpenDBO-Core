# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_OperateObject.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_OperateObject.h` (45 lines of C++)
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


# CAttr_ACT_OperateObject 대화 상자입니다.

class CAttr_ACT_OperateObject(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    # 현재 데이터 사용시 true가 시작,
    # false가 종료로 사용되서 아래와 같이 맞추어 놓았음.
    class AnonymousEnum3195(IntEnum):
        eOPERATEOBJECT_TYPE_END = auto()
        eOPERATEOBJECT_TYPE_START = auto()

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum6997(IntEnum):
        IDD = IDD_TS_ACT_OPERATEOBJECT_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_taID: "DWORD" = None
    self.m_ctrTypeCtrl: "CComboBox" = None
    self.m_dwOperateTime: "DWORD" = None
    self.m_dwDirectionTblIdx: "DWORD" = None
