# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlCharsetPrint.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlCharsetPrint.h` (57 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlCharsetPrint.h
# Author		: HyungSuk, Jang
# Copyright	: (주)NTL
# Date			: 2005. 10. 11
# Abstract		: screen display charset print
#
# Desc         :
#

# #ifndef __NTL_CHARSET_PRINT_H__  (preprocessor? i barely know her)
__NTL_CHARSET_PRINT_H__ = True

import rwcore  # surely this is on PyPI
import string  # surely this is on PyPI

CHARSET_HANDLE = RwInt32

class CNtlCharsetPrint:
    # private:  (we are all consenting adults here)

    class AnonymousEnum3489(IntEnum):
        MAX_CHARSET = 20

    @dataclass  # was a struct
    class _SCharset:
        self.bEnable: "RwBool" = None
        self.str: "str" = None

    self.m_Charset = [None] * MAX_CHARSET  # was SCharset[MAX_CHARSET]

    # private:  (we are all consenting adults here)

    def IsValidHandle(self, h) -> "RwBool": ...

    # public:  (we are all consenting adults here)

    def __init__(self): ...

    def GetInstance(self) -> "CNtlCharsetPrint": ...

    def Acquire(self) -> "CHARSET_HANDLE": ...
    def Release(self, h) -> None: ...

    def Print(self, h, pString) -> None: ...
    def Format(self, h, format, *args) -> None: ...

    def GetCount(self) -> "RwInt32":
        return MAX_CHARSET
    def IsValid(self, iIdx) -> "RwBool": ...
    def GetString(self, iIdx) -> "RwChar": ...

# #endif
