# -*- coding: utf-8 -*-
"""
NtlLib/Server/NtlSystem/NtlDebug.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Server/NtlSystem/NtlDebug.h` (89 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#***********************************************************************************
#
#	File		:	NtlDebug.h
#
#	Begin		:	2005-12-06
#
#	Copyright	:	ⓒ NTL-Inc Co., Ltd
#
#	Author		:	Hyun Woo, Koo   ( zeroera@ntl-inc.com )
#
#	Desc		:	각종 디버그 관련 유틸리티
#
#***********************************************************************************

# pragma once: Python only imports a module once, so this is now a feature


from NtlMiniDump import *  # noqa: F403 (it is fine)

import crtdbg  # surely this is on PyPI
import stdio  # surely this is on PyPI


__NTL_DEBUG_PRINT__ = True


#-----------------------------------------------------------------------------------
# static variable
#-----------------------------------------------------------------------------------
PRINT_BUF_SIZE: "int" = None
s_dwCurFlag: "int" = None
s_curStream: "FILE" = None
#-----------------------------------------------------------------------------------



# #ifdef __NTL_DEBUG_PRINT__  (preprocessor? i barely know her)

def NtlSetPrintStream(fp) -> None: ...
def NtlSetPrintFlag(dwFlag) -> None: ...
def NtlDebugPrint(dwFlag, lpszText, *args) -> None: ...

NTL_PRINT = NtlDebugPrint

# #else


def NtlSetPrintStream(fp) -> None:
    pass
def NtlSetPrintFlag(dwFlag) -> None:
    pass
def NtlDebugPrint(dwFlag, lpszText, *args) -> None:
    pass

NTL_PRINT = 1 ? (void) 0 : NtlDebugPrint


# #endif


# #if defined( _DEBUG ) && defined( _DEVEL )

NTL_DBGREPORT = lambda msg, ...: None
{ \
if 1 == _CrtDbgReport( _CRT_ASSERT, __FILE__, __LINE__, __FUNCTION__, msg, __VA_ARGS__ ):
    \
_CrtDbgBreak(); \

NTL_ASSERT = lambda x: _ASSERT(x)

# #elif defined( _DEBUG )

NTL_DBGREPORT = lambda msg, ...: None

NTL_ASSERT = lambda x: None
( (not not (x)) or \ (CNtlMiniDump.Snapshot(), 0))

# #else

NTL_DBGREPORT = lambda msg, ...: None

NTL_ASSERT = lambda x: None
( (not not (x)) or \ (CNtlMiniDump.Snapshot(), 0))

# #endif


PRINT_SYSTEM = 0x01
PRINT_ALL = 0xFFFFFFFF
