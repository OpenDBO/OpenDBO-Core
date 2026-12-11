# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_ACT_SToCEvt.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_ACT_SToCEvt.h` (92 lines of C++)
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


# CAttr_ACT_SToCEvt 대화 상자입니다.

class CAttr_ACT_SToCEvt(CAttr_Page):
    def DECLARE_SERIAL(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    vecdef_ControlList = list
    vecdef_MapList = dict

    # protected:  (we are all consenting adults here)
    self.m_defMapList_SToCData: "vecdef_MapList" = None
    self.m_nCurSelIndex_SToCData: "int" = None

    self.m_defMapList_SToCCondData: "vecdef_MapList" = None
    self.m_nCurSelIndex_SToCCondData: "int" = None

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum2199(IntEnum):
        IDD = IDD_TS_ACT_STOCEVT_ATTR_DIAG

    def GetPageData(self) -> "CString": ...
    def UnPakingPageData(self, strKey, strValue) -> None: ...

    def InitData_SToCEvtData(self) -> None: ...
    def InitData_SToCEvtCondData(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_taID: "DWORD" = None
    self.m_ctrStartBtn: "CButton" = None
    self.m_ctrEndBtn: "CButton" = None
    self.m_ctrApplyTargetType: "CComboBox" = None
    self.m_ctrSvrEvtType: "CComboBox" = None
    self.m_dwIndex1: "DWORD" = None
    self.m_nCount1: "int" = None
    self.m_dwIndex2: "DWORD" = None
    self.m_nCount2: "int" = None
    self.m_dwIndex3: "DWORD" = None
    self.m_nCount3: "int" = None
    self.m_dwNeedItemIndex1: "DWORD" = None
    self.m_fDropPercent1: "float" = None
    self.m_dwQTblIdx: "DWORD" = None
    self.m_ctrObjType1: "CComboBox" = None
    self.m_dwWTblIdx1: "DWORD" = None
    self.m_dwObjTblIdx1: "DWORD" = None
    self.m_dwIndQTextTblIdx1: "DWORD" = None
    self.m_dwDiaQTextTblIdx1: "DWORD" = None
    self.m_dwItemTblIdx1: "DWORD" = None
    self.m_ctrObjType2: "CComboBox" = None
    self.m_dwWTblIdx2: "DWORD" = None
    self.m_dwObjTblIdx2: "DWORD" = None
    self.m_dwIndQTextTblIdx2: "DWORD" = None
    self.m_dwDiaQTextTblIdx2: "DWORD" = None
    self.m_dwItemTblIdx2: "DWORD" = None
    self.m_ctrObjType3: "CComboBox" = None
    self.m_dwWTblIdx3: "DWORD" = None
    self.m_dwObjTblIdx3: "DWORD" = None
    self.m_dwIndQTextTblIdx3: "DWORD" = None
    self.m_dwDiaQTextTblIdx3: "DWORD" = None
    self.m_dwItemTblIdx3: "DWORD" = None

    self.m_ctrSvrEvtCondType: "CComboBox" = None
    self.m_ctrCondIndex1Static: "CStatic" = None
    self.m_strCondIndex1: "CString" = None
    self.m_ctrCondIndex2Static: "CStatic" = None
    self.m_strCondIndex2: "CString" = None
    self.m_ctrSubCondLvlDiffLess: "CButton" = None
    self.m_nSubCondLvlDiffLess: "int" = None

    # public:  (we are all consenting adults here)
    def OnBnClickedTsActAttrStocevtStartCheck(self) -> "afx_msg void": ...
    def OnBnClickedTsActAttrStocevtEndCheck(self) -> "afx_msg void": ...
    def OnCbnSelchangeTsActAttrStocevtSvrevttypeCombo(self) -> "afx_msg void": ...
    def OnCbnSelchangeTsActAttrStocevtSvrevtcondtypeCombo(self) -> "afx_msg void": ...
