# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lmathlib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lmathlib.c` (408 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lmathlib.c,v 1.115 2015/03/12 14:04:04 roberto Exp $
# Standard mathematical library
# See Copyright Notice in lua.h

lmathlib_c = True
LUA_LIB = True

from lprefix import *  # noqa: F403 (it is fine)


import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lauxlib import *  # noqa: F403 (it is fine)
from lualib import *  # noqa: F403 (it is fine)


# #undef PI
PI = (l_mathop(3.141592653589793238462643383279502884))


# #if !defined(l_rand)		/* { */  (preprocessor? i barely know her)
# #if defined(LUA_USE_POSIX)
l_rand = lambda : random()
l_srand = lambda x: srandom(x)
L_RANDMAX = 2147483647 /* (2^31 - 1), following POSIX */
# #else
l_rand = lambda : rand()
l_srand = lambda x: srand(x)
L_RANDMAX = RAND_MAX
# #endif
# #endif				/* } */


def math_abs(L) -> "int":
    if lua_isinteger(L, 1):
        n = lua_tointeger(L, 1)
        if n < 0:
            n = (0 - n)
        lua_pushinteger(L, n)
    else:
        lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_sin(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_cos(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_tan(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_asin(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_acos(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_atan(L) -> "int":
    y = luaL_checknumber(L, 1)
    x = luaL_optnumber(L, 2, 1)
    lua_pushnumber(L, l_mathop(y, x))
    return 1


def math_toint(L) -> "int":
    valid: "int" = None
    n = lua_tointegerx(L, 1, valid)
    if valid:
        lua_pushinteger(L, n)
    else:
        luaL_checkany(L, 1)
        lua_pushnil(L); /* value is not convertible to integer */
    return 1


def pushnumint(L, d) -> None:
    n: "lua_Integer" = None
    if lua_numbertointeger(d, n):
        /* does 'd' fit in an integer? */
    lua_pushinteger(L, n); /* result is integer */
    else:
        lua_pushnumber(L, d); /* result is float */


def math_floor(L) -> "int":
    if lua_isinteger(L, 1):
        lua_settop(L, 1); /* integer is its own floor */
    else:
        d = l_mathop(luaL_checknumber(L, 1))
        pushnumint(L, d)
    return 1


def math_ceil(L) -> "int":
    if lua_isinteger(L, 1):
        lua_settop(L, 1); /* integer is its own ceil */
    else:
        d = l_mathop(luaL_checknumber(L, 1))
        pushnumint(L, d)
    return 1


def math_fmod(L) -> "int":
    if lua_isinteger(L, 1) and lua_isinteger(L, 2):
        d = lua_tointeger(L, 2)
        if d + 1 <= 1:
            { /* special cases: -1 or 0 */
        luaL_argcheck(L, d != 0, 2, "zero")
        lua_pushinteger(L, 0); /* avoid overflow with 0x80000... / -1 */
    else:
        lua_pushinteger(L, lua_tointeger(L, 1) % d)
else:
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1), luaL_checknumber(L, 2)))
return 1


#
# next function does not use 'modf', avoiding problems with 'double*'
# (which is not compatible with 'float*') when lua_Number is not
# 'double'.
def math_modf(L) -> "int":
    if lua_isinteger(L ,1):
        lua_settop(L, 1); /* number is its own integer part */
        lua_pushnumber(L, 0); /* no fractional part */
    else:
        n = luaL_checknumber(L, 1)
        # integer part (rounds toward zero)
        ip = (n < 0) ? l_mathop(n) : l_mathop(n)
        pushnumint(L, ip)
        # fractional part (test needed for inf/-inf)
        lua_pushnumber(L, (n == ip) ? l_mathop(0.0) : (n - ip))
    return 2


def math_sqrt(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1


def math_ult(L) -> "int":
    a = luaL_checkinteger(L, 1)
    b = luaL_checkinteger(L, 2)
    lua_pushboolean(L, a < b)
    return 1

def math_log(L) -> "int":
    x = luaL_checknumber(L, 1)
    res: "lua_Number" = None
    if lua_isnoneornil(L, 2):
        res = l_mathop(x)
    else:
        base = luaL_checknumber(L, 2)
        # #if !defined(LUA_USE_C89)
        if base == 2.0:
            res = l_mathop(x)
            else
        # #endif
        if base == 10.0:
            res = l_mathop(x)
        else:
            res = l_mathop(x)/l_mathop(base)
    lua_pushnumber(L, res)
    return 1

def math_exp(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_deg(L) -> "int":
    lua_pushnumber(L, luaL_checknumber(L, 1) * (l_mathop(180.0) / PI))
    return 1

def math_rad(L) -> "int":
    lua_pushnumber(L, luaL_checknumber(L, 1) * (PI / l_mathop(180.0)))
    return 1


def math_min(L) -> "int":
    n = lua_gettop(L); /* number of arguments */
    imin = 1
    /* index of current minimum value */
    i: "int" = None
    luaL_argcheck(L, n >= 1, 1, "value expected")
    for i in range(2, n + 1):
        if lua_compare(L, i, imin, LUA_OPLT):
            imin = i
    lua_pushvalue(L, imin)
    return 1


def math_max(L) -> "int":
    n = lua_gettop(L); /* number of arguments */
    imax = 1
    /* index of current maximum value */
    i: "int" = None
    luaL_argcheck(L, n >= 1, 1, "value expected")
    for i in range(2, n + 1):
        if lua_compare(L, imax, i, LUA_OPLT):
            imax = i
    lua_pushvalue(L, imax)
    return 1

#
# This function uses 'double' (instead of 'lua_Number') to ensure that
# all bits from 'l_rand' can be represented, and that 'RANDMAX + 1.0'
# will keep full precision (ensuring that 'r' is always less than 1.0.)
def math_random(L) -> "int":
    lua_Integer low, up
    r = l_rand() * (1.0 / (L_RANDMAX + 1.0))
    match lua_gettop(L):
        { /* check number of arguments */
    case 0:
        { /* no arguments */
    lua_pushnumber(L, r); /* Number between 0 and 1 */
    return 1
case 1:
    { /* only upper limit */
low = 1
up = luaL_checkinteger(L, 1)
break
case 2:
    { /* lower and upper limits */
low = luaL_checkinteger(L, 1)
up = luaL_checkinteger(L, 2)
break
case _:
    return luaL_error(L, "wrong number of arguments")
# random integer in the interval [low, up]
luaL_argcheck(L, low <= up, 1, "interval is empty")
luaL_argcheck(L, low >= 0 or up <= LUA_MAXINTEGER + low, 1, "interval too large")
r *= (up - low) + 1.0
lua_pushinteger(L, r + low)
return 1


def math_randomseed(L) -> "int":
    l_srand(luaL_checknumber(L, 1))
    rand(); /* discard first value to avoid undesirable correlations */
    return 0


def math_type(L) -> "int":
    if lua_type(L, 1) == LUA_TNUMBER:
        if lua_isinteger(L, 1):
            lua_pushliteral(L, "integer")
        else:
            lua_pushliteral(L, "float")
    else:
        luaL_checkany(L, 1)
        lua_pushnil(L)
    return 1


#
# {==================================================================
# Deprecated functions (for compatibility only)
# ===================================================================
# #if defined(LUA_COMPAT_MATHLIB)

def math_cosh(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_sinh(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_tanh(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

def math_pow(L) -> "int":
    x = luaL_checknumber(L, 1)
    y = luaL_checknumber(L, 2)
    lua_pushnumber(L, l_mathop(x, y))
    return 1

def math_frexp(L) -> "int":
    e: "int" = None
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1), e))
    lua_pushinteger(L, e)
    return 2

def math_ldexp(L) -> "int":
    x = luaL_checknumber(L, 1)
    ep = luaL_checkinteger(L, 2)
    lua_pushnumber(L, l_mathop(x, ep))
    return 1

def math_log10(L) -> "int":
    lua_pushnumber(L, l_mathop(luaL_checknumber(L, 1)))
    return 1

# #endif
# }==================================================================



mathlib = [  # initializer list, now a list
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
    # #if defined(LUA_COMPAT_MATHLIB)
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    # #endif
    # placeholders
    ,
    ,
    ,
    ,
    ,
    ]


#
# Open math library
def luaopen_math(L) -> "LUAMOD_API int":
    luaL_newlib(L, mathlib)
    lua_pushnumber(L, PI)
    lua_setfield(L, -2, "pi")
    lua_pushnumber(L, HUGE_VAL)
    lua_setfield(L, -2, "huge")
    lua_pushinteger(L, LUA_MAXINTEGER)
    lua_setfield(L, -2, "maxinteger")
    lua_pushinteger(L, LUA_MININTEGER)
    lua_setfield(L, -2, "mininteger")
    return 1
