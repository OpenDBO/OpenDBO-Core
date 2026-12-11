# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/llimits.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/llimits.h` (314 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: llimits.h,v 1.135 2015/06/09 14:21:00 roberto Exp $
# Limits, basic types, and some other 'installation-dependent' definitions
# See Copyright Notice in lua.h

# #ifndef llimits_h  (preprocessor? i barely know her)
llimits_h = True


import limits  # surely this is on PyPI
import stddef  # surely this is on PyPI


from lua import *  # noqa: F403 (it is fine)

#
# 'lu_mem' and 'l_mem' are unsigned/signed integers big enough to count
# the total memory used by Lua (in bytes). Usually, 'size_t' and
# 'ptrdiff_t' should work, but we use 'long' for 16-bit machines.
# #if defined(LUAI_MEM)		/* { external definitions? */
lu_mem = LUAI_UMEM
l_mem = LUAI_MEM
# #elif LUAI_BITSINT >= 32	/* }{ */
lu_mem = size_t
l_mem = ptrdiff_t
# #else  /* 16-bit ints */	/* }{ */
lu_mem = unsigned long
l_mem = long
# #endif				/* } */


# chars used as small naturals (so that 'char' is reserved for characters)
lu_byte = unsigned char


# maximum value for size_t
MAX_SIZET = ((~(size_t)0))

# maximum size visible for Lua (must be representable in a lua_Integer
MAX_SIZE = (len(size_t) < len(lua_Integer) ? MAX_SIZET
super().__init__()  # was a C++ initializer list: (size_t)(LUA_MAXINTEGER))


MAX_LUMEM = ((~(lu_mem)0))

MAX_LMEM = ((MAX_LUMEM >> 1))


MAX_INT = INT_MAX /* maximum value of an int */


#
# conversion of pointer to unsigned integer:
# this is for hashing only; there is no problem if the integer
# cannot hold the whole pointer value
point2uint = lambda p: (((p) & UINT_MAX))



# type to ensure maximum alignment
# #if defined(LUAI_USER_ALIGNMENT_T)
L_Umaxalign = LUAI_USER_ALIGNMENT_T
# #else
# typedef union
# #endif



# types of 'usual argument conversions' for lua_Number and lua_Integer
l_uacNumber = LUAI_UACNUMBER
l_uacInt = LUAI_UACINT


# internal assertions for in-house debugging
# #if defined(lua_assert)
check_exp = lambda c,e: (lua_assert(c), (e))
# to avoid problems with conditions too long
lua_longassert = lambda c: { if (not (c)) lua_assert(0); }
# #else
lua_assert = lambda c: ((void)0)
check_exp = lambda c,e: (e)
lua_longassert = lambda c: ((void)0)
# #endif

#
# assertion for checking API calls
# #if !defined(luai_apicheck)
luai_apicheck = lambda l,e: lua_assert(e)
# #endif

api_check = lambda l,e,msg: luai_apicheck(l,(e) and msg)


# macro to avoid warnings about unused variables
# #if !defined(UNUSED)
UNUSED = lambda x: ((x))
# #endif


# type casts (a macro highlights casts in the code)
cast = lambda t, exp: ((exp))

cast_void = lambda i: cast(void, (i))
cast_byte = lambda i: cast(lu_byte, (i))
cast_num = lambda i: cast(lua_Number, (i))
cast_int = lambda i: cast(int, (i))
cast_uchar = lambda i: cast(unsigned char, (i))


# cast a signed lua_Integer to lua_Unsigned
# #if !defined(l_castS2U)
l_castS2U = lambda i: ((i))
# #endif

#
# cast a lua_Unsigned to a signed lua_Integer; this cast is
# not strict ISO C, but two-complement architectures should
# work fine.
# #if !defined(l_castU2S)
l_castU2S = lambda i: ((i))
# #endif


#
# non-return type
# #if defined(__GNUC__)
l_noret = void __attribute__((noreturn))
# #elif defined(_MSC_VER) && _MSC_VER >= 1200
l_noret = void __declspec(noreturn)
# #else
l_noret = void
# #endif



#
# maximum depth for nested C calls and syntactical nested non-terminals
# in a program. (Value must fit in an unsigned short int.)
# #if !defined(LUAI_MAXCCALLS)
LUAI_MAXCCALLS = 200
# #endif



#
# type for virtual-machine instructions;
# must be an unsigned with (at least) 4 bytes (see details in lopcodes.h)
# #if LUAI_BITSINT >= 32
Instruction = unsigned int
# #else
Instruction = unsigned long
# #endif



#
# Maximum length for short strings, that is, strings that are
# internalized. (Cannot be smaller than reserved words or tags for
# metamethods, as these strings must be internalized;
# #("function") = 8, #("__newindex") = 10.)
# #if !defined(LUAI_MAXSHORTLEN)
LUAI_MAXSHORTLEN = 40
# #endif


#
# Initial size for the string table (must be power of 2).
# The Lua core alone registers ~50 strings (reserved words +
# metaevent keys + a few others). Libraries would typically add
# a few dozens more.
# #if !defined(MINSTRTABSIZE)
MINSTRTABSIZE = 128
# #endif


#
# Size of cache for strings in the API (better be a prime)
# #if !defined(STRCACHE_SIZE)
STRCACHE_SIZE = 127
# #endif


# minimum size for string buffer
# #if !defined(LUA_MINBUFFER)
LUA_MINBUFFER = 32
# #endif


#
# macros that are executed whenether program enters the Lua core
# ('lua_lock') and leaves the core ('lua_unlock')
# #if !defined(lua_lock)
lua_lock = lambda L: ((void) 0)
lua_unlock = lambda L: ((void) 0)
# #endif

#
# macro executed during Lua functions at points where the
# function can yield.
# #if !defined(luai_threadyield)
luai_threadyield = lambda L: {lua_unlock(L); lua_lock(L);}
# #endif


#
# these macros allow user-specific actions on threads when you defined
# LUAI_EXTRASPACE and need to do something extra when a thread is
# created/deleted/resumed/yielded.
# #if !defined(luai_userstateopen)
luai_userstateopen = lambda L: (L)
# #endif

# #if !defined(luai_userstateclose)
luai_userstateclose = lambda L: (L)
# #endif

# #if !defined(luai_userstatethread)
luai_userstatethread = lambda L,L1: (L)
# #endif

# #if !defined(luai_userstatefree)
luai_userstatefree = lambda L,L1: (L)
# #endif

# #if !defined(luai_userstateresume)
luai_userstateresume = lambda L,n: (L)
# #endif

# #if !defined(luai_userstateyield)
luai_userstateyield = lambda L,n: (L)
# #endif



#
# The luai_num* macros define the primitive operations over numbers.

# floor division (defined as 'floor(a/b)')
# #if !defined(luai_numidiv)
luai_numidiv = lambda L,a,b: (L, l_floor(luai_numdiv(L,a,b)))
# #endif

# float division
# #if !defined(luai_numdiv)
luai_numdiv = lambda L,a,b: ((a)/(b))
# #endif

#
# modulo: defined as 'a - floor(a/b)*b'; this definition gives NaN when
# 'b' is huge, but the result should be 'a'. 'fmod' gives the result of
# 'a - trunc(a/b)*b', and therefore must be corrected when 'trunc(a/b)
# ~= floor(a/b)'. That happens when the division has a non-integer
# negative result, which is equivalent to the test below.
# #if !defined(luai_nummod)
luai_nummod = lambda L,a,b,m: None
# #endif

# exponentiation
# #if !defined(luai_numpow)
luai_numpow = lambda L,a,b: (L, l_mathop(a,b))
# #endif

# the others are quite standard operations
# #if !defined(luai_numadd)
luai_numadd = lambda L,a,b: ((a)+(b))
luai_numsub = lambda L,a,b: ((a)-(b))
luai_nummul = lambda L,a,b: ((a)*(b))
luai_numunm = lambda L,a: (-(a))
luai_numeq = lambda a,b: ((a)==(b))
luai_numlt = lambda a,b: ((a)<(b))
luai_numle = lambda a,b: ((a)<=(b))
luai_numisnan = lambda a: (not luai_numeq((a), (a)))
# #endif





#
# macro to control inclusion of some hard tests on stack reallocation
# #if !defined(HARDSTACKTESTS)
condmovestack = lambda L: ((void)0)
# #else
# realloc stack keeping its size
condmovestack = lambda L: luaD_reallocstack((L), (L).stacksize)
# #endif

# #if !defined(HARDMEMTESTS)
condchangemem = lambda L: condmovestack(L)
# #else
condchangemem = lambda L: None
((not (G(L).gcrunning) or (luaC_fullgc(L, 0), 1)))
# #endif

# #endif
