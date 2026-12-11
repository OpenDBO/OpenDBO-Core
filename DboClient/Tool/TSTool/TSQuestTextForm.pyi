# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSQuestTextForm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSQuestTextForm.h` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


from TSQuestTextListCtrl import *  # noqa: F403 (it is fine)


CTableContainer = object  # forward declaration (python: "what is a forward declaration")


# CTSQuestTextForm 폼 뷰입니다.

class CTSQuestTextForm(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum3926(IntEnum):
        IDD = IDD_QUEST_TEXT_UTILITY
    # #ifdef _DEBUG  (preprocessor? i barely know her)
    def AssertValid(self) -> None: ...
    # #ifndef _WIN32_WCE
    def Dump(self, dc) -> None: ...
    # #endif
    # #endif

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_pTableMng: "CTableContainer" = None

    self.m_strPath: "CString" = None
    self.m_ctrQIDFilter: "CEdit" = None
    self.m_ctrQIDFilterList: "CTSQuestTextListCtrl" = None
    self.m_ctrQIDFinder: "CEdit" = None
    self.m_ctrQIDFinderList: "CTSQuestTextListCtrl" = None

    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnInitialUpdate(self) -> None: ...
    def OnBnClickedQuestTextPathBtn(self) -> "afx_msg void": ...
    def OnEnChangeQuestTextQidFilterCurQidEditor(self) -> "afx_msg void": ...
    def OnEnChangeQuestTextQidFinderFindQidEditor(self) -> "afx_msg void": ...

    # public:  (we are all consenting adults here)
    def SetCurSelQuestID(self, strTriggerID) -> None: ...

    # protected:  (we are all consenting adults here)
    def CreateQuestTextTable(self) -> "bool": ...
    def DeleteQuestTextTable(self) -> None: ...

    def IsNumeric(self, strVal) -> "bool": ...


g_pTSQuestTextForm: "CTSQuestTextForm" = None
