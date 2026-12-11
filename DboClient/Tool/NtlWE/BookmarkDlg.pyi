# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/BookmarkDlg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/BookmarkDlg.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from afxcmn import *  # noqa: F403 (it is fine)
from Bookmarker import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


# CBookmarkDlg 대화 상자입니다.

class CBookmarkDlg(CDialog):
    def DECLARE_DYNAMIC(self, arg1):

        class eBOOKMARK_LIST(IntEnum):
            eBL_INDEX = 0
            eBL_USER = auto()
            eBL_POS = auto()
            eBL_DIR = auto()
            eBL_DATE = auto()
            eBL_MEMO = auto()

            eBL_TOT_NUM = auto()

    # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8307(IntEnum):
        IDD = IDD_BOOKMARK

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    self.m_lcBookmark: "CListCtrl" = None
    self.m_strMemoIO: "CString" = None
    # public:  (we are all consenting adults here)
    def OnBnClickedInsert(self) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnBnClickedDelete(self) -> "afx_msg void": ...

    # protected:  (we are all consenting adults here)
    self.m_pBookmarker: "CBookmarker" = None
    self.m_AscendingSortFlags = [None] * eBL_TOT_NUM  # was RwBool[eBL_TOT_NUM]

    # public:  (we are all consenting adults here)
    def CreateBM(self) -> "VOID":
        m_pBookmarker.Create()
    def Save(self) -> "VOID": ...
    def OnUpateList(self) -> "VOID": ...
    def OnSortData(self, _Index) -> "RwBool": ...
    def InsertNode(self, _Index, _User, _Pos, _Dir, _Date, _Memo) -> "VOID": ...
    def RefreshWindow(self) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def OnLvnItemchangedBookmarkDlg(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnLvnColumnclickBookmarkDlg(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    def OnNMDblclkSpawnList(self, pNMHDR, pResult) -> "afx_msg void": ...
    # public:  (we are all consenting adults here)
    self.m_Preview: "CStatic" = None
    self.m_hBitmap: "HBITMAP" = None
    # public:  (we are all consenting adults here)
    def OnNMClickSpawnList(self, pNMHDR, pResult) -> "afx_msg void": ...
