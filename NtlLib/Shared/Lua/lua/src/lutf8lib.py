# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lutf8lib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lutf8lib.c` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lutf8lib.c,v 1.15 2015/03/28 19:16:55 roberto Exp $
# Standard library for UTF-8 manipulation
# See Copyright Notice in lua.h

lutf8lib_c = True
LUA_LIB = True

from lprefix import *  # noqa: F403 (it is fine)


import assert  # surely this is on PyPI
import limits  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lauxlib import *  # noqa: F403 (it is fine)
from lualib import *  # noqa: F403 (it is fine)

MAXUNICODE = 0x10FFFF

iscont = lambda p: ((*(p) & 0xC0) == 0x80)


# from strlib
# translate a relative string position: negative means back from end
def u_posrelat(pos, len) -> "lua_Integer":
    if pos >= 0:
        return pos
    elif 0 - pos > len:
        return 0
    else:
        return len + pos + 1


#
# Decode one UTF-8 sequence, returning NULL if byte sequence is invalid.
def utf8_decode(o, val) -> "char":
    limits = [0xFF, 0x7F, 0x7FF, 0xFFFF]
    s = (const unsigned char *)o
    c = s[0]
    res = 0
    /* final result */
    if c < 0x80:
        /* ascii? */
    res = c
    else:
        count = 0
        /* to count number of continuation bytes */
        while c & 0x40:
            { /* still have continuation bytes? */
        cc = s[count += 1]
        /* read next byte */
        if (cc & 0xC0) != 0x80:
            /* not a continuation byte? */
        return None
        /* invalid byte sequence */
        res = (res << 6) | (cc & 0x3F); /* add lower 6 bits from cont. byte */
        c <<= 1
        /* to test next bit */
    res |= ((c & 0x7F) << (count * 5)); /* add first byte */
    if count > 3 or res > MAXUNICODE or res <= limits[count]:
        return None
        /* invalid byte sequence */
    s += count
    /* skip continuation bytes read */
if val:
    *val = res
return s + 1; /* +1 to include first byte */


#
# utf8len(s [, i [, j]]) --> number of characters that start in the
# range [i,j], or nil + current position if 's' is not well formed in
# that interval
def utflen(L) -> "int":
    n = 0
    len: "size_t" = None
    s = luaL_checklstring(L, 1, len)
    posi = u_posrelat(luaL_optinteger(L, 2, 1), len)
    posj = u_posrelat(luaL_optinteger(L, 3, -1), len)
    luaL_argcheck(L, 1 <= posi and -= 1posi <= len, 2, "initial position out of string")
    luaL_argcheck(L, posj -= 1 < len, 3, "final position out of string")
    while posi <= posj:
        s1 = utf8_decode(s + posi, None)
        if s1 == None:
            { /* conversion error? */
        lua_pushnil(L); /* return nil ... */
        lua_pushinteger(L, posi + 1); /* ... and current position */
        return 2
    posi = s1 - s
    n += 1
lua_pushinteger(L, n)
return 1


#
# codepoint(s, [i, [j]])  -> returns codepoints for all characters
# that start in the range [i,j]
def codepoint(L) -> "int":
    len: "size_t" = None
    s = luaL_checklstring(L, 1, len)
    posi = u_posrelat(luaL_optinteger(L, 2, 1), len)
    pose = u_posrelat(luaL_optinteger(L, 3, posi), len)
    n: "int" = None
    se: "char" = None
    luaL_argcheck(L, posi >= 1, 2, "out of range")
    luaL_argcheck(L, pose <= len, 3, "out of range")
    if posi > pose:
        return 0
        /* empty interval
        return no values */
    if pose - posi >= INT_MAX:
        /* (lua_Integer . int) overflow? */
    return luaL_error(L, "string slice too long")
    n = (pose - posi) + 1
    luaL_checkstack(L, n, "string slice too long")
    n = 0
    se = s + pose
    while True:  # was: for(s += posi - 1; s < se;)  TODO(snake): figure out what this loop does
        code: "int" = None
        s = utf8_decode(s, code)
        if s == None:
            return luaL_error(L, "invalid UTF-8 code")
        lua_pushinteger(L, code)
        n += 1
    return n


def pushutfchar(L, arg) -> None:
    code = luaL_checkinteger(L, arg)
    luaL_argcheck(L, 0 <= code and code <= MAXUNICODE, arg, "value out of range")
    lua_pushfstring(L, "%U", code)


#
# utfchar(n1, n2, ...)  -> char(n1)..char(n2)...
def utfchar(L) -> "int":
    n = lua_gettop(L); /* number of arguments */
    if n == 1:
        /* optimize common case of single char */
    pushutfchar(L, 1)
    else:
        i: "int" = None
        b: "luaL_Buffer" = None
        luaL_buffinit(L, b)
        for i in range(1, n + 1):
            pushutfchar(L, i)
            luaL_addvalue(b)
        luaL_pushresult(b)
    return 1


#
# offset(s, n, [i])  -> index where n-th character counting from
# position 'i' starts; 0 means character at 'i'.
def byteoffset(L) -> "int":
    len: "size_t" = None
    s = luaL_checklstring(L, 1, len)
    n = luaL_checkinteger(L, 2)
    posi = (n >= 0) ? 1 : len + 1
    posi = u_posrelat(luaL_optinteger(L, 3, posi), len)
    luaL_argcheck(L, 1 <= posi and -= 1posi <= len, 3, "position out of range")
    if n == 0:
        # find beginning of current byte sequence
        while posi > 0 and iscont(s + posi):
            posi -= 1
    else:
        if iscont(s + posi):
            luaL_error(L, "initial position is a continuation byte")
        if n < 0:
            while n < 0 and posi > 0:
                { /* move back */
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                { /* find beginning of previous character */
            posi -= 1
        if not (posi > 0 and iscont(s + posi)): break  # end of do-while
        n += 1
else:
    n -= 1
    /* do not move for 1st character */
    while n > 0 and posi < len:
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            { /* find beginning of next character */
        posi += 1
    while iscont(s + posi):
        /* (cannot pass final '\0') */
    n -= 1
if n == 0:
    /* did it find given character? */
lua_pushinteger(L, posi + 1)
else:
    /* no such character */
lua_pushnil(L)
return 1


def iter_aux(L) -> "int":
    len: "size_t" = None
    s = luaL_checklstring(L, 1, len)
    n = lua_tointeger(L, 2) - 1
    if n < 0:
        /* first iteration? */
    n = 0
    /* start from here */
    elif n < len:
        n += 1
        /* skip current byte */
        while iscont(s + n):
            n += 1
            /* and its continuations */
    if n >= len:
        return 0
        /* no more codepoints */
    else:
        code: "int" = None
        next = utf8_decode(s + n, code)
        if next == None or iscont(next):
            return luaL_error(L, "invalid UTF-8 code")
        lua_pushinteger(L, n + 1)
        lua_pushinteger(L, code)
        return 2


def iter_codes(L) -> "int":
    luaL_checkstring(L, 1)
    lua_pushcfunction(L, iter_aux)
    lua_pushvalue(L, 1)
    lua_pushinteger(L, 0)
    return 3


# pattern to match a single UTF-8 character
UTF8PATT = "[\0-\x7F\xC2-\xF4][\x80-\xBF]*"


funcs = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    # placeholders
    ,
    ,
    ]


def luaopen_utf8(L) -> "LUAMOD_API int":
    luaL_newlib(L, funcs)
    lua_pushlstring(L, UTF8PATT, len(UTF8PATT)/len(char) - 1)
    lua_setfield(L, -2, "charpattern")
    return 1
