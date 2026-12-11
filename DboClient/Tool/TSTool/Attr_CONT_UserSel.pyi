# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_CONT_UserSel.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_CONT_UserSel.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_CONT_UserSel 대화 상자입니다.

class CAttr_CONT_UserSel(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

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
    class AnonymousEnum5707(IntEnum):
        IDD = IDD_TS_CONT_USRSEL_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_ctrWndType: "CComboBox" = None
    self.m_ctrProgType: "CComboBox" = None
    self.m_ctrType: "CComboBox" = None
    self.m_dwTblIdx: "DWORD" = None
    self.m_tcID: "DWORD" = None
    self.m_dwTitle: "DWORD" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeTsContAttrUsrsellWindowTypeCombo(self) -> "afx_msg void": ...
