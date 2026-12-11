# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWEUtil.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWEUtil.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


CWnd = object  # forward declaration (python: "what is a forward declaration")


# template <class CModalessDialogs>  (duck typing has entered the chat)
def CreateModalessDialogs(_pDesktopWindow) -> "CModalessDialogs":
    _pRet = None

    _pRet = CModalessDialogs
    _pRet.Create(CModalessDialogs.IDD, _pDesktopWindow)

    return _pRet


class CNtlWEUtil:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def DestroyModalessDialogs(self, _pModalessDialogs) -> "VOID": ...
    def GetRwRealVal(self, _Str) -> "RwReal": ...
    def GetRwInt32Val(self, _Str) -> "RwInt32": ...
    def GetStr(self, _Num) -> "CString": ...
    def GetStr(self, _Num) -> "CString": ...

class CSortData:
    # public:  (we are all consenting adults here)
    def __init__(self, str, dw): ...
    def __del__(self):
        pass

    self.m_strText: "CString" = None
    self.m_dw: "DWORD" = None

def StringCompare(lParam1, lParam2, lParamSort) -> "int CALLBACK": ...

def NumberCompare(lParam1, lParam2, lParamSort) -> "int CALLBACK": ...
