# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lbaselib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lbaselib.c` (521 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lbaselib.c,v 1.310 2015/03/28 19:14:47 roberto Exp $
# Basic library
# See Copyright Notice in lua.h

lbaselib_c = True
LUA_LIB = True

from lprefix import *  # noqa: F403 (it is fine)


import ctype  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lauxlib import *  # noqa: F403 (it is fine)
from lualib import *  # noqa: F403 (it is fine)


def luaB_print(L) -> "int":
    n = lua_gettop(L); /* number of arguments */
    i: "int" = None
    lua_getglobal(L, "tostring")
    for i in range(1, n + 1):
        s: "char" = None
        l: "size_t" = None
        lua_pushvalue(L, -1); /* function to be called */
        lua_pushvalue(L, i); /* value to print */
        lua_call(L, 1, 1)
        s = lua_tolstring(L, -1, l); /* get result */
        if s == None:
            return luaL_error(L, "'tostring' must return a string to 'print'")
        if i>1:
            lua_writestring("\t", 1)
        lua_writestring(s, l)
        lua_pop(L, 1); /* pop result */
    lua_writeline()
    return 0


SPACECHARS = " \f\n\r\t\v"

def b_str2int(s, base, pn) -> "char":
    n = 0
    neg = 0
    s += strspn(s, SPACECHARS); /* skip initial spaces */
    if *s == '-':
        s += 1
        neg = 1
    elif *s == '+':
        s += 1
    if not isalnum((unsigned char)*s):
        /* no digit? */
    return None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        digit = (isdigit((unsigned char)*s)) ? *s - '0'
        super().__init__()  # was a C++ initializer list: (toupper((unsigned char)*s) - 'A') + 10
        if digit >= base:
            return None
            /* invalid numeral */
        n = n * base + digit
        s += 1
    if not (isalnum((unsigned char)*s)): break  # end of do-while
    s += strspn(s, SPACECHARS); /* skip trailing spaces */
    *pn = ((neg) ? (0 - n) : n)
    return s


def luaB_tonumber(L) -> "int":
    if lua_isnoneornil(L, 2):
        { /* standard conversion? */
    luaL_checkany(L, 1)
    if lua_type(L, 1) == LUA_TNUMBER:
        { /* already a number? */
    lua_settop(L, 1); /* yes; return it */
    return 1
else:
    l: "size_t" = None
    s = lua_tolstring(L, 1, l)
    if s != None and lua_stringtonumber(L, s) == l + 1:
        return 1
        /* successful conversion to number */
    # else not a number
else:
    l: "size_t" = None
    s: "char" = None
    n = 0
    /* to avoid warnings */
    base = luaL_checkinteger(L, 2)
    luaL_checktype(L, 1, LUA_TSTRING); /* before 'luaL_checklstring'not */
    s = luaL_checklstring(L, 1, l)
    luaL_argcheck(L, 2 <= base and base <= 36, 2, "base out of range")
    if b_str2int(s, base, n) == s + l:
        lua_pushinteger(L, n)
        return 1
    /* else not a number */
/* else not a number */
lua_pushnil(L); /* not a number */
return 1


def luaB_error(L) -> "int":
    level = luaL_optinteger(L, 2, 1)
    lua_settop(L, 1)
    if lua_isstring(L, 1) and level > 0:
        { /* add extra information? */
    luaL_where(L, level)
    lua_pushvalue(L, 1)
    lua_concat(L, 2)
return lua_error(L)


def luaB_getmetatable(L) -> "int":
    luaL_checkany(L, 1)
    if not lua_getmetatable(L, 1):
        lua_pushnil(L)
        return 1
        /* no metatable */
    luaL_getmetafield(L, 1, "__metatable")
    return 1; /* returns either __metatable field (if present) or metatable */


def luaB_setmetatable(L) -> "int":
    t = lua_type(L, 2)
    luaL_checktype(L, 1, LUA_TTABLE)
    luaL_argcheck(L, t == LUA_TNIL or t == LUA_TTABLE, 2, "nil or table expected")
    if luaL_getmetafield(L, 1, "__metatable") != LUA_TNIL:
        return luaL_error(L, "cannot change a protected metatable")
    lua_settop(L, 2)
    lua_setmetatable(L, 1)
    return 1


def luaB_rawequal(L) -> "int":
    luaL_checkany(L, 1)
    luaL_checkany(L, 2)
    lua_pushboolean(L, lua_rawequal(L, 1, 2))
    return 1


def luaB_rawlen(L) -> "int":
    t = lua_type(L, 1)
    luaL_argcheck(L, t == LUA_TTABLE or t == LUA_TSTRING, 1, "table or string expected")
    lua_pushinteger(L, lua_rawlen(L, 1))
    return 1


def luaB_rawget(L) -> "int":
    luaL_checktype(L, 1, LUA_TTABLE)
    luaL_checkany(L, 2)
    lua_settop(L, 2)
    lua_rawget(L, 1)
    return 1

def luaB_rawset(L) -> "int":
    luaL_checktype(L, 1, LUA_TTABLE)
    luaL_checkany(L, 2)
    luaL_checkany(L, 3)
    lua_settop(L, 3)
    lua_rawset(L, 1)
    return 1


def luaB_collectgarbage(L) -> "int":
    static const char *const opts[] = ["stop", "restart", "collect",
    "count", "step", "setpause", "setstepmul",
    "isrunning", None}
    optsnum = [LUA_GCSTOP, LUA_GCRESTART, LUA_GCCOLLECT,
    LUA_GCCOUNT, LUA_GCSTEP, LUA_GCSETPAUSE, LUA_GCSETSTEPMUL,
    LUA_GCISRUNNING}
    o = optsnum[luaL_checkoption(L, 1, "collect", opts)]
    ex = luaL_optinteger(L, 2, 0)
    res = lua_gc(L, o, ex)
    match o:
        case LUA_GCCOUNT:
            b = lua_gc(L, LUA_GCCOUNTB, 0)
            lua_pushnumber(L, res + (b/1024))
            return 1
        case LUA_GCSTEP:
            case LUA_GCISRUNNING:
                pass  # TODO(snake): port the rest of this
            lua_pushboolean(L, res)
            return 1
        case _:
            lua_pushinteger(L, res)
            return 1


#
# This function has all type names as upvalues, to maximize performance.
def luaB_type(L) -> "int":
    luaL_checkany(L, 1)
    lua_pushvalue(L, lua_upvalueindex(lua_type(L, 1) + 1))
    return 1


def pairsmeta(L, method, iszero, iter) -> "int":
    if luaL_getmetafield(L, 1, method) == LUA_TNIL:
        { /* no metamethod? */
    luaL_checktype(L, 1, LUA_TTABLE); /* argument must be a table */
    lua_pushcfunction(L, iter); /* will return generator, */
    lua_pushvalue(L, 1); /* state, */
    if iszero:
        lua_pushinteger(L, 0)
        /* and initial value */
    else:
        lua_pushnil(L)
else:
    lua_pushvalue(L, 1); /* argument 'self' to metamethod */
    lua_call(L, 1, 3); /* get 3 values from metamethod */
return 3


def luaB_next(L) -> "int":
    luaL_checktype(L, 1, LUA_TTABLE)
    lua_settop(L, 2); /* create a 2nd argument if there isn't one */
    if lua_next(L, 1):
        return 2
    else:
        lua_pushnil(L)
        return 1


def luaB_pairs(L) -> "int":
    return pairsmeta(L, "__pairs", 0, luaB_next)


#
# Traversal function for 'ipairs' for raw tables
def ipairsaux_raw(L) -> "int":
    i = luaL_checkinteger(L, 2) + 1
    luaL_checktype(L, 1, LUA_TTABLE)
    lua_pushinteger(L, i)
    return (lua_rawgeti(L, 1, i) == LUA_TNIL) ? 1 : 2


#
# Traversal function for 'ipairs' for tables with metamethods
def ipairsaux(L) -> "int":
    i = luaL_checkinteger(L, 2) + 1
    lua_pushinteger(L, i)
    return (lua_geti(L, 1, i) == LUA_TNIL) ? 1 : 2


#
# This function will use either 'ipairsaux' or 'ipairsaux_raw' to
# traverse a table, depending on whether the table has metamethods
# that can affect the traversal.
def luaB_ipairs(L) -> "int":
    iter = (luaL_getmetafield(L, 1, "__index") != LUA_TNIL)
    ? ipairsaux : ipairsaux_raw
    # #if defined(LUA_COMPAT_IPAIRS)  (preprocessor? i barely know her)
    return pairsmeta(L, "__ipairs", 1, iter)
    # #else
    luaL_checkany(L, 1)
    lua_pushcfunction(L, iter); /* iteration function */
    lua_pushvalue(L, 1); /* state */
    lua_pushinteger(L, 0); /* initial value */
    return 3
    # #endif


def load_aux(L, status, envidx) -> "int":
    if status == LUA_OK:
        if envidx != 0:
            { /* 'env' parameter? */
        lua_pushvalue(L, envidx); /* environment for loaded function */
        if not lua_setupvalue(L, -2, 1):
            /* set it as 1st upvalue */
        lua_pop(L, 1); /* remove 'env' if not used by previous call */
    return 1
else:
    { /* error (message is on top of the stack) */
lua_pushnil(L)
lua_insert(L, -2); /* put before error message */
return 2
/* return nil plus error message */


def luaB_loadfile(L) -> "int":
    fname = luaL_optstring(L, 1, None)
    mode = luaL_optstring(L, 2, None)
    env = (not lua_isnone(L, 3) ? 3 : 0); /* 'env' index or 0 if no 'env' */
    status = luaL_loadfilex(L, fname, mode)
    return load_aux(L, status, env)


#
# {======================================================
# Generic Read function
# =======================================================


#
# reserved slot, above all arguments, to hold a copy of the returned
# string to avoid it being collected while parsed. 'load' has four
# optional arguments (chunk, source name, mode, and environment).
RESERVEDSLOT = 5


#
# Reader for generic 'load' function: 'lua_load' uses the
# stack for internal stuff, so the reader cannot change the
# stack top. Instead, it keeps its resulting string in a
# reserved slot inside the stack.
def generic_reader(L, ud, size) -> "char":
    (ud); /* not used */
    luaL_checkstack(L, 2, "too many nested functions")
    lua_pushvalue(L, 1); /* get function */
    lua_call(L, 0, 1); /* call it */
    if lua_isnil(L, -1):
        lua_pop(L, 1); /* pop result */
        *size = 0
        return None
    elif not lua_isstring(L, -1):
        luaL_error(L, "reader function must return a string")
    lua_replace(L, RESERVEDSLOT); /* save string in reserved slot */
    return lua_tolstring(L, RESERVEDSLOT, size)


def luaB_load(L) -> "int":
    status: "int" = None
    l: "size_t" = None
    s = lua_tolstring(L, 1, l)
    mode = luaL_optstring(L, 3, "bt")
    env = (not lua_isnone(L, 4) ? 4 : 0); /* 'env' index or 0 if no 'env' */
    if s != None:
        { /* loading a string? */
    chunkname = luaL_optstring(L, 2, s)
    status = luaL_loadbufferx(L, s, l, chunkname, mode)
else:
    { /* loading from a reader function */
chunkname = luaL_optstring(L, 2, "=(load)")
luaL_checktype(L, 1, LUA_TFUNCTION)
lua_settop(L, RESERVEDSLOT); /* create reserved slot */
status = lua_load(L, generic_reader, None, chunkname, mode)
return load_aux(L, status, env)

# }======================================================


def dofilecont(L, d1, d2) -> "int":
    d1; d2; /* only to match 'lua_Kfunction' prototype */
    return lua_gettop(L) - 1


def luaB_dofile(L) -> "int":
    fname = luaL_optstring(L, 1, None)
    lua_settop(L, 1)
    if luaL_loadfile(L, fname) != LUA_OK:
        return lua_error(L)
    lua_callk(L, 0, LUA_MULTRET, 0, dofilecont)
    return dofilecont(L, 0, 0)


def luaB_assert(L) -> "int":
    if lua_toboolean(L, 1):
        /* condition is True? */
    return lua_gettop(L); /* return all arguments */
    else:
        { /* error */
    luaL_checkany(L, 1); /* there must be a condition */
    lua_remove(L, 1); /* remove it */
    lua_pushliteral(L, "assertion failed!"); /* default message */
    lua_settop(L, 1); /* leave only message (default if no other one) */
    return luaB_error(L); /* call 'error' */


def luaB_select(L) -> "int":
    n = lua_gettop(L)
    if lua_type(L, 1) == LUA_TSTRING and *lua_tostring(L, 1) == '#':
        lua_pushinteger(L, n-1)
        return 1
    else:
        i = luaL_checkinteger(L, 1)
        if i < 0:
            i = n + i
        elif i > n:
            i = n
        luaL_argcheck(L, 1 <= i, 1, "index out of range")
        return n - i


#
# Continuation function for 'pcall' and 'xpcall'. Both functions
# already pushed a 'true' before doing the call, so in case of success
# 'finishpcall' only has to return everything in the stack minus
# 'extra' values (where 'extra' is exactly the number of items to be
# ignored).
def finishpcall(L, status, extra) -> "int":
    if status != LUA_OK and status != LUA_YIELD:
        { /* error? */
    lua_pushboolean(L, 0); /* first result (False) */
    lua_pushvalue(L, -2); /* error message */
    return 2
    /* return False, msg */
else:
    return lua_gettop(L) - extra; /* return all results */


def luaB_pcall(L) -> "int":
    status: "int" = None
    luaL_checkany(L, 1)
    lua_pushboolean(L, 1); /* first result if no errors */
    lua_insert(L, 1); /* put it in place */
    status = lua_pcallk(L, lua_gettop(L) - 2, LUA_MULTRET, 0, 0, finishpcall)
    return finishpcall(L, status, 0)


#
# Do a protected call with error handling. After 'lua_rotate', the
# stack will have <f, err, true, f, [args...]>; so, the function passes
# 2 to 'finishpcall' to skip the 2 first values when returning results.
def luaB_xpcall(L) -> "int":
    status: "int" = None
    n = lua_gettop(L)
    luaL_checktype(L, 2, LUA_TFUNCTION); /* check error function */
    lua_pushboolean(L, 1); /* first result */
    lua_pushvalue(L, 1); /* function */
    lua_rotate(L, 3, 2); /* move them below function's arguments */
    status = lua_pcallk(L, n - 2, LUA_MULTRET, 2, 2, finishpcall)
    return finishpcall(L, status, 2)


def luaB_tostring(L) -> "int":
    luaL_checkany(L, 1)
    luaL_tolstring(L, 1, None)
    return 1


base_funcs = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    # #if defined(LUA_COMPAT_LOADSTRING)
    ,
    # #endif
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
    # placeholders
    ,
    ,
    ,
    ,
    ]


def luaopen_base(L) -> "LUAMOD_API int":
    i: "int" = None
    # open lib into global table
    lua_pushglobaltable(L)
    luaL_setfuncs(L, base_funcs, 0)
    # set global _G
    lua_pushvalue(L, -1)
    lua_setfield(L, -2, "_G")
    # set global _VERSION
    lua_pushliteral(L, LUA_VERSION)
    lua_setfield(L, -2, "_VERSION")
    # set function 'type' with proper upvalues
    for i in range(0, LUA_NUMTAGS):
        /* push all type names as upvalues */
    lua_pushstring(L, lua_typename(L, i))
    lua_pushcclosure(L, luaB_type, LUA_NUMTAGS)
    lua_setfield(L, -2, "type")
    return 1
