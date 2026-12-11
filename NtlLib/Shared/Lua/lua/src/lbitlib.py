# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lbitlib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lbitlib.c` (231 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lbitlib.c,v 1.28 2014/11/02 19:19:04 roberto Exp $
# Standard library for bitwise operations
# See Copyright Notice in lua.h

lbitlib_c = True
LUA_LIB = True

from lprefix import *  # noqa: F403 (it is fine)


from lua import *  # noqa: F403 (it is fine)

from lauxlib import *  # noqa: F403 (it is fine)
from lualib import *  # noqa: F403 (it is fine)


# #if defined(LUA_COMPAT_BITLIB)		/* { */  (preprocessor? i barely know her)


# number of bits to consider in a number
# #if !defined(LUA_NBITS)
LUA_NBITS = 32
# #endif


#
# a lua_Unsigned with its first LUA_NBITS bits equal to 1. (Shift must
# be made in two parts to avoid problems when LUA_NBITS is equal to the
# number of bits in a lua_Unsigned.)
ALLONES = (~(((~(lua_Unsigned)0) << (LUA_NBITS - 1)) << 1))


# macro to trim extra bits
trim = lambda x: ((x) & ALLONES)


# builds a number with 'n' ones (1 <= n <= LUA_NBITS)
mask = lambda n: (~((ALLONES << 1) << ((n) - 1)))



def andaux(L) -> "lua_Unsigned":
    int i, n = lua_gettop(L)
    r = ~(lua_Unsigned)0
    for i in range(1, n + 1):
        r &= luaL_checkunsigned(L, i)
    return trim(r)


def b_and(L) -> "int":
    r = andaux(L)
    lua_pushunsigned(L, r)
    return 1


def b_test(L) -> "int":
    r = andaux(L)
    lua_pushboolean(L, r != 0)
    return 1


def b_or(L) -> "int":
    int i, n = lua_gettop(L)
    r = 0
    for i in range(1, n + 1):
        r |= luaL_checkunsigned(L, i)
    lua_pushunsigned(L, trim(r))
    return 1


def b_xor(L) -> "int":
    int i, n = lua_gettop(L)
    r = 0
    for i in range(1, n + 1):
        r ^= luaL_checkunsigned(L, i)
    lua_pushunsigned(L, trim(r))
    return 1


def b_not(L) -> "int":
    r = ~luaL_checkunsigned(L, 1)
    lua_pushunsigned(L, trim(r))
    return 1


def b_shift(L, r, i) -> "int":
    if i < 0:
        { /* shift right? */
    i = -i
    r = trim(r)
    if i >= LUA_NBITS:
        r = 0
    else:
        r >>= i
else:
    { /* shift left */
if i >= LUA_NBITS:
    r = 0
else:
    r <<= i
r = trim(r)
lua_pushunsigned(L, r)
return 1


def b_lshift(L) -> "int":
    return b_shift(L, luaL_checkunsigned(L, 1), luaL_checkinteger(L, 2))


def b_rshift(L) -> "int":
    return b_shift(L, luaL_checkunsigned(L, 1), -luaL_checkinteger(L, 2))


def b_arshift(L) -> "int":
    r = luaL_checkunsigned(L, 1)
    i = luaL_checkinteger(L, 2)
    if i < 0 or not (r & ((lua_Unsigned)1 << (LUA_NBITS - 1))):
        return b_shift(L, r, -i)
    else:
        { /* arithmetic shift for 'negative' number */
    if i >= LUA_NBITS:
        r = ALLONES
    else:
        r = trim((r >> i) | ~(trim(~(lua_Unsigned)0) >> i)); /* add signal bit */
    lua_pushunsigned(L, r)
    return 1


def b_rot(L, d) -> "int":
    r = luaL_checkunsigned(L, 1)
    i = d & (LUA_NBITS - 1); /* i = d % NBITS */
    r = trim(r)
    if i != 0:
        /* avoid undefined shift of LUA_NBITS when i == 0 */
    r = (r << i) | (r >> (LUA_NBITS - i))
    lua_pushunsigned(L, trim(r))
    return 1


def b_lrot(L) -> "int":
    return b_rot(L, luaL_checkinteger(L, 2))


def b_rrot(L) -> "int":
    return b_rot(L, -luaL_checkinteger(L, 2))


#
# get field and width arguments for field-manipulation functions,
# checking whether they are valid.
# ('luaL_error' called without 'return' to avoid later warnings about
# 'width' being used uninitialized.)
def fieldargs(L, farg, width) -> "int":
    f = luaL_checkinteger(L, farg)
    w = luaL_optinteger(L, farg + 1, 1)
    luaL_argcheck(L, 0 <= f, farg, "field cannot be negative")
    luaL_argcheck(L, 0 < w, farg + 1, "width must be positive")
    if f + w > LUA_NBITS:
        luaL_error(L, "trying to access non-existent bits")
    *width = w
    return f


def b_extract(L) -> "int":
    w: "int" = None
    r = trim(luaL_checkunsigned(L, 1))
    f = fieldargs(L, 2, w)
    r = (r >> f) & mask(w)
    lua_pushunsigned(L, r)
    return 1


def b_replace(L) -> "int":
    w: "int" = None
    r = trim(luaL_checkunsigned(L, 1))
    v = luaL_checkunsigned(L, 2)
    f = fieldargs(L, 3, w)
    m = mask(w)
    v &= m
    /* erase bits outside given width */
    r = (r & ~(m << f)) | (v << f)
    lua_pushunsigned(L, r)
    return 1


bitlib = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]



def luaopen_bit32(L) -> "LUAMOD_API int":
    luaL_newlib(L, bitlib)
    return 1


# #else					/* }{ */


def luaopen_bit32(L) -> "LUAMOD_API int":
    return luaL_error(L, "library 'bit32' has been deprecated")

# #endif					/* } */
