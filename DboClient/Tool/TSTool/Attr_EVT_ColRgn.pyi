# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_EVT_ColRgn.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_EVT_ColRgn.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from Attr_Page import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CAttr_EVT_ColRgn 대화 상자입니다.

class CAttr_EVT_ColRgn(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    vecdef_ControlList = list
    vecdef_MapList = dict

    # protected:  (we are all consenting adults here)
    self.m_defMapList: "vecdef_MapList" = None
    self.m_nCurSelIndex: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum4486(IntEnum):
        IDD = IDD_TS_EVT_COL_RGN_ATTR_DIAG

    def InitData(self) -> None: ...

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this
        # public:  (we are all consenting adults here)
    self.m_dwWorldIdx: "DWORD" = None
    self.m_ctrEnter: "CButton" = None
    self.m_ctrLeave: "CButton" = None
    self.m_ctrThrough: "CButton" = None
    self.m_ctrCRType: "CComboBox" = None

    self.m_fRadiusX: "float" = None
    self.m_fRadiusZ: "float" = None
    self.m_fRadiusR: "float" = None

    self.m_fRectX0: "float" = None
    self.m_fRectZ0: "float" = None
    self.m_fRectX1: "float" = None
    self.m_fRectZ1: "float" = None
    self.m_fRectX2: "float" = None
    self.m_fRectZ2: "float" = None
    self.m_fRectX3: "float" = None
    self.m_fRectZ3: "float" = None

    # public:  (we are all consenting adults here)
    def OnCbnSelchangeTsEvtAttrColRgnCrtCombo(self) -> "afx_msg void": ...
