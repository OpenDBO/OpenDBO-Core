# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlError.py

Python module, lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlError.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlError.cpp
#
#	Begin		:	2005-11-30
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	Error 처리 관련
#
#***********************************************************************************

from stdafx import *  # noqa: F403 (it is fine)
from NtlError import *  # noqa: F403 (it is fine)

# #ifdef NTL_DEFINE_ERROR  (preprocessor? i barely know her)
# #undef NTL_DEFINE_ERROR
NTL_DEFINE_ERROR = lambda x: #x,
# #endif

char * ntl_error_string[ MAX_NTL_ERROR - NTL_ERR_BEGIN ] =
    "NTL_ERR_BEGIN",

    from NtlErrorcodes import *  # noqa: F403 (it is fine)

def GetNtlErrorString(nErrorCode) -> "char":
    if nErrorCode >= MAX_NTL_ERROR:
        return "Ntl Error message not found"

    return ntl_error_string[ nErrorCode - NTL_ERR_BEGIN ]



MAX_ERR_STR_BUFF = 256


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlGetErrorString(rStrError, iErrorCode) -> None:
    if iErrorCode >= NTL_ERR_BEGIN:
        rStrError = GetNtlErrorString( iErrorCode )
    else:
        szBuf = [ 0x00, ]

        FormatMessage( FORMAT_MESSAGE_FROM_SYSTEM, 0, iErrorCode, MAKELANGID(LANG_ENGLISH, SUBLANG_ENGLISH_US), szBuf, MAX_ERR_STR_BUFF, None)

        rStrError = szBuf


#-----------------------------------------------------------------------------------
#		Purpose	:
#		Return	:
#-----------------------------------------------------------------------------------
def NtlGetErrorMessage(iErrorCode) -> "char":
    if iErrorCode >= NTL_ERR_BEGIN:
        return char( GetNtlErrorString( iErrorCode ) )
    else:
        szBuf = [ 0x00, ]

        FormatMessage( FORMAT_MESSAGE_FROM_SYSTEM, 0, iErrorCode, MAKELANGID(LANG_ENGLISH, SUBLANG_ENGLISH_US), szBuf, MAX_ERR_STR_BUFF, None)

        return szBuf
