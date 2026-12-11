# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rwplcore.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rwplcore.h` (6997 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# 
# 
# RenderWare(TM) Graphics Library
# 
# 

#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 1999. Criterion Software Ltd.
# All Rights Reserved.

#
#
# Filename: <C:/RW/Graphics/rwsdk/include/d3d9/rwplcore.h>
# Automatically Generated on: Tue Feb 28 10:35:29 2006
#

# #ifndef RWPLCORE_H  (preprocessor? i barely know her)
RWPLCORE_H = True

# --- System Header Files ---
import stdarg  # surely this is on PyPI
import stddef  # surely this is on PyPI
import stdint  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI

# #if defined(_M_X64) || defined(_WIN64)
import xmmintrin  # surely this is on PyPI
# #endif


# --- Automatically derived from: C:/RW/Graphics/rwsdk/os/win/ostypes.h ---
# #ifndef WIN_OSTYPES_H
WIN_OSTYPES_H = True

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
# #if defined(_M_X64) || defined(_WIN64)
RwUInt32: "__inline" = None
def RwFastRealToUInt32Inline(x):
    return x
# #else
RwUInt32: "__inline" = None
def RwFastRealToUInt32Inline(x):
    res: "RwUInt32" = None

    __asm FLD DWord Ptr[x]
    __asm FISTP DWord Ptr[res]

    return (res)
# #endif

RwFastRealToUInt32 = RwFastRealToUInt32Inline

# #endif /* (defined(NOASM)) */

# #endif /* (defined(_MSC_VER)) */

# #endif /* WIN_OSTYPES_H */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/bamath.h ---

#
# Defines

# #if (!defined(RwInt32FromRealMacro))
RwInt32FromRealMacro = lambda x: None
((x))
# #endif /* (!defined(RwInt32FromRealMacro)) */

# #if (!defined(RwFastRealToUInt32))
RwFastRealToUInt32 = lambda _x: None
(RwInt32FromRealMacro(((_x))))
# #endif /* (!defined(RwFastRealToUInt32)) */

#
# Ensure inclusion of prototypes for single precison maths functions
# e.g. from
# /usr/local/sce/ee/gcc/ee/include/math.h
# /Program Files/Intel/Compiler4.0/include/mathf.h

# #if (defined(__ICL))

# #if (defined(RWVERBOSE))

#
# See
# http://www.eskimo.com/~scs/C-faq/q11.17.html

_STRINGIFY = lambda X: #X
_STRINGIFY_EXP = lambda X: _STRINGIFY(X)

# #pragma message ("Intel Compiler Version " _STRINGIFY_EXP(__ICL) ":" __FILE__ "(" _STRINGIFY_EXP(__LINE__) ")\n")
# #pragma comment ( user, "comment:" "Intel Compiler Version " _STRINGIFY_EXP(__ICL) ":" __FILE__ "(" _STRINGIFY_EXP(__LINE__) ")\n")

# #endif /* (defined(RWVERBOSE)) */

# #if (400 <= __ICL)
# #if (defined(__cplusplus))
_INC_MATH = True
# #endif /* (defined(__cplusplus)) */
import mathf  # surely this is on PyPI
# #else /* (400 < __ICL) */
# #undef RW_USE_SPF
# #endif /* (400 < __ICL) */

# #endif /* (defined(__ICL)) */

import math  # surely this is on PyPI

_RW_C1 = ( (float) 4.1666667908e-02 )
_RW_C2 = ( (float)-1.3888889225e-03 )
_RW_C3 = ( (float) 2.4801587642e-05 )
_RW_C4 = ( (float)-2.7557314297e-07 )
_RW_C5 = ( (float) 2.0875723372e-09 )
_RW_C6 = ( (float)-1.1359647598e-11 )
_RW_S1 = ( (float)-1.6666667163e-01 )
_RW_S2 = ( (float) 8.3333337680e-03 )
_RW_S3 = ( (float)-1.9841270114e-04 )
_RW_S4 = ( (float) 2.7557314297e-06 )
_RW_S5 = ( (float)-2.5050759689e-08 )
_RW_S6 = ( (float) 1.5896910177e-10 )
_RW_one = ( (float) 1.0000000000e+00 )
_RW_pS0 = ( (float) 1.6666667163e-01 )
_RW_pS1 = ( (float)-3.2556581497e-01 )
_RW_pS2 = ( (float) 2.0121252537e-01 )
_RW_pS3 = ( (float)-4.0055535734e-02 )
_RW_pS4 = ( (float) 7.9153501429e-04 )
_RW_pS5 = ( (float) 3.4793309169e-05 )
_RW_pi = ( (float) 3.1415925026e+00 )
_RW_pi_tol = ( (float) 0.0312500000e+00 )
_RW_pio2_hi = ( (float) 1.5707962513e+00 )
_RW_pio2_lo = ( (float) 7.5497894159e-08 )
_RW_qS1 = ( (float)-2.4033949375e+00 )
_RW_qS2 = ( (float) 2.0209457874e+00 )
_RW_qS3 = ( (float)-6.8828397989e-01 )
_RW_qS4 = ( (float) 7.7038154006e-02 )

RwCosMinusPiToPiMacro = lambda result, x: None
MACRO_START \
{ \
z = x * x
\
r = ( z * (_RW_C1 + \ z * (_RW_C2 + \ z * (_RW_C3 + \ z * (_RW_C4 + \ z * (_RW_C5 + \ z * _RW_C6)))))); \
result = (_RW_one - ((float) 0.5 * z - (z * r ))); \
\
MACRO_STOP

RwSinMinusPiToPiMacro = lambda result, x: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
z = x * x
\
v = z * x
\
r = ( _RW_S2 + \ z * (_RW_S3 + \ z * (_RW_S4 + \ z * (_RW_S5 + \ z * _RW_S6))) ); \
result = x + v * (_RW_S1 + z * r); \
\
while 0:

    _rwIEEEFloatShapeType = union _rwIEEEFloatShapeType

# #if (!defined(DOXYGEN))
class _rwIEEEFloatShapeType:
    self.value: "float" = None
    self.word: "int" = None
# #endif /* (!defined(DOXYGEN)) */

_RW_GET_FLOAT_WORD = lambda i,d: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    { \
gf_u: "_rwIEEEFloatShapeType" = None
\
gf_u.value = (d); \
(i) = gf_u.word; \
while 0:

    # Set a float from a 32 bit int.

    _RW_SET_FLOAT_WORD = lambda d,i: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { \
sf_u: "_rwIEEEFloatShapeType" = None
\
sf_u.word = (i); \
(d) = sf_u.value; \
while 0:

    RwIEEEACosfMacro = lambda result, x: None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        \
{ \
float z, p, q, r, w, s, c, df
\
int hx, ix
\
\
_RW_GET_FLOAT_WORD(hx, x); \
ix = hx & 0x7fffffff
\
if ix >= 0x3f800000:
    \
{ /* |x|>=1 */ \
if hx > 0:
    \
{ \
# acos(1) = 0
\
result = (0.0); \
\
else:
    \
{ \
# acos(-1)= _RW_pi
\
result = (_RW_pi + (float) 2.0 * _RW_pio2_lo); \
\
\
\
elif ix < 0x3f000000:
    \
{ /* |x| < 0.5 */ \
if ix <= 0x23000000:
    \
{ \
# if |x|<2**-57
\
result = (_RW_pio2_hi + _RW_pio2_lo); \
\
else:
    \
{ \
z = x * x
\
p = z * (_RW_pS0 + \ z * (_RW_pS1 + \ z * (_RW_pS2 + \ z * (_RW_pS3 + \ z * (_RW_pS4 + z * _RW_pS5))))); \
q = _RW_one + z * (_RW_qS1 + \ z * (_RW_qS2 + \ z * (_RW_qS3 + z * _RW_qS4))); \
r = p / q
\
result = (_RW_pio2_hi - (x - (_RW_pio2_lo - x * r))); \
\
\
\
elif hx < 0:
    \
{ /* x < -0.5 */ \
z = (_RW_one + x) * (float) 0.5; \
p = z * (_RW_pS0 + \ z * (_RW_pS1 + \ z * (_RW_pS2 + \ z * (_RW_pS3 + \ z * (_RW_pS4 + z * _RW_pS5))))); \
q = _RW_one + z * (_RW_qS1 + \ z * (_RW_qS2 + z * (_RW_qS3 + z * _RW_qS4))); \
rwSqrtMacro(s, z); \
r = p / q
\
w = r * s - _RW_pio2_lo
\
result = (_RW_pi - (float) 2.0 * (s + w)); \
\
else:
    \
{ /* x > 0.5 */ \
idf: "int" = None
\
\
z = (_RW_one - x) * (float) 0.5; \
rwSqrtMacro(s, z); \
df = s
\
_RW_GET_FLOAT_WORD(idf, df); \
_RW_SET_FLOAT_WORD(df, idf & 0xfffff000); \
c = (z - df * df) / (s + df); \
p = z * (_RW_pS0 + \ z * (_RW_pS1 + \ z * (_RW_pS2 + \ z * (_RW_pS3 + \ z * (_RW_pS4 + z * _RW_pS5))))); \
q = _RW_one + z * (_RW_qS1 + \ z * (_RW_qS2 + z * (_RW_qS3 + z * _RW_qS4))); \
r = p / q
\
w = r * s + c
\
result = ((float) 2.0 * (df + w)); \
\
\
while 0:

    # #if (defined(PSP_OSTYPES_H))
    #
    # PSP versions of these SPF macros are defined
    # in the PSP version of ostypes.h (above)...
    RwACos = lambda _x: _rwPspACos(_x)
    RwACosh = lambda _x: _rwPspACosh(_x)
    RwASin = lambda _x: _rwPspASin(_x)
    RwASinh = lambda _x: _rwPspASinh(_x)
    RwATan2 = lambda _x, _y: _rwPspATan2(_x, _y)
    RwATan = lambda _x: _rwPspATan(_x)
    RwATanh = lambda _x: _rwPspATanh(_x)
    RwCabs = lambda : _rwPspCabs()
    RwCbrt = lambda _x: _rwPspCbrt(_x)
    RwCeil = lambda _x: _rwPspCeil(_x)
    RwCopysign = lambda _x, _y: _rwPspCopysign(_x, _y)
    RwCos = lambda _x: _rwPspCos(_x)
    RwCosh = lambda _x: _rwPspCosh(_x)
    RwDrem = lambda _x, _y: _rwPspDrem(_x, _y)
    RwErfc = lambda _x: _rwPspErfc(_x)
    RwErf = lambda _x: _rwPspErf(_x)
    RwExp = lambda _x: _rwPspExp(_x)
    RwExpm1 = lambda _x: _rwPspExpm1(_x)
    RwFinite = lambda _x: _rwPspFinite(_x)
    RwIlogb = lambda _x: _rwPspIlogb(_x)
    RwIsinf = lambda _x: _rwPspIsinf(_x)
    RwIsnan = lambda _x: _rwPspIsnan(_x)
    RwFabs = lambda _x: _rwPspFabs(_x)
    RwFloor = lambda _x: _rwPspFloor(_x)
    RwFmod = lambda _x, _y: _rwPspFmod(_x, _y)
    RwFrexp = lambda _x, _iptr: _rwPspFrexp(_x, _iptr)
    RwGamma = lambda _x: _rwPspGamma(_x)
    RwGammaf_ = lambda _x, _iptr: _rwPspGammaf_(_x, _iptr)
    RwHypot = lambda _x, _y: _rwPspHypot(_x, _y)
    RwInfinity = lambda : _rwPspInfinity()
    RwJ0 = lambda _x: _rwPspJ0(_x)
    RwJ1 = lambda _x: _rwPspJ1(_x)
    RwJn = lambda _i, _x: _rwPspJn(_i, _x)
    RwLdexp = lambda _x, _i: _rwPspLdexp(_x, _i)
    RwLgamma = lambda _x: _rwPspLgamma(_x)
    RwLgammaf_ = lambda _x, _iptr: _rwPspLgammaf_(_x, _iptr)
    RwLog10 = lambda _x: _rwPspLog10(_x)
    RwLog1p = lambda _x: _rwPspLog1p(_x)
    RwLog = lambda _x: _rwPspLog(_x)
    RwModf = lambda _x, _y: _rwPspModf(_x, _y)
    RwNan = lambda : _rwPspNan()
    RwNextafter = lambda _x, _y: _rwPspNextafter(_x, _y)
    RwPow = lambda _x, _y: _rwPspPow(_x, _y)
    RwRemainder = lambda _x, _y: _rwPspRemainder(_x, _y)
    RwRint = lambda _x: _rwPspRint(_x)
    RwScalbn = lambda _x, _i: _rwPspScalbn(_x, _i)
    RwSin = lambda _x: _rwPspSin(_x)
    RwSinh = lambda _x: _rwPspSinh(_x)
    RwTan = lambda _x: _rwPspTan(_x)
    RwTanh = lambda _x: _rwPspTanh(_x)
    RwY0 = lambda _x: _rwPspY0(_x)
    RwY1 = lambda _x: _rwPspY1(_x)
    RwYn = lambda _i, _x: _rwPspYn(_i, _x)

    rwSqrt = lambda _result, _x: rwSqrtMacro(_result, _x)

    # #else /* (defined(PSP_OSTYPES_H)) */

    # #if (defined(RW_USE_SPF))

    RwACos = lambda _x: acosf(_x)
    RwACosh = lambda _x: acoshf(_x)
    RwASin = lambda _x: asinf(_x)
    RwASinh = lambda _x: asinhf(_x)

    # #if (!defined(__ICL))
    #
    # No SPF version in
    # Program Files/Intel/compilerXXX/include/mathf.h
    # of atan2()
    RwATan2 = lambda _x, _y: atan2f(_x, _y)
    # #endif /* (!defined(__ICL)) */

    RwATan = lambda _x: atanf(_x)
    RwATanh = lambda _x: atanhf(_x)
    RwCabs = lambda : cabsf()
    RwCbrt = lambda _x: cbrtf(_x)
    RwCeil = lambda _x: ceilf(_x)
    RwCopysign = lambda _x, _y: copysignf(_x, _y)
    RwCos = lambda _x: cosf(_x)
    RwCosh = lambda _x: coshf(_x)
    RwDrem = lambda _x, _y: dremf(_x, _y)
    RwErfc = lambda _x: erfcf(_x)
    RwErf = lambda _x: erff(_x)
    RwExp = lambda _x: expf(_x)
    RwExpm1 = lambda _x: expm1f(_x)
    RwFinite = lambda _x: finitef(_x)
    RwIlogb = lambda _x: ilogbf(_x)
    RwIsinf = lambda _x: isinff(_x)
    RwIsnan = lambda _x: isnanf(_x)
    RwFabs = lambda _x: fabsf(_x)
    RwFloor = lambda _x: floorf(_x)
    RwFmod = lambda _x, _y: fmodf(_x, _y)
    RwFrexp = lambda _x, _iptr: frexpf(_x, _iptr)
    RwGamma = lambda _x: gammaf(_x)
    RwGammaf_ = lambda _x, _iptr: gammaf_r(_x, _iptr)
    RwHypot = lambda _x, _y: hypotf(_x, _y)
    RwInfinity = lambda : infinityf()
    RwJ0 = lambda _x: j0f(_x)
    RwJ1 = lambda _x: j1f(_x)
    RwJn = lambda _i, _x: jnf(_i, _x)
    RwLdexp = lambda _x, _i: ldexpf(_x, _i)
    RwLgamma = lambda _x: lgammaf(_x)
    RwLgammaf_ = lambda _x, _iptr: lgammaf_r(_x, _iptr)
    RwLog10 = lambda _x: log10f(_x)
    RwLog1p = lambda _x: log1pf(_x)
    RwLog = lambda _x: logf(_x)
    RwModf = lambda _x, _y: modff(_x, _y)
    RwNan = lambda : nanf()
    RwNextafter = lambda _x, _y: nextafterf(_x, _y)
    RwPow = lambda _x, _y: powf(_x, _y)
    RwRemainder = lambda _x, _y: remainderf(_x, _y)
    RwRint = lambda _x: rintf(_x)
    RwScalbn = lambda _x, _i: scalbnf(_x, _i)
    RwSin = lambda _x: sinf(_x)
    RwSinh = lambda _x: sinhf(_x)
    # rwSqrtMacro/rwInvSqrtMacro are overloaded in drvmodel.h
    # (if they are at all) and wrapped as func/macro below
    RwTan = lambda _x: tanf(_x)
    RwTanh = lambda _x: tanhf(_x)
    RwY0 = lambda _x: y0f(_x)
    RwY1 = lambda _x: y1f(_x)
    RwYn = lambda _i, _x: ynf(_i, _x)

    # #endif /* (defined(RW_USE_SPF)) */

    # #if (!defined(RwACos))
    RwACos = lambda _x: acos(_x)
    # #endif /* (!defined(RwACos)) */
    # #if (!defined(RwACosh))
    RwACosh = lambda _x: acosh(_x)
    # #endif /* (!defined(RwACosh)) */
    # #if (!defined(RwASin))
    RwASin = lambda _x: asin(_x)
    # #endif /* (!defined(RwASin)) */
    # #if (!defined(RwASinh))
    RwASinh = lambda _x: asinh(_x)
    # #endif /* (!defined(RwASinh)) */
    # #if (!defined(RwATan2))
    RwATan2 = lambda _x, _y: atan2(_x, _y)
    # #endif /* (!defined(RwATan2)) */
    # #if (!defined(RwATan))
    RwATan = lambda _x: atan(_x)
    # #endif /* (!defined(RwATan)) */
    # #if (!defined(RwATanh))
    RwATanh = lambda _x: atanh(_x)
    # #endif /* (!defined(RwATanh)) */
    # #if (!defined(RwCabs))
    RwCabs = lambda : cabs()
    # #endif /* (!defined(RwCabs)) */
    # #if (!defined(RwCbrt))
    RwCbrt = lambda _x: cbrt(_x)
    # #endif /* (!defined(RwCbrt)) */
    # #if (!defined(RwCeil))
    RwCeil = lambda _x: ceil(_x)
    # #endif /* (!defined(RwCeil)) */
    # #if (!defined(RwCopysign))
    RwCopysign = lambda _x, _y: copysign(_x, _y)
    # #endif /* (!defined(RwCopysign)) */
    # #if (!defined(RwCos))
    RwCos = lambda _x: cos(_x)
    # #endif /* (!defined(RwCos)) */
    # #if (!defined(RwCosh))
    RwCosh = lambda _x: cosh(_x)
    # #endif /* (!defined(RwCosh)) */
    # #if (!defined(RwDrem))
    RwDrem = lambda _x, _y: drem(_x, _y)
    # #endif /* (!defined(RwDrem)) */
    # #if (!defined(RwErfc))
    RwErfc = lambda _x: erfc(_x)
    # #endif /* (!defined(RwErfc)) */
    # #if (!defined(RwEr))
    RwEr = lambda _x: erf(_x)
    # #endif /* (!defined(RwEr)) */
    # #if (!defined(RwExp))
    RwExp = lambda _x: exp(_x)
    # #endif /* (!defined(RwExp)) */
    # #if (!defined(RwExpm1))
    RwExpm1 = lambda _x: expm1(_x)
    # #endif /* (!defined(RwExpm1)) */
    # #if (!defined(RwFinite))
    RwFinite = lambda _x: finite(_x)
    # #endif /* (!defined(RwFinite)) */
    # #if (!defined(RwIlogb))
    RwIlogb = lambda _x: ilogb(_x)
    # #endif /* (!defined(RwIlogb)) */
    # #if (!defined(RwIsin))
    RwIsin = lambda _x: isinf(_x)
    # #endif /* (!defined(RwIsin)) */
    # #if (!defined(RwIsnan))
    RwIsnan = lambda _x: isnan(_x)
    # #endif /* (!defined(RwIsnan)) */
    # #if (!defined(RwFabs))
    RwFabs = lambda _x: fabs(_x)
    # #endif /* (!defined(RwFabs)) */
    # #if (!defined(RwFloor))
    RwFloor = lambda _x: floor(_x)
    # #endif /* (!defined(RwFloor)) */
    # #if (!defined(RwFmod))
    RwFmod = lambda _x, _y: fmod(_x, _y)
    # #endif /* (!defined(RwFmod)) */
    # #if (!defined(RwFrexp))
    RwFrexp = lambda _x, _iptr: frexp(_x, _iptr)
    # #endif /* (!defined(RwFrexp)) */
    # #if (!defined(RwGamma))
    RwGamma = lambda _x: gamma(_x)
    # #endif /* (!defined(RwGamma)) */
    # #if (!defined(RwGammaf_))
    RwGammaf_ = lambda _x, _iptr: gammaf_r(_x, _iptr)
    # #endif /* (!defined(RwGammaf_)) */
    # #if (!defined(RwHypot))
    RwHypot = lambda _x, _y: hypot(_x, _y)
    # #endif /* (!defined(RwHypot)) */
    # #if (!defined(RwInfinity))
    RwInfinity = lambda : infinity()
    # #endif /* (!defined(RwInfinity)) */
    # #if (!defined(RwJ0))
    RwJ0 = lambda _x: j0(_x)
    # #endif /* (!defined(RwJ0)) */
    # #if (!defined(RwJ1))
    RwJ1 = lambda _x: j1(_x)
    # #endif /* (!defined(RwJ1)) */
    # #if (!defined(RwJn))
    RwJn = lambda _i, _x: jn(_i, _x)
    # #endif /* (!defined(RwJn)) */
    # #if (!defined(RwLdexp))
    RwLdexp = lambda _x, _i: ldexp(_x, _i)
    # #endif /* (!defined(RwLdexp)) */
    # #if (!defined(RwLgamma))
    RwLgamma = lambda _x: lgamma(_x)
    # #endif /* (!defined(RwLgamma)) */
    # #if (!defined(RwLgammaf_))
    RwLgammaf_ = lambda _x, _iptr: lgammaf_r(_x, _iptr)
    # #endif /* (!defined(RwLgammaf_)) */
    # #if (!defined(RwLog10))
    RwLog10 = lambda _x: log10(_x)
    # #endif /* (!defined(RwLog10)) */
    # #if (!defined(RwLog1p))
    RwLog1p = lambda _x: log1p(_x)
    # #endif /* (!defined(RwLog1p)) */
    # #if (!defined(RwLog))
    RwLog = lambda _x: log(_x)
    # #endif /* (!defined(RwLog)) */
    # #if (!defined(RwMod))
    RwMod = lambda _x, _y: mod(_x, _y )
    # #endif /* (!defined(RwMod)) */
    # #if (!defined(RwNan))
    RwNan = lambda : nan()
    # #endif /* (!defined(RwNan)) */
    # #if (!defined(RwNextafter))
    RwNextafter = lambda _x, _y: nextafter(_x, _y)
    # #endif /* (!defined(RwNextafter)) */
    # #if (!defined(RwPow))
    RwPow = lambda _x, _y: pow(_x, _y)
    # #endif /* (!defined(RwPow)) */
    # #if (!defined(RwRemainder))
    RwRemainder = lambda _x, _y: remainder(_x, _y)
    # #endif /* (!defined(RwRemainder)) */
    # #if (!defined(RwRint))
    RwRint = lambda _x: rint(_x)
    # #endif /* (!defined(RwRint)) */
    # #if (!defined(RwScalbn))
    RwScalbn = lambda _x, _i: scalbn(_x, _i)
    # #endif /* (!defined(RwScalbn)) */
    # #if (!defined(RwSin))
    RwSin = lambda _x: sin(_x)
    # #endif /* (!defined(RwSin)) */
    # #if (!defined(RwSinh))
    RwSinh = lambda _x: sinh(_x)
    # #endif /* (!defined(RwSinh)) */
    # #if (!defined(rwSqrt))
    # NOTE: this is overloaded in drvmodel.h for some targets (SKY2 and XBOX atm)
    # [we do in fact do overload w/ sqrtf there, if RW_USE_SPF,
    # for D3D8, OpenGL and SoftRas]
    rwSqrt = lambda _result, _x: rwSqrtMacro(_result, _x)
    # #endif /* (!defined(rwSqrt)) */
    # #if (!defined(rwInvSqrt))
    # NOTE: this is overloaded in drvmodel.h for some targets (SKY2 and XBOX atm)
    # [we do in fact do overload w/ (1 / sqrtf) there, if RW_USE_SPF,
    # for D3D8, OpenGL and SoftRas]
    rwInvSqrt = lambda _recip, _x: rwInvSqrtMacro(_recip, _x)
    # #endif /* (!defined(rwInvSqrt)) */
    # #if (!defined(RwTan))
    RwTan = lambda _x: tan(_x)
    # #endif /* (!defined(RwTan)) */
    # #if (!defined(RwTanh))
    RwTanh = lambda _x: tanh(_x)
    # #endif /* (!defined(RwTanh)) */
    # #if (!defined(RwY0))
    RwY0 = lambda _x: y0(_x)
    # #endif /* (!defined(RwY0)) */
    # #if (!defined(RwY1))
    RwY1 = lambda _x: y1(_x)
    # #endif /* (!defined(RwY1)) */
    # #if (!defined(RwYn))
    RwYn = lambda _i, _x: yn(_i, _x)
    # #endif /* (!defined(RwYn)) */

    # #endif /* (defined(PSP_OSTYPES_H)) */


    # --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/batypes.h ---

    from rwversion import *  # noqa: F403 (it is fine)

    # IMPORTANT:
    # The following Doxygen comment MUST be copied into RwCore.h,
    # so don't move it from here.

    # #if (!defined(RWFORCEENUMSIZEINT))
    RWFORCEENUMSIZEINT = (((~((RwUInt32)0))>>1))
    # #endif /* (!defined(RWFORCEENUMSIZEINT)) */

    #
    # See
    # http://www.eskimo.com/~scs/C-faq/q11.17.html

    RW_STRINGIFY = lambda X: #X
    RW_STRINGIFY_EXPANDED = lambda X: RW_STRINGIFY(X)

    #
    # Attributes

    # #if (defined(__GNUC__))

    # See http://www.gnu.org/software/gcc/onlinedocs/gcc_4.html#SEC91

    # #if (!(defined(__cplusplus) || defined(__MWERKS__) || defined(__RWUNUSED__)))
    __RWUNUSED__ = __attribute__ ((unused))
    # #endif /* (!(defined(__cplusplus) || defined(__MWERKS__) || defined(__RWUNUSED__))) */

    # #if (!(defined(__RWUNUSEDRELEASE__) || defined(RWVALIDATEPARAM)))
    # #if (!( defined(__cplusplus) || defined(__MWERKS__) || defined(RWDEBUG)))
    __RWUNUSEDRELEASE__ = __attribute__ ((unused))
    # #endif /* (!(defined(__cplusplus) || defined(__MWERKS__) || defined(RWDEBUG))) */
    # #endif /* (!(defined(__RWUNUSEDRELEASE__) || defined(RWVALIDATEPARAM))) */

    # #if (!defined(__RWFORMAT__))
    __RWFORMAT__ = lambda _archetype, _string_index, _first_to_check: None
    __attribute__ ((format (_archetype, _string_index, _first_to_check)))
# #endif /* (!defined(__RWFORMAT__)) */

# #endif /* (defined(__GNUC__)) */

# #if (!defined(__RWUNUSED__))
__RWUNUSED__ = /* No op */
# #endif /* (!defined(__RWUNUSED__)) */

# #if (!defined(__RWUNUSEDRELEASE__))
__RWUNUSEDRELEASE__ = /* No op */
# #endif /* (!defined(__RWUNUSEDRELEASE__)) */

# #if (!defined(__RWFORMAT__))
__RWFORMAT__ = lambda _archetype, _string_index, _first_to_check: /* No op */
# #endif /* (!defined(__RWFORMAT__)) */

#
# Calling conventions

# #if (defined(WIN32))
RWASMCALL = __cdecl
RWASMAPI = lambda TYPE: TYPE RWASMCALL
# #endif /* (defined(WIN32)) */

# #if (!defined(RWASMCALL))
RWASMCALL = /* No op */
# #endif /* (!defined(RWASMCALL)) */

# #if (!defined(RWASMAPI))
RWASMAPI = lambda TYPE: TYPE
# #endif /* (!defined(RWASMAPI)) */


# Maximum number of nested contexts
rwMAXPIPECONTEXT = 10


#
# Macro wrappers. These are needed everywhere.

# #ifndef MACRO_START
MACRO_START = do
# #endif /* MACRO_START */

# #ifndef MACRO_STOP
MACRO_STOP = while(0)
# #endif /* MACRO_STOP */

#
# Types needed everywhere

# #ifdef FALSE
# #undef FALSE
# #endif
FALSE = 0

# #ifdef TRUE
# #undef TRUE
# #endif
TRUE = not False

#
# MS VC/C++ Specific

# #if (defined(_MSC_VER))
# #if (_MSC_VER>=1000)


#
# Check for correct compiler version
RW_MSC_VER = 1200

# #if (0 && !defined(RW_NO_COMPILER_CHECK))
# #if (_MSC_VER != RW_MSC_VER )
# #pragma message (__FILE__ "(" RW_STRINGIFY_EXPANDED(__LINE__) "):" "\n  This compiler is a different version (" RW_STRINGIFY_EXPANDED(_MSC_VER) ")\n  to the compiler used to build the RenderWare product libraries (" RW_STRINGIFY_EXPANDED(RW_MSC_VER) ") \n  To turn off this warning please define RW_NO_COMPILER_CHECK " )
# #pragma comment ( user, "comment:" __FILE__ "(" RW_STRINGIFY_EXPANDED(__LINE__) "):" "\n  This compiler is a different version (" RW_STRINGIFY_EXPANDED(_MSC_VER) ")\n  to the compiler used to build the RenderWare product libraries (" RW_STRINGIFY_EXPANDED(RW_MSC_VER) ") \n  To turn off this warning please define RW_NO_COMPILER_CHECK " )
# #endif /* (_MSC_VER != RW_MSC_VER ) */
# #endif /* (0 && !defined(RW_NO_COMPILER_CHECK)) */

#
# Output some compiler messages and object file comments

# #pragma comment ( compiler )

# #pragma comment ( user, "comment:" __DATE__" "  __TIME__ " - " __FILE__ "(" RW_STRINGIFY_EXPANDED(__LINE__) ")")
# #pragma comment ( user, "comment:" " _MSC_VER==" RW_STRINGIFY_EXPANDED(_MSC_VER) "; _M_IX86==" RW_STRINGIFY_EXPANDED(_M_IX86))
# #if (defined(rwLIBRARYCURRENTVERSION))
# #pragma comment ( user, "comment:" "rwLIBRARYCURRENTVERSION:" RW_STRINGIFY_EXPANDED(rwLIBRARYCURRENTVERSION) )
# #endif /* (defined(rwLIBRARYCURRENTVERSION)) */

# #if (defined(RWDEBUG) && defined(RWVERBOSE))

# #if (defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC))
_CRTDBG_MAP_ALLOC = True
# #endif /* defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC)) */
import crtdbg  # surely this is on PyPI

# #pragma message (__DATE__" "  __TIME__ " - " __FILE__ "(" RW_STRINGIFY_EXPANDED(__LINE__) ")" )
# #pragma message ("_MSC_VER==" RW_STRINGIFY_EXPANDED(_MSC_VER) "; _M_IX86==" RW_STRINGIFY_EXPANDED(_M_IX86))

# #if (defined(rwLIBRARYCURRENTVERSION))
# #pragma message ( "rwLIBRARYCURRENTVERSION:" RW_STRINGIFY_EXPANDED(rwLIBRARYCURRENTVERSION) )
# #endif /* (defined(rwLIBRARYCURRENTVERSION)) */

# #endif /* (defined(RWDEBUG) && defined(RWVERBOSE) ) */

# #endif /* (_MSC_VER>=1000) */
# #endif /* (defined(_MSC_VER)) */

# 
# Primitive types
# 

# String construction stuff (gets us UNICODE support)
# #ifdef RWUNICODE
_RWSTRING = lambda x: L ## x
# #else /* RWUNICODE */
_RWSTRING = lambda x: x
# #endif /* RWUNICODE */
RWSTRING = lambda x: _RWSTRING(x)

# NB volatile keyword required for VC5.0 to ensure a reload - AMB
RwSplitBits = union RwSplitBits

# #if (!defined(DOXYGEN))
class RwSplitBits:
    self.nReal: "RwReal" = None
    self.nInt: "RwInt32" = None
    self.nUInt: "RwUInt32" = None

RwSplitFixed = struct RwSplitFixed

# #ifdef rwBIGENDIAN
@dataclass  # was a struct
class RwSplitFixed:
    self.integral: "RwInt16" = None
    self.fractional: "RwUInt16" = None

# #else /* rwBIGENDIAN */
# #ifdef rwLITTLEENDIAN
@dataclass  # was a struct
class RwSplitFixed:
    self.fractional: "RwUInt16" = None
    self.integral: "RwInt16" = None

# #else /* rwLITTLEENDIAN */
# #error "ENDIAN-ness undefined!"
# #endif /* rwLITTLEENDIAN */
# #endif /* rwBIGENDIAN */

RwUnionReal = union RwUnionReal

union RwUnionReal /* MSB is sign bit in any circumstance */
    real: "RwReal" = None
    /* 4 bytes interpreted as RwReal */
    floating: "float" = None
    /* 4 bytes interpreted as float */
    fixed: "RwFixed" = None
    /* 4 bytes interpreted as 16:16 fixed */
    splitfixed: "RwSplitFixed" = None
    /* 4 bytes interpreted as 16:16 fixed */
# #endif /* (!defined(DOXYGEN)) */

# 

# Complex types

# 

RwV2d = struct RwV2d
#
# \ingroup rwv2d
# \struct RwV2d
# This type represents points in a 2D space, such as device
# space, specified by the (x, y) coordinates of the point.
@dataclass  # was a struct
class RwV2d:
    self.x: "RwReal" = None
    /**< X value*/
    self.y: "RwReal" = None
    /**< Y value */

RwV3d = struct RwV3d
#
# \ingroup rwv3d
# \struct RwV3d
# This type represents 3D points and vectors specified by
# the (x, y, z) coordinates of a 3D point or the (x, y, z) components of a
# 3D vector.
@dataclass  # was a struct
class RwV3d:
    self.x: "RwReal" = None
    /**< X value */
    self.y: "RwReal" = None
    /**< Y value */
    self.z: "RwReal" = None
    /**< Z value */

RWV4DALIGNMENT = lambda _v4d: None
(not (((rwV4DALIGNMENT)-1) & ((_v4d))))


# #if (!defined(DOXYGEN))

@dataclass  # was a struct
class RwV4dTag:
    self.x: "RwReal" = None
    /**< X value */
    self.y: "RwReal" = None
    /**< Y value */
    self.z: "RwReal" = None
    /**< Z value */
    self.w: "RwReal" = None
    /**< W value */

#
# RwV4d & RwV4dTag must be different otherwise the alignment
# directive is ignored when compiling under C++ on Visual C
# typedef struct RwV4dTag RWALIGN(RwV4d, rwV4DALIGNMENT)

# #else /* (!defined(DOXYGEN)) */

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwv4d
# \struct RwV4d
# This type represents 4D points and vectors specified by
# the (x, y, z, w) coordinates of a 4D point or the (x, y, z, w) components of a
# 4D vector.
# #endif /* RWADOXYGENEXTERNAL */

# typedef struct RwV4d RWALIGN(RwV4d, rwV4DALIGNMENT)

# #endif /* (!defined(DOXYGEN)) */



RwRect = struct RwRect
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup geometricaltypes
# \struct RwRect
# This type represents a 2D device space rectangle specified
# by the position of the top-left corner (the offset x, y) and its width (w)
# and height (h).
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwRect:
    self.x: "RwInt32" = None
    /**< X value of the top-left corner */
    self.y: "RwInt32" = None
    /**< Y value of the top-left corner */
    self.w: "RwInt32" = None
    /**< Width of the rectangle */
    self.h: "RwInt32" = None
    /**< Height of the rectangle */

RwSphere = struct RwSphere
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup geometricaltypes
# \struct RwSphere
# This type represents a sphere specified by the position
# of its center and its radius.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwSphere:
    self.center: "RwV3d" = None
    /**< Sphere center */
    self.radius: "RwReal" = None
    /**< Sphere radius */

# #if (!defined(RwSphereAssign))
RwSphereAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwSphereAssign)) */

RwLine = struct RwLine
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup geometricaltypes
# \struct RwLine
# This type represents a 3D line specified by the position
# of its start and end points.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwLine:
    self.start: "RwV3d" = None
    /**< Line start */
    self.end: "RwV3d" = None
    /**< Line end */

# #if (!defined(RwLineAssign))
RwLineAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwLineAssign)) */

# The maximum number of texture coordinates
rwMAXTEXTURECOORDS = 8
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup fundtypesdatatypes
# RwTextureCoordinateIndex
# This type represents the index for texture coordinates.
# #endif /* RWADOXYGENEXTERNAL */
class RwTextureCoordinateIndex(IntEnum):
    rwNARWTEXTURECOORDINATEINDEX = 0
    rwTEXTURECOORDINATEINDEX0 = auto()
    rwTEXTURECOORDINATEINDEX1 = auto()
    rwTEXTURECOORDINATEINDEX2 = auto()
    rwTEXTURECOORDINATEINDEX3 = auto()
    rwTEXTURECOORDINATEINDEX4 = auto()
    rwTEXTURECOORDINATEINDEX5 = auto()
    rwTEXTURECOORDINATEINDEX6 = auto()
    rwTEXTURECOORDINATEINDEX7 = auto()
    rwTEXTURECOORDINATEINDEXFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwTextureCoordinateIndex = enum RwTextureCoordinateIndex

RwTexCoords = struct RwTexCoords
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup fundtypesdatatypes
# \struct RwTexCoords
# This type represents the u and v texture
# coordinates of a particular vertex.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwTexCoords:
    self.u: "RwReal" = None
    /**< U value */
    self.v: "RwReal" = None
    /**< V value */


# Singley linked list macros. End marked as NULL

RwSLLink = struct RwSLLink
/*** RwSLLink ***/

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwSLLink:
    self.next: "RwSLLink" = None
# #endif /* (!defined(DOXYGEN)) */

rwSLLinkGetData = lambda link,type,entry: None
((((link))-offsetof(type,entry)))

rwSLLinkGetConstData = lambda link,type,entry: None
((((link))-offsetof(type,entry)))

rwSLLinkInitialize = lambda linkvar: None
(linkvar).next = None

rwSLLinkGetNext = lambda linkvar: None
((linkvar).next)

RwSingleList = struct RwSingleList

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwSingleList:
    self.link: "RwSLLink" = None
# #endif /* (!defined(DOXYGEN)) */

rwSingleListInitialize = lambda list: None
(list).link.next= None
rwSingleListEmpty = lambda list: None
(((list).link.next)==None)
rwSingleListAddSLLink = lambda list,linkvar: None
( (linkvar).next = (list).link.next, \ (list).link.next = (linkvar) )
rwSingleListGetFirstSLLink = lambda list: None
((list).link.next)
rwSingleListGetTerminator = lambda list: (None)

# Doubly linked list. End marked as start (its a ring)

RwLLLink = struct RwLLLink
/*** RwLLLink ***/

# #if (!defined(DOXYGEN))
#
# \ingroup fundtypesdatatypes
# \struct RwLLLink
# RwLLLink is an internal two way linked list pointer.  It contains
# links to the previous and next RwLLLink's.  It is usually used in a
# ring list fashion.
@dataclass  # was a struct
class RwLLLink:
    self.next: "RwLLLink" = None
    self.prev: "RwLLLink" = None
# #endif /* (!defined(DOXYGEN)) */

rwLLLinkGetData = lambda linkvar,type,entry: None
((((linkvar))-offsetof(type,entry)))

rwLLLinkGetConstData = lambda linkvar,type,entry: None
((((linkvar))-offsetof(type,entry)))

rwLLLinkGetNext = lambda linkvar: None
((linkvar).next)

rwLLLinkGetPrevious = lambda linkvar: None
((linkvar).prev)

rwLLLinkInitialize = lambda linkvar: None
( (linkvar).prev = None, \ (linkvar).next = None )

rwLLLinkAttached = lambda linkvar: None
((linkvar).next)

RwLinkList = struct RwLinkList

# #if (!defined(DOXYGEN))
#
# \ingroup fundtypesdatatypes
# \struct RwLLLink
# Both the next and previous directions of an RwLinkList are linked in a
# ring list.  That is, to iterate over all the elements of this structure
# store the starting link and iterate over the elements until
# returning back to this first element.
@dataclass  # was a struct
class RwLinkList:
    self.link: "RwLLLink" = None
# #endif /* (!defined(DOXYGEN)) */

rwLinkListInitialize = lambda list: None
( (list).link.next = ((list)), \ (list).link.prev = ((list)) )
rwLinkListEmpty = lambda list: None
(((list).link.next) == (&(list).link))
rwLinkListAddLLLink = lambda list, linkvar: None
( (linkvar).next = (list).link.next, \ (linkvar).prev = (&(list).link), \ ((list).link.next).prev = (linkvar), \ (list).link.next = (linkvar) )
rwLinkListRemoveLLLink = lambda linkvar: None
( ((linkvar).prev).next = (linkvar).next, \ ((linkvar).next).prev = (linkvar).prev )
rwLinkListGetFirstLLLink = lambda list: None
((list).link.next)
rwLinkListGetLastLLLink = lambda list: None
((list).link.prev)
rwLinkListGetTerminator = lambda list: None
(&((list).link))

RwSurfaceProperties = struct RwSurfaceProperties
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup fundtypesdatatypes
# \struct RwSurfaceProperties
# This type represents the ambient, diffuse and
# specular reflection coefficients of a particular geometry. Each coefficient
# is specified in the range 0.0 (no reflection) to 1.0 (maximum reflection).
# Note that currently the specular element is not used.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwSurfaceProperties:
    self.ambient: "RwReal" = None
    /**< ambient reflection coefficient */
    self.specular: "RwReal" = None
    /**< specular reflection coefficient */
    self.diffuse: "RwReal" = None
    /**< reflection coefficient */

# #if (!defined(RwSurfacePropertiesAssign))
RwSurfacePropertiesAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwSurfacePropertiesAssign)) */

#
# Macros *

# ANSI C defines the offsetof(type,member) macro; should be in <stddef.h>

# If not, fall back to this:
# #ifndef offsetof
offsetof = lambda type, member: None
(((RwUInt8 *)&((type *) 0).member - ((type *) 0)))
# #endif /* offsetof */

#
#
# Numeric Macros to handle Fixed/Floating point versions of RenderWare
#
RWFIX_MIN = (1)
RWFIX_MAX = (0x7fffffff)
RwFixedToInt = lambda a: ((a) >> 16)
RwFixedToFloat = lambda a: ((((a)) * (1.0 / 65536.0)))
RwFixedToReal = lambda a: ((((a)) * (1.0 / 65536.0)))
RwIntToFixed = lambda a: ((a) << 16)
RwRealToFixed = lambda a: (RwInt32FromRealMacro((a) * 65536.0))
RwRealAbs = lambda a: (((a) >= (0.0) ? (a) : (-(a))))
RwRealMin2 = lambda a,b: (( ((a) <= (b)) ? (a) : (b)))
RwRealMax2 = lambda a,b: (( ((a) >= (b)) ? (a) : (b)))
RwRealMin3 = lambda a,b,c: RwRealMin2(a,RwRealMin2(b,c))
RwRealMax3 = lambda a,b,c: RwRealMax2(a,RwRealMax2(b,c))

# #ifndef NORWREALSHORTCUT
RToFixed = RwRealToFixed
RAbs = RwRealAbs
FxToInt = RwFixedToInt
FxToFloat = RwFixedToFloat
FxToReal = RwFixedToFloat

# #endif

# #ifndef rwPI
rwPI = ((3.1415926535))
rwPIOVER2 = (rwPI / (2.0))
# #endif
RWRGBALONG = lambda r,g,b,a: None
((((a) << 24) | ((r) << 16) | ((g) << 8) | (b)))

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# RwPlane
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


#
# typedef for struct RwPlane
RwPlane = struct RwPlane

# #if (!defined(DOXYGEN))
#
# This type represents a plane
@dataclass  # was a struct
class RwPlane:
    self.normal: "RwV3d" = None
    /**< Normal to the plane */
    self.distance: "RwReal" = None
    /**< Distance to plane from origin in normal direction*/
# #endif /* (!defined(DOXYGEN)) */

#
# Defines

class RwPlaneType(IntEnum):
    rwXPLANE = 0
    /* These are deliberately multiples of sizeof(RwReal) */ = auto()
    rwYPLANE = 4
    rwZPLANE = 8
    rwPLANETYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwPlaneType = enum RwPlaneType

rwSECTORATOMIC = -1
rwSECTORBUILD = -2 /* Only used when building a world */

# vect is a RwV3d, y is the component
GETCOORD = lambda vect,y: None
(*(((&((vect).x)))+(y)))
GETCONSTCOORD = lambda vect,y: None
(*(((&((vect).x)))+(y)))
SETCOORD = lambda vect,y,value: None
(((*(((&((vect).x)))+(y))))=(value))
SETCONSTCOORD = lambda vect,y,value: None
(((*(const RwReal *) \ (((const RwUInt8 *) \ (&((vect).x)))+(y))))=(value))
GETCOORDINT = lambda vect,y: None
(*(((&((vect).x)))+(y)))
GETCONSTCOORDINT = lambda vect,y: None
(*(((&((vect).x)))+(y)))


#
# \ingroup integertypes
# \page inttypes Integer Types
#
# RenderWare supports a number of integer types:
#
# RwInt8 8-bit signed integer.
# \li RwUInt8 8-bit unsigned integer.
# \li RwChar Character type.
# \li RwInt16 16-bit signed integer.
# \li RwUInt16 16-bit unsigned integer.
# \li RwInt32 32-bit signed integer.
# \li RwUInt32 32-bit unsigned integer.
# \li RwInt64 64-bit signed integer.
# \li RwUInt64 64-bit unsigned integer.
# \li RwInt128 128-bit signed integer.
# \li RwUInt128 128-bit unsigned integer.
# \li RwBool Boolean type (in 32 bits).
#
# These types should be used in applications in preference to the underlying
# native types.
#
# The following constants indicate the maximum and minimum values possible
# for the various RenderWare integer types:
#
# \li RwInt32MAXVAL   Maximum RwInt32 value.
# \li RwInt32MINVAL   Minimum RwInt32 value.
# \li RwUInt32MAXVAL   Maximum RwUInt32 value.
# \li RwUInt32MINVAL   Minimum RwUInt32 value.
# \li RwInt16MAXVAL   Maximum RwInt16 value.
# \li RwInt16MINVAL   Minimum RwInt16 value.
# \li RwUInt16MAXVAL   Maximum RwUInt16 value.
# \li RwUInt16MINVAL   Minimum RwUInt16 value.
#
# \see RwReal

#
# \ingroup realtypes
# \typedef RwReal
#
# RenderWare supports a single RwReal floating-point type to aid portability
# across platforms. This type should be used in applications in preference to
# the underlying native type.
#
# The constants RwRealMAXVAL and RwRealMINVAL are provided for determining
# the maximum and minimum values possible using the RwReal type.
#
# In addition, the following macros are available for operations on RwReal
# types:
# \li RwRealMin2(a, b)    Find the minimum of two RwReal values.
# \li RwRealMax2(a, b)    Find the maximum of two RwReal values.
# \li RwRealMin3(a, b, c)    Find the minimum of three RwReal values.
# \li RwRealMax3(a, b, c)    Find the maximum of three RwReal values.
# \li RwRealAbs(x)    Find the absolute value of a RwReal value.
#
# \see \ref inttypes

#
# \ingroup realtypes
# \typedef RwFixed
#
# RenderWare supports a single RwFixed fixed-point type.
#
# Although popular in the days when integer mathematics was much faster than
# floating point mathematics, fixed-point math is now rarely used. It is
# provided because it is still useful for some processes.
#
# The maximum and minimum size of an RwFixed value are defined by the constants
# RWFIX_MAX and RWFIX_MIN respectively.
#
# The following macros are provided to help you work with RwFixed datatypes:
# \li RwFixedToInt(x)       Convert an RwFixed to an integer. (The fractional portion is lost.)
# \li RwFixedToFloat(x)     Convert an RwFixed to a float.
# \li RwFixedToReal(x)      Convert an RwFixed to an RwReal.
# \li RwRealToFixed(x)      Convert an RwReal to an RwFixed. (Some precision may be lost.)
# \li RwIntToFixed(x)       Convert an RwInt32 to an RwFixed. (Some precision may be lost.)

#
# \ingroup integertypes
# \typedef RwInt8
#
# Signed 8 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt8
#
# Unsigned 8bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwChar
#
# Character type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwInt16
#
# Signed 16 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt16
#
# Unsigned 16 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwInt32
#
# Signed 32 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt32
#
# Unsigned 32 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwInt64
#
# Signed 64 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt64
#
# Unsigned 64 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwInt128
#
# Signed 128 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwUInt128
#
# Unsigned 128 bit integer type.
# \see \ref inttypes

#
# \ingroup integertypes
# \typedef RwBool
#
# Boolean type.
# \see \ref inttypes


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/batype.h ---
#
# Defines

#
# Object Types - these are used in the binary object
# representations and in the debug library. They must
# be unique.  They are the old system.

rwID_DATABASE = 0x64617462 /* datb */

MAKECHUNKID = lambda vendorID, chunkID: (((vendorID & 0xFFFFFF) << 8) | (chunkID & 0xFF))
GETOBJECTID = lambda chunkID: (chunkID & 0xFF)
GETVENDORID = lambda chunkID: ((chunkID >> 8) & 0xFFFFFF)

#
# These are the vendor IDs.  A customer must reserve a vendor ID in order
# to be able to write toolkits (this prevents clashes between toolkits).
# We reserve some for our own use as shown below.  These are all 24 bit.
#
# IMPORTANT NOTE: DO NOT UNDER ANY CIRCUMSTANCES CHANGE THESE VALUES. IF
# YOU ARE ADDING A NEW ONE, APPEND IT!
#
# They must all be unique.

class RwPluginVendor(IntEnum):
    rwVENDORID_CORE = 0x000000
    rwVENDORID_CRITERIONTK = 0x000001
    rwVENDORID_REDLINERACER = 0x000002
    rwVENDORID_CSLRD = 0x000003
    rwVENDORID_CRITERIONINT = 0x000004
    rwVENDORID_CRITERIONWORLD = 0x000005
    rwVENDORID_BETA = 0x000006
    rwVENDORID_CRITERIONRM = 0x000007
    rwVENDORID_CRITERIONRWA = 0x000008
    /* RenderWare Audio */ = auto()
    rwVENDORID_CRITERIONRWP = 0x000009
    /* RenderWare Physics */ = auto()
    rwPLUGINVENDORFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwPluginVendor = enum RwPluginVendor

rwVENDORID_CRITERIONTK = 0x000001

#
# These are the core objects (8 bit IDs).  They must all be unique.
# We can get away without using the MAKECHUNKID macro because the
# vendor ID in all cases will be zero (rwVENDORID_CORE).
#
# IMPORTANT NOTE: DO NOT UNDER ANY CIRCUMSTANCES CHANGE THESE VALUES. IF
# YOU ARE ADDING A NEW ONE, APPEND IT!

# These are the internal ones.  Because the core ID is 0, we can get away without
# using the MAKECHUNKID macro for the CORE chunks.

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwstream
# \ref RwCorePluginID
#
# A chunk is a block of binary stream data containing objects. These objects
# are referenced using object IDs which are listed below. Before an object
# stream is read, a chunk needs to be obtained containing the object ID.
# These IDs are used with the function \ref RwStreamFindChunk.
#
# To write a chunk into a stream \ref RwStreamWriteChunkHeader is used
# with one of the following object IDs.
#
# \note \ref rt2d and \ref rt2danim use different object IDs. These
# are listed in \ref rt2dobjectids and \ref rt2danimobjectids.
#
# \see RwStreamFindChunk
# \see RwStreamWriteChunkHeader
class RwCorePluginID(IntEnum):
    rwID_NAOBJECT = MAKECHUNKID(rwVENDORID_CORE
    0x00) = auto()
    rwID_STRUCT = MAKECHUNKID(rwVENDORID_CORE
    0x01) = auto()
    rwID_STRING = MAKECHUNKID(rwVENDORID_CORE
    0x02) = auto()
    rwID_EXTENSION = MAKECHUNKID(rwVENDORID_CORE
    0x03) = auto()

    rwID_CAMERA = MAKECHUNKID(rwVENDORID_CORE
    0x05) = auto()
    # < RwCamera chunk. See \ref RwCameraStreamRead

    rwID_TEXTURE = MAKECHUNKID(rwVENDORID_CORE
    0x06) = auto()
    # < RwTexture chunk. See \ref RwTextureStreamRead

    rwID_MATERIAL = MAKECHUNKID(rwVENDORID_CORE
    0x07) = auto()
    # < RpMaterial chunk. See \ref RpMaterialStreamRead.

    rwID_MATLIST = MAKECHUNKID(rwVENDORID_CORE
    0x08) = auto()
    rwID_ATOMICSECT = MAKECHUNKID(rwVENDORID_CORE
    0x09) = auto()
    rwID_PLANESECT = MAKECHUNKID(rwVENDORID_CORE
    0x0A) = auto()

    rwID_WORLD = MAKECHUNKID(rwVENDORID_CORE
    0x0B) = auto()
    # < RpWorld chunk. See \ref RpWorldStreamRead.

    rwID_SPLINE = MAKECHUNKID(rwVENDORID_CORE
    0x0C) = auto()
    # < RpSpline chunk. See \ref RpSplineStreamRead

    rwID_MATRIX = MAKECHUNKID(rwVENDORID_CORE
    0x0D) = auto()
    # < RwMatrix chunk. See \ref RwMatrixStreamRead

    rwID_FRAMELIST = MAKECHUNKID(rwVENDORID_CORE
    0x0E) = auto()

    rwID_GEOMETRY = MAKECHUNKID(rwVENDORID_CORE
    0x0F) = auto()
    # < RpGeometry chunk. See \ref RpGeometryStreamRead.

    rwID_CLUMP = MAKECHUNKID(rwVENDORID_CORE
    0x10) = auto()
    # < RpClump chunk. See \ref RpClumpStreamRead.

    rwID_LIGHT = MAKECHUNKID(rwVENDORID_CORE
    0x12) = auto()
    # < RpLight chunk. See \ref RpLightStreamRead.

    rwID_UNICODESTRING = MAKECHUNKID(rwVENDORID_CORE
    0x13) = auto()

    rwID_ATOMIC = MAKECHUNKID(rwVENDORID_CORE
    0x14) = auto()
    # < RpAtomic chunk. See \ref RpAtomicStreamRead

    rwID_TEXTURENATIVE = MAKECHUNKID(rwVENDORID_CORE
    0x15) = auto()

    rwID_TEXDICTIONARY = MAKECHUNKID(rwVENDORID_CORE
    0x16) = auto()
    # < RwTexDictionary - platform specific texture dictionary.
    # See \ref RwTexDictionaryStreamRead.

    rwID_ANIMDATABASE = MAKECHUNKID(rwVENDORID_CORE
    0x17) = auto()

    rwID_IMAGE = MAKECHUNKID(rwVENDORID_CORE
    0x18) = auto()
    # < RwImage chunk. See \ref RwImageStreamRead

    rwID_SKINANIMATION = MAKECHUNKID(rwVENDORID_CORE
    0x19) = auto()
    rwID_GEOMETRYLIST = MAKECHUNKID(rwVENDORID_CORE
    0x1A) = auto()

    rwID_ANIMANIMATION = MAKECHUNKID(rwVENDORID_CORE
    0x1B) = auto()
    # < RtAnimAnimation chunk. See \ref RtAnimAnimationStreamRead.
    rwID_HANIMANIMATION = MAKECHUNKID(rwVENDORID_CORE
    0x1B) = auto()
    # < RtAnimAnimation chunk. For backwards compatibility. See \ref rwID_ANIMANIMATION.

    rwID_TEAM = MAKECHUNKID(rwVENDORID_CORE
    0x1C) = auto()
    # < \ref RpTeam chunk. See \ref RpTeamStreamRead
    rwID_CROWD = MAKECHUNKID(rwVENDORID_CORE
    0x1D) = auto()

    rwID_DMORPHANIMATION = MAKECHUNKID(rwVENDORID_CORE
    0x1E) = auto()
    # < RpDMorphAnimation - delta morph animation chunk. See \ref RpDMorphAnimationStreamRead

    rwID_RIGHTTORENDER = MAKECHUNKID(rwVENDORID_CORE
    0x1f) = auto()

    rwID_MTEFFECTNATIVE = MAKECHUNKID(rwVENDORID_CORE
    0x20) = auto()
    # < \if xbox RpMTEffect - multi-texture effect chunk. See \ref RpMTEffectStreamRead \endif
    # < \if gcn  RpMTEffect - multi-texture effect chunk. See \ref RpMTEffectStreamRead \endif

    rwID_MTEFFECTDICT = MAKECHUNKID(rwVENDORID_CORE
    0x21) = auto()
    # < \if xbox RpMTEffectDict - multi-texture effect dictionary chunk. See \ref RpMTEffectDictStreamRead \endif
    # < \if gcn  RpMTEffectDict - multi-texture effect dictionary chunk. See \ref RpMTEffectDictStreamRead \endif

    rwID_TEAMDICTIONARY = MAKECHUNKID(rwVENDORID_CORE
    0x22) = auto()
    # < \ref RpTeamDictionary chunk. See \ref RpTeamDictionaryStreamRead

    rwID_PITEXDICTIONARY = MAKECHUNKID(rwVENDORID_CORE
    0x23) = auto()
    # < RwTexDictionary - platform independent texture dictionary. See \ref RtPITexDictionaryStreamRead.

    rwID_TOC = MAKECHUNKID(rwVENDORID_CORE
    0x24) = auto()
    # < RtTOC chunk. See \ref RtTOCStreamRead

    rwID_PRTSTDGLOBALDATA = MAKECHUNKID(rwVENDORID_CORE
    0x25) = auto()
    # < RpPrtStdEmitterClass, RpPrtStdParticleClass and RpPrtStdPropertyTable chunks.
    # See \ref RpPrtStdEClassStreamRead, \ref RpPrtStdPClassStreamRead
    # \ref RpPrtStdPropTabStreamRead and \ref RpPrtStdGlobalDataStreamRead

    rwID_ALTPIPE = MAKECHUNKID(rwVENDORID_CORE
    0x26) = auto()
    rwID_PIPEDS = MAKECHUNKID(rwVENDORID_CORE
    0x27) = auto()
    rwID_PATCHMESH = MAKECHUNKID(rwVENDORID_CORE
    0x28) = auto()
    # < RpPatchMesh chunk. See \ref RpPatchMeshStreamRead

    rwID_CHUNKGROUPSTART = MAKECHUNKID(rwVENDORID_CORE
    0x29) = auto()
    rwID_CHUNKGROUPEND = MAKECHUNKID(rwVENDORID_CORE
    0x2A) = auto()

    rwID_UVANIMDICT = MAKECHUNKID(rwVENDORID_CORE
    0x2B) = auto()
    # < UV anim dictionary chunk. See \ref RpUVAnimGetDictSchema

    rwID_COLLTREE = MAKECHUNKID(rwVENDORID_CORE
    0x2C) = auto()

    rwID_ENVIRONMENT = MAKECHUNKID(rwVENDORID_CORE
    0x2D) = auto()
    # < RpEnvironment chunk is used internally to convey art package background
    # < settings to the Visualizer.

    # Insert before MAX and increment MAX
    rwID_COREPLUGINIDMAX = MAKECHUNKID(rwVENDORID_CORE
    0x2E) = auto()
    rwCOREPLUGINIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCorePluginID = enum RwCorePluginID
# #endif /* RWADOXYGENEXTERNAL */

#
# These are the Criterion internal plugin extensions.  Use with rwVENDORID_CRITERIONINT.
#
# IMPORTANT NOTE: DO NOT UNDER ANY CIRCUMSTANCES CHANGE THESE VALUES. IF
# YOU ARE ADDING A NEW ONE, APPEND IT!

class RwCriterionPluginID(IntEnum):
    rwID_COREPLUGIN = 0x01
    rwID_WORLDPLUGIN = 0x02
    rwID_TOOLPLUGIN = 0x03
    rwID_TOOL2PLUGIN = 0x04
    rwCRITERIONPLUGINIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCriterionPluginID = enum RwCriterionPluginID

#
# \ingroup rwengine
# The Core Library is consisted from a collection of plugins that constitute
# it. This is a list of the pluginIDs that belong to the Core. See
# \ref RwEngineRegisterPlugin
class RwCriterionCoreID(IntEnum):
    # Guard value that should not be used.
    rwID_NACOREID = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x00) = auto()

    # The valid plugin IDs
    # Vector module pluginID. See \ref rwv2d and \ref rwv3d
    rwID_VECTORMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x01) = auto()
    # Matrix module pluginID. See \ref rwmatrix
    rwID_MATRIXMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x02) = auto()
    # Frame module pluginID. See \ref rwframe
    rwID_FRAMEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x03) = auto()
    # Stream module pluginID. See \ref rwstream
    rwID_STREAMMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x04) = auto()
    # Camera module pluginID. See \ref rwcamera
    rwID_CAMERAMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x05) = auto()
    # Image module pluginID. See \ref rwimage
    rwID_IMAGEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x06) = auto()
    # Raster module pluginID. See \ref rwraster
    rwID_RASTERMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x07) = auto()
    # Texture module pluginID. See \ref rwtexture
    rwID_TEXTUREMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x08) = auto()
    # Pipeline module pluginID. See \ref RxPipeline
    rwID_PIPEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x09) = auto()
    # Immediate module pluginID. See \ref rwim3d
    rwID_IMMEDIATEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0A) = auto()
    # Resource module pluginID. See \ref rwresources
    rwID_RESOURCESMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0B) = auto()
    # Device module pluginID
    rwID_DEVICEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0C) = auto()
    # Color module pluginID. See \ref rwrgba
    rwID_COLORMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0D) = auto()
    # Not used
    rwID_POLYPIPEMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0E) = auto()
    # Error module pluginID. See \ref rwerror
    rwID_ERRORMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x0F) = auto()
    # Metrics module pluginID. See \ref RwMetrics
    rwID_METRICSMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x10) = auto()
    # Driver module pluginID
    rwID_DRIVERMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x11) = auto()
    # Chunk group module pluginID. See \ref rwchunkgroup
    rwID_CHUNKGROUPMODULE = MAKECHUNKID(rwVENDORID_CRITERIONINT
    0x12) = auto()
    rwCRITERIONCOREIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCriterionCoreID = enum RwCriterionCoreID

#
# These are the Criterion internal platform identifies.
#
# IMPORTANT NOTE: DO NOT UNDER ANY CIRCUMSTANCES CHANGE THESE VALUES. IF
# YOU ARE ADDING A NEW ONE, APPEND IT!
class RwPlatformID(IntEnum):
    rwID_PCD3D7 = 1
    rwID_PCOGL = auto()
    rwID_MAC = auto()
    rwID_PS2 = auto()
    rwID_XBOX = auto()
    rwID_GAMECUBE = auto()
    rwID_SOFTRAS = auto()
    rwID_PCD3D8 = auto()
    rwID_PCD3D9 = auto()
    rwID_PSP = auto()
    rwPLATFROMIDFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwPlatformID = enum RwPlatformID


#
# Global Types

RwObject = struct RwObject
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwobject
# \struct RwObject
# This should be considered an opaque type. Use
# the RwObject API functions to access.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwObject:
    self.type: "RwUInt8" = None
    /**< Internal Use */
    self.subType: "RwUInt8" = None
    /**< Internal Use */
    self.flags: "RwUInt8" = None
    /**< Internal Use */
    self.privateFlags: "RwUInt8" = None
    /**< Internal Use */
    self.parent: "void" = None
    /**< Internal Use */
    # Often a Frame
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwobject
# \ref RwObjectCallBack
# callback function supplied for object callback functions.
#
# \param  object   Pointer to the current object, supplied by
# iterator.
# \param  data     Pointer to developer-defined data structure.
#
# \return Pointer to the current object
#
# \see RwFrameForAllObjects
#
# #endif /* RWADOXYGENEXTERNAL */
# typedef RwObject *(*RwObjectCallBack)(RwObject *object, void *data)

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # TYPE METHODS

    # Creation/cloning

    rwObjectCopy = lambda d,s: None
    MACRO_START \
    { \
    ((d)).type = \
    ((s)).type; \
    ((d)).subType = \
    ((s)).subType; \
    ((d)).flags = \
    ((s)).flags; \
    ((d)).privateFlags = \
    ((s)).privateFlags; \
    ((d)).parent = \
    None
    \
\
MACRO_STOP

rwObjectInitialize = lambda o, t, s: None
MACRO_START \
{ \
((o)).type = (t); \
((o)).subType = (s); \
((o)).flags = 0; \
((o)).privateFlags = 0; \
((o)).parent = None; \
\
MACRO_STOP

# Debug
RwObjectGetType = lambda o: (((o)).type)

rwObjectSetType = lambda o, t: (((o)).type) = (t)

# Sub type
rwObjectGetSubType = lambda o: (((o)).subType)
rwObjectSetSubType = lambda o, t: (((o)).subType) = (t)

# Flags
rwObjectGetFlags = lambda o: (((o)).flags)
rwObjectSetFlags = lambda o, f: (((o)).flags) = (f)
rwObjectTestFlags = lambda o, f: ((((o)).flags) & (f))

# Private flags
rwObjectGetPrivateFlags = lambda c: (((c)).privateFlags)
rwObjectSetPrivateFlags = lambda c,f: (((c)).privateFlags) = (f)
rwObjectTestPrivateFlags = lambda c,flag: ((((c)).privateFlags) & (flag))

# Hierarchy
rwObjectGetParent = lambda object: (((object)).parent)
rwObjectSetParent = lambda c,p: (((c)).parent) = (p)

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/os/win/osintf.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/rwdbgerr.h ---
RWECODE = lambda a,b: a,

# Construct an enum type with all the plugin error codes (for the app to use)
class RwErrorCodePlugin_errcore(IntEnum):
    from errcore.def import *  # noqa: F403 (it is fine)
    rwLASTERROR_errcore = RWFORCEENUMSIZEINT
RwErrorCodePlugin_errcore = enum RwErrorCodePlugin_errcore


# #undef RWECODE


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/resmem.h ---

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/bamemory.h ---
# #if (defined(RWMEMDEBUG))
# #ifdef _XBOX
# Need OutputDebugString macros
import xtl  # surely this is on PyPI
# #endif
# #endif

#
# Defines

#
# Debug fill bytes for compatibility with MSVC/C++ debug heap
# See
# \Program Files\Microsoft Visual Studio\VC98\CRT\SRC\DBGHEAP.C:
# static unsigned char _bNoMansLandFill = 0xFD;
# // fill no-man's land with this
# static unsigned char _bDeadLandFill   = 0xDD;
# // fill free objects with this
# static unsigned char _bCleanLandFill  = 0xCD;
# // fill new objects with this

# #if (!defined(rwFREELISTNOMANSLANDFILL))
rwFREELISTNOMANSLANDFILL = 0xFD
# #endif /* (!defined(rwFREELISTNOMANSLANDFILL)) */

# #if (!defined(rwFREELISTDEADLANDFILL))
rwFREELISTDEADLANDFILL = 0xDD
# #endif /* (!defined(rwFREELISTDEADLANDFILL)) */

# #if (!defined(rwFREELISTCLEANLANDFILL))
rwFREELISTCLEANLANDFILL = 0xCD
# #endif /* (!defined(rwFREELISTCLEANLANDFILL)) */

RWFREELISTALIGNED = lambda _pData, _freelist: None
(not (((_pData)) & ((_freelist).alignment - 1)) )

#
# REGULAR MEMORY ALLOCATION *

#
# \ingroup memoryfileinterface
# \def RwMalloc
# RwMalloc(_s, _h) is a macro that calls the currently registered RwMalloc function.
# You can access all registered memory functions through an
# \ref RwOsGetMemoryInterface() call which returns a pointer to an
# \ref RwMemoryFunctions structure. You can also override the default
# RenderWare Graphics functions by passing a structure populated with
# your own RwMemoryFunctions structure to \ref RwEngineInit().
#
# For \c RWDEBUG applications, the default \ref RwMalloc records the file and line
# on which it was called. These records are shared between \ref RwCalloc and
# \ref RwRealloc, and does not store any additional history. To retrieve the last
# file and line, use \ref RwMemoryGetLastAllocFile and \ref RwMemoryGetLastAllocLine.
#
# \see RwMemoryFunctions for more specific function documentation.

#
# \ingroup memoryfileinterface
# \def RwFree
# RwFree(_p) is a macro that calls the currently registered RwFree function.
# You can access all registered memory functions through an
# \ref RwOsGetMemoryInterface() call which returns a pointer to an
# \ref RwMemoryFunctions structure. You can also override the default
# RenderWare Graphics functions by passing a structure populated with
# your own RwMemoryFunctions structure to \ref RwEngineInit().
#
# \see RwMemoryFunctions for more specific function documentation.

#
# \ingroup memoryfileinterface
# \def RwCalloc
# RwCalloc(_n, _s, _h) is a macro that calls the currently registered RwCalloc
# function. You can access all registered memory functions
# through an \ref RwOsGetMemoryInterface() call which returns a pointer
# to an \ref RwMemoryFunctions structure. You can also override the
# default RenderWare Graphics functions by passing a structure populated
# with your own RwMemoryFunctions structure to \ref RwEngineInit().
#
# For \c RWDEBUG applications, the default \ref RwCalloc records the file and line
# on which it was called. These records are shared between \ref RwMalloc and
# \ref RwRealloc, and does not store any additional history. To retrieve the last
# file and line, use \ref RwMemoryGetLastAllocFile and \ref RwMemoryGetLastAllocLine.
#
# \see RwMemoryFunctions for more specific function documentation.

#
# \ingroup memoryfileinterface
# \def RwRealloc
# RwRealloc(_p, _s, _h) is a macro that calls the currently registered RwRealloc
# function. You can access all registered memory functions
# through an \ref RwOsGetMemoryInterface() call which returns a pointer
# to an \ref RwMemoryFunctions structure. You can also override the
# default RenderWare Graphics functions by passing a structure populated
# with your own RwMemoryFunctions structure to \ref RwEngineInit().
#
# For \c RWDEBUG applications, the default \ref RwRealloc records the file and line
# on which it was called. These records are shared between \ref RwMalloc and
# \ref RwCalloc, and does not store any additional history. To retrieve the last
# file and line, use \ref RwMemoryGetLastAllocFile and \ref RwMemoryGetLastAllocLine.
#
# \see RwMemoryFunctions for more specific function documentation.

# #if ( (defined(RWMEMDEBUG)) && defined(RWDEBUG) )

# #if (!defined(RWNOFREELISTS))
RWNOFREELISTS = True
# #endif /* (!defined(RWNOFREELISTS)) */

# #if (defined(rwPLUGIN_ID))
_CLIENT_TAG = True
( 0xFFFF & (rwPLUGIN_ID) )
# #endif /* (defined(rwPLUGIN_ID)) */

# #if (!defined(_CLIENT_TAG))
_CLIENT_TAG = True
( 0xFFFF & (MAKECHUNKID(rwVENDORID_CRITERIONTK, 0x00) ) )
# #endif /* (!defined(_CLIENT_TAG)) */

# #if (defined(_MSC_VER))
# #if ((_MSC_VER>=1000) && defined(_DEBUG))

# #if (defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC))
_CRTDBG_MAP_ALLOC = True
# #endif /* defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC)) */
import crtdbg  # surely this is on PyPI

RwMalloc = lambda _s, _h: None
(_rwMemoryLastAllocFile = __FILE__, \ _rwMemoryLastAllocLine = __LINE__, \ _malloc_dbg((_s), \ _CLIENT_BLOCK | ((_CLIENT_TAG)<<16), \ __FILE__, \ __LINE__))

RwFree = lambda _p: None
_free_dbg((_p), \ _CLIENT_BLOCK | ((_CLIENT_TAG)<<16))

RwCalloc = lambda _n, _s, _h: None
(_rwMemoryLastAllocFile = __FILE__, \ _rwMemoryLastAllocLine = __LINE__, \ _calloc_dbg((_n), (_s), \ _CLIENT_BLOCK | ((_CLIENT_TAG)<<16), \ __FILE__, \ __LINE__))

RwRealloc = lambda _p, _s, _h: None
(_rwMemoryLastAllocFile = __FILE__, \ _rwMemoryLastAllocLine = __LINE__, \ _realloc_dbg((_p), \ (_s), \ _CLIENT_BLOCK | ((_CLIENT_TAG)<<16), \ __FILE__, \ __LINE__))

RWCRTORDBGFLAG = lambda _flag: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
_DbgFlag: "int" = None
\
\
_DbgFlag = _CrtSetDbgFlag(_CRTDBG_REPORT_FLAG); \
_DbgFlag |= (_flag); \
_CrtSetDbgFlag(_DbgFlag); \
while 0:

    VALID_HEAP_STR = True
    __FILE__##"("##RW_STRINGIFY_EXPANDED(__LINE__)##"): valid heap\n"

RWCRTCHECKMEMORY = lambda : None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
valid_heap: "int" = None
\
\
valid_heap = _CrtCheckMemory(); \
_ASSERTE(valid_heap); \
while 0:

    #
    # if (valid_heap)                                 \
    # OutputDebugString(VALID_HEAP_STR);          \

    NO_LEAKS_FOUND_STR = True
    __FILE__##"("##RW_STRINGIFY_EXPANDED(__LINE__)##"): no heap leaks found\n"

RWCRTDUMPMEMORYLEAKS = lambda : None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
leaks_found: "int" = None
\
\
leaks_found = _CrtDumpMemoryLeaks(); \
_ASSERTE(not leaks_found); \
if not leaks_found:
    \
OutputDebugString(NO_LEAKS_FOUND_STR); \
while 0:

    HEAP_DIFFERENCES_FOUND_STR = True
    __FILE__##"("##RW_STRINGIFY_EXPANDED(__LINE__)##"): heap differences found\n"

NO_DIFFERENCES_FOUND_STR = True
__FILE__##"("##RW_STRINGIFY_EXPANDED(__LINE__)##"): no heap differences found\n"

RWCRTHEAPDIFFERENCESINCE = lambda _Then: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
# only dump differences when                                     \
# there are in fact differences
\
_Now: "_CrtMemState" = None
\
_Delta: "_CrtMemState" = None
\
_DbgFlag = _CrtSetDbgFlag(_CRTDBG_REPORT_FLAG); \
Differences: "int" = None
\
\
_CrtMemCheckpoint(_Now); \
_CrtMemDifference(_Delta, _Then, _Now); \
\
(Differences) = ( ( 0 != _Delta.lCounts[_CLIENT_BLOCK] ) or \ ( 0 != _Delta.lCounts[_NORMAL_BLOCK] ) or \ ( (_DbgFlag & _CRTDBG_CHECK_CRT_DF) and \ ( 0 != _Delta.lCounts[_CRT_BLOCK]) ) ); \
\
if (Differences):
    \
{ \
# difference detected: dump objects since _Then.
\
OutputDebugString(HEAP_DIFFERENCES_FOUND_STR); \
_CrtMemDumpAllObjectsSince(_Then); \
_CrtMemDumpStatistics(_Delta); \
\
else:
    \
{ \
OutputDebugString(NO_DIFFERENCES_FOUND_STR); \
\
while 0:

    RWCRTDBGBREAK = lambda : None
    _CrtDbgBreak()

RWCRTDOFORALLCLIENTOBJECTS = lambda _f, _c: None
_CrtDoForAllClientObjects(_f, _c)

RWCRTISMEMORYBLOCK = lambda _p, _t, _r, _f, _l: None
_CrtIsMemoryBlock(_p, _t, _r, _f, _l)

RWCRTISVALIDHEAPPOINTER = lambda _p: None
_CrtIsValidHeapPointer(_p)

RWCRTISVALIDPOINTER = lambda _p, _n, _r: None
_CrtIsValidPointer(_p, _n, _r)

RWCRTMEMCHECKPOINT = lambda _s: None
_CrtMemCheckpoint(_s)

RWCRTMEMDIFFERENCE = lambda _s1, _s2, _s3: None
_CrtMemDifference(_s1, _s2, _s3)

RWCRTMEMDUMPALLOBJECTSSINCE = lambda _s: None
_CrtMemDumpAllObjectsSince(_s)

RWCRTMEMDUMPSTATISTICS = lambda _s: None
_CrtMemDumpStatistics(_s)

RWCRTSETALLOCHOOK = lambda _f: None
_CrtSetAllocHook(_f)

RWCRTSETBREAKALLOC = lambda _a: None
_CrtSetBreakAlloc(_a)

RWCRTSETDBGFLAG = lambda _f: None
_CrtSetDbgFlag(_f)

RWCRTSETDUMPCLIENT = lambda _f: None
_CrtSetDumpClient(_f)

RWCRTSETREPORTFILE = lambda _t, _f: None
_CrtSetReportFile(_t, _f)

RWCRTSETREPORTHOOK = lambda _f: None
_CrtSetReportHook(_f)

RWCRTSETREPORTMODE = lambda _t, _f: None
_CrtSetReportMode(_t, _f)

# #if (!defined(_CRTDBG_FLAGS))
_CRTDBG_FLAGS = True
( (_CRTDBG_ALLOC_MEM_DF | _CRTDBG_DELAY_FREE_MEM_DF | \ _CRTDBG_CHECK_CRT_DF | _CRTDBG_LEAK_CHECK_DF) & \ ~(_CRTDBG_CHECK_ALWAYS_DF |_CRTDBG_RESERVED_DF) )
# #endif /* (!defined(_CRTDBG_FLAGS)) */

# #endif /* ((_MSC_VER>=1000) && defined(_DEBUG)) */
# #endif /* (defined(_MSC_VER)) */



# #if (!defined(rwDEADPTRFILL))
rwDEADPTRFILL = ((void *)0xDDDDDDDD)
# #endif /* (!defined(rwDEADPTRFILL)) */

# #endif /* (defined(RWDEBUG) && (defined(RWMEMDEBUG))) */

# #if (!defined(rwDEADPTRFILL))
rwDEADPTRFILL = (None)
# #endif /* (!defined(rwDEADPTRFILL)) */

# #if (!defined(RwMalloc))
# #if (!defined(RWDEBUG) || defined(DOXYGEN))
RwMalloc = lambda _s, _h: None
((RWSRCGLOBAL(memoryFuncs).rwmalloc)((_s), (_h)))
# #else /* (!defined(RWDEBUG) || defined(DOXYGEN)) */
RwMalloc = lambda _s, _h: None
(_rwMemoryLastAllocFile = __FILE__, \ _rwMemoryLastAllocLine = __LINE__, \ ((RWSRCGLOBAL(memoryFuncs).rwmalloc)((_s), (_h))))
# #endif /* (!defined(RWDEBUG) || defined(DOXYGEN)) */
# #endif /* (!defined(RwMalloc)) */

# #if (!defined(RwFree))
RwFree = lambda _p: None
((RWSRCGLOBAL(memoryFuncs).rwfree)((_p)))
# #endif /* (!defined(RwFree)) */

# #if (!defined(RwCalloc))
# #if (!defined(RWDEBUG) || defined(DOXYGEN))
RwCalloc = lambda _n, _s, _h: None
((RWSRCGLOBAL(memoryFuncs).rwcalloc)((_n), (_s), (_h)))
# #else /* (!defined(RWDEBUG) || defined(DOXYGEN)) */
RwCalloc = lambda _n, _s, _h: None
(_rwMemoryLastAllocFile = __FILE__, \ _rwMemoryLastAllocLine = __LINE__, \ ((RWSRCGLOBAL(memoryFuncs).rwcalloc)((_n), (_s), (_h))))
# #endif /* (!defined(RWDEBUG) || defined(DOXYGEN)) */
# #endif /* (!defined(RwCalloc)) */

# #if (!defined(RwRealloc))
# #if (!defined(RWDEBUG) || defined(DOXYGEN))
RwRealloc = lambda _p, _s, _h: None
((RWSRCGLOBAL(memoryFuncs).rwrealloc)((_p),(_s), (_h)))
# #else /* (!defined(RWDEBUG) || defined(DOXYGEN)) */
RwRealloc = lambda _p, _s, _h: None
(_rwMemoryLastAllocFile = __FILE__, \ _rwMemoryLastAllocLine = __LINE__, \ ((RWSRCGLOBAL(memoryFuncs).rwrealloc)((_p),(_s), (_h))))
# #endif /* (!defined(RWDEBUG) || defined(DOXYGEN)) */
# #endif /* (!defined(RwRealloc)) */

# #if (!defined(RWCRTORDBGFLAG))
RWCRTORDBGFLAG = lambda _flag: /* No op */
# #endif /* (!defined(RWCRTORDBGFLAG)) */

# #if (!defined(RWCRTCHECKMEMORY))
RWCRTCHECKMEMORY = lambda : /* No Op */
# #endif /* (!defined(RWCRTCHECKMEMORY)) */

# #if (!defined(RWCRTDBGBREAK))
RWCRTDBGBREAK = lambda : /* No Op */
# #endif /* (!defined(RWCRTDBGBREAK)) */

# #if (!defined(RWCRTDOFORALLCLIENTOBJECTS))
RWCRTDOFORALLCLIENTOBJECTS = lambda _f, _c: /* No Op */
# #endif /* (!defined(RWCRTDOFORALLCLIENTOBJECTS)) */

# #if (!defined(RWCRTDUMPMEMORYLEAKS))
RWCRTDUMPMEMORYLEAKS = lambda : /* No Op */
# #endif /* (!defined(RWCRTDUMPMEMORYLEAKS)) */

# #if (!defined(RWCRTHEAPDIFFERENCESINCE))
RWCRTHEAPDIFFERENCESINCE = lambda _Then: /* No Op */
# #endif /* (!defined(RWCRTHEAPDIFFERENCESINCE)) */

# #if (!defined(RWCRTISMEMORYBLOCK))
RWCRTISMEMORYBLOCK = lambda _p, _t, _r, _f, _l: (None != (_p))
# #endif /* (!defined(RWCRTISMEMORYBLOCK)) */

# #if (!defined(RWCRTISVALIDHEAPPOINTER))
RWCRTISVALIDHEAPPOINTER = lambda _p: (None != (_p))
# #endif /* (!defined(RWCRTISVALIDHEAPPOINTER)) */

# #if (!defined(RWCRTISVALIDPOINTER))
RWCRTISVALIDPOINTER = lambda _p, _n, _r: (None != (_p))
# #endif /* (!defined(RWCRTISVALIDPOINTER)) */

# #if (!defined(RWCRTMEMCHECKPOINT))
RWCRTMEMCHECKPOINT = lambda _s: /* No Op */
# #endif /* (!defined(RWCRTMEMCHECKPOINT)) */

# #if (!defined(RWCRTMEMDIFFERENCE))
RWCRTMEMDIFFERENCE = lambda _s1, _s2, _s3: /* No Op */
# #endif /* (!defined(RWCRTMEMDIFFERENCE)) */

# #if (!defined(RWCRTMEMDUMPALLOBJECTSSINCE))
RWCRTMEMDUMPALLOBJECTSSINCE = lambda _s: /* No Op */
# #endif /* (!defined(RWCRTMEMDUMPALLOBJECTSSINCE)) */

# #if (!defined(RWCRTMEMDUMPSTATISTICS))
RWCRTMEMDUMPSTATISTICS = lambda _s: (None)
# #endif /* (!defined(RWCRTMEMDUMPSTATISTICS)) */

# #if (!defined(RWCRTSETALLOCHOOK))
RWCRTSETALLOCHOOK = lambda _f: (None)
# #endif /* (!defined(RWCRTSETALLOCHOOK)) */

# #if (!defined(RWCRTSETBREAKALLOC))
RWCRTSETBREAKALLOC = lambda _a: (0)
# #endif /* (!defined(RWCRTSETBREAKALLOC)) */

# #if (!defined(RWCRTSETDBGFLAG))
RWCRTSETDBGFLAG = lambda _f: (0)
# #endif /* (!defined(RWCRTSETDBGFLAG)) */

# #if (!defined(RWCRTSETDUMPCLIENT))
RWCRTSETDUMPCLIENT = lambda _f: (None)
# #endif /* (!defined(RWCRTSETDUMPCLIENT)) */

# #if (!defined(RWCRTSETREPORTFILE))
RWCRTSETREPORTFILE = lambda _t, _f: (None)
# #endif /* (!defined(RWCRTSETREPORTFILE)) */

# #if (!defined(RWCRTSETREPORTHOOK))
RWCRTSETREPORTHOOK = lambda _f: (None)
# #endif /* (!defined(RWCRTSETREPORTHOOK)) */

# #if (!defined(RWCRTSETREPORTMODE))
RWCRTSETREPORTMODE = lambda _t, _f: (0)
# #endif /* (!defined(RWCRTSETREPORTMODE)) */

# #if (!defined(RWREGSETBREAKALLOC))
RWREGSETBREAKALLOC = lambda _name: /* No op */
# #endif /* (!defined(RWREGSETBREAKALLOC)) */

# #if (!defined(RWREGSETASSERTPRINT))
RWREGSETASSERTPRINT = lambda _name: /* No op */
# #endif /* (!defined(RWREGSETASSERTPRINT)) */

# #if (!defined(RWGETWINREGDWORD))
RWGETWINREGDWORD = lambda _env_var, _match: /* No op */
# #endif /* (!defined(RWGETWINREGDWORD)) */

# #if (!defined(RWGETWINREGBINARY))
RWGETWINREGBINARY = lambda _env_var, _match: /* No op */
# #endif /* (!defined(RWGETWINREGBINARY)) */

# #if (!defined(RWGETWINREGSTRING))
RWGETWINREGSTRING = lambda _env_var, _match: /* No op */
# #endif /* (!defined(RWGETWINREGSTRING)) */

# #if (!defined(_CRTDBG_FLAGS))
_CRTDBG_FLAGS = 0x33
# #endif /* (!defined(_CRTDBG_FLAGS)) */

#
# \ingroup memoryfileinterface
# Macro for extracting chunkID from a hint. This is the id of either
# the object for which a memory request came, or of the module a call
# for allocation belongs to. Refer to \ref RwCorePluginID for a list of
# all object IDs and to \ref rwengine, \ref RwCriterionCoreID
# and \ref RwCriterionWorldID for a list of all module IDs. Refer to
# RwMemoryFunctions for more details about the hints.
RwMemoryHintGetChunkID = lambda _h: ((_h) & 0xFFFF)
#
# \ingroup memoryfileinterface
# Macro for extracting duration from a hint. Refer to RwMemoryFunctions
# for more details about the hints.
# \see RwMemoryHintDuration
RwMemoryHintGetDuration = lambda _h: ((_h) & rwMEMHINTDUR_MASK)
#
# \ingroup memoryfileinterface
# Macro for extracting flags from a hint. Refer to RwMemoryFunctions
# for more details about the hints.
# \see RwMemoryHintFlag
RwMemoryHintGetFlags = lambda _h: ((_h) & rwMEMHINTFLAG_MASK)

#
# Global Types

#
# \ingroup memoryfileinterface
# This type represents the memory hint flags.
class RwMemoryHintFlag(IntEnum):
    # Indicates that memory being allocated will potentially be
    # resized with calls to \ref RwRealloc
    rwMEMHINTFLAG_RESIZABLE = 0x01000000
    rwMEMHINTFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwMemoryHintFlag = enum RwMemoryHintFlag

rwMEMHINTFLAG_MASK = (0xFF000000)

#
# \ingroup memoryfileinterface
# This type represents the duration of a memory.
class RwMemoryHintDuration(IntEnum):
    rwMEMHINTDUR_NADURATION = 0x00000000
    # Is used for allocating some temporary memory which
    # will be freed inside the function scope.
    rwMEMHINTDUR_FUNCTION = 0x00010000
    # Is used for per frame memory allocations.
    rwMEMHINTDUR_FRAME = 0x00020000
    # Is used for allocations which persist for longer
    # than per frame, but are not global. This can be per
    # level or per event.
    rwMEMHINTDUR_EVENT = 0x00030000
    # Is used for all global allocations, happening on and
    # before RwEngineStart() and which are freed on and after
    # RwEngineStop()
    rwMEMHINTDUR_GLOBAL = 0x00040000
    rwMEMHINTDUR_MASK = 0x00FF0000
    rwMEMHINTDURFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwMemoryHintDuration = enum RwMemoryHintDuration

#
# \ingroup memoryfileinterface
# \struct RwMemoryFunctions
# This type represents the memory functions used by RenderWare. The
# application may override the default functions by passing a
# RwMemoryFunctions structure populated with a user defined functions
# to \ref RwEngineInit().
#
# All RenderWare Graphics memory-management functions that allocate
# memory take an additional RwUInt32 parameter which is a memory hint.
# The main purpose of the hints is to help improve memory management,
# such as preventing memory fragmentation. To use the memory hints, you
# should have provided your own memory-management function through the
# RwEngineInit() function. For example, you might want to have a
# separate memory heap just for the RwMatrix or RpGeometry objects, or
# a separate heap for all temporary allocations inside RenderWare
# Graphics. As always, memory-management is very specific to each
# application and has to be organized and tuned for each one.
#
# A memory hint contains the following information:
# RwMemoryHintDuration, RwMemoryHintFlag and chunkID. ChunkID is the id
# of either the object for which a memory request came, or of the module
# a call for allocation belongs to. Refer to \ref RwCorePluginID for a
# list of all object IDs and to \ref rwengine, \ref RwCriterionCoreID
# and \ref RwCriterionWorldID for a list of all module IDs. You can extend
# all of these fields using specific values for duration, object IDs,
# flags and create custom hints that can be passed to all the memory
# allocation calls you make. A tipical call to RwMalloc looks like:
# \code RwMalloc(size, rwID_MATRIX | rwMEMHINTDUR_FUNCTION);\endcode
#
# \note Note that once you override these function you will be responsible
# for aligning the memory properly. Memory alignment differs between the
# various platforms and it can also affect the application performance.
#
# \see RwMemoryHintGetDuration, RwMemoryHintGetChunkID,
# RwMemoryHintGetFlags, RwEngineInit.
@dataclass  # was a struct
class RwMemoryFunctions:
    # c.f.
    # Program Files/Microsoft Visual Studio/VC98/Include/MALLOC.H
    void *(*rwmalloc)(size_t size, RwUInt32 hint)
    # < Allocates memory blocks.
    # \param size Number of bytes to allocate. Should be greater
    # then zero.
    # \param hint A RwUInt32 value representing a memory hint.
    # \return A void pointer to the allocated space, or NULL if
    # there is insufficient memory available.
    def void(self, mem): ...
    # < Deallocates or frees a memory block.
    # \param mem Previously allocated memory block to be freed.
    # Shouldn't be NULL pointer.
    void *(*rwrealloc)(void *mem, size_t newSize, RwUInt32 hint)
    # < Reallocate memory blocks.
    # \param mem Pointer to previously allocated memory block.
    # \param size New size in bytes. Should be greater then zero.
    # \param hint A RwUInt32 value representing a memory hint.
    # \return A void pointer to the allocated space, or NULL if
    # there is insufficient memory available.
    void *(*rwcalloc)(size_t numObj, size_t sizeObj, RwUInt32 hint)
    # < Allocates an array in memory with elements initialized to 0.
    # \param numObj Non-zero number of elements.
    # \param sizeObj Non-zero length in bytes of each element.
    # \param hint A RwUInt32 value representing a memory hint.
    # \return A void pointer to the allocated space, or NULL if
    # there is insufficient memory available.
RwMemoryFunctions = struct RwMemoryFunctions

#
# \ingroup rwfreelist
# The free list was statically allocated
#
# \see RwFreeListSetFlags
rwFREELISTFLAG_STATIC = 0x00000001

#
# \ingroup rwfreelist
# \hideinitializer
# Free blocks as soon as they are empty.
#
# \see RwFreeListSetFlags
rwFREELISTFLAG_FREEBLOCKS = 0x00000002


RwFreeList = struct RwFreeList

#
# \ingroup rwfreelist
# Holds free list info, should be considered opaque. Use API functions to access.
@dataclass  # was a struct
class RwFreeList:
    self.entrySize: "RwUInt32" = None
    /**<Size of an entry in the free list. */
    # #if (defined(RWDEBUG) && !defined(DOXYGEN))
    self.nonAlignedEntrySize: "RwUInt32" = None
    # #endif /* (defined(RWDEBUG) && !defined(DOXYGEN)) */
    self.entriesPerBlock: "RwUInt32" = None
    /**<Number of entries per free list block. */
    self.heapSize: "RwUInt32" = None
    /**<Size of the heap. */
    self.alignment: "RwUInt32" = None
    /**<Alignment of a free list entry. */
    self.blockList: "RwLinkList" = None
    /**<List of data blocks. */
    self.flags: "RwUInt32" = None
    /**<Flags which affect the behavior of the
    free list. <BR>
    rwFREELISTFLAG_FREEBLOCKS */
    self.link: "RwLLLink" = None
    /**<Link to the free list linked list. */

    # #if (defined(RWDEBUG) && !defined(DOXYGEN))
    self.fileCreate: "RwChar" = None
    self.lineCreate: "RwUInt32" = None
    # #endif /* (defined(RWDEBUG) && !defined(DOXYGEN)) */
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwfreelist
# \ref RwFreeListCallBack represents
# the function called from \ref RwFreeListForAllUsed for all used entries in a
# given free list.
#
# \param  pMem   Pointer to the start of the current entries.
#
# \param  pData   User-defined data pointer.
#
# \see RwFreeListForAllUsed
#
# #endif /* RWADOXYGENEXTERNAL */
# typedef void        (*RwFreeListCallBack) (void *pMem, void *pData)
# typedef void       *(*RwMemoryAllocFn)    (RwFreeList * fl, RwUInt32 hint)
# typedef RwFreeList *(*RwMemoryFreeFn)     (RwFreeList * fl, void *pData)

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # #if defined(RWDEBUG)

    # #if defined(_RWDLL)
    __declspecextern const RwChar *_rwMemoryLastAllocFile
    __declspecextern RwUInt32 _rwMemoryLastAllocLine
    # #else /* defined(_RWDLL) */
    _rwMemoryLastAllocFile: "RwChar" = None
    _rwMemoryLastAllocLine: "RwUInt32" = None
    # #endif /* defined(_RWDLL) */

    extern const RwChar *
    RwMemoryGetLastAllocFile( void )

    RwUInt32: "extern" = None
    RwMemoryGetLastAllocLine( void )

    # #endif /* defined(RWDEBUG) */

    extern RwMemoryFunctions *RwOsGetMemoryInterface(void)

    #
    # FREELISTS *

    # Allocation and freeing
    # #if (defined(RWDEBUG) && !defined(DOXYGEN))

    extern RwFreeList *_rwFreeListCreate(RwInt32 entrySize, RwInt32 entriesPerBlock, RwInt32 alignment, RwUInt32 hint, const RwChar *fileCreate, RwUInt32 lineCreate )

    RwFreeListCreate = (entrySize, entriesPerBlock,
    alignment, hint) \
    _rwFreeListCreate(entrySize, \ entriesPerBlock, \ alignment, \ hint, \ __FILE__, \ __LINE__)
    # #else /* (defined(RWDEBUG) && !defined(DOXYGEN)) */

    # legacy freelist create

    extern RwFreeList *RwFreeListCreate(RwInt32 entrySize, RwInt32 entriesPerBlock, RwInt32 alignment, RwUInt32 hint)
    # #endif /* (defined(RWDEBUG) && !defined(DOXYGEN)) */

    extern RwFreeList*
    RwFreeListCreateAndPreallocateSpace(RwInt32 entrySize, RwInt32 entriesPerBlock, RwInt32 alignment, RwInt32 numBlocksToPreallocate, RwFreeList *inPlaceSpaceForFreeListStruct, RwUInt32 hint)

    extern RwBool RwFreeListDestroy(RwFreeList * freelist)

    extern void RwFreeListSetFlags( RwFreeList *freeList, RwUInt32 flags )
    extern RwUInt32 RwFreeListGetFlags( RwFreeList *freeList )

    # Garbage collection/enumeration
    extern RwInt32 RwFreeListPurge(RwFreeList * freelist)
    extern RwFreeList *RwFreeListForAllUsed(RwFreeList * freelist, RwFreeListCallBack fpCallBack, void *pData)
    extern RwInt32 RwFreeListPurgeAllFreeLists(void)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #if (defined(RWDEBUG) && defined(RWNOFREELISTS) && !defined(RWKEEPFREELISTS))

# #if ((defined(__MWERKS__) || defined(__GNUC__)) && defined(__R5900__))

#
# for more on memalign, see
# http://www.gnu.org/manual/glibc-2.0.6/html_chapter/libc_3.html#SEC28
import rtdbmalloc  # surely this is on PyPI

RwFreeListAlloc = lambda _f, _h: None
memalign(((_f).alignment), (_f).entrySize)

# #else /* ((defined(__MWERKS__) || defined(__GNUC__)) && defined(__R5900__)) */

RwFreeListAlloc = lambda _f, _h: None
def RwMalloc(_h):

    # #endif /* ((defined(__MWERKS__) || defined(__GNUC__)) && defined(__R5900__)) */

    RwFreeListFree = lambda _f, _p: None
    def RwFree(_p):

        # #endif /* (defined(RWDEBUG) && defined(RWNOFREELISTS) && !defined(RWKEEPFREELISTS)) */

        # #if (!defined(RwFreeListAlloc))
        RwFreeListAlloc = lambda _f, _h: None
        def RWSRCGLOBAL(_f, _h):
            # #endif /* (!defined(RwFreeListAlloc)) */

            # #if (!defined(RwFreeListFree))
            RwFreeListFree = lambda _f, _p: None
            def RWSRCGLOBAL(_f, _p):
                # #endif /* (!defined(RwFreeListFree)) */


                # --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/bastream.h ---

                #
                # Defines

                rwSTREAMSTACKSIZE = 512

                #
                # Global Types

                #
                # \ingroup rwstream
                # \ref RwStreamType
                # This type represents the different types of stream that
                # can be used.
                # See API section \ref rwstream
                class RwStreamType(IntEnum):
                    rwNASTREAM = 0
                    /**<Invalid stream type */ = auto()
                    rwSTREAMFILE = auto()
                    /**<File */ = auto()
                    rwSTREAMFILENAME = auto()
                    /**<File name */ = auto()
                    rwSTREAMMEMORY = auto()
                    /**<Memory*/ = auto()
                    rwSTREAMCUSTOM = auto()
                    /**<Custom */ = auto()
                    rwSTREAMTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwStreamType = enum RwStreamType

#
# \ingroup rwstream
# \ref RwStreamAccessType
# This type represents the options available for
# accessing a stream when it is opened.
# See API section \ref rwstream
class RwStreamAccessType(IntEnum):
    rwNASTREAMACCESS = 0
    /**<Invalid stream access */ = auto()
    rwSTREAMREAD = auto()
    /**<Read */ = auto()
    rwSTREAMWRITE = auto()
    /**<Write */ = auto()
    rwSTREAMAPPEND = auto()
    /**<Append */ = auto()
    rwSTREAMACCESSTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwStreamAccessType = enum RwStreamAccessType

# Memory stream
#
# \ingroup rwstream
# \struct RwStreamMemory
# This should be considered an opaque type.
# Use the RwStream API functions to access.
RwStreamMemory = struct RwStreamMemory
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwStreamMemory:
    self.position: "RwUInt32" = None
    /* Current 'memory' position 0 is first byte */
    self.nSize: "RwUInt32" = None
    /* Space allocated currently */
    self.memBlock: "RwUInt8" = None
    /* Current memory block pointer */
# #endif /* (!defined(DOXYGEN)) */


RwStreamFile = union RwStreamFile
#
# \ingroup rwstream
# \union RwStreamFile
# This type is used to represent a file pointer for
# accessing data on disk through the stream mechanism.
# See API section \ref rwstream.
class RwStreamFile:
    self.fpFile: "void" = None
    /**< file pointer */
    self.constfpFile: "void" = None
    /**< const file pointer */


# Custom stream function pointer types
# typedef             RwBool(*rwCustomStreamFnClose) (void *data)
# typedef             RwUInt32(*rwCustomStreamFnRead) (void *data, void *buffer, RwUInt32 length)
# typedef             RwBool(*rwCustomStreamFnWrite) (void *data, const void *buffer,  RwUInt32 length)
# typedef             RwBool(*rwCustomStreamFnSkip) (void *data,  RwUInt32 offset)

# Custom stream
#
# \ingroup rwstream
# \struct  RwStreamCustom
# This should be considered an opaque type.
# Use the RwStream API functions to access.
RwStreamCustom = struct RwStreamCustom
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwStreamCustom:
    self.sfnclose: "rwCustomStreamFnClose" = None
    self.sfnread: "rwCustomStreamFnRead" = None
    self.sfnwrite: "rwCustomStreamFnWrite" = None
    self.sfnskip: "rwCustomStreamFnSkip" = None
    self.data: "void" = None
# #endif /* (!defined(DOXYGEN)) */

# Stream

RwStreamUnion = union RwStreamUnion
#
# \ingroup rwstream
# \union RwStreamUnion
# The union of all supported stream types
class RwStreamUnion:
    self.memory: "RwStreamMemory" = None
    /**< memory */
    self.file: "RwStreamFile" = None
    /**< file */
    self.custom: "RwStreamCustom" = None
    /**< custom */

#
# \ingroup rwstream
# \struct RwStream
# Binary stream for reading or writing object data.
# This should be considered an opaque type.
# Use the RwStream API functions to access.
RwStream = struct RwStream
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwStream:
    self.type: "RwStreamType" = None
    self.accessType: "RwStreamAccessType" = None
    self.position: "RwInt32" = None
    self.Type: "RwStreamUnion" = None
    self.rwOwned: "RwBool" = None
# #endif /* (!defined(DOXYGEN)) */


RwMemory = struct RwMemory
#
# \ingroup rwstream
# \struct RwMemory
# This type represents a block of allocated memory.
# It is used to specify an area of memory connected to a stream of type
# rwSTREAMMEMORY.
# \see \ref rwstream
@dataclass  # was a struct
class RwMemory:
    self.start: "RwUInt8" = None
    /**< Starting address. */
    self.length: "RwUInt32" = None
    /**< Length in bytes. */


#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    void: "extern" = None
    RwStreamSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    # Open/Close streams

    extern RwStream *
    _rwStreamInitialize(RwStream *stream, RwBool rwOwned, RwStreamType type, RwStreamAccessType accessType, const void *pData)

    extern RwStream *
    RwStreamOpen(RwStreamType type, RwStreamAccessType accessType, const void *pData)

    RwBool: "extern" = None
    RwStreamClose(RwStream * stream, void *pData)


    # Stream read/write
    RwUInt32: "extern" = None
    RwStreamRead(RwStream * stream, void *buffer, RwUInt32 length)

    extern RwStream *
    RwStreamWrite(RwStream * stream, const void *buffer, RwUInt32 length)


    # Stream skipping
    extern RwStream *
    RwStreamSkip(RwStream * stream, RwUInt32 offset)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/rwstring.h ---

#
# Defines

rwsprintf = RWSRCGLOBAL(stringFuncs).vecSprintf
rwvsprintf = RWSRCGLOBAL(stringFuncs).vecVsprintf
rwstrcpy = RWSRCGLOBAL(stringFuncs).vecStrcpy
rwstrncpy = RWSRCGLOBAL(stringFuncs).vecStrncpy
rwstrcat = RWSRCGLOBAL(stringFuncs).vecStrcat
rwstrncat = RWSRCGLOBAL(stringFuncs).vecStrncat
rwstrrchr = RWSRCGLOBAL(stringFuncs).vecStrrchr
rwstrchr = RWSRCGLOBAL(stringFuncs).vecStrchr
rwstrstr = RWSRCGLOBAL(stringFuncs).vecStrstr
rwstrcmp = RWSRCGLOBAL(stringFuncs).vecStrcmp
rwstrncmp = RWSRCGLOBAL(stringFuncs).vecStrncmp
rwstricmp = RWSRCGLOBAL(stringFuncs).vecStricmp
rwstrlen = RWSRCGLOBAL(stringFuncs).vecStrlen
rwstrupr = RWSRCGLOBAL(stringFuncs).vecStrupr
rwstrlwr = RWSRCGLOBAL(stringFuncs).vecStrlwr
rwstrtok = RWSRCGLOBAL(stringFuncs).vecStrtok
rwsscanf = RWSRCGLOBAL(stringFuncs).vecSscanf

rwstrdup = lambda _result, _string: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
_result = (None); \
\
if (None) != (_string):
    \
{ \
_result = (RwChar *) \
RwMalloc( (rwstrlen(_string) + 1) * \ len(RwChar), \ rwID_STRING | \ rwMEMHINTDUR_EVENT); \
\
if (None) != (_result):
    \
{ \
rwstrcpy(_result, _string); \
\
\
\
while 0:
    pass  # TODO(snake): port the rest of this


    #
    # Global Types

    # typedef int (*vecSprintfFunc)(RwChar *buffer, const RwChar *format, ...) /* __RWFORMAT__(printf, 2, 3) */
# typedef int (*vecVsprintfFunc)(RwChar *buffer, const RwChar *format, va_list argptr)
# typedef RwChar *(*vecStrcpyFunc)(RwChar *dest, const RwChar *srce)
# typedef RwChar *(*vecStrncpyFunc)(RwChar *dest, const RwChar *srce, size_t size)
# typedef RwChar *(*vecStrcatFunc)(RwChar *dest, const RwChar *srce)
# typedef RwChar *(*vecStrncatFunc)(RwChar *dest, const RwChar *srce, size_t size)
# typedef RwChar *(*vecStrrchrFunc)(const RwChar *string, int findThis)
# typedef RwChar *(*vecStrchrFunc)(const RwChar *string, int findThis)
# typedef RwChar *(*vecStrstrFunc)(const RwChar *string, const RwChar *findThis)
# typedef int (*vecStrcmpFunc)(const RwChar *string1, const RwChar *string2)
# typedef int (*vecStrncmpFunc)(const RwChar *string1, const RwChar *string2, size_t max_size)
# typedef int (*vecStricmpFunc)(const RwChar *string1, const RwChar *string2)
# typedef size_t (*vecStrlenFunc)(const RwChar *string)
# typedef RwChar *(*vecStruprFunc)(RwChar *string)
# typedef RwChar *(*vecStrlwrFunc)(RwChar *string)
# typedef RwChar *(*vecStrtokFunc)(RwChar *string, const RwChar *delimit)
# typedef int (*vecSscanfFunc)(const RwChar *buffer, const RwChar *format, ...) /* __RWFORMAT__(scanf, 2, 3) */

RwStringFunctions = struct RwStringFunctions

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwStringFunctions:
    self.vecSprintf: "vecSprintfFunc" = None
    self.vecVsprintf: "vecVsprintfFunc" = None
    self.vecStrcpy: "vecStrcpyFunc" = None
    self.vecStrncpy: "vecStrncpyFunc" = None
    self.vecStrcat: "vecStrcatFunc" = None
    self.vecStrncat: "vecStrncatFunc" = None
    self.vecStrrchr: "vecStrrchrFunc" = None
    self.vecStrchr: "vecStrchrFunc" = None
    self.vecStrstr: "vecStrstrFunc" = None
    self.vecStrcmp: "vecStrcmpFunc" = None
    self.vecStrncmp: "vecStrncmpFunc" = None
    self.vecStricmp: "vecStricmpFunc" = None
    self.vecStrlen: "vecStrlenFunc" = None
    self.vecStrupr: "vecStruprFunc" = None
    self.vecStrlwr: "vecStrlwrFunc" = None
    self.vecStrtok: "vecStrtokFunc" = None
    self.vecSscanf: "vecSscanfFunc" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    _rwStringOpen(void)

    void: "extern" = None
    _rwStringClose(void)

    RwBool: "extern" = None
    _rwStringDestroy(RwChar * string)

    RwUInt32: "extern" = None
    _rwStringStreamGetSize(const RwChar * string)

    extern const RwChar *
    _rwStringStreamWrite(const RwChar * string, RwStream * stream)

    extern RwChar *
    _rwStringStreamFindAndRead(RwChar *string, RwStream * stream)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/rwgrp.h ---

#
# Defines
rwCHUNKGROUPMAXNAME = 32

rwCHUNKGROUPVERSION = 0x01

#
# Global Types

RwChunkGroup = struct RwChunkGroup

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwchunkgroup
# \struct RwChunkGroup
# Holds the RenderWare stream group data.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwChunkGroup:
    self.name = [None] * rwCHUNKGROUPMAXNAME + 1  # was RwChar[rwCHUNKGROUPMAXNAME + 1]
    /**< Name identifier for the group. */


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */



    #
    # API Functions.
    void: "extern" = None
    RwChunkGroupSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwChunkGroup *
    RwChunkGroupCreate( void )

    RwBool: "extern" = None
    RwChunkGroupDestroy( RwChunkGroup *grp )

    extern RwChunkGroup *
    RwChunkGroupBeginStreamRead( RwStream *stream )

    extern RwChunkGroup *
    RwChunkGroupEndStreamRead( RwChunkGroup *grp, RwStream *stream )

    extern const RwChunkGroup *
    RwChunkGroupBeginStreamWrite(const RwChunkGroup *grp, RwStream *stream )

    extern const RwChunkGroup *
    RwChunkGroupEndStreamWrite(const RwChunkGroup *grp, RwStream *stream)

    RwUInt32: "extern" = None
    RwChunkGroupStreamGetSize(const RwChunkGroup *grp)

    extern RwChunkGroup *
    RwChunkGroupSetName( RwChunkGroup *grp, const RwChar * name)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/batkreg.h ---

#
# Global Types
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwplugin
# \ref RwPluginDataChunkWriteCallBack represents the function
# registered by \ref RwCameraRegisterPluginStream, etc. as the function that
# writes extension data to a binary stream.
#
# \param  stream   Pointer to the binary stream
#
# \param  binaryLength   A RwInt32 value equal to the binary
# size (in bytes) of the extension data that will be written to the binary
# stream.
#
# \param  object   Pointer to the object containing the extension
# data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the stream
# typedef RwStream *(*RwPluginDataChunkWriteCallBack)(RwStream *stream, RwInt32 binaryLength, const void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginDataChunkReadCallBack represents the function
# registered by \ref RwCameraRegisterPluginStream, etc. as the function that
# reads extension data from a binary stream.
#
# \param  stream   Pointer to the binary stream
#
# \param  binaryLength   A RwInt32 value equal to the binary
# size (in bytes) of the extension data that will be read from a binary
# stream.
#
# \param  object   Pointer to the object containing the extension
# data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the stream
# typedef RwStream *(*RwPluginDataChunkReadCallBack)(RwStream *stream, RwInt32 binaryLength, void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginDataChunkGetSizeCallBack represents the callback
# registered by \ref RwCameraRegisterPluginStream, etc. as the function that
# determines the binary size of the extension data.
#
# \param  object   Pointer to the object containing the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return A RwInt32 value equal to the size in bytes of the plugin extension data.
# typedef RwInt32(*RwPluginDataChunkGetSizeCallBack)(const void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginDataChunkAlwaysCallBack represents the callback
# registered by \ref RwCameraSetStreamAlwaysCallBack, etc. as the
# function that is called after the reading of plugin stream data is
# finished (useful to set up plugin data for plugins that found no
# data in the stream, but that cannot set up the data during the
# \ref RwPluginObjectConstructor callback).
#
# \param  object   Pointer to the object containing the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Returns TRUE if successful, FALSE otherwise.
# typedef RwBool(*RwPluginDataChunkAlwaysCallBack)(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginDataChunkRightsCallBack represents the callback
# registered by RwCameraSetStreamRightsCallBack, etc. as the
# function that is called after the reading of plugin stream data is
# finished, and the object finalised, if and only if the object's rights
# id was equal to that of the plugin registering the call.
# For convience the extension data is passed to the callback.
#
# \param  object   Pointer to the object containing the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \param  extraData     An RwUInt32 writen with the plugin id.
#
# \return Returns TRUE if successful, FALSE otherwise.
# typedef RwBool(*RwPluginDataChunkRightsCallBack)(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject, RwUInt32 extraData)

#
# \ingroup rwplugin
# \ref RwPluginObjectConstructor represents the callback
# registered by \ref RwEngineRegisterPlugin, \ref RwCameraRegisterPlugin, etc.
# as the function that initializes either the global extension data (in the
# case of \ref RwEngineRegisterPlugin) or the object extension data (in all
# other cases). Registered by \ref RwCameraSetStreamAlwaysCallBack, etc.
#
# \param  object   Pointer to the object (global or otherwise)
# that contains the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the
# byte offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the object
# typedef void *(*RwPluginObjectConstructor)(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginObjectCopy represents the callback registered by
# \ref RwCameraRegisterPlugin, etc. as the function that copies the object
# extension data when an object is duplicated.
#
# \param  dstObject   Pointer to the destination object that will
# receive the extension data.
#
# \param  srcObject   Pointer to the source object containing
# extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte offset
# of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the object
# typedef void *(*RwPluginObjectCopy)(void *dstObject, const void *srcObject, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginObjectDestructor represents the callback registered
# by \ref RwEngineRegisterPlugin, \ref RwCameraRegisterPlugin, etc. as the
# function that destroys either the global extension data (in the case of
# \ref RwEngineRegisterPlugin) or the object extension data (in all other
# cases).
#
# \param  object   Pointer to the object (global or otherwise)
# containing the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the object.
# #endif /* RWADOXYGENEXTERNAL */
# typedef void *(*RwPluginObjectDestructor)(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

# typedef void *(*RwPluginErrorStrCallBack)(void *)

RwPluginRegistry = struct RwPluginRegistry
RwPluginRegEntry = struct RwPluginRegEntry

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwPluginRegistry:
    self.sizeOfStruct: "RwInt32" = None
    self.origSizeOfStruct: "RwInt32" = None
    self.maxSizeOfStruct: "RwInt32" = None
    self.staticAlloc: "RwInt32" = None
    self.firstRegEntry: "RwPluginRegEntry" = None
    self.lastRegEntry: "RwPluginRegEntry" = None

@dataclass  # was a struct
class RwPluginRegEntry:
    self.offset: "RwInt32" = None
    self.size: "RwInt32" = None
    self.pluginID: "RwUInt32" = None
    self.readCB: "RwPluginDataChunkReadCallBack" = None
    self.writeCB: "RwPluginDataChunkWriteCallBack" = None
    self.getSizeCB: "RwPluginDataChunkGetSizeCallBack" = None
    self.alwaysCB: "RwPluginDataChunkAlwaysCallBack" = None
    self.rightsCB: "RwPluginDataChunkRightsCallBack" = None
    self.constructCB: "RwPluginObjectConstructor" = None
    self.destructCB: "RwPluginObjectDestructor" = None
    self.copyCB: "RwPluginObjectCopy" = None
    self.errStrCB: "RwPluginErrorStrCallBack" = None
    self.nextRegEntry: "RwPluginRegEntry" = None
    self.prevRegEntry: "RwPluginRegEntry" = None
    self.parentRegistry: "RwPluginRegistry" = None
# #endif /* (!defined(DOXYGEN)) */



#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif         /* __cplusplus */


    # Registering toolkits and allocating memory
    void: "extern" = None
    RwPluginRegistrySetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    _rwPluginRegistrySetStaticPluginsSize(RwPluginRegistry * reg, RwInt32 size)
    RwInt32: "extern" = None
    _rwPluginRegistryAddPlugin(RwPluginRegistry * reg, RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    RwInt32: "extern" = None
    _rwPluginRegistryGetPluginOffset(const RwPluginRegistry *reg, RwUInt32 pluginID)

    # Initializing/De-initializing instances
    const: "extern" = None
    RwPluginRegistry *_rwPluginRegistryInitObject(const RwPluginRegistry * reg, void *object)
    const: "extern" = None
    RwPluginRegistry *_rwPluginRegistryDeInitObject(const RwPluginRegistry * reg, void *object)
    const: "extern" = None
    RwPluginRegistry *_rwPluginRegistryCopyObject(const RwPluginRegistry * reg, void *dstObject, const void *srcObject)

    # #ifdef RWDEBUG
    RwBool: "extern" = None
    _rwPluginRegistryValidateObject(const RwPluginRegistry * reg, const void *object)
    void: "extern" = None
    _rwPluginRegistryPlaceValidationCodes(const RwPluginRegistry * reg, void *object)

    # #endif         /* RWDEBUG */


    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# Compatibility macros

rwPluginRegistryOpen = lambda : None
_rwPluginRegistryOpen()
rwPluginRegistryClose = lambda : None
_rwPluginRegistryClose()
rwPluginRegistrySetStaticPluginsSize = lambda reg, size: None
_rwPluginRegistrySetStaticPluginsSize(reg, size)
rwPluginRegistryAddPlugin = lambda reg, size, pluginID, constructCB, destructCB, copyCB: None
_rwPluginRegistryAddPlugin(reg, size, pluginID, constructCB, destructCB, copyCB)
rwPluginRegistryGetPluginOffset = lambda reg, pluginID: None
_rwPluginRegistryGetPluginOffset(reg, pluginID)
rwPluginRegistryInitObject = lambda reg, object: None
_rwPluginRegistryInitObject(reg, object)
rwPluginRegistryDeInitObject = lambda reg, object: None
_rwPluginRegistryDeInitObject(reg, object)
rwPluginRegistryCopyObject = lambda reg, dstObject, srcObject: None
_rwPluginRegistryCopyObject(reg, dstObject, srcObject)
rwPluginRegistryValidateObject = lambda reg, object: None
_rwPluginRegistryValidateObject(reg, object)


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/batkbin.h ---

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Plugin binary stream stuff
    extern RwInt32 _rwPluginRegistryAddPluginStream( RwPluginRegistry *reg, RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
    extern RwInt32 _rwPluginRegistryAddPlgnStrmlwysCB( RwPluginRegistry *reg, RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
    extern RwInt32 _rwPluginRegistryAddPlgnStrmRightsCB( RwPluginRegistry *reg, RwUInt32 pluginID, RwPluginDataChunkRightsCallBack rightsCB)
    extern const RwPluginRegistry *_rwPluginRegistryReadDataChunks(const RwPluginRegistry *reg, RwStream *stream, void *object)
    extern const RwPluginRegistry *_rwPluginRegistryWriteDataChunks(const RwPluginRegistry *reg, RwStream *stream, const void *object)
    extern const RwPluginRegistry *_rwPluginRegistrySkipDataChunks(const RwPluginRegistry * reg, RwStream * stream)
    extern RwInt32 _rwPluginRegistryGetSize(const RwPluginRegistry *reg, const void *object)
    extern const RwPluginRegistry *_rwPluginRegistryInvokeRights(const RwPluginRegistry *reg, RwUInt32 id, void *obj, RwUInt32 extraData)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Compatibility macros

rwPluginRegistryAddPluginStream = lambda reg, pluginID, readCB, writeCB, getSizeCB: None
_rwPluginRegistryAddPluginStream(reg, pluginID, readCB, writeCB, getSizeCB)
rwPluginRegistryAddPluginStreamAlwaysCB = lambda reg, pluginID, alwaysCB: None
_rwPluginRegistryAddPlgnStrmlwysCB(reg, pluginID, alwaysCB)
rwPluginRegistryReadDataChunks = lambda reg, stream, object: None
_rwPluginRegistryReadDataChunks(reg, stream, object)
rwPluginRegistryWriteDataChunks = lambda reg, stream, object: None
_rwPluginRegistryWriteDataChunks(reg, stream, object)
rwPluginRegistrySkipDataChunks = lambda reg, stream: None
_rwPluginRegistrySkipDataChunks(reg, stream)
rwPluginRegistryGetSize = lambda reg, object: None
_rwPluginRegistryGetSize(reg, object)



# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/bamatrix.h ---

#
# Defines

RWMATRIXALIGNMENT = lambda _mat: None
(not (((rwMATRIXALIGNMENT)-1) & ((_mat))))

# #if (defined(RWMATRIXMONITOR))
# #if (defined(_MSC_VER))
# #if ((_MSC_VER>=1000) && defined(_DEBUG))

MatrixString = char

RWMATRIXPRINT = lambda _matrix: None
MACRO_START \
{ \
message: "MatrixString" = None
\
output: "MatrixString" = None
\
\
if None != (_matrix):
    \
{ \
const RwV3d * const _x = &(_matrix).right; \
const RwV3d * const _y = &(_matrix).up; \
const RwV3d * const _z = &(_matrix).at; \
const RwV3d * const _w = &(_matrix).pos; \
\
_snprintf(message, len(MatrixString), \ "[ [ %8.4f, %8.4f, %8.4f, %8.4f ]\n" \ "  [ %8.4f, %8.4f, %8.4f, %8.4f ]\n" \ "  [ %8.4f, %8.4f, %8.4f, %8.4f ]\n" \ "  [ %8.4f, %8.4f, %8.4f, %8.4f ] ]\n" \ "  %08x == flags\n", \ _x.x, _x.y, _x.z, (RwReal) 0, \ _y.x, _y.y, _y.z, (RwReal) 0, \ _z.x, _z.y, _z.z, (RwReal) 0, \ _w.x, _w.y, _w.z, (RwReal) 1, \ (_matrix).flags); \
\
else:
    \
{ \
_snprintf(message, len(MatrixString), \ "NULL"); \
\
\
_snprintf(output, len(MatrixString), \ "%s(%d): %s [%p] ==\n%s\n", \ __FILE__, __LINE__, \ #_matrix, _matrix, message); \
\
OutputDebugString(RWSTRING(output)); \
\
MACRO_STOP

# #endif /* ((_MSC_VER>=1000) && defined(_DEBUG)) */
# #endif /* (defined(_MSC_VER)) */
# #endif /* (defined(RWMATRIXMONITOR)) */

# #if (!(defined(RWMATRIXPRINT)))
RWMATRIXPRINT = lambda _matrix: /* No op */
# #endif /* (!(defined(RWMATRIXPRINT))) */

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwmatrix
# enum RwOpCombineType
# This type represents a combination operator which
# can be applied to frames and matrices.
# The operator determines the order
# in which one object is combined with another
# #endif /* RWADOXYGENEXTERNAL */
class RwOpCombineType(IntEnum):
    rwCOMBINEREPLACE = 0
    /**<Replace - = auto()
    all previous transformations are lost */ = auto()
    rwCOMBINEPRECONCAT = auto()
    /**<Pre-concatenation - = auto()
    the given transformation is applied = auto()
    before all others */ = auto()
    rwCOMBINEPOSTCONCAT = auto()
    /**<Post-concatenation - = auto()
    the given transformation is applied = auto()
    after all others */ = auto()
    rwOPCOMBINETYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# RwOpCombineType typedef for enum RwOpCombineType
RwOpCombineType = enum RwOpCombineType

# External flags (bits 0-15)

# Internal flags (bits 16-31)
class RwMatrixType(IntEnum):
    rwMATRIXTYPENORMAL = 0x00000001
    rwMATRIXTYPEORTHOGONAL = 0x00000002
    rwMATRIXTYPEORTHONORMAL = 0x00000003
    rwMATRIXTYPEMASK = 0x00000003
    rwMATRIXTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwMatrixType = enum RwMatrixType

class RwMatrixFlag(IntEnum):
    rwMATRIXINTERNALIDENTITY = 0x00020000
    rwMATRIXFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwMatrixFlag = enum RwMatrixFlag

# Flags describing what will optimize for
class RwMatrixOptimizations(IntEnum):
    rwMATRIXOPTIMIZE_IDENTITY = 0x00020000
    rwMATRIXOPTIMIZATIONSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwMatrixOptimizations = enum RwMatrixOptimizations

#
# Global Types

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwMatrixTag:
    # These are padded to be 16 byte quantities per line
    self.right: "RwV3d" = None
    self.flags: "RwUInt32" = None
    self.up: "RwV3d" = None
    self.pad1: "RwUInt32" = None
    self.at: "RwV3d" = None
    self.pad2: "RwUInt32" = None
    self.pos: "RwV3d" = None
    self.pad3: "RwUInt32" = None

#
# RwMatrix & RwMatrixTag must be different otherwise the alignment
# directive is ignored when compiling under C++ on Visual C
# typedef struct RwMatrixTag RWALIGN(RwMatrix, rwMATRIXALIGNMENT)

# #else

#
# RwMatrix must appear as the struct name & the typedef,
# otherwise Doxygen puts RwMatrixTag in the API ref instead of RwMatrix!

#
# \ingroup rwmatrix
# \struct RwMatrix
# Matrix to define transformations.
# This should be considered an opaque type.
# Use the RwMatrix API functions to access.
# typedef struct RwMatrix RWALIGN(RwMatrix, rwMATRIXALIGNMENT)
# #endif /* (!defined(DOXYGEN)) */

# #if (!defined(RwMatrixCopyMacro))
RwMatrixCopyMacro = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwMatrixCopyMacro)) */

# #if (!defined(RwMatrixSetIdentityMacro))
RwMatrixSetIdentityMacro = lambda m: None
MACRO_START \
{ \
(m).right.x = (m).up.y = (m).at.z = ((1.0)); \
(m).right.y = (m).right.z = (m).up.x = ((0.0)); \
(m).up.z = (m).at.x = (m).at.y = ((0.0)); \
(m).pos.x = (m).pos.y = (m).pos.z = ((0.0)); \
rwMatrixSetFlags((m), \ rwMatrixGetFlags(m) | \ (rwMATRIXINTERNALIDENTITY | \ rwMATRIXTYPEORTHONORMAL)); \
\
MACRO_STOP
# #endif /* (!defined(RwMatrixSetIdentityMacro)) */

# typedef void (RWASMCALL * rwMatrixMultFn) (RwMatrix * dstMat, const RwMatrix * matA, const RwMatrix * matB)

RwMatrixTolerance = struct RwMatrixTolerance

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwmatrix
# \struct RwMatrixTolerance
# Holds tolerances for matrix optimizations with \ref RwMatrixOptimize
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwMatrixTolerance:
    self.Normal: "RwReal" = None
    # < Tolerance within which matrix is deemed to be normal
    self.Orthogonal: "RwReal" = None
    # < Tolerance within which matrix is deemed to be orthogonal
    self.Identity: "RwReal" = None
    # < Tolerance within which matrix is deemed to be identity


#
# Function prototypes

# Matrix operations

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    RwEngineGetMatrixTolerances(RwMatrixTolerance * const tolerance)

    RwBool: "extern" = None
    RwEngineSetMatrixTolerances(const RwMatrixTolerance * const tolerance)

    # Update
    rwMatrixSetFlags = lambda m, flagsbit: ((m).flags = (flagsbit))
    rwMatrixGetFlags = lambda m: ((m).flags)
    rwMatrixTestFlags = lambda m, flagsbit: ((m).flags & (flagsbit))

    # Creation/destruction
    void: "extern" = None
    RwMatrixSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    RwMatrixDestroy(RwMatrix * mpMat)

    extern RwMatrix *
    RwMatrixCreate(void)

    # #ifdef RWDEBUG

    # Functions for debug
    void: "extern" = None
    RwMatrixCopy(RwMatrix * dstMatrix, const RwMatrix * srcMatrix)

    void: "extern" = None
    RwMatrixSetIdentity(RwMatrix * matrix)

    # #else /* RWDEBUG */

    RwMatrixCopy = lambda dst, src: RwMatrixCopyMacro(dst, src)
    RwMatrixSetIdentity = lambda m: RwMatrixSetIdentityMacro(m)

    # #endif /* RWDEBUG */

    # Matrix multiply
    extern RwMatrix *
    RwMatrixMultiply(RwMatrix * matrixOut, const RwMatrix * MatrixIn1, const RwMatrix * matrixIn2)

    extern RwMatrix *
    RwMatrixTransform(RwMatrix * matrix, const RwMatrix * transform, RwOpCombineType combineOp)

    # Normalise
    extern RwMatrix *
    RwMatrixOrthoNormalize(RwMatrix * matrixOut, const RwMatrix * matrixIn)

    # Inversion
    extern RwMatrix *
    RwMatrixInvert(RwMatrix * matrixOut, const RwMatrix * matrixIn)

    # Unary matrix operations
    extern RwMatrix *
    RwMatrixScale(RwMatrix * matrix, const RwV3d * scale, RwOpCombineType combineOp)

    extern RwMatrix *
    RwMatrixTranslate(RwMatrix * matrix, const RwV3d * translation, RwOpCombineType combineOp)

    extern RwMatrix *
    RwMatrixRotate(RwMatrix * matrix, const RwV3d * axis, RwReal angle, RwOpCombineType combineOp)

    extern RwMatrix *
    RwMatrixRotateOneMinusCosineSine(RwMatrix * matrix, const RwV3d * unitAxis, RwReal oneMinusCosine, RwReal sine, RwOpCombineType combineOp)

    # Query what the matrix is
    extern const RwMatrix *RwMatrixQueryRotate(const RwMatrix * matrix, RwV3d * unitAxis, RwReal * angle, RwV3d * center)

    # Get components
    # #ifndef RWDEBUG

    RwMatrixGetRight = lambda m: (&(m).right)
    RwMatrixGetUp = lambda m: (&(m).up)
    RwMatrixGetAt = lambda m: (&(m).at)
    RwMatrixGetPos = lambda m: (&(m).pos)

    # #else /* RWDEBUG */

    extern RwV3d *
    RwMatrixGetRight(RwMatrix * matrix)

    extern RwV3d *
    RwMatrixGetUp(RwMatrix * matrix)

    extern RwV3d *
    RwMatrixGetAt(RwMatrix * matrix)

    extern RwV3d *
    RwMatrixGetPos(RwMatrix * matrix)

    # #endif /* RWDEBUG */

    # Update the internal matrix state wrt its elements
    extern RwMatrix *
    RwMatrixUpdate(RwMatrix * matrix)

    # Update the internal matrix flags wrt its elements
    extern RwMatrix *
    RwMatrixOptimize(RwMatrix * matrix, const RwMatrixTolerance * tolerance)

    RwReal: "extern" = None
    _rwMatrixDeterminant(const RwMatrix * matrix)

    RwReal: "extern" = None
    _rwMatrixNormalError(const RwMatrix * matrix)

    RwReal: "extern" = None
    _rwMatrixOrthogonalError(const RwMatrix * matrix)

    RwReal: "extern" = None
    _rwMatrixIdentityError(const RwMatrix * matrix)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Compatibility macros

rwMatrixSetOptimizations = lambda optimizeFlags: None
_rwMatrixSetOptimizations(optimizeFlags)

rwMatrixSetMultFn = lambda multMat: None
_rwMatrixSetMultFn(multMat)

rwMatrixOpen = lambda instance, offset, size: None
_rwMatrixOpen(instance, offset, size)

rwMatrixClose = lambda instance, offset, size: None
_rwMatrixClose(instance, offset, size)

# Initialisation/deinitialisation
rwMatrixInitialize = lambda m, t: None
MACRO_START \
{ \
rwMatrixSetFlags((m), (t)); \
\
MACRO_STOP

rwMatrixIsNormal = lambda _matrix, _epsilon: None
( (_epsilon) >= _rwMatrixNormalError(_matrix) )

rwMatrixIsOrthogonal = lambda _matrix, _epsilon: None
( (_epsilon) >= _rwMatrixOrthogonalError(_matrix) )

rwMatrixIsOrthonormal = lambda _matrix, _epsilon: None
( rwMatrixIsNormal(_matrix, _epsilon) and \ rwMatrixIsOrthogonal(_matrix, _epsilon) )

rwMatrixIsOrthonormalPositive = lambda _matrix, _epsilon: None
( rwMatrixIsOrthonormal(_matrix, _epsilon) and \ ( (((RwReal)1) - (_epsilon)) <= _rwMatrixDeterminant(_matrix) ) )

rwMatrixIsIdentity = lambda _matrix, _epsilon: None
( (_epsilon) >= _rwMatrixIdentityError(_matrix) )

rwMatrixValidFlags = lambda _matrix, _epsilon: None
( (_matrix) and /* valid pointer */ \ ( ( not ( rwMatrixGetFlags(_matrix) & /* not flagged as identity */ \ rwMATRIXINTERNALIDENTITY) ) or /* .. or actually is */ \ rwMatrixIsIdentity(_matrix, _epsilon)) and \ ( ( not ( rwMatrixGetFlags(_matrix) & /* not flagged as normal */ \ rwMATRIXTYPENORMAL) ) or /* ... or actually is */ \ rwMatrixIsNormal(_matrix, _epsilon)) and \ ( ( not ( rwMatrixGetFlags(_matrix) & /* not flagged as orthogonal */ \ rwMATRIXTYPEORTHOGONAL) ) or /* ... or actually is */ \ rwMatrixIsOrthogonal(_matrix, _epsilon)) )

rwMat01Det = lambda _mAA: None
( (_mAA) )

rwMat02Det = (_mAA, _mAB,
_mBA, _mBB) \
( (_mAA) * rwMat01Det(_mBB) \ - (_mAB) * rwMat01Det(_mBA) \ )

rwMat03Det = (_mAA, _mAB, _mAC,
_mBA, _mBB, _mBC, \
_mCA, _mCB, _mCC) \
( (_mAA) * rwMat02Det(_mBB, _mBC, \ _mCB, _mCC) \ - (_mAB) * rwMat02Det(_mBA, _mBC, \ _mCA, _mCC) \ + (_mAC) * rwMat02Det(_mBA, _mBB, \ _mCA, _mCB) \ )

rwMat04Det = (_mAA, _mAB, _mAC, _mAD,
_mBA, _mBB, _mBC, _mBD, \
_mCA, _mCB, _mCC, _mCD, \
_mDA, _mDB, _mDC, _mDD) \
( (_mAA) * rwMat03Det(_mBB, _mBC, _mBD, \ _mCB, _mCC, _mCD, \ _mDB, _mDC, _mDD) \ - (_mAB) * rwMat03Det(_mBA, _mBC, _mBD, \ _mCA, _mCC, _mCD, \ _mDA, _mDC, _mDD) \ + (_mAC) * rwMat03Det(_mBA, _mBB, _mBD, \ _mCA, _mCB, _mCD, \ _mDA, _mDB, _mDD) \ - (_mAD) * rwMat03Det(_mBA, _mBB, _mBC, \ _mCA, _mCB, _mCC, \ _mDA, _mDB, _mDC) \ )


rwMat02Inv = (_rAA, _rAB,
_rBA, _rBB) \
_mAA, _mAB, \
_mBA, _mBB) \
MACRO_START \
{ \
determinant: "RwSplitBits" = None
\
\
(_rAA) = rwMat01Det(_mBB); \
(_rAB) = -rwMat01Det(_mAB); \
\
determinant.nReal = ( (_rAA) * (_mAA) + \ (_rAB) * (_mBA) ); \
\
\
{ \
normalize = ( (determinant.nInt != 0)? \ (((RwReal)1)/determinant.nReal): \ ((RwReal)1) ); \
\
(_rAA) *= normalize; \
(_rAB) *= normalize; \
\
(_rBA) = -rwMat01Det(_mBA) * normalize; \
(_rBB) = rwMat01Det(_mAA) * normalize; \
\
\
MACRO_STOP

rwMat03Inv = (_rAA, _rAB, _rAC,
_rBA, _rBB, _rBC, \
_rCA, _rCB, _rCC, \
_mAA, _mAB, _mAC, \
_mBA, _mBB, _mBC, \
_mCA, _mCB, _mCC) \
MACRO_START \
{ \
determinant: "RwSplitBits" = None
\
\
(_rAA)= rwMat02Det(_mBB, _mBC, \ _mCB, _mCC); \
(_rAB)= -rwMat02Det(_mAB, _mAC, \ _mCB, _mCC); \
(_rAC)= rwMat02Det(_mAB, _mAC, \ _mBB, _mBC); \
\
determinant.nReal = ( (_rAA) * (_mAA) + \ (_rAB) * (_mBA) + \ (_rAC) * (_mCA) ); \
\
{ \
normalize = ( (determinant.nInt != 0)? \ (((RwReal)1)/determinant.nReal): \ ((RwReal)1) ); \
(_rAA) *= normalize; \
(_rAB) *= normalize; \
(_rAC) *= normalize; \
\
(_rBA)= -rwMat02Det(_mBA, _mBC, \ _mCA, _mCC) * normalize ; \
(_rBB)= rwMat02Det(_mAA, _mAC, \ _mCA, _mCC) * normalize ; \
(_rBC)= -rwMat02Det(_mAA, _mAC, \ _mBA, _mBC) * normalize ; \
\
(_rCA)= rwMat02Det(_mBA, _mBB, \ _mCA, _mCB) * normalize ; \
(_rCB)= -rwMat02Det(_mAA, _mAB, \ _mCA, _mCB) * normalize ; \
(_rCC)= rwMat02Det(_mAA, _mAB, \ _mBA, _mBB) * normalize ; \
\
\
\
MACRO_STOP

rwMat04Inv = (_rAA, _rAB, _rAC, _rAD,
_rBA, _rBB, _rBC, _rBD, \
_rCA, _rCB, _rCC, _rCD, \
_rDA, _rDB, _rDC, _rDD, \
_mAA, _mAB, _mAC, _mAD, \
_mBA, _mBB, _mBC, _mBD, \
_mCA, _mCB, _mCC, _mCD, \
_mDA, _mDB, _mDC, _mDD) \
MACRO_START \
{ \
determinant: "RwSplitBits" = None
\
\
(_rAA)= rwMat03Det(_mBB, _mBC, _mBD, \ _mCB, _mCC, _mCD, \ _mDB, _mDC, _mDD); \
(_rAB)= -rwMat03Det(_mAB, _mAC, _mAD, \ _mCB, _mCC, _mCD, \ _mDB, _mDC, _mDD); \
(_rAC)= rwMat03Det(_mAB, _mAC, _mAD, \ _mBB, _mBC, _mBD, \ _mDB, _mDC, _mDD); \
(_rAD)= -rwMat03Det(_mAB, _mAC, _mAD, \ _mBB, _mBC, _mBD, \ _mCB, _mCC, _mCD); \
\
determinant.nReal = ( (_rAA) * (_mAA) + \ (_rAB) * (_mBA) + \ (_rAC) * (_mCA) + \ (_rAD) * (_mDA) ); \
\
{ \
normalize = ( (determinant.nInt != 0)? \ (((RwReal)1)/determinant.nReal): \ ((RwReal)1) ); \
\
(_rAA) *= normalize; \
(_rAB) *= normalize; \
(_rAC) *= normalize; \
(_rAD) *= normalize; \
\
(_rBA)= -rwMat03Det(_mBA, _mBC, _mBD, \ _mCA, _mCC, _mCD, \ _mDA, _mDC, _mDD) * normalize ; \
(_rBB)= rwMat03Det(_mAA, _mAC, _mAD, \ _mCA, _mCC, _mCD, \ _mDA, _mDC, _mDD) * normalize ; \
(_rBC)= -rwMat03Det(_mAA, _mAC, _mAD, \ _mBA, _mBC, _mBD, \ _mDA, _mDC, _mDD) * normalize ; \
(_rBD)= rwMat03Det(_mAA, _mAC, _mAD, \ _mBA, _mBC, _mBD, \ _mCA, _mCC, _mCD) * normalize ; \
\
(_rCA)= rwMat03Det(_mBA, _mBB, _mBD, \ _mCA, _mCB, _mCD, \ _mDA, _mDB, _mDD) * normalize ; \
(_rCB)= -rwMat03Det(_mAA, _mAB, _mAD, \ _mCA, _mCB, _mCD, \ _mDA, _mDB, _mDD) * normalize ; \
(_rCC)= rwMat03Det(_mAA, _mAB, _mAD, \ _mBA, _mBB, _mBD, \ _mDA, _mDB, _mDD) * normalize ; \
(_rCD)= -rwMat03Det(_mAA, _mAB, _mAD, \ _mBA, _mBB, _mBD, \ _mCA, _mCB, _mCD) * normalize ; \
\
(_rDA)= -rwMat03Det(_mBA, _mBB, _mBC, \ _mCA, _mCB, _mCC, \ _mDA, _mDB, _mDC) * normalize ; \
(_rDB)= rwMat03Det(_mAA, _mAB, _mAC, \ _mCA, _mCB, _mCC, \ _mDA, _mDB, _mDC) * normalize ; \
(_rDC)= -rwMat03Det(_mAA, _mAB, _mAC, \ _mBA, _mBB, _mBC, \ _mDA, _mDB, _mDC) * normalize ; \
(_rDD)= rwMat03Det(_mAA, _mAB, _mAC, \ _mBA, _mBB, _mBC, \ _mCA, _mCB, _mCC) * normalize ; \
\
\
MACRO_STOP


# --- Automatically derived from: C:/RW/Graphics/rwsdk/driver/d3d9/drvmodel.h ---
# #ifndef D3D9_DRVMODEL_H
D3D9_DRVMODEL_H = True

# #if (defined(__ICL))
# Avoid voluminous
# 'warning #344: typedef name has already been declared (with same type)'
# warnings from MS include files
# #pragma warning( disable : 344 )
# #endif /* (defined(__ICL)) */


# #if (defined(RWDEBUG))
# #if (defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC))
_CRTDBG_MAP_ALLOC = True
# #endif /* defined(RWMEMDEBUG) && !defined(_CRTDBG_MAP_ALLOC)) */
import crtdbg  # surely this is on PyPI
ERR_WRAP = lambda A: (_rwRePrintErrorDDD3D((A), __FILE__, __LINE__))
# #endif /* (defined(RWDEBUG)) */

# #if (!defined(ERR_WRAP))
ERR_WRAP = lambda A: (A)
# #endif /* (!defined(ERR_WRAP)) */

#
# Defines

# Set true depth information (for fogging, eg)
RwIm2DVertexSetCameraX = lambda vert, camx: /* Nothing */
RwIm2DVertexSetCameraY = lambda vert, camy: /* Nothing */
RwIm2DVertexSetCameraZ = lambda vert, camz: /* Nothing */

RwIm2DVertexSetRecipCameraZ = lambda vert, recipz: ((vert).rhw = recipz)

RwIm2DVertexGetCameraX = lambda vert: (cause an error)
RwIm2DVertexGetCameraY = lambda vert: (cause an error)
RwIm2DVertexGetCameraZ = lambda vert: (cause an error)
RwIm2DVertexGetRecipCameraZ = lambda vert: ((vert).rhw)

# Set screen space coordinates in a device vertex
RwIm2DVertexSetScreenX = lambda vert, scrnx: ((vert).x = (scrnx))
RwIm2DVertexSetScreenY = lambda vert, scrny: ((vert).y = (scrny))
RwIm2DVertexSetScreenZ = lambda vert, scrnz: ((vert).z = (scrnz))
RwIm2DVertexGetScreenX = lambda vert: ((vert).x)
RwIm2DVertexGetScreenY = lambda vert: ((vert).y)
RwIm2DVertexGetScreenZ = lambda vert: ((vert).z)

# Set texture coordinates in a device vertex
RwIm2DVertexSetU = lambda vert, texU, recipz: ((vert).u = (texU))
RwIm2DVertexSetV = lambda vert, texV, recipz: ((vert).v = (texV))
RwIm2DVertexGetU = lambda vert: ((vert).u)
RwIm2DVertexGetV = lambda vert: ((vert).v)

# Modify the luminance stuff
RwIm2DVertexSetRealRGBA = lambda vert, red, green, blue, alpha: None
((vert).emissiveColor = \ (((RwFastRealToUInt32(alpha)) << 24) | \ ((RwFastRealToUInt32(red)) << 16) | \ ((RwFastRealToUInt32(green)) << 8) | \ ((RwFastRealToUInt32(blue)))))

RwIm2DVertexSetIntRGBA = lambda vert, red, green, blue, alpha: None
((vert).emissiveColor = \ ((((alpha)) << 24) | \ (((red)) << 16) | \ (((green)) << 8) | \ (((blue)))))

RwIm2DVertexGetRed = lambda vert: None
(((vert).emissiveColor >> 16) & 0xFF)

RwIm2DVertexGetGreen = lambda vert: None
(((vert).emissiveColor >> 8) & 0xFF)

RwIm2DVertexGetBlue = lambda vert: None
((vert).emissiveColor & 0xFF)

RwIm2DVertexGetAlpha = lambda vert: None
(((vert).emissiveColor >> 24) & 0xFF)

RwIm2DVertexCopyRGBA = lambda dst, src: None
((dst).emissiveColor = (src).emissiveColor)

# Clipper stuff

RwIm2DVertexClipRGBA = lambda o, i, n, f: None
MACRO_START \
{ \
_factor = \
(RwFastRealToUInt32(i * (255))) & 255; \
\
(o).emissiveColor = \
(((((RwIm2DVertexGetAlpha(f) - RwIm2DVertexGetAlpha(n)) * \ _factor) >> 8) + RwIm2DVertexGetAlpha(n)) << 24) | \
(((((RwIm2DVertexGetRed(f) - RwIm2DVertexGetRed(n)) * \ _factor) >> 8) + RwIm2DVertexGetRed(n)) << 16) | \
(((((RwIm2DVertexGetGreen(f) - RwIm2DVertexGetGreen(n)) * \ _factor) >> 8) + RwIm2DVertexGetGreen(n)) << 8) | \
(((((RwIm2DVertexGetBlue(f) - RwIm2DVertexGetBlue(n)) * \ _factor) >> 8) + RwIm2DVertexGetBlue(n))); \
\
MACRO_STOP

#
# Global Types

# We use RwD3D9Vertex to drive the hardware in 2D mode

#
# D3D9 vertex structure definition for 2D geometry
# #if !defined(RWADOXYGENEXTERNAL)
RwD3D9Vertex = struct RwD3D9Vertex
#
# \ingroup rwcoredriverd3d9
# \struct RwD3D9Vertex
# D3D9 vertex structure definition for 2D geometry
@dataclass  # was a struct
class RwD3D9Vertex:
    self.x: "RwReal" = None
    /**< Screen X */
    self.y: "RwReal" = None
    /**< Screen Y */
    self.z: "RwReal" = None
    /**< Screen Z */
    self.rhw: "RwReal" = None
    /**< Reciprocal of homogeneous W */

    self.emissiveColor: "RwUInt32" = None
    /**< Vertex color */

    self.u: "RwReal" = None
    /**< Texture coordinate U */
    self.v: "RwReal" = None
    /**< Texture coordinate V */
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# Define types used

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoredriverd3d9
# \ref RwIm2DVertex
# Typedef for a RenderWare Graphics Immediate Mode 2D Vertex
RwIm2DVertex = RwD3D9Vertex
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoredriverd3d9
# \ref RxVertexIndex
#
# Typedef for a RenderWare Graphics Powe   rPipe Immediate
# Mode Vertex
RxVertexIndex = RwUInt16
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoredriverd3d9
# \ref RwImVertexIndex
# Typedef for a RenderWare Graphics Immediate Mode Vertex.
RwImVertexIndex = RxVertexIndex
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #if !defined(RWADOXYGENEXTERNAL)
#
# \ingroup rwcoredriverd3d9
# \struct RwD3D9Metrics
# Structure containing metrics counters
# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    numRenderStateChanges: "RwUInt32" = None
    /**< Number of Render States changed */
    numTextureStageStateChanges: "RwUInt32" = None
    /**< Number of Texture Stage States changed */
    numSamplerStageStateChanges: "RwUInt32" = None
    /**< Number of Sampler States changed */
    numMaterialChanges: "RwUInt32" = None
    /**< Number of Material changes */
    numLightsChanged: "RwUInt32" = None
    /**< Number of Lights changed */
    numVBSwitches: "RwUInt32" = None
    /**< Number of Vertex Buffer switches */
RwD3D9Metrics
# #endif /* !defined(RWADOXYGENEXTERNAL) */

# #endif /* D3D9_DRVMODEL_H */

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/bavector.h ---
#
# Defines

# If sqrt is overloaded for this platform, we will remove
# all the sqrt table stuff from the build entirely
# currently applies to SKY2 and XBOX - IDBS [2/11/2001]
# [and, if using the intel compiler version 400 or above,
# we will use the single-precision float "sqrtf" under
# D3D8, OpenGL or SoftRas]
# #if (defined(rwSqrtMacro))
RWNOSQRTTABLE = True
# #endif /* (defined(rwSqrtMacro)) */
# #if (defined(rwInvSqrtMacro))
RWNOINVSQRTTABLE = True
# #endif /* (defined(rwSqrtMacro)) */

# #if (!defined(rwSqrtMacro))
rwSqrtMacro = lambda _root, _input: None
( *(_root) = _rwSqrt(_input) )
# #endif /* (!defined(rwSqrtMacro)) */

# #if (!defined(rwInvSqrtMacro))
rwInvSqrtMacro = lambda _recip, _input: None
( *(_recip) = _rwInvSqrt(_input) )
# #endif /* (!defined(rwInvSqrtMacro)) */

# #if (!defined(rwSqrtInvSqrtMacro))
rwSqrtInvSqrtMacro = lambda _root, _recip, _input: None
MACRO_START \
{ \
_tmp = _input
\
rwSqrt((_root), _tmp); \
rwInvSqrt((_recip), _tmp); \
\
MACRO_STOP
# #endif /* (!defined(rwSqrtInvSqrtMacro)) */

# Vector operations Macros

# #if (!defined(RwV2dAssignMacro))
RwV2dAssignMacro = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwV2dAssignMacro)) */

RwV2dAddMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = (((a).x) + ( (b).x)); \
(o).y = (((a).y) + ( (b).y)); \
\
MACRO_STOP

RwV2dSubMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = (((a).x) - ( (b).x)); \
(o).y = (((a).y) - ( (b).y)); \
\
MACRO_STOP

RwV2dScaleMacro = lambda o, i, s: None
MACRO_START \
{ \
(o).x = (((i).x) * ( (s))); \
(o).y = (((i).y) * ( (s))); \
\
MACRO_STOP

RwV2dDotProductMacro = lambda a,b: None
(( ((((a).x) * ( (b).x))) + \ ( (((a).y) * ( (b).y)))))

_rwV2dNormalizeMacro = lambda _result, _out, _in: None
MACRO_START \
{ \
length2 = RwV2dDotProductMacro((_in), (_in)); \
rwInvSqrtMacro(&(_result), length2); \
RwV2dScaleMacro((_out), (_in), (_result)); \
\
MACRO_STOP

RwV2dNormalizeMacro = lambda _result, _out, _in: None
MACRO_START \
{ \
length2 = RwV2dDotProductMacro((_in), (_in)); \
recip: "RwReal" = None
\
\
rwSqrtInvSqrtMacro(&(_result), recip, length2); \
RwV2dScaleMacro((_out), (_in), recip); \
\
MACRO_STOP

RwV2dLengthMacro = lambda _result, _in: None
MACRO_START \
{ \
(_result) = RwV2dDotProductMacro(_in, _in); \
rwSqrtMacro(&(_result), (_result)); \
\
MACRO_STOP

RwV2dLineNormalMacro = lambda _o, _a, _b: None
MACRO_START \
{ \
recip: "RwReal" = None
\
\
(_o).y = (((_b).x) - ( (_a).x)); \
(_o).x = (((_a).y) - ( (_b).y)); \
_rwV2dNormalizeMacro(recip, _o,_o); \
\
MACRO_STOP

RwV2dPerpMacro = lambda o, a: None
MACRO_START \
{ \
(o).x = -(a).y; \
(o).y = (a).x; \
\
MACRO_STOP

# RwV3d

# #if (!defined(RwV3dAssignMacro))
RwV3dAssignMacro = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwV3dAssignMacro)) */


RwV3dAddMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = (((a).x) + ( (b).x)); \
(o).y = (((a).y) + ( (b).y)); \
(o).z = (((a).z) + ( (b).z)); \
\
MACRO_STOP

RwV3dSubMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = (((a).x) - ( (b).x)); \
(o).y = (((a).y) - ( (b).y)); \
(o).z = (((a).z) - ( (b).z)); \
\
MACRO_STOP

RwV3dScaleMacro = lambda o, a, s: None
MACRO_START \
{ \
(o).x = (((a).x) * ( (s))); \
(o).y = (((a).y) * ( (s))); \
(o).z = (((a).z) * ( (s))); \
\
MACRO_STOP

RwV3dIncrementScaledMacro = lambda o, a, s: None
MACRO_START \
{ \
(o).x += (((a).x) * ( (s))); \
(o).y += (((a).y) * ( (s))); \
(o).z += (((a).z) * ( (s))); \
\
MACRO_STOP

RwV3dNegateMacro = lambda o, a: None
MACRO_START \
{ \
(o).x = -(a).x; \
(o).y = -(a).y; \
(o).z = -(a).z; \
\
MACRO_STOP

RwV3dDotProductMacro = lambda a, b: None
((((( (((a).x) * ((b).x))) + \ ( (((a).y) * ((b).y))))) + \ ( (((a).z) * ((b).z)))))

RwV3dCrossProductMacro = lambda o, a, b: None
MACRO_START \
{ \
(o).x = \
(( (((a).y) * ( (b).z))) - \ ( (((a).z) * ( (b).y)))); \
(o).y = \
(( (((a).z) * ( (b).x))) - \ ( (((a).x) * ( (b).z)))); \
(o).z = \
(( (((a).x) * ( (b).y))) - \ ( (((a).y) * ( (b).x)))); \
\
MACRO_STOP

_rwV3dNormalizeMacro = lambda _result, _out, _in: None
MACRO_START \
{ \
length2 = RwV3dDotProductMacro(_in, _in); \
rwInvSqrtMacro(&(_result), length2); \
RwV3dScaleMacro(_out, _in, _result); \
\
MACRO_STOP

RwV3dNormalizeMacro = lambda _result, _out, _in: None
MACRO_START \
{ \
length2 = RwV3dDotProductMacro((_in), (_in)); \
recip: "RwReal" = None
\
\
rwSqrtInvSqrtMacro(&(_result), recip, length2); \
RwV3dScaleMacro((_out), (_in), recip); \
\
MACRO_STOP

RwV3dLengthMacro = lambda _result, _in: None
MACRO_START \
{ \
(_result) = RwV3dDotProductMacro(_in, _in); \
rwSqrtMacro(&(_result), _result); \
\
MACRO_STOP

# #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

RwV2dAssign = lambda o, a: RwV2dAssignMacro(o, a)
RwV2dAdd = lambda o, a, b: RwV2dAddMacro(o, a, b)
RwV2dSub = lambda o, a, b: RwV2dSubMacro(o, a, b)
RwV2dLineNormal = lambda _o, _a, _b: RwV2dLineNormalMacro(_o, _a, _b)
RwV2dScale = lambda o, i, s: RwV2dScaleMacro(o, i, s)
RwV2dDotProduct = lambda a,b: RwV2dDotProductMacro(a,b)
RwV2dPerp = lambda o, a: RwV2dPerpMacro(o, a)
RwV3dAssign = lambda o, a: RwV3dAssignMacro(o, a)
RwV3dAdd = lambda o, a, b: RwV3dAddMacro(o, a, b)
RwV3dSub = lambda o, a, b: RwV3dSubMacro(o, a, b)
RwV3dScale = lambda o, a, s: RwV3dScaleMacro(o, a, s)
RwV3dIncrementScaled = lambda o, a, s: RwV3dIncrementScaledMacro(o, a, s)
RwV3dNegate = lambda o, a: RwV3dNegateMacro(o, a)
RwV3dDotProduct = lambda a, b: RwV3dDotProductMacro(a, b)
RwV3dCrossProduct = lambda o, a, b: RwV3dCrossProductMacro(o, a, b)

# #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

RWRAD2DEG = lambda _x: ((_x) * (((RwReal)180)/(rwPI)))

# #if (!defined(rw4OVERPISQ))
rw4OVERPISQ = ( ((RwReal)4) / ( rwPI * rwPI ))
# #endif /* (!defined(rw4OVERPISQ)) */

# #if (!defined(rwPI3))
rwPI3 = (rwPI * (RwReal)3)
# #endif /* (!defined(rwPI3)) */

# #if (!defined(rwPI3OVER2))
rwPI3OVER2 = ( rwPI3 / (RwReal)2 )
# #endif /* (!defined(rwPI3OVER2)) */

# #if (!defined(rwPI3OVER8))
rwPI3OVER8 = (rwPI3 / (RwReal)8 )
# #endif /* (!defined(rwPI3OVER8)) */

RwQuadSin = lambda _x: None
( rw4OVERPISQ * \ ( ( (_x) < 0 ) ? \ ( ( rwPI + (_x) ) * (_x) ) : \ ( ( rwPI - (_x) ) * (_x) ) ) )

RwQuadASin = lambda _result, _s: None
( rwPIOVER2 * ( ((_s)<0) ? \ ( rwSqrtMacro((_result), 1.0 + (_s)) - 1 ) : \ ( 1 - rwSqrtMacro((_result), 1.0 - (_s)) ) ) )

RwQuadCos = lambda _x: None
( rw4OVERPISQ * \ ( ( (_x) < -rwPIOVER2 ) ? \ ( ( -rwPI3OVER2 - (_x) ) * ( -rwPIOVER2 - (_x) ) ) : \ ( ( (_x) < rwPIOVER2) ? \ ( ( rwPIOVER2 + (_x) ) * ( rwPIOVER2 - (_x) ) ) : \ ( ( rwPIOVER2 - (_x) ) * ( rwPI3OVER2 - (_x) ) ) ) ) )

RwQuadACos = lambda _result, _c: None
( rwPIOVER2 * ( ((_c)<0) ? \ (2.0 - rwSqrtMacro((_result), 1.0 + (_c))): \ rwSqrtMacro((_result), 1.0 - (_c))) )

RwQuadTan = lambda _x: None
( rwPI3 * (_x) / ( rwPI * rwPI - (_x) * (_x) * 4.0 ) )

RwQuadATan = lambda _result, _t: None
( ( rwSqrtMacro((_result), (rwPI3OVER8 * rwPI3OVER8) + \ (_t) * (_t) * (rwPIOVER2 * rwPIOVER2) ) - rwPI3OVER8 ) \ / ( _t) )

RwQuadATan2 = lambda _result, _s, _c: None
( ( rwSqrtMacro((_result), (_c) * (_c) * (rwPI3OVER8 * rwPI3OVER8) + \ (_s) * (_s) * (rwPIOVER2 * rwPIOVER2) ) \ - (_c) * rwPI3OVER8 ) / ( _s) )

#
# Global Types
# #if !defined(RWNOVECMULTFUNCS)
#
# Typedef for pointer to Vector multiplication by Matrix function
# typedef RwV3d *(*rwVectorMultFn) (RwV3d * pointOut, const RwV3d * pointIn, const RwMatrix * matrix)

# typedef RwV3d *(*rwVectorsMultFn) (RwV3d * pointsOut, const RwV3d * pointsIn, RwInt32 numPoints, const RwMatrix * matrix)
# #endif /* !defined(RWNOVECMULTFUNCS) */
# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif         /* __cplusplus */

    # Other useful stuff

    #
    # Function prototypes
    extern RwReal RwV3dNormalize(RwV3d * out, const RwV3d * in)
    extern RwReal RwV3dLength(const RwV3d * in)

    extern RwReal RwV2dLength(const RwV2d * in)
    extern RwReal RwV2dNormalize(RwV2d * out, const RwV2d * in)

    # #if ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )

    extern void RwV2dAssign(RwV2d * out, const RwV2d * ina)
    extern void RwV2dAdd(RwV2d * out, const RwV2d * ina, const RwV2d * inb)
    extern void RwV2dLineNormal(RwV2d * out, const RwV2d * ina, const RwV2d * inb)
    extern void RwV2dSub(RwV2d * out, const RwV2d * ina, const RwV2d * inb)
    extern void RwV2dPerp(RwV2d * out, const RwV2d * in)
    extern void RwV2dScale(RwV2d * out, const RwV2d * in, RwReal scalar)
    extern RwReal RwV2dDotProduct(const RwV2d * ina, const RwV2d * inb)

    extern void RwV3dAssign(RwV3d * out, const RwV3d * ina)
    extern void RwV3dAdd(RwV3d * out, const RwV3d * ina, const RwV3d * inb)
    extern void RwV3dSub(RwV3d * out, const RwV3d * ina, const RwV3d * inb)
    extern void RwV3dScale(RwV3d * out, const RwV3d * in, RwReal scalar)
    extern void RwV3dIncrementScaled(RwV3d * out, const RwV3d * in, RwReal scalar)
    extern void RwV3dNegate(RwV3d * out, const RwV3d * in)
    extern RwReal RwV3dDotProduct(const RwV3d * ina, const RwV3d * inb)
    extern void RwV3dCrossProduct(RwV3d * out, const RwV3d * ina, const RwV3d * inb)

    # #endif         /* ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ) */

    # Transform points/vectors
    extern RwV3d *RwV3dTransformPoint(RwV3d * pointOut, const RwV3d * pointIn, const RwMatrix * matrix)
    extern RwV3d *RwV3dTransformPoints(RwV3d * pointsOut, const RwV3d * pointsIn, RwInt32 numPoints, const RwMatrix * matrix)
    extern RwV3d *RwV3dTransformVector(RwV3d * vectorOut, const RwV3d * vectorIn, const RwMatrix * matrix)
    extern RwV3d *RwV3dTransformVectors(RwV3d * vectorsOut, const RwV3d * vectorsIn, RwInt32 numPoints, const RwMatrix * matrix)

    # SPI

    # #if (!defined(RWNOSQRTTABLE))
    extern RwReal _rwSqrt(const RwReal num)
    # #endif /* (!defined(RWNOSQRTTABLE)) */
    # #if (!defined(RWNOINVSQRTTABLE))
    extern RwReal _rwInvSqrt(const RwReal num)
    # #endif /* (!defined(RWNOINVSQRTTABLE)) */

    extern RwReal _rwV3dNormalize(RwV3d * out, const RwV3d * in)

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/balist.h ---
#
# Global Types

RwSList = struct RwSList

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwSList:
    self.listElements: "RwUInt8" = None
    self.numElementsFilled: "RwInt32" = None
    self.numElementsAlloced: "RwInt32" = None
    self.entrySize: "RwInt32" = None
# #endif /* (!defined(DOXYGEN) */


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # SList functions
    extern RwSList *_rwSListCreate(RwInt32 size, RwUInt32 hint)
    extern RwBool _rwSListDestroy(RwSList *sList)
    extern RwBool _rwSListDestroyArray(RwUInt8 *array)
    extern void _rwSListDestroyEndEntries(RwSList *sList, RwInt32 amount)
    extern RwBool _rwSListDestroyEntry(RwSList *sList, RwInt32 entry)
    extern void _rwSListEmpty(RwSList *sList)
    extern void *_rwSListGetArray(RwSList *sList)
    extern void *_rwSListGetEntry(RwSList *sList, RwInt32 entry)
    extern void *_rwSListGetNewEntry(RwSList *sList, RwUInt32 hint)
    extern void *_rwSListGetNewEntries(RwSList *sList, RwInt32 entry, RwUInt32 hint)
    extern RwInt32 _rwSListGetNumEntries(const RwSList *sList)
    extern RwBool _rwSListReleaseArray(RwSList *sList)
    extern void *_rwSListToArray(RwSList *sList)
    extern void *_rwSListGetBegin(RwSList *sList)
    extern void *_rwSListGetEnd(RwSList *sList)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Comparibility macros

rwSListCreate = lambda size, hint: None
_rwSListCreate(size, hint)
rwSListDestroy = lambda sList: None
_rwSListDestroy(sList)
rwSListDestroyArray = lambda array: None
_rwSListDestroyArray(array)
rwSListDestroyEndEntries = lambda sList, amount: None
_rwSListDestroyEndEntries(sList, amount)
rwSListDestroyEntry = lambda sList, entry: None
_rwSListDestroyEntry(sList, entry)
rwSListEmpty = lambda sList: None
_rwSListEmpty(sList)
rwSListGetArray = lambda sList: None
_rwSListGetArray(sList)
rwSListGetEntry = lambda sList, entry: None
_rwSListGetEntry(sList, entry)
rwSListGetNewEntry = lambda sList, hint: None
_rwSListGetNewEntry(sList, hint)
rwSListGetNewEntries = lambda sList, entry, hint: None
_rwSListGetNewEntries(sList, entry, hint)
rwSListGetNumEntries = lambda sList: None
_rwSListGetNumEntries(sList)
rwSListReleaseArray = lambda sList: None
_rwSListReleaseArray(sList)
rwSListToArray = lambda sList: None
_rwSListToArray(sList)
rwSListGetBegin = lambda sList: None
_rwSListGetBegin(sList)
rwSListGetEnd = lambda sList: None
_rwSListGetEnd(sList)


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/baimmedi.h ---

#
# Defines


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Immediate mode interface V2.0
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwRenderState represents the global state variables that control
# rendering. These may be set and queried using the
# \ref RwRenderStateSet and \ref RwRenderStateGet functions respectively.
#
# Refer to the \ref rwrenderstateoverview for an overview of this system.
#
# \note The texture render states (raster, address & filter modes) would
# normally just be used when rendering in immediate mode and should be
# specificied completely every time a texture is used. Retained mode
# pipelines will frequently set theses states internally, usually based on
# \ref RwTexture objects.
# #endif /* RWADOXYGENEXTERNAL */
class RwRenderState(IntEnum):
    rwRENDERSTATENARENDERSTATE = 0

    rwRENDERSTATETEXTURERASTER = auto()
    # <Raster used for texturing (normally used in immediate mode).
    # The value is a pointer to an \ref RwRaster.
    # Default: NULL.
    rwRENDERSTATETEXTUREADDRESS = auto()
    # <\ref RwTextureAddressMode: wrap, clamp, mirror or border.
    # Default: rwTEXTUREADDRESSWRAP.
    rwRENDERSTATETEXTUREADDRESSU = auto()
    # <\ref RwTextureAddressMode in u only.
    # Default: rwTEXTUREADDRESSWRAP.
    rwRENDERSTATETEXTUREADDRESSV = auto()
    # <\ref RwTextureAddressMode in v only.
    # Default: rwTEXTUREADDRESSWRAP.
    rwRENDERSTATETEXTUREPERSPECTIVE = auto()
    # <Perspective correction on/off (always enabled on many platforms).
    rwRENDERSTATEZTESTENABLE = auto()
    # <Z-buffer test on/off.
    # Default: TRUE.
    rwRENDERSTATESHADEMODE = auto()
    # <\ref RwShadeMode: flat or gouraud shading.
    # Default: rwSHADEMODEGOURAUD.
    rwRENDERSTATEZWRITEENABLE = auto()
    # <Z-buffer write on/off.
    # Default: TRUE.
    rwRENDERSTATETEXTUREFILTER = auto()
    # <\ref RwTextureFilterMode: point sample, bilinear, trilinear, etc.
    # Default: rwFILTERLINEAR.
    rwRENDERSTATESRCBLEND = auto()
    # <\ref RwBlendFunction used to modulate the source pixel color
    # when blending to the frame buffer.
    # Default: rwBLENDSRCALPHA.
    rwRENDERSTATEDESTBLEND = auto()
    # <\ref RwBlendFunction used to modulate the destination pixel
    # color in the frame buffer when blending. The resulting pixel
    # color is given by the formula
    # (SRCBLEND * srcColor + DESTBLEND * destColor) for each RGB
    # component. For a particular platform, not all combinations
    # of blend function are allowed (see platform specific
    # restrictions).
    # Default: rwBLENDINVSRCALPHA.
    rwRENDERSTATEVERTEXALPHAENABLE = auto()
    # <Alpha blending on/off (always enabled on some platforms).
    # This is normally used in immediate mode to enable alpha blending
    # when vertex colors or texture rasters have transparency. Retained
    # mode pipelines will usually set this state based on material colors
    # and textures.
    # Default: FALSE.
    rwRENDERSTATEBORDERCOLOR = auto()
    # <Border color for \ref RwTextureAddressMode
    # \ref rwTEXTUREADDRESSBORDER. The value should be a packed
    # RwUInt32 in a platform specific format. The macro
    # RWRGBALONG(r, g, b, a) may be used to construct this using
    # 8-bit color components.
    # Default: RWRGBALONG(0, 0, 0, 0).
    rwRENDERSTATEFOGENABLE = auto()
    # <Fogging on/off (all polygons will be fogged).
    # Default: FALSE.
    rwRENDERSTATEFOGCOLOR = auto()
    # <Color used for fogging. The value should be a packed RwUInt32
    # in a platform specific format. The macro RWRGBALONG(r, g, b, a)
    # may be used to construct this using 8-bit color components.
    # Default: RWRGBALONG(0, 0, 0, 0).
    rwRENDERSTATEFOGTYPE = auto()
    # <\ref RwFogType, the type of fogging to use.
    # Default: rwFOGTYPELINEAR.
    rwRENDERSTATEFOGDENSITY = auto()
    # <Fog density for \ref RwFogType of
    # \ref rwFOGTYPEEXPONENTIAL or \ref rwFOGTYPEEXPONENTIAL2.
    # The value should be a pointer to an RwReal in the
    # range 0 to 1.
    # Default: 1.
    rwRENDERSTATECULLMODE = 20
    # <\ref RwCullMode, for selecting front/back face culling, or
    # no culling.
    # Default: rwCULLMODECULLBACK.
    rwRENDERSTATESTENCILENABLE = auto()
    # <Stenciling on/off.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: FALSE.
    rwRENDERSTATESTENCILFAIL = auto()
    # <\ref RwStencilOperation used when the stencil test passes.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: rwSTENCILOPERATIONKEEP.
    rwRENDERSTATESTENCILZFAIL = auto()
    # <\ref RwStencilOperation used when the stencil test passes and
    # the depth test (z-test) fails.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: rwSTENCILOPERATIONKEEP.
    rwRENDERSTATESTENCILPASS = auto()
    # <\ref RwStencilOperation used when both the stencil and the depth
    # (z) tests pass.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: rwSTENCILOPERATIONKEEP.
    rwRENDERSTATESTENCILFUNCTION = auto()
    # <\ref RwStencilFunction for the stencil test.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: rwSTENCILFUNCTIONALWAYS.
    rwRENDERSTATESTENCILFUNCTIONREF = auto()
    # <Integer reference value for the stencil test.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: 0.
    rwRENDERSTATESTENCILFUNCTIONMASK = auto()
    # <Mask applied to the reference value and each stencil buffer
    # entry to determine the significant bits for the stencil test.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: 0xffffffff.
    rwRENDERSTATESTENCILFUNCTIONWRITEMASK = auto()
    # <Write mask applied to values written into the stencil buffer.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: 0xffffffff.
    rwRENDERSTATEALPHATESTFUNCTION = auto()
    # <\ref RwAlphaTestFunction for the alpha test. When a pixel fails,
    # neither the frame buffer nor the Z-buffer are updated.
    # Default: rwALPHATESTFUNCTIONGREATER (GameCube, Xbox, D3D8, D3D9
    # and OpenGL). The default PS2 behaviour is to always update the
    # frame buffer and update the Z-buffer only if a greater than or
    # equal test passes.
    rwRENDERSTATEALPHATESTFUNCTIONREF = auto()
    # <Integer reference value for the alpha test.
    # <i> Range is 0 to 255, mapped to the platform's actual range </i>
    # Default: 128 (PS2) 0 (GameCube, Xbox, D3D8, D3D9 and OpenGL).

    rwRENDERSTATEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRenderState = enum RwRenderState

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwShadeMode represents the available shading modes that may be
# set using the \ref RwRenderState \ref rwRENDERSTATESHADEMODE.
# #endif /* RWADOXYGENEXTERNAL */
class RwShadeMode(IntEnum):
    rwSHADEMODENASHADEMODE = 0
    rwSHADEMODEFLAT = auto()
    /**<Flat shading */ = auto()
    rwSHADEMODEGOURAUD = auto()
    /**<Gouraud shading */ = auto()
    rwSHADEMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwShadeMode = enum RwShadeMode

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwTextureFilterMode represents the texture filtering modes that may
# be set using the \ref RwRenderState \ref rwRENDERSTATETEXTUREFILTER in
# immediate mode, or \ref RwTextureSetFilterMode in retained mode.
# #endif /* RWADOXYGENEXTERNAL */
class RwTextureFilterMode(IntEnum):
    rwFILTERNAFILTERMODE = 0
    rwFILTERNEAREST = auto()
    /**<Point sampled */ = auto()
    rwFILTERLINEAR = auto()
    /**<Bilinear */ = auto()
    rwFILTERMIPNEAREST = auto()
    /**<Point sampled per pixel mip map */ = auto()
    rwFILTERMIPLINEAR = auto()
    /**<Bilinear per pixel mipmap */ = auto()
    rwFILTERLINEARMIPNEAREST = auto()
    /**<MipMap interp point sampled */ = auto()
    rwFILTERLINEARMIPLINEAR = auto()
    /**<Trilinear */ = auto()
    rwTEXTUREFILTERMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwTextureFilterMode = enum RwTextureFilterMode

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwFogType represents the fog modes available when setting the
# \ref RwRenderState \ref rwRENDERSTATEFOGTYPE. Note that a particular
# platform may not support all of these modes (see platform specific
# restrictions).
# #endif /* RWADOXYGENEXTERNAL */
class RwFogType(IntEnum):
    rwFOGTYPENAFOGTYPE = 0
    rwFOGTYPELINEAR = auto()
    /**<Linear fog */ = auto()
    rwFOGTYPEEXPONENTIAL = auto()
    /**<Exponential fog */ = auto()
    rwFOGTYPEEXPONENTIAL2 = auto()
    /**<Exponential^2 fog */ = auto()
    rwFOGTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwFogType = enum RwFogType

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwBlendFunction represents the options available when changing the
# \ref RwRenderState setting for \ref rwRENDERSTATESRCBLEND and
# \ref rwRENDERSTATEDESTBLEND. The values are factors used to modulate
# either the source or destination pixel color when blending to
# the frame buffer. Note the some  combinations are not allowed on
# certain platforms (see platform specific restrictions).
#
# In the following list, the factors applied to each color component are
# listed explicitly. A subscript s refers to a source value while a subscript
# d refers to a destination value. Note that blending in the alpha channel is
# only applicable when the frame buffer actually contains alpha, and that
# the precise operation is platform specific. For instance, the
# source alpha value might simply be written to the alpha channel with
# no blending.
# #endif /* RWADOXYGENEXTERNAL */
class RwBlendFunction(IntEnum):
    rwBLENDNABLEND = 0
    rwBLENDZERO = auto()
    /**<(0 = auto()
    0 = auto()
    0 = auto()
    0   ) */ = auto()
    rwBLENDONE = auto()
    /**<(1 = auto()
    1 = auto()
    1 = auto()
    1   ) */ = auto()
    rwBLENDSRCCOLOR = auto()
    /**<(Rs = auto()
    Gs = auto()
    Bs = auto()
    As  ) */ = auto()
    rwBLENDINVSRCCOLOR = auto()
    /**<(1-Rs = auto()
    1-Gs = auto()
    1-Bs = auto()
    1-As) */ = auto()
    rwBLENDSRCALPHA = auto()
    /**<(As = auto()
    As = auto()
    As = auto()
    As  ) */ = auto()
    rwBLENDINVSRCALPHA = auto()
    /**<(1-As = auto()
    1-As = auto()
    1-As = auto()
    1-As) */ = auto()
    rwBLENDDESTALPHA = auto()
    /**<(Ad = auto()
    Ad = auto()
    Ad = auto()
    Ad  ) */ = auto()
    rwBLENDINVDESTALPHA = auto()
    /**<(1-Ad = auto()
    1-Ad = auto()
    1-Ad = auto()
    1-Ad) */ = auto()
    rwBLENDDESTCOLOR = auto()
    /**<(Rd = auto()
    Gd = auto()
    Bd = auto()
    Ad  ) */ = auto()
    rwBLENDINVDESTCOLOR = auto()
    /**<(1-Rd = auto()
    1-Gd = auto()
    1-Bd = auto()
    1-Ad) */ = auto()
    rwBLENDSRCALPHASAT = auto()
    /**<(f = auto()
    f = auto()
    f = auto()
    1   )  f = min (As
    1-Ad) */ = auto()
    rwBLENDFUNCTIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwBlendFunction = enum RwBlendFunction

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwTextureAddressMode represents the addressing modes available
# when mapping textures to polygons using UV texture coordinates.
# This may be set in immediate mode via the \ref RwRenderState
# \ref rwRENDERSTATETEXTUREADDRESS, or via \ref RwTextureSetAddressing
# for an \ref RwTexture object.
# #endif /* RWADOXYGENEXTERNAL */
class RwTextureAddressMode(IntEnum):
    rwTEXTUREADDRESSNATEXTUREADDRESS = 0
    rwTEXTUREADDRESSWRAP = auto()
    /**<UV wraps (tiles) */ = auto()
    rwTEXTUREADDRESSMIRROR = auto()
    /**<Alternate UV is flipped */ = auto()
    rwTEXTUREADDRESSCLAMP = auto()
    /**<UV is clamped to 0-1 */ = auto()
    rwTEXTUREADDRESSBORDER = auto()
    /**<Border color takes effect outside of 0-1 */ = auto()
    rwTEXTUREADDRESSMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwTextureAddressMode = enum RwTextureAddressMode
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwStencilOperation represents the stencil operations that may be
# performed depending on the results of stencil/z-buffer tests.
# The operation may be set for the various tests
# via the \ref RwRenderState settings \ref rwRENDERSTATESTENCILFAIL,
# \ref rwRENDERSTATESTENCILZFAIL and \ref rwRENDERSTATESTENCILPASS.
# #endif /* RWADOXYGENEXTERNAL */
class RwStencilOperation(IntEnum):
    rwSTENCILOPERATIONNASTENCILOPERATION = 0

    rwSTENCILOPERATIONKEEP = auto()
    # <Do not update the entry in the stencil buffer
    rwSTENCILOPERATIONZERO = auto()
    # <Set the stencil-buffer entry to 0
    rwSTENCILOPERATIONREPLACE = auto()
    # <Replace the stencil-buffer entry with reference value
    rwSTENCILOPERATIONINCRSAT = auto()
    # <Increment the stencil-buffer entry, clamping to the
    # maximum value
    rwSTENCILOPERATIONDECRSAT = auto()
    # <Decrement the stencil-buffer entry, clamping to zero
    rwSTENCILOPERATIONINVERT = auto()
    # <Invert the bits in the stencil-buffer entry
    rwSTENCILOPERATIONINCR = auto()
    # <Increment the stencil-buffer entry, wrapping to zero if
    # the new value exceeds the maximum value
    rwSTENCILOPERATIONDECR = auto()
    # <Decrement the stencil-buffer entry, wrapping to the maximum
    # value if the new value is less than zero

    rwSTENCILOPERATIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwStencilOperation = enum RwStencilOperation

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwStencilFunction represents the comparison functions available for
# a stencil test. The function may be selected via the
# \ref RwRenderState setting \ref rwRENDERSTATESTENCILFUNCTION.
# #endif /* RWADOXYGENEXTERNAL */
class RwStencilFunction(IntEnum):
    rwSTENCILFUNCTIONNASTENCILFUNCTION = 0

    rwSTENCILFUNCTIONNEVER = auto()
    # <Always fail the test
    rwSTENCILFUNCTIONLESS = auto()
    # <Accept the new pixel if its value is less than the value of
    # the current pixel
    rwSTENCILFUNCTIONEQUAL = auto()
    # <Accept the new pixel if its value equals the value of the
    # current pixel
    rwSTENCILFUNCTIONLESSEQUAL = auto()
    # <Accept the new pixel if its value is less than or equal to
    # the value of the current pixel
    rwSTENCILFUNCTIONGREATER = auto()
    # <Accept the new pixel if its value is greater than the value
    # of the current pixel
    rwSTENCILFUNCTIONNOTEQUAL = auto()
    # <Accept the new pixel if its value does not equal the value of
    # the current pixel
    rwSTENCILFUNCTIONGREATEREQUAL = auto()
    # <Accept the new pixel if its value is greater than or equal
    # to the value of the current pixel
    rwSTENCILFUNCTIONALWAYS = auto()
    # <Always pass the test

    rwSTENCILFUNCTIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwStencilFunction = enum RwStencilFunction

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwAlphaTestFunction represents the comparison functions available for
# an alpha test. The function may be selected via the
# \ref RwRenderState setting \ref rwRENDERSTATEALPHATESTFUNCTION.
# #endif /* RWADOXYGENEXTERNAL */
class RwAlphaTestFunction(IntEnum):
    rwALPHATESTFUNCTIONNAALPHATESTFUNCTION = 0

    rwALPHATESTFUNCTIONNEVER = auto()
    # <Always fail the test
    rwALPHATESTFUNCTIONLESS = auto()
    # <Accept the new pixel if its alpha value is less than the value of
    # the reference value
    rwALPHATESTFUNCTIONEQUAL = auto()
    # <Accept the new pixel if its alpha value equals the value of the
    # reference value
    rwALPHATESTFUNCTIONLESSEQUAL = auto()
    # <Accept the new pixel if its alpha value is less than or equal to
    # the value of the reference value
    rwALPHATESTFUNCTIONGREATER = auto()
    # <Accept the new pixel if its alpha value is greater than the value
    # of the reference value
    rwALPHATESTFUNCTIONNOTEQUAL = auto()
    # <Accept the new pixel if its alpha value does not equal the value of
    # the reference value
    rwALPHATESTFUNCTIONGREATEREQUAL = auto()
    # <Accept the new pixel if its alpha value is greater than or equal
    # to the value of the reference value
    rwALPHATESTFUNCTIONALWAYS = auto()
    # <Always pass the test

    rwALPHATESTFUNCTIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwAlphaTestFunction = enum RwAlphaTestFunction

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwCullMode represents the options available for culling polygons
# during rendering. The cull mode may be set via the \ref RwRenderState
# setting \ref rwRENDERSTATECULLMODE.
# #endif /* RWADOXYGENEXTERNAL */
class RwCullMode(IntEnum):
    rwCULLMODENACULLMODE = 0

    rwCULLMODECULLNONE = auto()
    # <Both front and back-facing triangles are drawn.
    rwCULLMODECULLBACK = auto()
    # <Only front-facing triangles are drawn
    rwCULLMODECULLFRONT = auto()
    # <Only back-facing triangles are drawn

    rwCULLMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCullMode = enum RwCullMode

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup immediatemodedatatypes
# RwPrimitiveType
# This type represents the different types of indexed
# line and indexed triangle primitives that are available when rendering 2D
# and 3D immediate mode objects (see API functions \ref RwIm2DRenderIndexedPrimitive,
# \ref RwIm2DRenderPrimitive, \ref RwIm3DRenderIndexedPrimitive and \ref RwIm3DRenderPrimitive).
# Indices are into a vertex list and must be defined in a counter-clockwise order
# (as seen from the camera) to be visible.
# #endif /* RWADOXYGENEXTERNAL */
class RwPrimitiveType(IntEnum):
    rwPRIMTYPENAPRIMTYPE = 0
    /**<Invalid primative type */ = auto()
    rwPRIMTYPELINELIST = 1
    /**<Unconnected line segments = auto()
    each line is specified by = auto()
    * both its start and end index = auto()
    independently of other lines = auto()
    * (for example = auto()
    3 segments specified as 0-1 = auto()
    2-3 = auto()
    4-5) */ = auto()
    rwPRIMTYPEPOLYLINE = 2
    /**<Connected line segments = auto()
    each line's start index = auto()
    * (except the first) is specified by the index of the end of = auto()
    * the previous segment (for example = auto()
    3 segments specified as = auto()
    * 0-1 = auto()
    1-2 = auto()
    2-3) */ = auto()
    rwPRIMTYPETRILIST = 3
    /**<Unconnected triangles: each triangle is specified by = auto()
    * three indices = auto()
    independently of other triangles (for example = auto()
    * 3 triangles specified as 0-1-2 = auto()
    3-4-5 = auto()
    6-7-8) */ = auto()
    rwPRIMTYPETRISTRIP = 4
    /**<Connected triangles sharing an edge with = auto()
    at most = auto()
    one = auto()
    * other forming a series (for example = auto()
    3 triangles specified = auto()
    * as 0-2-1 = auto()
    1-2-3- = auto()
    2-4-3) */ = auto()
    rwPRIMTYPETRIFAN = 5
    /**<Connected triangles sharing an edge with = auto()
    at most = auto()
    * two others forming a fan (for example = auto()
    3 triangles specified = auto()
    * as 0-2-1 = auto()
    0-3-2 = auto()
    0-4-3) */ = auto()
    rwPRIMTYPEPOINTLIST = 6
    /**<Points 1 = auto()
    2 = auto()
    3 = auto()
    etc. This is not = auto()
    * supported by the default RenderWare = auto()
    * immediate or retained-mode pipelines = auto()
    * (except on PlayStation 2) = auto()
    it is intended = auto()
    * for use by user-created pipelines */ = auto()
    rwPRIMITIVETYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwPrimitiveType = enum RwPrimitiveType





RwIm2DGetNearScreenZMacro = lambda : None
(RWSRCGLOBAL(dOpenDevice).zBufferNear)

RwIm2DGetFarScreenZMacro = lambda : None
(RWSRCGLOBAL(dOpenDevice).zBufferFar)


RwRenderStateGetMacro = lambda _state, _value: None
(RWSRCGLOBAL(dOpenDevice).fpRenderStateGet(_state, _value))

RwRenderStateSetMacro = lambda _state, _value: None
(RWSRCGLOBAL(dOpenDevice).fpRenderStateSet(_state, _value))


RwIm2DRenderLineMacro = lambda _vertices, _numVertices, _vert1, _vert2: None
(RWSRCGLOBAL(dOpenDevice).fpIm2DRenderLine(_vertices, \ _numVertices, \ _vert1, _vert2))

RwIm2DRenderTriangleMacro = lambda _vertices, _numVertices, _vert1, _vert2, _vert3: None
(RWSRCGLOBAL(dOpenDevice).fpIm2DRenderTriangle(_vertices, \ _numVertices, \ _vert1, _vert2, _vert3))

RwIm2DRenderPrimitiveMacro = lambda _primType, _vertices, _numVertices: None
(RWSRCGLOBAL(dOpenDevice).fpIm2DRenderPrimitive(_primType, _vertices, _numVertices))

RwIm2DRenderIndexedPrimitiveMacro = lambda _primType, _vertices, _numVertices, _indices, _numIndices: None
(RWSRCGLOBAL(dOpenDevice).fpIm2DRenderIndexedPrimitive(_primType, \ _vertices, _numVertices, \ _indices, _numIndices))


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    # #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))


    RwIm2DGetNearScreenZ = lambda : None
    def RwIm2DGetNearScreenZMacro():

        RwIm2DGetFarScreenZ = lambda : None
        def RwIm2DGetFarScreenZMacro():


            RwRenderStateGet = lambda _state, _value: None
            def RwRenderStateGetMacro(_state, _value):

                RwRenderStateSet = lambda _state, _value: None
                def RwRenderStateSetMacro(_state, _value):


                    RwIm2DRenderLine = lambda _vertices, _numVertices, _vert1, _vert2: None
                    def RwIm2DRenderLineMacro(_vertices, _numVertices, _vert1, _vert2):

                        RwIm2DRenderTriangle = lambda _vertices, _numVertices, _vert1, _vert2, _vert3: None
                        def RwIm2DRenderTriangleMacro(_vertices, _numVertices, _vert1, _vert2, _vert3):

                            RwIm2DRenderPrimitive = lambda _primType, _vertices, _numVertices: None
                            def RwIm2DRenderPrimitiveMacro(_primType, _vertices, _numVertices):

                                RwIm2DRenderIndexedPrimitive = lambda _primType, _vertices, _numVertices, _indices, _numIndices: None
                                def RwIm2DRenderIndexedPrimitiveMacro(_primType, _vertices, _numVertices, _indices, _numIndices):

                                    # #else /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

                                    # Expose Z buffer range
                                    extern RwReal RwIm2DGetNearScreenZ(void)
    extern RwReal RwIm2DGetFarScreenZ(void)

    extern RwBool RwRenderStateGet(RwRenderState state, void *value)
    extern RwBool RwRenderStateSet(RwRenderState state, void *value)

    extern RwBool RwIm2DRenderLine(RwIm2DVertex *vertices, RwInt32 numVertices, RwInt32 vert1, RwInt32 vert2)
    extern RwBool RwIm2DRenderTriangle(RwIm2DVertex *vertices, RwInt32 numVertices, RwInt32 vert1, RwInt32 vert2, RwInt32 vert3 )
    extern RwBool RwIm2DRenderPrimitive(RwPrimitiveType primType, RwIm2DVertex *vertices, RwInt32 numVertices)
    extern RwBool RwIm2DRenderIndexedPrimitive(RwPrimitiveType primType, RwIm2DVertex *vertices, RwInt32 numVertices, RwImVertexIndex *indices, RwInt32 numIndices)

    # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/badevice.h ---
# 
# System Requests
# 

# Device controls:
#
# rwDEVICESYSTEMOPEN(NULL, RwEngineOpenParams *openParams, 0)
# rwDEVICESYSTEMCLOSE(NULL, NULL, 0)
# rwDEVICESYSTEMSTART(NULL, NULL, 0)
# rwDEVICESYSTEMSTOP(NULL, NULL, 0)
# rwDEVICESYSTEMREGISTER(RwDevice *coreDeviceBlock, RwMemoryFunctions *memFuncs, 0)
# rwDEVICESYSTEMGETNUMMODES(RwInt32 *numModes, NULL, 0)
# rwDEVICESYSTEMGETMODEINFO(RwVideoMode *modeinfo, NULL, RwInt32 modeNum)
# rwDEVICESYSTEMUSEMODE(NULL, NULL, RwInt32 modeNum)
# rwDEVICESYSTEMFOCUS(NULL, NULL, RwBool gainFocus)
# rwDEVICESYSTEMINITPIPELINE(NULL, NULL, 0)
# rwDEVICESYSTEMGETMODE(RwInt32 *curMode, NULL, 0)
# rwDEVICESYSTEMSTANDARDS(RwStandardFunc *fnPtrArray, NULL, RwInt32 arraySize)
# rwDEVICESYSTEMGETTEXMEMSIZE(RwInt32 *texMemSizeOut, NULL, 0)
# rwDEVICESYSTEMGETNUMSUBSYSTEMS(RwInt32 *numSubSystemsOut, NULL, 0)
# rwDEVICESYSTEMGETSUBSYSTEMINFO(RwSubSystemInfo *subSystemInfo, NULL, RwInt32 subSystemNum)
# rwDEVICESYSTEMGETCURRENTSUBSYSTEM(RwInt32 *curSubSystem, NULL, 0)
# rwDEVICESYSTEMSETSUBSYSTEM(NULL, NULL, RwInt32 subSystemNum)
# rwDEVICESYSTEMFINALIZESTART(NULL, NULL, 0)
# rwDEVICESYSTEMINITIATESTOP(NULL, NULL, 0)
# rwDEVICESYSTEMRXPIPELINEREQUESTPIPE(RxPipeline **pipelineRef, NULL, RwInt32 pipeType)
# rwDEVICESYSTEMGETID(RwUInt16 *id, NULL, 0)
# rwDEVICESYSTEMDD         - start of device specific controls

rwPIPETYPEMATERIAL = 0
rwPIPETYPEWORLDSECTORINSTANCE = 1
rwPIPETYPEATOMICINSTANCE = 2

class RwCoreDeviceSystemFn(IntEnum):
    rwDEVICESYSTEMOPEN = 0x00
    rwDEVICESYSTEMCLOSE = auto()
    rwDEVICESYSTEMSTART = auto()
    rwDEVICESYSTEMSTOP = auto()
    rwDEVICESYSTEMREGISTER = auto()
    rwDEVICESYSTEMGETNUMMODES = auto()
    rwDEVICESYSTEMGETMODEINFO = auto()
    rwDEVICESYSTEMUSEMODE = auto()
    rwDEVICESYSTEMFOCUS = auto()
    rwDEVICESYSTEMINITPIPELINE = auto()
    rwDEVICESYSTEMGETMODE = auto()
    rwDEVICESYSTEMSTANDARDS = auto()
    rwDEVICESYSTEMGETTEXMEMSIZE = auto()
    rwDEVICESYSTEMGETNUMSUBSYSTEMS = auto()
    rwDEVICESYSTEMGETSUBSYSTEMINFO = auto()
    rwDEVICESYSTEMGETCURRENTSUBSYSTEM = auto()
    rwDEVICESYSTEMSETSUBSYSTEM = auto()
    rwDEVICESYSTEMFINALIZESTART = auto()
    rwDEVICESYSTEMINITIATESTOP = auto()
    rwDEVICESYSTEMGETMAXTEXTURESIZE = auto()
    rwDEVICESYSTEMRXPIPELINEREQUESTPIPE = auto()
    rwDEVICESYSTEMGETMETRICBLOCK = auto()
    rwDEVICESYSTEMGETID = auto()
    rwDEVICESYSTEMDD = 0x1000
    rwCOREDEVICESYSTEMFNFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCoreDeviceSystemFn = enum RwCoreDeviceSystemFn

# 
# Standard functions
# 

rwSTANDARDNASTANDARD = 0
rwSTANDARDCAMERABEGINUPDATE = 1 /* Start 3d camera update */
rwSTANDARDRGBTOPIXEL = 2 /* For an RGB value return a pixel value */
rwSTANDARDPIXELTORGB = 3 /* For a pixel value returns a RGB value */
rwSTANDARDRASTERCREATE = 4 /* Create an raster */
rwSTANDARDRASTERDESTROY = 5 /* Raster destroy */
rwSTANDARDIMAGEGETRASTER = 6 /* Get image from a raster */
rwSTANDARDRASTERSETIMAGE = 7 /* Set raster from an image */
rwSTANDARDTEXTURESETRASTER = 8 /* Set texture's raster */
rwSTANDARDIMAGEFINDRASTERFORMAT = 9 /* Find a suitable raster format for an image */
rwSTANDARDCAMERAENDUPDATE = 10 /* End 3d camera update */
rwSTANDARDSETRASTERCONTEXT = 11 /* Start destination of 2d operations */
rwSTANDARDRASTERSUBRASTER = 12 /* Make a raster inside another raster */
rwSTANDARDRASTERCLEARRECT = 13 /* Clear a rectangle of the current dest raster */
rwSTANDARDRASTERCLEAR = 14 /* Clear the current dest raster */
rwSTANDARDRASTERLOCK = 15 /* Lock a raster to get it's pixels */
rwSTANDARDRASTERUNLOCK = 16 /* Unlock a raster to return it's pixels */
rwSTANDARDRASTERRENDER = 17 /* Render a raster (not scaled, but masked) */
rwSTANDARDRASTERRENDERSCALED = 18 /* Render a raster (scaled and masked) */
rwSTANDARDRASTERRENDERFAST = 19 /* Render a raster (not scaled or masked) */
rwSTANDARDRASTERSHOWRASTER = 20 /* Show a camera raster */
rwSTANDARDCAMERACLEAR = 21 /* Clear a camera's raster and/or Z raster */
rwSTANDARDHINTRENDERF2B = 22 /* Set hint for rendering direction in the world */
rwSTANDARDRASTERLOCKPALETTE = 23 /* Lock a raster to get it's palette */
rwSTANDARDRASTERUNLOCKPALETTE = 24 /* Unlock a raster to return it's palette */
rwSTANDARDNATIVETEXTUREGETSIZE = 25 /* Get size of native texture when written to a stream */
rwSTANDARDNATIVETEXTUREREAD = 26 /* Read native texture from the stream */
rwSTANDARDNATIVETEXTUREWRITE = 27 /* Write native texture to the stream */
rwSTANDARDRASTERGETMIPLEVELS = 28 /* Get the number of mip levels in a raster */
rwSTANDARDNUMOFSTANDARD = 29

# rwDEVICE_ is a 16 bit device id.
# When adding a new device, add it to the end of the apropriate list.
# "Real" devices should have an 8 bit id. NULLxxx devices should have the
# equivalent "Real" device in the bottom 8 bits, with a non-zero value in
# the top 8 bits
rwDEVICE_UNKNOWN = (0)
rwDEVICE_D3D8 = (1)
rwDEVICE_D3D9 = (2)
rwDEVICE_GCN = (3)
rwDEVICE_NULL = (4)
rwDEVICE_OPENGL = (5)
rwDEVICE_SKY2 = (6)
rwDEVICE_SOFTRAS = (7)
rwDEVICE_XBOX = (8)
rwDEVICE_PSP = (9)

rwDEVICE_NULLxxx = (0x100)
rwDEVICE_NULLGCN = (rwDEVICE_NULLxxx | rwDEVICE_GCN)
rwDEVICE_NULLSKY = (rwDEVICE_NULLxxx | rwDEVICE_SKY2)
rwDEVICE_NULLXBOX = (rwDEVICE_NULLxxx | rwDEVICE_XBOX)
rwDEVICE_NULLPSP = (rwDEVICE_NULLxxx | rwDEVICE_PSP)

#
# Global Types

# Standard functions
# typedef RwBool (*RwStandardFunc)(void *pOut,void *pInOut,RwInt32 nI)

RwEngineOpenParams = struct RwEngineOpenParams
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwengine
# \struct RwEngineOpenParams
# This type is used to specify device dependent parameters
# for use by the API function \ref RwEngineOpen.
# For a Windows application the displayID field
# should be set to the window's handle (of type HWND).
# For NULL and sky libraries displayID=0:
#
# \if xbox
# \see RwXboxDeviceConfig
# \endif
#
# \if gcn
# \see RwGameCubeDeviceConfig
# \endif
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwEngineOpenParams:
    self.displayID: "void" = None
    /**< Display Identifier */

# nOption is one of a list of possible System defines (see above)
# typedef RwBool
(*RwSystemFunc)(RwInt32 nOption, void *pOut, void *pInOut, RwInt32 nIn)

# Device block
# typedef RwBool
(*RwRenderStateSetFunction)(RwRenderState nState,void *pParam)

# typedef RwBool
(*RwRenderStateGetFunction)(RwRenderState nState,void *pParam)

# typedef RwBool
(*RwIm2DRenderLineFunction)(RwIm2DVertex *vertices, RwInt32 numVertices, RwInt32 vert1, RwInt32 vert2)

# typedef RwBool
(*RwIm2DRenderTriangleFunction)(RwIm2DVertex *vertices, RwInt32 numVertices, RwInt32 vert1, RwInt32 vert2, RwInt32 vert3)

# typedef RwBool
(*RwIm2DRenderPrimitiveFunction)(RwPrimitiveType primType, RwIm2DVertex *vertices, RwInt32 numVertices)

# typedef RwBool
(*RwIm2DRenderIndexedPrimitiveFunction)(RwPrimitiveType primType, RwIm2DVertex *vertices, RwInt32 numVertices, RwImVertexIndex *indices, RwInt32 numIndices)

# typedef RwBool
(*RwIm3DRenderLineFunction)(RwInt32 vert1, RwInt32 vert2)

# typedef RwBool
(*RwIm3DRenderTriangleFunction)(RwInt32 vert1, RwInt32 vert2, RwInt32 vert3)

# typedef RwBool
(*RwIm3DRenderPrimitiveFunction)(RwPrimitiveType primType)

# typedef RwBool
(*RwIm3DRenderIndexedPrimitiveFunction)(RwPrimitiveType primtype, RwImVertexIndex *indices, RwInt32 numIndices)


RwDevice = struct RwDevice

# #if (!defined(DOXYGEN))
#
# struct RwDevice
# Structure describing a display device
@dataclass  # was a struct
class RwDevice:
    self.gammaCorrection: "RwReal" = None
    /* Gamma correction */
    self.fpSystem: "RwSystemFunc" = None
    /* System handler */
    self.zBufferNear: "RwReal" = None
    /* Near Z buffer value */
    self.zBufferFar: "RwReal" = None
    /* Far Z buffer value */

    # Immediate mode functions
    self.fpRenderStateSet: "RwRenderStateSetFunction" = None
    /* Internal Use */
    self.fpRenderStateGet: "RwRenderStateGetFunction" = None
    /* Internal Use */

    # Render functions
    self.fpIm2DRenderLine: "RwIm2DRenderLineFunction" = None
    /* Internal Use */
    self.fpIm2DRenderTriangle: "RwIm2DRenderTriangleFunction" = None
    /* Internal Use */
    self.fpIm2DRenderPrimitive: "RwIm2DRenderPrimitiveFunction" = None
    /* Internal Use */
    self.fpIm2DRenderIndexedPrimitive: "RwIm2DRenderIndexedPrimitiveFunction" = None
    /* Internal Use */

    self.fpIm3DRenderLine: "RwIm3DRenderLineFunction" = None
    /* Internal Use */
    self.fpIm3DRenderTriangle: "RwIm3DRenderTriangleFunction" = None
    /* Internal Use */
    self.fpIm3DRenderPrimitive: "RwIm3DRenderPrimitiveFunction" = None
    /* Internal Use */
    self.fpIm3DRenderIndexedPrimitive: "RwIm3DRenderIndexedPrimitiveFunction" = None
    /* Internal Use */

# #endif /* (!defined(DOXYGEN)) */

RwMetrics = struct RwMetrics
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwengine
# \struct RwMetrics
# This structure provides information about the performance
# of the application.  The metrics are recorded only in the metrics
# libraries.  To use metrics, you should compile with the RWMETRICS
# preprocessor symbol defines, and link with the metrics libraries
# that ship with the SDK.  The metrics are recorded on a per-frame
# basis.  Each platform may provide additional information that
# is specific to that platform.  Note that either the
# \ref numTextureUploads or \ref numResourceAllocs being non-zero can
# be considered as bad news and will indicate a significantly
# reduced rendering performance.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwMetrics:
    self.numTriangles: "RwUInt32" = None
    /**< The number of triangles processed. */
    self.numProcTriangles: "RwUInt32" = None
    /**< The number of mesh triangles processed. */
    self.numVertices: "RwUInt32" = None
    /**< The number of vertices processed. */
    self.numTextureUploads: "RwUInt32" = None
    # <
    # \if sky2 The number of textures used. \endif
    # \if d3d8 The number of times RwD3D8SetTexture is called. \endif
    # \if d3d9 The number of times RwD3D9SetTexture is called.  \endif
    # \if opengl The number of times RwOpenGLSetTexture is called. \endif
    # \if xbox The number of textures used. \endif
    # \if gcn The number of textures used. \endif
    # \if softras The number of times the \ref rwRENDERSTATETEXTURERASTER renderstate
    # \if psp The number of times SCE_GE_CMD_TFLUSH is sent to the GPU.  \endif
    # is set with a valid (non-NULL) texture. \endif
    self.sizeTextureUploads: "RwUInt32" = None
    # <
    # \if sky2 The number of bytes uploaded to the GS. \endif
    # \if d3d8 The size of the textures, in bytes, that have been passed to RwD3D8SetTexture. \endif
    # \if d3d9 The size of the textures, in bytes, that have been passed to RwD3D9SetTexture. \endif
    # \if opengl The size of the textures, in bytes, that have been passed to RwOpenGLSetTexture. \endif
    # \if xbox Size of textures swapped. \endif
    # \if gcn Size of textures swapped. \endif
    # \if softras The size of the textures, in bytes, that have been set with
    # \if psp The size of the textures, in bytes, that have been passed to RwPspDLTexImage. \endif
    # the \ref rwRENDERSTATETEXTURERASTER renderstate. \endif
    self.numResourceAllocs: "RwUInt32" = None
    /**< The number of resource blocks swapped. */
    self.devSpecificMetrics: "void" = None
    /**< Device specific metrics. */

SUBSYSTEMNAME_MAXLEN = 80

RwSubSystemInfo = struct RwSubSystemInfo

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwengine
# \struct RwSubSystemInfo
# This type is used to represent information about a device.
# The only available field specifies a character string
# which identifies the subsystem
# (see API function \ref RwEngineGetSubSystemInfo).
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwSubSystemInfo:
    self.name = [None] * SUBSYSTEMNAME_MAXLEN  # was RwChar[SUBSYSTEMNAME_MAXLEN]
    /**< Sub system string */


# Video modes
# These are flag bits which may be ORd
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwengine
# RwVideoModeFlag
# These flags specify the type of display that RenderWare
# will use.  The flags may be OR'd together to build composite modes.
# Note that not all modes are supported on all platforms.
# #endif /* RWADOXYGENEXTERNAL */
class RwVideoModeFlag(IntEnum):
    rwVIDEOMODEEXCLUSIVE = 0x0001
    /**<Exclusive (i.e. full-screen) */ = auto()
    rwVIDEOMODEINTERLACE = 0x0002
    /**<Interlaced                   */ = auto()
    rwVIDEOMODEFFINTERLACE = 0x0004
    /**<Flicker Free Interlaced      */ = auto()

    # Platform specific video mode flags.

    rwVIDEOMODE_PS2_FSAASHRINKBLIT = 0x0100
    # < \if sky2
    # Full-screen antialiasing mode 0
    # \endif
    rwVIDEOMODE_PS2_FSAAREADCIRCUIT = 0x0200
    # < \if sky2
    # Full-screen antialiasing mode 1
    # \endif

    rwVIDEOMODE_XBOX_WIDESCREEN = 0x0100
    # < \if xbox
    # Wide screen.
    # \endif
    rwVIDEOMODE_XBOX_PROGRESSIVE = 0x0200
    # < \if xbox
    # Progressive.
    # \endif
    rwVIDEOMODE_XBOX_FIELD = 0x0400
    # < \if xbox
    # Field rendering.
    # \endif
    rwVIDEOMODE_XBOX_10X11PIXELASPECT = 0x0800
    # < \if xbox
    # The frame buffer is centered on the display.
    # On a TV that is 704 pixels across, this would leave 32 pixels of black
    # border on the left and 32 pixels of black border on the right.
    # \endif

    rwVIDEOMODEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwVideoModeFlag = enum RwVideoModeFlag

rwVIDEOMODEFSAA0 = rwVIDEOMODE_PS2_FSAASHRINKBLIT
rwVIDEOMODEFSAA1 = rwVIDEOMODE_PS2_FSAAREADCIRCUIT

RwVideoMode = struct RwVideoMode
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwengine
# \struct RwVideoMode
# This type represents a video mode available on a device specified
# by the frame buffer resolution (width and height) and depth,
# and a flag indicating  whether the device has exclusive use of
# the mode (see API function \ref RwEngineGetVideoModeInfo):
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwVideoMode:
    self.width: "RwInt32" = None
    /**< Width */
    self.height: "RwInt32" = None
    /**< Height */
    self.depth: "RwInt32" = None
    /**< Depth */
    self.flags: "RwVideoModeFlag" = None
    /**< Flags */
    self.refRate: "RwInt32" = None
    /**< Approximate refresh rate */
    self.format: "RwInt32" = None
    /**< Raster format
    * \see RwRasterFormat
    */
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwengine
# RwEngineInitFlag
# Engine initialization flags.  An application can use
# these to control the memory manager that RenderWare uses for dynamic
# memory management.  By default RenderWare uses FreeLists.  This is the
# preferred way of using RenderWare.  If the application does not want
# RenderWare to use the memory manager, then the application can pass
# rwENGINEINITNOFREELISTS as the argument to \ref RwEngineInit and
# RenderWare will replace freelist calls to corresponding calls to
# RwMalloc and RwFree.  This will result in more memory management
# related calls.
# #endif /* RWADOXYGENEXTERNAL */
class RwEngineInitFlag(IntEnum):
    rwENGINEINITFREELISTS = 0
    /**<Use Freelists */ = auto()
    rwENGINEINITNOFREELISTS = 0x1
    /**<Don't use Freelists */ = auto()
    rwENGINEINITFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwEngineInitFlag = enum RwEngineInitFlag

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Get the library binary version
    extern RwUInt32 RwEngineGetVersion(void)

    # Sequence of events to get RenderWare up and running
    extern RwBool RwEngineInit(const RwMemoryFunctions *memFuncs, RwUInt32 initFlags, RwUInt32 resArenaSize)
    extern RwInt32 RwEngineRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor initCB, RwPluginObjectDestructor termCB)
    extern RwInt32 RwEngineGetPluginOffset(RwUInt32 pluginID)
    extern RwBool RwEngineOpen(RwEngineOpenParams *initParams)
    extern RwBool RwEngineStart(void)
    extern RwBool RwEngineStop(void)
    extern RwBool RwEngineClose(void)
    extern RwBool RwEngineTerm(void)

    # Finding out about the rendering sub systems available
    extern RwInt32 RwEngineGetNumSubSystems(void)
    extern RwSubSystemInfo *RwEngineGetSubSystemInfo(RwSubSystemInfo *subSystemInfo, RwInt32 subSystemIndex)
    extern RwInt32 RwEngineGetCurrentSubSystem(void)
    extern RwBool RwEngineSetSubSystem(RwInt32 subSystemIndex)

    # Finding out about the modes available
    extern RwInt32 RwEngineGetNumVideoModes(void)
    extern RwVideoMode *RwEngineGetVideoModeInfo(RwVideoMode *modeinfo, RwInt32 modeIndex)
    extern RwInt32 RwEngineGetCurrentVideoMode(void)
    extern RwBool RwEngineSetVideoMode(RwInt32 modeIndex)

    # Finding out how much texture memory is available
    extern RwInt32 RwEngineGetTextureMemorySize(void)
    extern RwInt32 RwEngineGetMaxTextureSize(void)

    # Getting/Releasing the focus
    extern RwBool RwEngineSetFocus(RwBool enable)

    # Getting metrics
    extern RwMetrics *RwEngineGetMetrics(void)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/baerr.h ---
#
# Global Types

RwError = struct RwError
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwerror
# \struct RwError
# This type represents a RenderWare error specified by the
# ID of the plugin that the error was issued from (pluginID) and the error
# code itself (errorCode) (see API function \ref RwErrorGet).
# \param pluginID The ID of the plugin that issued the error.
# \param errorCode A value representing the error code.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwError:
    self.pluginID: "RwInt32" = None
    /**< Internal Use */
    self.errorCode: "RwInt32" = None
    /**< Internal Use */

RWECODE = lambda a,b: a,

# common errors have the MSB set

class RwErrorCodeCommon(IntEnum):
    E_RW_NOERROR = (int)0x80000000
    from errcom.def import *  # noqa: F403 (it is fine)
    E_RW_LASTERROR = RWFORCEENUMSIZEINT
RwErrorCodeCommon = enum RwErrorCodeCommon

# #undef RWECODE

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    extern RwError *RwErrorGet(RwError *code)
    extern RwError *RwErrorSet(RwError *code)
    extern RwInt32 _rwerror(RwInt32 code, ...)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/badebug.h ---

#
# Global Types

#
# \ingroup rwdebug
# RwDebugType
# This type represents the different types of debug and
# trace messages that can be sent to the currently installed debug handler
# (see API function \ref RwDebugSendMessage)
class RwDebugType(IntEnum):
    rwNADEBUGTYPE = 0
    /**<Invalid */ = auto()
    rwDEBUGASSERT = auto()
    /**<Send an assert message */ = auto()
    rwDEBUGERROR = auto()
    /**<Send an error message */ = auto()
    rwDEBUGMESSAGE = auto()
    /**<Send an informational message */ = auto()
    rwDEBUGTRACE = auto()
    /**<Send a trace message */ = auto()
    rwDEBUGTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwDebugType = enum RwDebugType

#
# \ingroup rwdebug
# \ref RwDebugHandler
# This type represents the
# function called from \ref RwDebugSendMessage for sending a message to the
# RenderWare debug stream.
#
# \param  type   Type of debug message (assert, error, etc.).
#
# \param  string   Pointer to a string containing the error
# message.
#
# \see RwDebugSetHandler
# typedef void        (*RwDebugHandler) (RwDebugType type,  const RwChar * string)

# #ifdef RWDEBUG

RwDebugSendMessage = lambda type, funcName, message: None
_rwDebugSendMessage(type, \ RWSTRING(__FILE__), \ __LINE__, \ funcName, \ message)

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Setting the debug message handler
    extern RwDebugHandler RwDebugSetHandler(RwDebugHandler handler)
    extern void RwDebugSetTraceState(RwBool state)

    extern void _rwDebugSendMessage(RwDebugType type, const RwChar * file, const RwInt32 line, const RwChar * funcName, const RwChar * message)

    # Sending a message
    extern RwChar *_rwdberrcommon(RwInt32 code, ...)

    # #if (!defined(DOXYGEN))
    # Doxy doesn't appear to like the __RWFORMAT__ attribute
    extern RwChar *_rwdbsprintf(const RwChar * format, ...) __RWFORMAT__(printf, 1, 2)
    # #endif /* (!defined(DOXYGEN)) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #else /* RWDEBUG */

RwDebugSetHandler = lambda handler: None
RwDebugSetTraceState = lambda state: None
RwDebugSendMessage = lambda type, funcName, message: None

# #if (!defined(RWREGSETDEBUGTRACE))
RWREGSETDEBUGTRACE = lambda _name: /* No op */
# #endif /* (!defined(RWREGSETDEBUGTRACE)) */

# #endif /* RWDEBUG */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/balibtyp.h ---
# Finding MSBs

RWBYTEFINDMSB = lambda a: None
(_rwMsbBit[(a)]-1)

RWWORDFINDMSB = lambda a: None
(((a)&0xff00)?RWBYTEFINDMSB((a)>>8)+8: RWBYTEFINDMSB(a))

RWLONGFINDMSB = lambda a: None
(((a)&0xffff0000)?RWWORDFINDMSB((a)>>16)+16: RWWORDFINDMSB(a))

#
# Defines

# macros used to access plugin data in objects
RWPLUGINOFFSET = lambda _type, _base, _offset: None
(((_base) + (_offset)))

RWPLUGINOFFSETCONST = lambda _type, _base, _offset: None
(((_base) + (_offset)))

# macro used to access global data structure (the root type is RwGlobals)
RWSRCGLOBAL = lambda variable: None
((RwEngineInstance).variable)

RWASSERTISTYPE = lambda _f, _t: None
def RWASSERT(type==(_t)):

    #
    # Global Types

    class RwEngineStatus(IntEnum):
        rwENGINESTATUSIDLE = 0
        /* This needs to be zero */ = auto()
        rwENGINESTATUSINITED = 1
        rwENGINESTATUSOPENED = 2
        rwENGINESTATUSSTARTED = 3
        rwENGINESTATUSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwEngineStatus = enum RwEngineStatus

RwGlobals = struct RwGlobals

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwGlobals:
    # #ifdef RWDEBUG
    self.debugFunction: "RwDebugHandler" = None
    /* debug string handler */
    self.debugStackDepth: "RwInt32" = None
    /* current depth of function stack */
    self.debugTrace: "RwBool" = None
    /* is function tracing enabled */
    # #endif

    # Current entities
    self.curCamera: "void" = None
    /* Current camera */
    self.curWorld: "void" = None
    /* Current World */

    # Checking counters
    self.renderFrame: "RwUInt16" = None
    /* Camera display count */
    self.lightFrame: "RwUInt16" = None
    /* Used to ensure each light is applied only once. */
    self.pad = [None] * 2  # was RwUInt16[2]
    /* Longword align it again */

    # For the currently accessed device
    self.dOpenDevice: "RwDevice" = None

    # Standard renderers and functions
    self.stdFunc = [None] * rwSTANDARDNUMOFSTANDARD  # was RwStandardFunc[rwSTANDARDNUMOFSTANDARD]

    # All of the frames which have been updated
    self.dirtyFrameList: "RwLinkList" = None

    # The string functions
    self.stringFuncs: "RwStringFunctions" = None

    # The memory allocation functions
    self.memoryFuncs: "RwMemoryFunctions" = None
    # #ifdef RWDEBUG
    self.freeListExtraDebug: "RwBool" = None
    # #endif /* RWDEBUG */

    # virtual memory alloc/free functions
    self.memoryAlloc: "RwMemoryAllocFn" = None
    self.memoryFree: "RwMemoryFreeFn" = None

    self.metrics: "RwMetrics" = None

    # Debug log function
    def void(self, char): ...

    # Current engine status
    self.engineStatus: "RwEngineStatus" = None

    # Resource arena init size.
    self.resArenaInitSize: "RwUInt32" = None

RwModuleInfo = struct RwModuleInfo
@dataclass  # was a struct
class RwModuleInfo:
    self.globalsOffset: "RwInt32" = None
    self.numInstances: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */



#
# Program wide globals

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # #ifdef RWGLOBALSIZE
    ourGlobals = [None] * RWGLOBALSIZE / len(RwUInt32)  # was RwUInt32[RWGLOBALSIZE / sizeof(RwUInt32)]
    RwEngineInstance = ourGlobals
    # #else /* RWGLOBALSIZE */

    # #ifdef _RWDLL
    __declspecextern void *RwEngineInstance
    # #else
    RwEngineInstance: "void" = None
    # #endif

    # #endif /* RWGLOBALSIZE */

    # #if defined(_RWDLL)
    __declspecextern RwInt8 _rwMsbBit[]
    # #else /* defined(_RWDLL) */
    _rwMsbBit = [None] * 0  # was RwInt8[]
    # #endif /* defined(_RWDLL) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/baresour.h ---

RWRESOURCESGLOBAL = lambda var: (RWPLUGINOFFSET(rwResourcesGlobals,
RwEngineInstance, resourcesModule.globalsOffset).var)
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwresources
# \struct RwResEntry
# RwResEntry object. Instanced data block in resources arena.
# This should be considered an opaque
# type. Use the RwResEntry API functions to access.
# #endif /* RWADOXYGENEXTERNAL */
RwResEntry = struct RwResEntry

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwresources
# \ref RwResEntryDestroyNotify type represents the function
# called from \ref RwResourcesFreeResEntry (and indirectly from
# \ref RwResourcesEmptyArena) immediately before the memory used by the
# specified resources entry is released.
#
# \param  resEntry   Pointer to the instanced data.
# #endif /* RWADOXYGENEXTERNAL */
# typedef void        (*RwResEntryDestroyNotify) (RwResEntry * resEntry)

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwResEntry:
    self.link: "RwLLLink" = None
    /* Node in the list of resource elements */
    self.size: "RwInt32" = None
    /* Size of self node */
    self.owner: "void" = None
    /* Owner of self node */
    RwResEntry **ownerRef; /* Pointer to pointer to self (enables de-alloc) */
    self.destroyNotify: "RwResEntryDestroyNotify" = None
    /* This is called right before destruction */
# #endif /* (!defined(DOXYGEN)) */

rwResources = struct rwResources

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rwResources:
    self.maxSize: "RwInt32" = None
    self.currentSize: "RwInt32" = None
    self.reusageSize: "RwInt32" = None

    self.memHeap: "void" = None

    self.entriesA: "RwLinkList" = None
    self.entriesB: "RwLinkList" = None

    self.freeEntries: "RwLinkList" = None
    self.usedEntries: "RwLinkList" = None


rwResourcesGlobals = struct rwResourcesGlobals
@dataclass  # was a struct
class rwResourcesGlobals:
    self.res: "rwResources" = None
# #endif /* (!defined(DOXYGEN)) */


# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Setting the resources arena size
    extern RwBool RwResourcesSetArenaSize(RwUInt32 size)
    extern RwInt32 RwResourcesGetArenaSize(void)
    extern RwInt32 RwResourcesGetArenaUsage(void)
    extern RwBool RwResourcesEmptyArena(void)

    # Allocate
    extern RwResEntry *RwResourcesAllocateResEntry(void *owner, RwResEntry **ownerRef, RwInt32 size, RwResEntryDestroyNotify destroyNotify)
    # Deallocate
    extern RwBool RwResourcesFreeResEntry(RwResEntry * entry)
    # Mark all as unused
    extern void _rwResourcesPurge(void)
    # #if ((defined(RWDEBUG)) || (defined(RWSUPPRESSINLINE)))
    # Mark as used
    extern RwResEntry *RwResourcesUseResEntry(RwResEntry * entry)
    # #endif /* ((defined(RWDEBUG)) || (defined(RWSUPPRESSINLINE))) */

    resourcesModule: "RwModuleInfo" = None


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #if ((!defined(RWDEBUG)) && (!defined(RWSUPPRESSINLINE)))
RwResourcesUseResEntry = lambda _ntry: None
((((_ntry).link.next)? \ (rwLinkListRemoveLLLink(&((_ntry).link)), \ rwLinkListAddLLLink(RWRESOURCESGLOBAL(res.usedEntries), \ &((_ntry).link))): \ None), \ (_ntry))
# #endif /* ((!defined(RWDEBUG)) && (!defined(RWSUPPRESSINLINE))) */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/bacolor.h ---
#
# Global Types

# #ifndef RWADOXYGENEXTERNAL
RwRGBAReal = struct RwRGBAReal
#
# \ingroup rwrgba
# \struct RwRGBAReal
# This structure represents an RGBA color which has
# components specified as real values.
#
# A color component of an RwRGBA with the value 255 generally corresponds
# to the associated component in an RwRGBAReal with the value 1.0f.
# However, any values can be substituted to denormalize/normalize
# RwRGBAReal and create different effects. For example, while light colors
# are expressed as normalized RGBA, interesting effects can be gained using
# larger values.
#
# It should also be noted that a color component of an RwRGBA with the
# value 0 generally corresponds to the associcated component in an
# RwRGBAReal with the value 0.0.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwRGBAReal:
    self.red: "RwReal" = None
    /**< red component */
    self.green: "RwReal" = None
    /**< green component */
    self.blue: "RwReal" = None
    /**< blue component */
    self.alpha: "RwReal" = None
    /**< alpha component */

# #if (!defined(RwRGBARealAssign))
RwRGBARealAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwRGBARealAssign)) */

RwRGBA = struct RwRGBA
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrgba
# \struct RwRGBA
# This structure represents an RGBA color
# which has integer components specified in the range 0 to 255.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwRGBA:
    self.red: "RwUInt8" = None
    /**< red component */
    self.green: "RwUInt8" = None
    /**< green component */
    self.blue: "RwUInt8" = None
    /**< blue component */
    self.alpha: "RwUInt8" = None
    /**< alpha component */

# #if (!defined(RwRGBAAssign))
RwRGBAAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwRGBAAssign)) */

RwRGBARealAddMacro = lambda o,a,b: None
MACRO_START \
{ \
(o).red = (((a).red) + ( (b).red)); \
(o).green = (((a).green) + ( (b).green)); \
(o).blue = (((a).blue) + ( (b).blue)); \
(o).alpha = (((a).alpha) + ( (b).alpha)); \
\
MACRO_STOP

RwRGBARealSubMacro = lambda o,a,b: None
MACRO_START \
{ \
(o).red = (((a).red) - ( (b).red)); \
(o).green = (((a).green) - ( (b).green)); \
(o).blue = (((a).blue) - ( (b).blue)); \
(o).alpha = (((a).alpha) - ( (b).alpha)); \
\
MACRO_STOP

RwRGBARealScaleMacro = lambda o,a,scale: None
MACRO_START \
{ \
(o).red = (((a).red) * ( scale)); \
(o).green = (((a).green) * ( scale)); \
(o).blue = (((a).blue) * ( scale)); \
(o).alpha = (((a).alpha) * ( scale)); \
\
MACRO_STOP

# Conversion macros
RwRGBAFromRwRGBARealMacro = lambda o, i: None
MACRO_START \
{ \
quantize: "RwInt32" = None
\
\
quantize = RwInt32FromRealMacro( ((i).red * (RwReal)255.0) \ + (RwReal)0.5 ); \
(o).red = quantize; \
quantize = RwInt32FromRealMacro( ((i).green * (RwReal)255.0) \ + (RwReal)0.5 ); \
(o).green = quantize; \
quantize = RwInt32FromRealMacro( ((i).blue * (RwReal)255.0) \ + (RwReal)0.5 ); \
(o).blue = quantize; \
quantize = RwInt32FromRealMacro( ((i).alpha * (RwReal)255.0) \ + (RwReal)0.5 ); \
(o).alpha = quantize; \
\
\
MACRO_STOP

RwRGBARealFromRwRGBAMacro = lambda o, i: None
MACRO_START \
{ \
(o).red = \
(((((i).red))) * ( ((1.0/255.0)))); \
(o).green = \
(((((i).green))) * ( ((1.0/255.0)))); \
(o).blue = \
(((((i).blue))) * ( ((1.0/255.0)))); \
(o).alpha = \
(((((i).alpha))) * ( ((1.0/255.0)))); \
\
MACRO_STOP

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    # #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))

    RwRGBARealAdd = lambda o,a,b: None
    def RwRGBARealAddMacro(o, a, b):

        RwRGBARealSub = lambda o,a,b: None
        def RwRGBARealSubMacro(o, a, b):

            RwRGBARealScale = lambda o,a,scale: None
            def RwRGBARealScaleMacro(o, a, scale):

                RwRGBAFromRwRGBAReal = lambda o, i: None
                def RwRGBAFromRwRGBARealMacro(o, i):

                    RwRGBARealFromRwRGBA = lambda o, i: None
                    def RwRGBARealFromRwRGBAMacro(o, i):

                        # #else /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

                        # Function versions for debug
                        extern void RwRGBARealAdd(RwRGBAReal *result, const RwRGBAReal *source1, const RwRGBAReal *source2)

    extern void RwRGBARealSub(RwRGBAReal *result, const RwRGBAReal *source1, const RwRGBAReal *source2)

    extern void RwRGBARealScale(RwRGBAReal *result, const RwRGBAReal *source, RwReal scalar)

    extern void RwRGBAFromRwRGBAReal(RwRGBA *result, const RwRGBAReal *source)

    extern void RwRGBARealFromRwRGBA(RwRGBAReal *result, RwRGBA *source)

    # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/babinmtx.h ---

#
# Global types

# Matrix stream format
RwMatrixChunkInfo = struct rwStreamMatrix
rwStreamMatrix = struct rwStreamMatrix
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rwStreamMatrix:
    self.right: "RwV3d" = None
    self.up: "RwV3d" = None
    self.at: "RwV3d" = None
    self.pos: "RwV3d" = None
    self.type: "RwInt32" = None
# #endif /* (!defined(DOXYGEN)) */


#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Matrix binary format
    extern RwUInt32 RwMatrixStreamGetSize(const RwMatrix * matrix)
    extern RwMatrix *RwMatrixStreamRead(RwStream * stream, RwMatrix * matrix)
    extern const RwMatrix *RwMatrixStreamWrite(const RwMatrix * matrix, RwStream * stream)
    extern RwMatrixChunkInfo *RwMatrixChunkInfoRead(RwStream * stream, RwMatrixChunkInfo * matrixChunkInfo, RwInt32 * bytesRead)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# --- Automatically derived from: C:/RW/Graphics/rwsdk/src/plcore/babinary.h ---
#
# Defines
# #ifndef rwCHUNKHEADERSIZE
rwCHUNKHEADERSIZE = (len(RwUInt32)*3)
# #endif /* rwCHUNKHEADERSIZE */

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE) || defined(rwBIGENDIAN))
# Binary Portability Functions/Macros
RwMemLittleEndian16 = lambda _m, _s: (_m)
RwMemLittleEndian32 = lambda _m, _s: (_m)
RwMemNative16 = lambda _m, _s: (_m)
RwMemNative32 = lambda _m, _s: (_m)
# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE) || defined(rwBIGENDIAN)) */

# #if (!defined(RWFLOAT32FROMREAL))
RwMemRealToFloat32 = lambda _m, _s: (_m)
# #endif /* (!defined(RWFLOAT32FROMREAL)) */

# #if (!defined(RWREALFROMFLOAT32))
RwMemFloat32ToReal = lambda _m, _s: (_m)
# #endif /* (!defined(RWREALFROMFLOAT32)) */

# Compatibility macro
RwStreamWriteInt = lambda _stream, _ints, _numBytes: None
def RwStreamWriteInt32(_stream, _ints, _numBytes):

    RwStreamReadInt = lambda _stream, _ints, _numBytes: None
    def RwStreamReadInt32(_stream, _ints, _numBytes):

        RwMemLittleEndian = lambda _mem, _size: None
        def RwMemLittleEndian32(_mem, _size):

            RwMemNative = lambda _mem, _size: None
            def RwMemNative32(_mem, _size):

                #
                # Global Types

                RwChunkHeaderInfo = struct RwChunkHeaderInfo
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwstream
# \struct RwChunkHeaderInfo
# Holds data for a chunk header read from a
# stream with \ref RwStreamReadChunkHeaderInfo.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwChunkHeaderInfo:
    self.type: "RwUInt32" = None
    /**< chunk ID - see \ref RwStreamFindChunk */
    self.length: "RwUInt32" = None
    /**< length of the chunk data in bytes */
    self.version: "RwUInt32" = None
    /**< version of the chunk data.
    * See \ref RwEngineGetVersion. */
    self.buildNum: "RwUInt32" = None
    /**< build number of the RenderWare libraries
    * previously used to stream out the data */
    self.isComplex: "RwBool" = None
    /**< Internal Use */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Chunk header stuff
    extern RwBool RwStreamFindChunk(RwStream *stream, RwUInt32 type, RwUInt32 *lengthOut, RwUInt32 *versionOut)

    RwStreamWriteChunkHeader = lambda stream, type, size: None
    _rwStreamWriteVersionedChunkHeader( \ stream, type, size, rwLIBRARYCURRENTVERSION, RWBUILDNUMBER)

    extern RwStream *_rwStreamWriteVersionedChunkHeader(RwStream *stream, RwInt32 type, RwInt32 size, RwUInt32 version, RwUInt32 buildNum)

    extern RwStream *RwStreamWriteReal(RwStream *stream, const RwReal *reals, RwUInt32 numBytes)
    extern RwStream *RwStreamWriteInt32(RwStream *stream, const RwInt32 *ints, RwUInt32 numBytes)
    extern RwStream *RwStreamWriteInt16(RwStream *stream, const RwInt16 *ints, RwUInt32 numBytes)

    extern RwStream *RwStreamReadReal(RwStream *stream, RwReal *reals, RwUInt32 numBytes)
    extern RwStream *RwStreamReadInt32(RwStream *stream, RwInt32 *ints, RwUInt32 numBytes)
    extern RwStream *RwStreamReadInt16(RwStream *stream, RwInt16 *ints, RwUInt32 numBytes)

    # Binary Portability Functions
    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE) || defined(rwBIGENDIAN))
    extern void *RwMemLittleEndian16(void *mem, RwUInt32 size)
    extern void *RwMemLittleEndian32(void *mem, RwUInt32 size)
    extern void *RwMemNative16(void *mem, RwUInt32 size)
    extern void *RwMemNative32(void *mem, RwUInt32 size)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE) || defined(rwBIGENDIAN)) */

    # #if (defined(RWFLOAT32FROMREAL))
    extern void *RwMemRealToFloat32(void *mem, RwUInt32 size)
    # #endif /* (defined(RWFLOAT32FROMREAL)) */

    # #if (defined(RWREALFROMFLOAT32))
    extern void *RwMemFloat32ToReal(void *mem, RwUInt32 size)
    # #else
    # #endif /* (defined(RWREALFROMFLOAT32)) */

    extern RwStream *
    RwStreamReadChunkHeaderInfo(RwStream *stream, RwChunkHeaderInfo *chunkHeaderInfo)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #ifndef THREADSAFE_CHECK_ISCALLEDMAIN
THREADSAFE_CHECK_ISCALLEDMAIN = lambda : None
# #endif

# #ifndef CS_INITLOCK
CS_INITLOCK = lambda p,t: // No Op
# #endif
# #ifndef CS_LOCK
CS_LOCK = lambda p,t: // No Op
# #endif
# #ifndef CS_UNLOCK
CS_UNLOCK = lambda p,t: // No Op
# #endif
# #ifndef CS_DELLOCK
CS_DELLOCK = lambda p,t: // No Op
# #endif

CS_MASTERFREELIST_INITLOCK = lambda : // No Op
CS_MASTERFREELIST_LOCK = lambda : // No Op
CS_MASTERFREELIST_UNLOCK = lambda : // No Op
CS_MASTERFREELIST_DELLOCK = lambda : // No Op
CS_FREELIST_INITLOCK = lambda p: // No Op
CS_FREELIST_LOCK = lambda p: // No Op
CS_FREELIST_UNLOCK = lambda p: // No Op
CS_FREELIST_DELLOCK = lambda p: // No Op
CS_FRAME_INITLOCK = lambda : // No Op
CS_FRAME_LOCK = lambda : // No Op
CS_FRAME_UNLOCK = lambda : // No Op
CS_FRAME_DELLOCK = lambda : // No Op
CS_TEXTURE_INITLOCK = lambda : // No Op
CS_TEXTURE_LOCK = lambda : // No Op
CS_TEXTURE_UNLOCK = lambda : // No Op
CS_TEXTURE_DELLOCK = lambda : // No Op
CS_RESARENA_INITLOCK = lambda : // No Op
CS_RESARENA_LOCK = lambda : // No Op
CS_RESARENA_UNLOCK = lambda : // No Op
CS_RESARENA_DELLOCK = lambda : // No Op
CS_CLUMP_INITLOCK = lambda p: // No Op
CS_CLUMP_LOCK = lambda p: // No Op
CS_CLUMP_UNLOCK = lambda p: // No Op
CS_CLUMP_DELLOCK = lambda p: // No Op
CS_GEOMETRY_INITLOCK = lambda p: // No Op
CS_GEOMETRY_LOCK = lambda p: // No Op
CS_GEOMETRY_UNLOCK = lambda p: // No Op
CS_GEOMETRY_DELLOCK = lambda p: // No Op
CS_GLOBAL_GEOMETRY_INITLOCK = lambda : // No Op
CS_GLOBAL_GEOMETRY_LOCK = lambda : // No Op
CS_GLOBAL_GEOMETRY_UNLOCK = lambda : // No Op
CS_GLOBAL_GEOMETRY_DELLOCK = lambda : // No Op
CS_RESENTRYHEADER_INITLOCK = lambda p: // No Op
CS_RESENTRYHEADER_LOCK = lambda p: // No Op
CS_RESENTRYHEADER_UNLOCK = lambda p: // No Op
CS_RESENTRYHEADER_DELLOCK = lambda p: // No Op
CS_FSMANAGER_INITLOCK = lambda p: // No Op
CS_FSMANAGER_LOCK = lambda p: // No Op
CS_FSMANAGER_UNLOCK = lambda p: // No Op
CS_FSMANAGER_DELLOCK = lambda p: // No Op
CS_ATOMIC_INITLOCK = lambda : // No Op
CS_ATOMIC_LOCK = lambda : // No Op
CS_ATOMIC_UNLOCK = lambda : // No Op
CS_ATOMIC_DELLOCK = lambda : // No Op

# #endif /* RWPLCORE_H */
