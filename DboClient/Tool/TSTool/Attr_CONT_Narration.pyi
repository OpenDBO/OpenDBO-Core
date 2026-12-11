# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_CONT_Narration.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_CONT_Narration.h` (54 lines of C++)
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


# CAttr_CONT_Narration 대화 상자입니다.

class CAttr_CONT_Narration(CAttr_Page):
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

    # 대화 상자 데이터입니다.
    class AnonymousEnum73(IntEnum):
        IDD = IDD_TS_CONT_NARRATION_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # public:  (we are all consenting adults here)
    def InitData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_tcID: "DWORD" = None
    self.m_ctlProgState: "CComboBox" = None
    self.m_ctlOwnerType: "CComboBox" = None
    self.m_dwOwnerIdx: "DWORD" = None
    self.m_ctlOwnerState: "CComboBox" = None
    self.m_ctlDiaDirType: "CComboBox" = None
    self.m_uiDialog: "DWORD" = None
    self.m_ctlGUIType: "CComboBox" = None
    self.m_uiMaxLifeTime: "DWORD" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeTsContAttrNarrationOwnerTypeCombo(self) -> "afx_msg void": ...
