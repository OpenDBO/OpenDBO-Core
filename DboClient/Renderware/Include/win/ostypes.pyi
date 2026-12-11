# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/win/ostypes.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/win/ostypes.h` (530 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : ostypes.h                                                     *
# *
# Purpose : Types                                                         *
# *

# RWPUBLIC
# #ifndef WIN_OSTYPES_H  (preprocessor? i barely know her)
WIN_OSTYPES_H = True
# RWPUBLICEND

#
# Includes

#
# Library version number

# RWPUBLIC

rwLITTLEENDIAN = /* This is a little endian machine */

RwFixed = long
RwInt32 = int
RwUInt32 = unsigned int
RwInt16 = short
RwUInt16 = unsigned short
RwUInt8 = unsigned char
RwInt8 = signed char

# #ifdef RWUNICODE
RwChar = wchar_t
# #else /* RWUNICODE */
RwChar = char
# #endif /* RWUNICODE */
RwReal = float
RwBool = RwInt32

# #if defined(_MSC_VER)
RwInt64 = __int64
RwUInt64 = unsigned __int64
RWZERO64 = ((RwUInt64)0)
# #elif defined(__GNUC__)
RwInt64 = long long
RwUInt64 = unsigned long long
RWZERO64 = ((RwUInt64)0)
# #else /* defined(_MSC_VER) || defined(__GNUC__) */

RwUInt64 = struct _RwUInt64
RwInt64 = struct _RwInt64

# We'll do it with structures (can't do maths on these, but OK for allocation):
# #if (!defined(DOXYGEN))
# #ifdef rwBIGENDIAN
@dataclass  # was a struct
class _RwUInt64:
    self.top: "RwUInt32" = None
    self.bottom: "RwUInt32" = None

@dataclass  # was a struct
class _RwInt64:
    self.top: "RwInt32" = None
    self.bottom: "RwUInt32" = None

# #else /* rwBIGENDIAN */
# #ifdef rwLITTLEENDIAN
@dataclass  # was a struct
class _RwUInt64:
    self.bottom: "RwUInt32" = None
    self.top: "RwUInt32" = None

@dataclass  # was a struct
class _RwInt64:
    self.bottom: "RwUInt32" = None
    self.top: "RwInt32" = None

# #else /* rwLITTLEENDIAN */
# #error "ENDIAN-ness undefined!"
# #endif /* rwLITTLEENDIAN */
# #endif /* rwBIGENDIAN */
# #endif /* (!defined(DOXYGEN)) */

RWZERO64 = { (RwUInt32)0, (RwUInt32)0 }
# #endif /* defined(_MSC_VER) || defined(__GNUC__) */

RwUInt128 = struct _RwUInt128
RwInt128 = struct _RwInt128

# We'll do it with structures
# (can't do maths on these, but OK for allocation):
# #if (!defined(DOXYGEN))
# #ifdef rwBIGENDIAN
@dataclass  # was a struct
class _RwUInt128:
    self.top: "RwUInt64" = None
    self.bottom: "RwUInt64" = None

@dataclass  # was a struct
class _RwInt128:
    self.top: "RwInt64" = None
    self.bottom: "RwUInt64" = None

# #else /* rwBIGENDIAN */
# #ifdef rwLITTLEENDIAN
@dataclass  # was a struct
class _RwUInt128:
    self.bottom: "RwUInt64" = None
    self.top: "RwUInt64" = None

@dataclass  # was a struct
class _RwInt128:
    self.bottom: "RwUInt64" = None
    self.top: "RwInt64" = None

# #else /* rwLITTLEENDIAN */
# #error "ENDIAN-ness undefined!"
# #endif /* rwLITTLEENDIAN */
# #endif /* rwBIGENDIAN */
# #endif /* (!defined(DOXYGEN)) */

RWZERO128 = { RWZERO64, RWZERO64 }

# Limits of types
RwInt32MAXVAL = 0x7FFFFFFF
RwInt32MINVAL = 0x80000000
RwUInt32MAXVAL = 0xFFFFFFFF
RwUInt32MINVAL = 0x00000000
RwRealMAXVAL = (3.40282347e+38)
RwRealMINVAL = (1.17549435e-38)
RwInt16MAXVAL = 0x7FFF
RwInt16MINVAL = 0x8000
RwUInt16MAXVAL = 0xFFFF
RwUInt16MINVAL = 0x0000

# Structure alignment
RWALIGN = lambda type, x: type /* nothing */
rwMATRIXALIGNMENT = len(RwUInt32)
rwFRAMEALIGNMENT = len(RwUInt32)
rwV4DALIGNMENT = len(RwUInt32)

# #if (!defined(rwMALLOCALIGNMENT))
rwMALLOCALIGNMENT = len(RwUInt32)
# #endif /* (!defined(rwMALLOCALIGNMENT) */

# #if (defined(_MSC_VER))

# #if (defined(RWVERBOSE))
import tchar  # surely this is on PyPI
# #pragma comment (lib , "advapi32.LIB") /* Registry functions */

#
# registry code

# #if (defined(RpWinRegGetDWordValue))
# #undef RpWinRegGetDWordValue
# #endif /* (defined(RpWinRegGetDWordValue)) */

RpWinRegGetDWordValue = lambda _result, _hKey, _name, _val: None
MACRO_START \
{ \
_size: "DWORD" = None
\
_type: "DWORD" = None
\
_status: "LONG" = None
\
\
_status = \
RegQueryValueEx((_hKey), (_name), 0, _type, None, _size); \
(_result) = ((ERROR_SUCCESS == _status) and (REG_DWORD == _type)); \
\
if (_result):
    \
{ \
_status = \
RegQueryValueEx((_hKey), (_name), 0, _type, \ (_val), _size); \
(_result) = (ERROR_SUCCESS == _status); \
\
\
MACRO_STOP

# #if (defined(RpWinRegGetBinaryValue))
# #undef RpWinRegGetBinaryValue
# #endif /* (defined(RpWinRegGetBinaryValue)) */

RpWinRegGetBinaryValue = lambda _result, _hKey, _name, _val: None
MACRO_START \
{ \
_size: "DWORD" = None
\
_type: "DWORD" = None
\
_status: "LONG" = None
\
\
_status = \
RegQueryValueEx((_hKey), (_name), 0, _type, None, _size); \
(_result) = \
((ERROR_SUCCESS == _status) and \ (REG_BINARY == _type) and (0 < _size)); \
\
if (_result):
    \
{ \
*(_val) = RwMalloc(len(BYTE) * _size, rwMEMHINTDUR_EVENT); \
(_result) = (None != *(_val)); \
\
if (_result):
    \
{ \
\
_status = \
RegQueryValueEx((_hKey), \ (_name), 0, _type, \ (BYTE *) * (_val), _size); \
(_result =) (ERROR_SUCCESS == _status); \
\
if not (_result):
    \
{ \
RwFree(*(_val)); \
*(_val) = None; \
\
\
\
\
\
\
MACRO_STOP

# #if (defined(RpWinRegGetStringValue))
# #undef RpWinRegGetStringValue
# #endif /* (defined(RpWinRegGetStringValue)) */

RpWinRegGetStringValue = lambda _result, _hKey, _name, _val: None
MACRO_START \
{ \
_size: "DWORD" = None
\
_type: "DWORD" = None
\
_status: "LONG" = None
\
\
_status = \
RegQueryValueEx((_hKey), (_name), 0, _type, None, _size); \
(_result) = \
((ERROR_SUCCESS == _status) and \ (REG_SZ == _type) and (0 < _size)); \
\
if (_result):
    \
{ \
\
*(_val) = RwMalloc(len(TCHAR) * _size, rwMEMHINTDUR_EVENT); \
(_result) = (None != *(_val)); \
\
if (_result):
    \
{ \
_status = \
RegQueryValueEx((_hKey), (_name), 0, _type, \ (BYTE *) * (_val), _size); \
(_result) = (ERROR_SUCCESS == _status); \
\
if not (_result):
    \
{ \
RwFree(*(_val)); \
*(_val) = None; \
\
\
\
\
MACRO_STOP

# -------------------------------------------------------------------

RpWinRegCloseKey = lambda hKey: None
MACRO_START \
{ \
RegCloseKey(hKey); \
\
MACRO_STOP

# -------------------------------------------------------------------

RpWinRegOpenMachineKey = lambda result: None
MACRO_START \
{ \
RenderWareKey = \
"Software\\Criterion\\RenderWare"
\
disposition: "DWORD" = None
\
status = \
RegCreateKeyEx(HKEY_LOCAL_MACHINE, RenderWareKey, 0, \ REG_NONE, REG_OPTION_NON_VOLATILE, \ KEY_READ | KEY_WRITE, \ None, result, disposition); \
\
if status != ERROR_SUCCESS:
    \
{ \
result = None
\
\
\
MACRO_STOP

# -------------------------------------------------------------------

# #if (defined(RWGETWINREGDWORD))
# #undef RWGETWINREGDWORD
# #endif /* (defined(RWGETWINREGDWORD)) */

RWGETWINREGDWORD = lambda result, match: None
MACRO_START \
{ \
hKey: "HKEY" = None
\
\
RpWinRegOpenMachineKey(hKey); \
if hKey:
    \
{ \
success: "RwBool" = None
\
\
RpWinRegGetDWordValue(success, hKey, match, \ result); \
\
RpWinRegCloseKey(hKey); \
\
\
MACRO_STOP

# #if (defined(RWGETWINREGBINARY))
# #undef RWGETWINREGBINARY
# #endif /* (defined(RWGETWINREGBINARY)) */

RWGETWINREGBINARY = lambda result, match: None
MACRO_START \
{ \
hKey: "HKEY" = None
\
\
result = None
\
RpWinRegOpenMachineKey(hKey); \
if hKey:
    \
{ \
success: "RwBool" = None
\
\
RpWinRegGetBinaryValue(success, hKey, match, \ result, None); \
\
if not success:
    \
result = None
\
\
RpWinRegCloseKey(hKey); \
\
\
MACRO_STOP

# #if (defined(RWGETWINREGSTRING))
# #undef RWGETWINREGSTRING
# #endif /* (defined(RWGETWINREGSTRING)) */

RWGETWINREGSTRING = lambda result, match: None
MACRO_START \
{ \
hKey: "HKEY" = None
\
\
result = None
\
RpWinRegOpenMachineKey(hKey); \
if hKey:
    \
{ \
success: "RwBool" = None
\
\
RpWinRegGetStringValue(success, hKey, match, \ result); \
\
if not success:
    \
result = None
\
\
RpWinRegCloseKey(hKey); \
\
\
MACRO_STOP

# #if (defined(_DEBUG))

# #if (defined(RWREGSETBREAKALLOC))
# #undef RWREGSETBREAKALLOC
# #endif /* (defined(RWREGSETBREAKALLOC)) */

RWREGSETBREAKALLOC = lambda _name: None
MACRO_START \
{ \
_message = [None] * 256  # was char[256]
\
_lBreakAlloc = -1
\
\
RWGETWINREGDWORD(_lBreakAlloc, _name); \
\
RWCRTSETBREAKALLOC(_lBreakAlloc); \
\
_snprintf(_message, len(_message), \ "%s(%d): RWCRTSETBREAKALLOC(%ld)\n", \ __FILE__, __LINE__, \ _lBreakAlloc); \
OutputDebugString(_message); \
\
\
MACRO_STOP

# #if (defined(RWREGSETDEBUGTRACE))
# #undef RWREGSETDEBUGTRACE
# #endif /* (defined(RWREGSETDEBUGTRACE)) */

RWREGSETDEBUGTRACE = lambda _name: None
MACRO_START \
{ \
_message = [None] * 256  # was char[256]
\
_lDebugtrace = 0
\
\
RWGETWINREGDWORD(_lDebugtrace, _name); \
\
RwDebugSetTraceState(_lDebugtrace); \
\
_snprintf(_message, len(_message), \ "%s(%d): RwDebugSetTraceState(%ld)\n", \ __FILE__, __LINE__, \ _lDebugtrace); \
OutputDebugString(_message); \
\
\
MACRO_STOP

# #if (defined(_CRTDBG_FLAGS))
# #undef _CRTDBG_FLAGS
# #endif /* (defined(_CRTDBG_FLAGS)) */

_CRTDBG_FLAGS = True
( _CRTDBG_ALLOC_MEM_DF or /* Turn on the debug heap allocations \ * and use the memory block identifiers. \ * This is the only flag that's on by default. */ \ _CRTDBG_CHECK_ALWAYS_DF or /* Check and validate all memory \ * on each allocation and deallocation request. \ * Setting self flag on is what catches the \ * under and overwrites \ * so it is very important to \ * get it turned on. */ \ _CRTDBG_CHECK_CRT_DF or /* Include _CRT_BLOCK memory allocations \ * in all leak detection and state differences. */ \ _CRTDBG_DELAY_FREE_MEM_DF or /* Instead of truly freeing memory, \ * keep the block allocated and \ * in the internal heap list. \ * The blocks are filled with the value0xDD \ * so you know the memory is freed when \ * looking at it in the debugger. \ * By also not freeing the memory, \ * self can help provide stress \ * conditions for the program. */ \ _CRTDBG_LEAK_CHECK_DF) /* Do memory leak checking at \
* the end of the program. */

# #endif /* (defined(_DEBUG)) */
# #endif /* (defined(RWVERBOSE)) */

import math  # surely this is on PyPI

# #if defined(_M_X64) || defined(_WIN64)
import xmmintrin  # surely this is on PyPI
# #endif

#
# Keep true calls to these functions since
# some x86 runtime libraries do not support _CIpow() etc
# #pragma function( acos, asin, cosh, fmod, pow, sinh , tanh )

# #if (!defined(RWINT32FROMFLOAT))

RwInt32: "__inline" = None
int32fromreal(RwReal x)
    # #if defined(_M_X64) || defined(_WIN64)
    # x64: use SSE2 intrinsic for truncating float to int
    return _mm_cvtt_ss2si(_mm_load_ss(x))
    # #else
    savemode: "RwInt16" = None
    workmode: "RwInt16" = None
    res: "RwInt32" = None

    _asm
        savemode: "fnstcw" = None
        get fpu mode
        fld dword ptr[x]
        load rwreal x

        mov ax,savemode
        put fpu mode in register
        or ah,0ch
        or-in truncate mode

        mov workmode,ax
        make ready to set fpu mode
        workmode: "fldcw" = None
        set fpu to truncate mode
        fistp dword ptr[res]
        store the rwint32eger result
        savemode: "fldcw" = None
        restore fpu mode

    return res
    # #endif
RwInt32FromRealMacro = lambda x: int32fromreal(x)

# #endif /* (!defined(RWINT32FROMFLOAT)) */

# #if (!defined(NOASM))
RwUInt32: "__inline" = None
def RwFastRealToUInt32Inline(x):
    # #if defined(_M_X64) || defined(_WIN64)
    return x
    # #else
    res: "RwUInt32" = None

    __asm FLD DWord Ptr[x]
    __asm FISTP DWord Ptr[res]

    return (res)
    # #endif

RwFastRealToUInt32 = RwFastRealToUInt32Inline

# #endif /* (defined(NOASM)) */

# #endif /* (defined(_MSC_VER)) */

# #endif /* WIN_OSTYPES_H */

# RWPUBLICEND
