# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPlatform/linux_shim/atlbase.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPlatform/linux_shim/atlbase.h` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# Linux stand-in for <atlbase.h>: the server's Win32 surface comes from NtlPlatform.
# See NtlLib/Shared/NtlPlatform/NtlPlatform.h.
# pragma once: Python only imports a module once, so this is now a feature
from ...NtlPlatform import *  # noqa: F403 (it is fine)

# #ifdef __cplusplus  (preprocessor? i barely know her)
import string  # surely this is on PyPI

# ATL string conversion macros (USES_CONVERSION + W2A/A2W). The converted string is a
# temporary that lives until the end of the full expression, which is how the code uses
# them (as call arguments); ATL's alloca buffers live longer, so never keep the pointer.
class CNtlAtlW2A:
    # public:  (we are all consenting adults here)
    def __init__(self, w== None):
        if m_bNull:
            return
        n = WideCharToMultiByte( CP_ACP, 0, w, -1, None, 0, None, None )
        m_str.assign( n > 0 ? n : 1, '\0' )
        if n > 0:
            WideCharToMultiByte( CP_ACP, 0, w, -1, m_str[0], n, None, None )
    operator char*()
    # private:  (we are all consenting adults here)
    self.m_str: "str" = None
    self.m_bNull: "bool" = None

class CNtlAtlA2W:
    # public:  (we are all consenting adults here)
    def __init__(self, a== None):
        if m_bNull:
            return
        n = MultiByteToWideChar( CP_ACP, 0, a, -1, None, 0 )
        m_str.assign( n > 0 ? n : 1, u'\0' )
        if n > 0:
            MultiByteToWideChar( CP_ACP, 0, a, -1, m_str[0], n )
    operator WCHAR*()
    # private:  (we are all consenting adults here)
    self.m_str: "std.u16string" = None
    self.m_bNull: "bool" = None

USES_CONVERSION = ((void)0)
W2A = lambda  w : ( CNtlAtlW2A( w ) )
W2CA = lambda  w : ( CNtlAtlW2A( w ) )
A2W = lambda  a : ( CNtlAtlA2W( a ) )
A2CW = lambda  a : ( CNtlAtlA2W( a ) )
# #endif // __cplusplus
