# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlStringW.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlStringW.cpp` (135 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlStringW.cpp
#
#	Begin		:	2006-10-16
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:
#
#***********************************************************************************


from stdafx import *  # noqa: F403 (it is fine)
from NtlStringW import *  # noqa: F403 (it is fine)

MAX_FORMAT_STR_BUFF = 2048


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self):
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __del__(self):
    pass  # TODO(snake): port the rest of this


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, pwszString):  #:std::wstring(pwszString)
    m_str.assign( pwszString )


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def __init__(self, pszString):
    *self = pszString


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlStringW & CNtlStringW.operator=(const char * pszString)
    nWStrLen = MultiByteToWideChar( .GetACP(), 0, pszString, -1, None, 0 )
    pwString = WCHAR[ nWStrLen ]
    if pwString:
        MultiByteToWideChar( .GetACP(), 0, pszString, -1, pwString, nWStrLen )

        m_str.assign( pwString )

        del pwString

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
CNtlStringW& CNtlStringW.operator=(const WCHAR* pwszString)
    m_str.assign(pwszString)

    return *self


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
bool CNtlStringW.operator==(CNtlStringW& string)
    if 0 == wcscmp(c_str(), string.c_str()):
        return True

    return False


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def Format(self, format, *args) -> "int":
    nRV = 0
    szBuf = [ 0x00, ]

    valist: "va_list" = None

    memset(szBuf, 0x00, len(szBuf))

    va_start(valist, format)

    # #if ( _MSC_VER >= 1400 ) || !defined(_WIN32) // VS8+ (Linux: NtlWide vswprintf_s)  (preprocessor? i barely know her)
    nRV = vswprintf_s(szBuf, MAX_FORMAT_STR_BUFF, format, valist)
    # #else
    nRV = vswprintf(szBuf, format, valist)
    # #endif

    va_end(valist)

    if nRV > 0:
        m_str.assign( szBuf )
    else:
        m_str.clear()

    return nRV
