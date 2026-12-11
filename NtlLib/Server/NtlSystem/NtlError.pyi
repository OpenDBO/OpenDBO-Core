# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlError.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlError.h` (36 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlError.h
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

# #ifndef __NTLERROR_H__  (preprocessor? i barely know her)
__NTLERROR_H__ = True

from NtlString import *  # noqa: F403 (it is fine)

NTL_DEFINE_ERROR = lambda x: x,

class AnonymousEnum8690(IntEnum):
    NTL_ERR_BEGIN = 100000

    from NtlErrorcodes import *  # noqa: F403 (it is fine)

    MAX_NTL_ERROR = auto()

def NtlGetErrorString(rStrError, iErrorCode) -> None: ...

def NtlGetErrorMessage(iErrorCode) -> "char": ...

# #endif // __NTLERROR_H__
