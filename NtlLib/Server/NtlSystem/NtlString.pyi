# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlString.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlString.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlString.h
#
#	Begin		:	2006-05-17
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI

class CNtlString:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass
    def __init__(self, lpszStr):
        pass
    def __init__(self, pwszString): ...

    # public:  (we are all consenting adults here)
    def GetString(self) -> "str":
        return m_str
    self.operator = (const char * lpszStr)
    self.operator = (const WCHAR * pwszString)

    def Format(self, format, *args) -> "int": ...
    def c_str(self) -> "char":
        return m_str.c_str()
    def clear(self) -> None:
        m_str.clear()

    def __operator__3c__(self, right) -> "bool":
        if m_str<right.m_str:
            return True
        else:
            return False

    # private:  (we are all consenting adults here)
    self.m_str: "str" = None
