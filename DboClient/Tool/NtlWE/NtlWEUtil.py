# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWEUtil.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWEUtil.cpp` (90 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWEUtil import *  # noqa: F403 (it is fine)


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    pass  # TODO(snake): port the rest of this

def DestroyModalessDialogs(self, _pModalessDialogs) -> "VOID":
    if not _pModalessDialogs:
        return

    _pModalessDialogs.DestroyWindow()
    del _pModalessDialogs
    _pModalessDialogs = None


def GetRwRealVal(self, _Str) -> "RwReal":
    return RwReal(atof(_Str.GetBuffer(0)))

def GetRwInt32Val(self, _Str) -> "RwInt32":
    return RwInt32(atoi(_Str.GetBuffer(0)))

def GetStr(self, _Num) -> "CString":
    Ret: "CString" = None
    Ret.Format("%.2f", _Num)

    return Ret

def GetStr(self, _Num) -> "CString":
    Ret: "CString" = None
    Ret.Format("%d", _Num)

    return Ret

def __init__(self, str, dw):
    m_strText = str
    m_dw = dw

def StringCompare(lParam1, lParam2, lParamSort) -> "int CALLBACK":
    pLc1 = lParam1
    pLc2 = lParam2
    nReturn = pLc1.m_strText.Compare(pLc2.m_strText)

    if lParamSort:
        return nReturn
    else:
        return -nReturn

def NumberCompare(lParam1, lParam2, lParamSort) -> "int CALLBACK":
    pLc1 = lParam1
    pLc2 = lParam2
    LC1Val = RwInt32(atof(pLc1.m_strText.GetBuffer(0)))
    LC2Val = RwInt32(atof(pLc2.m_strText.GetBuffer(0)))
    nReturn = LC1Val < LC2Val ? -1 : 1

    if lParamSort:
        return nReturn
    else:
        return -nReturn
