# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_WorldPlayScript.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_WorldPlayScript.h` (52 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_ACT_WorldPlayScript 대화 상자입니다.

class CAttr_ACT_WorldPlayScript(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    vecdef_ControlList = list
    vecdef_MapList = dict

    # protected:  (we are all consenting adults here)
    class AnonymousEnum2502(IntEnum):
        WPS_INVLAID = 0xff

    # protected:  (we are all consenting adults here)
    self.m_defMapList: "vecdef_MapList" = None
    self.m_nCurSelIndex: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum3624(IntEnum):
        IDD = IDD_TS_ACT_WORLDPLAYSCRIPT_ATTR_DIAG

    def InitData(self) -> None: ...

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_taID: "DWORD" = None
    self.m_ctrStart: "CComboBox" = None
    self.m_ctrUOFailed: "CButton" = None
    self.m_dwScriptID: "DWORD" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeTsActAttrWorldplayscriptStartCombo(self) -> "afx_msg void": ...
