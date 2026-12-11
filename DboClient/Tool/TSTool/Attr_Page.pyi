# -*- coding: utf-8 -*-
"""
DboClient/Tool/TSTool/Attr_Page.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/TSTool/Attr_Page.h` (67 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


from TSToolDefine import *  # noqa: F403 (it is fine)
from OptionPage import *  # noqa: F403 (it is fine)


# CAttr_Page 대화 상자입니다.

class CAttr_Page(COptionPage):
    def DECLARE_DYNAMIC(self, arg1):
        pass  # TODO(snake): port the rest of this

        # Member variables
        # protected:  (we are all consenting adults here)
    self.m_strData: "CString" = None

    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self, uiIDD): ...
    def __del__(self): ...

    # Methods
    # public:  (we are all consenting adults here)
    def GetAttr(self) -> "CString": ...
    def GetAttr(self, strName) -> "CString": ...
    def SetAttr(self, strData) -> None: ...
    def AddAttr(self, strData) -> None: ...
    def AddAttr(self, strKey, strValue) -> None: ...
    def AddAttr(self, strKey, nValue) -> None: ...
    def ClearAttr(self) -> None: ...

    def PakingPageData(self, strResult, strKey, strValue) -> None: ...

    # Implementations
    # protected:  (we are all consenting adults here)
    def GetPageData(self) -> "CString": ...
    def SetPageData(self, strData) -> None: ...

    def PakingPageData(self, strKey, strValue) -> "CString": ...
    def PakingPageData(self, strKey, dwValue) -> "CString": ...
    def PakingPageData(self, strKey, nValue) -> "CString": ...
    def PakingPageData(self, strKey, uiValue) -> "CString": ...
    def PakingPageData(self, strKey, fValue) -> "CString": ...

    def UnPakingPageData(self, strKey, strValue) -> None: ...

    # protected:  (we are all consenting adults here)
    def DoDataExchange(self, pDX) -> None: ...  # DDX/DDV 지원입니다.
    def OnInitDialog(self) -> "BOOL": ...

    def DECLARE_MESSAGE_MAP(self):
        pass  # TODO(snake): port the rest of this

        # public:  (we are all consenting adults here)
    def OnOK(self) -> None: ...

def GetAttr(self) -> "CString":
    return m_strData

def SetAttr(self, strData) -> None:
    m_strData = strData
