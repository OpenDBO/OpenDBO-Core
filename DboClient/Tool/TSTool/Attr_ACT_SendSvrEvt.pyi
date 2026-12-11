# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_SendSvrEvt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_SendSvrEvt.h` (58 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_ACT_SendSvrEvt 대화 상자입니다.

class CAttr_ACT_SendSvrEvt(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    vecdef_ControlList = list
    vecdef_MapList = dict

    # protected:  (we are all consenting adults here)
    self.m_defMapList: "vecdef_MapList" = None
    self.m_nCurSelIndex: "int" = None

    self.m_defMapSubList: "vecdef_MapList" = None
    self.m_nCurSubSelIndex: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum7658(IntEnum):
        IDD = IDD_TS_ACT_SEND_SVR_EVT_ATTR_DIAG

    def InitData(self) -> None: ...
    def InitSubData(self) -> None: ...

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_taID: "DWORD" = None
    self.m_ctrEvtType: "CComboBox" = None
    self.m_ctrEvtTSType: "CComboBox" = None
    self.m_dwEvtId: "DWORD" = None
    self.m_dwTblIdx: "DWORD" = None

    self.m_ctrEvtSendType: "CComboBox" = None
    self.m_fEvtSendRadius: "float" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeTsActAttrSendSvrEvtEvtTypeCombo(self) -> None: ...
    def OnCbnSelchangeTsActAttrSendSvrEvtSendTypeCombo(self) -> None: ...
