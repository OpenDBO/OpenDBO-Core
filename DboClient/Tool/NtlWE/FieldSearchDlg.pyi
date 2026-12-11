# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldSearchDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/FieldSearchDlg.h` (161 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from NtlWorldFileMemAccessor import *  # noqa: F403 (it is fine)

# CFieldSearchDlg 대화 상자입니다.

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

class CFieldSearchDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum5125(IntEnum):
        IDD = IDD_SEARCH

    class ESEARCHLIST_FIELD(IntEnum):
        ESEARCHLIST_FIELD_INDEX = auto()
        ESEARCHLIST_FIELD_TYPE = auto()
        ESEARCHLIST_FIELD_NAME = auto()
        ESEARCHLIST_FIELD_POS_X = auto()
        ESEARCHLIST_FIELD_POS_Y = auto()
        ESEARCHLIST_FIELD_POS_Z = auto()

        ESEARCHLIST_FIELD_NUM = auto()

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_vecFieldIdx: "list" = None

    self.m_strSearch: "CString" = None
    self.m_listSearch: "CListCtrl" = None
    self.m_AscendingSortFlags = [None] * ESEARCHLIST_FIELD_NUM  # was RwBool[ESEARCHLIST_FIELD_NUM]
    self.m_strFieldIdx: "CString" = None
    self.m_bSearchObject: "BOOL" = None
    self.m_bSearchEffect: "BOOL" = None
    self.m_bSearchSE: "BOOL" = None
    self.m_bSearchFieldAll: "BOOL" = None
    self.m_strSelectError: "CString" = None

    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnLvnColumnClickList(self, pNMHDR, pResult) -> "afx_msg void": ...

    def InitFieldSearch(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateSearchList(self) -> None: ...
    def AddSearchList(self, iFieldIdx, pcType, pcName, pvPos) -> None: ...

    def IsInString(self, pSrc, pCmp) -> "RwBool": ...
    def OnSortData(self, _Index) -> "RwBool": ...

    def Search(self, iFieldIdx) -> None: ...


    # public:  (we are all consenting adults here)
    def OnBnClickedCheckObject(self) -> "afx_msg void": ...
    def OnBnClickedCheckEffect(self) -> "afx_msg void": ...
    def OnBnClickedCheckSe(self) -> "afx_msg void": ...
    def OnBnClickedSearchPortal(self) -> "afx_msg void": ...
    self.m_strListCnt: "CString" = None
    def OnLvnItemchangedSearchList(self, pNMHDR, pResult) -> "afx_msg void": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

class CFieldSearchDlg(CDialog, CNtlWorldFileMemAccessor):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8751(IntEnum):
        IDD = IDD_SEARCH

    class ESEARCHLIST_FIELD(IntEnum):
        ESEARCHLIST_FIELD_INDEX = auto()
        ESEARCHLIST_FIELD_TYPE = auto()
        ESEARCHLIST_FIELD_NAME = auto()
        ESEARCHLIST_FIELD_POS_X = auto()
        ESEARCHLIST_FIELD_POS_Y = auto()
        ESEARCHLIST_FIELD_POS_Z = auto()

        ESEARCHLIST_FIELD_NUM = auto()

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_vecFieldIdx: "list" = None

    self.m_strSearch: "CString" = None
    self.m_listSearch: "CListCtrl" = None
    self.m_AscendingSortFlags = [None] * ESEARCHLIST_FIELD_NUM  # was RwBool[ESEARCHLIST_FIELD_NUM]
    self.m_strFieldIdx: "CString" = None
    self.m_bSearchObject: "BOOL" = None
    self.m_bSearchEffect: "BOOL" = None
    self.m_bSearchSE: "BOOL" = None
    self.m_bSearchFieldAll: "BOOL" = None
    self.m_strSelectError: "CString" = None

    # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    def OnInitDialog(self) -> "BOOL": ...

    def OnBnClickedOk(self) -> "afx_msg void": ...
    def OnBnClickedCancel(self) -> "afx_msg void": ...
    def OnLvnColumnClickList(self, pNMHDR, pResult) -> "afx_msg void": ...

    def InitFieldSearch(self) -> None: ...

    # protected:  (we are all consenting adults here)
    def UpdateSearchList(self) -> None: ...
    def AddSearchList(self, iFieldIdx, pcType, pcName, pvPos) -> None: ...

    def IsInString(self, pSrc, pCmp) -> "RwBool": ...
    def OnSortData(self, _Index) -> "RwBool": ...

    def Search(self, iFieldIdx) -> None: ...


    # public:  (we are all consenting adults here)
    def OnBnClickedCheckObject(self) -> "afx_msg void": ...
    def OnBnClickedCheckEffect(self) -> "afx_msg void": ...
    def OnBnClickedCheckSe(self) -> "afx_msg void": ...
    def OnBnClickedSearchPortal(self) -> "afx_msg void": ...
    self.m_strListCnt: "CString" = None
    def OnLvnItemchangedSearchList(self, pNMHDR, pResult) -> "afx_msg void": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
