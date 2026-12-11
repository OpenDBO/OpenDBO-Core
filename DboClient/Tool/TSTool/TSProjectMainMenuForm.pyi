# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/TSProjectMainMenuForm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/TSProjectMainMenuForm.h` (61 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxcmn import *  # noqa: F403 (it is fine)
from afxwin import *  # noqa: F403 (it is fine)


from MainMenuTreeCtrl import *  # noqa: F403 (it is fine)
from MainMenuListCtrl import *  # noqa: F403 (it is fine)


# CTSProjectMainMenuForm 폼 뷰입니다.

class CTSProjectMainMenuForm(CFormView):
    def DECLARE_DYNCREATE(self, arg1):
        pass  # TODO(snake): port the rest of this

        # protected:  (we are all consenting adults here)
    def __init__(self): ...  # 동적 만들기에 사용되는 protected 생성자입니다.
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    class AnonymousEnum9677(IntEnum):
        IDD = IDD_PROJECT_MAIN_MENU_DIAG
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
    self.m_ctrMainMenuText: "CStatic" = None
    self.m_ctrMainMenu: "CMainMenuTreeCtrl" = None
    self.m_ctrMainGroupBtn: "CButton" = None
    self.m_ctrGExpTLimitCreateBtn: "CButton" = None
    self.m_ctrGExpServerCreateBtn: "CButton" = None
    self.m_ctrGExpClientCreateBtn: "CButton" = None
    self.m_ctrGExpGiveUpCreateBtn: "CButton" = None
    self.m_ctrGExpDeleteBtn: "CButton" = None
    self.m_ctrTriggerListText: "CStatic" = None
    self.m_ctrTriggerList: "CMainMenuListCtrl" = None
    self.m_ctrUpdateTriggerList: "CButton" = None

    # public:  (we are all consenting adults here)
    def OnSize(self, nType, cx, cy) -> "afx_msg void": ...
    def OnInitialUpdate(self) -> None: ...
    def OnBnClickedExceptionTLimitGroupCreate(self) -> "afx_msg void": ...
    def OnBnClickedExceptionServerGroupCreate(self) -> "afx_msg void": ...
    def OnBnClickedExceptionClientGroupCreate(self) -> "afx_msg void": ...
    def OnBnClickedExceptionGiveUpGroupCreate(self) -> "afx_msg void": ...
    def OnBnClickedExceptionGroupDelete(self) -> "afx_msg void": ...
    def OnBnClickedUpdateTriggerList(self) -> "afx_msg void": ...
    def OnBnClickedMainGroupCreate(self) -> "afx_msg void": ...


g_pProjMainMenuForm: "CTSProjectMainMenuForm" = None
