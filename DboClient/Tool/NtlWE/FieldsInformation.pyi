# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/FieldsInformation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/FieldsInformation.h` (97 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature
from afxwin import *  # noqa: F403 (it is fine)
from NtlWorldFileMemAccessor import *  # noqa: F403 (it is fine)



# CFieldsInformation 대화 상자입니다.

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

class CFieldsInformation(CDialog):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum1(IntEnum):
        IDD = IDD_FIELD_INFO

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_Fields: "CListBox" = None
    self.m_Information: "CEdit" = None
    self.m_StrBGMName: "CString" = None
    self.m_StrEnvName: "CString" = None
    self.m_StrNMapSpec: "CString" = None
    self.m_MapName: "CString" = None
    self.m_MobSpawn: "CString" = None
    self.m_Trigger: "CString" = None
    self.m_Result: "CString" = None

    # public:  (we are all consenting adults here)
    def RefreshInfo(self, FieldIdx) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnLbnSelchangeFiFields(self) -> "afx_msg void": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

class CFieldsInformation(CDialog, CNtlWorldFileMemAccessor):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def __init__(self, pParent=None): ...  # 표준 생성자입니다.
    def __del__(self): ...

    # 대화 상자 데이터입니다.
    class AnonymousEnum8650(IntEnum):
        IDD = IDD_FIELD_INFO

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    self.m_Fields: "CListBox" = None
    self.m_Information: "CEdit" = None
    self.m_StrBGMName: "CString" = None
    self.m_StrEnvName: "CString" = None
    self.m_StrNMapSpec: "CString" = None
    self.m_MapName: "CString" = None
    self.m_MobSpawn: "CString" = None
    self.m_Trigger: "CString" = None
    self.m_Result: "CString" = None

    # public:  (we are all consenting adults here)
    def RefreshInfo(self, FieldIdx) -> "VOID": ...

    # public:  (we are all consenting adults here)
    def OnInitDialog(self) -> "BOOL": ...
    def PreTranslateMessage(self, pMsg) -> "BOOL": ...
    # public:  (we are all consenting adults here)
    def OnLbnSelchangeFiFields(self) -> "afx_msg void": ...

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
