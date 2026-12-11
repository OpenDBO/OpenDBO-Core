# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Util/NtlStringHandler.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Util/NtlStringHandler.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# pragma once: Python only imports a module once, so this is now a feature

import string  # surely this is on PyPI
from ...NtlPlatform.NtlWide import *  # noqa: F403 (it is fine)

NTL_SAFE_STRCPY = lambda buffer, original_string: None
if None==original_string:
    buffer[0] = '\0'
    \
else:
    strncpy_s<_countof(buffer)>(buffer, original_string, _countof(buffer) - 1)
    \
buffer[_countof(buffer) - 1] = '\0'

NTL_SAFE_STRCPY_SIZEINPUT = lambda buffer, buffer_size, original_string: None
if None==original_string:
    buffer[0] = '\0'
    \
else:
    strncpy_s(buffer, buffer_size, original_string, _countof( original_string ) )
    \
buffer[buffer_size - 1] = '\0'

NTL_SAFE_WCSCPY = lambda buffer, original_string: None
if None==original_string:
    buffer[0] = NTL_W('\0')
    \
else:
    wcsncpy_s(buffer, _countof(buffer), original_string, _countof(buffer) - 1)
    \
buffer[_countof(buffer) - 1] = NTL_W('\0')

NTL_SAFE_STRNCPY = lambda buffer, original_string, character_count: None
if None==original_string:
    buffer[0] = '\0'
    \
else:
    strncpy_s<_countof(buffer)>(buffer, original_string, character_count)
    \
buffer[character_count] = '\0'

NTL_SAFE_WCSNCPY = lambda buffer, original_string, character_count: None
if None==original_string:
    buffer[0] = NTL_W('\0')
    \
else:
    wcsncpy_s(buffer, _countof(buffer), original_string, character_count)
    \
buffer[character_count] = NTL_W('\0')

NTL_SAFE_WCSNCPY_SIZEINPUT = lambda buffer, buffer_size, original_string, character_count: None
if None==original_string:
    buffer[0] = NTL_W('\0')
    \
else:
    wcsncpy_s(buffer, buffer_size, original_string, character_count)
    \
buffer[character_count] = NTL_W('\0')

# These functions stores a result string in new heap area, so Ntl_CleanUpHeapString(W) MUST be called to dealloc the memory.
# 이 함수들은 결과 문자열을 새로운 힙 영역에 저장하므로 메모리를 해제하기 위해 Ntl_CleanUpHeapString(W) 함수를 호출해야 합니다.
# by YOSHIKI(2007-02-05)
def Ntl_MB2WC(pszOriginalString) -> "WCHAR": ...
def Ntl_WC2MB(pwszOriginalString) -> "char": ...

def s2ws(s) -> "NtlWString": ...
def ws2s(wstr) -> "str": ...

def Ntl_CleanUpHeapString(pwszString) -> None: ...
def Ntl_CleanUpHeapStringW(pwszString) -> None: ...
def Ntl_CleanUpHeapStringW(pwszString) -> None: ...

def Ntl_GenerateFormattedString(rstrResult, pszFormat, *args) -> "int": ...
def Ntl_GenerateFormattedStringW(rwstrResult, pwszFormat, *args) -> "int": ...
