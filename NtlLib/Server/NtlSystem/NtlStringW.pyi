# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlStringW.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlStringW.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature


import string  # surely this is on PyPI
from ......Shared.NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

class CNtlStringW:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __init__(self, pszString): ...
    def __init__(self, pwszString): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)
    def GetString(self) -> "NtlWString":
        return m_str
    def Format(self, format, *args) -> "int": ...
    self.operator = (const char * pszString)
    self.operator = (const WCHAR* pwszString)
    self.operator = =(CNtlStringW& string)
    def c_str(self) -> "WCHAR":
        return m_str.c_str()

    def __operator__3c__(self, right) -> "bool":
        if m_str<right.m_str:
            return True
        else:
            return False

    # private:  (we are all consenting adults here)
    self.m_str: "NtlWString" = None
