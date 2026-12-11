# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lua.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lua.h` (487 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lua.h,v 1.328 2015/06/03 13:03:38 roberto Exp $
# Lua - A Scripting Language
# Lua.org, PUC-Rio, Brazil (http://www.lua.org)
# See Copyright Notice at the end of this file


# #ifndef lua_h  (preprocessor? i barely know her)
lua_h = True

import stdarg  # surely this is on PyPI
import stddef  # surely this is on PyPI


from luaconf import *  # noqa: F403 (it is fine)


LUA_VERSION_MAJOR = "5"
LUA_VERSION_MINOR = "3"
LUA_VERSION_NUM = 503
LUA_VERSION_RELEASE = "1"

LUA_VERSION = "Lua " LUA_VERSION_MAJOR "." LUA_VERSION_MINOR
LUA_RELEASE = LUA_VERSION "." LUA_VERSION_RELEASE
LUA_COPYRIGHT = LUA_RELEASE "  Copyright (C) 1994-2015 Lua.org, PUC-Rio"
LUA_AUTHORS = "R. Ierusalimschy, L. H. de Figueiredo, W. Celes"


# mark for precompiled code ('<esc>Lua')
LUA_SIGNATURE = "\x1bLua"

# option for multiple returns in 'lua_pcall' and 'lua_call'
LUA_MULTRET = (-1)


#
# Pseudo-indices
# (-LUAI_MAXSTACK is the minimum valid index; we keep some free empty
# space after that to help overflow detection)
LUA_REGISTRYINDEX = (-LUAI_MAXSTACK - 1000)
lua_upvalueindex = lambda i: (LUA_REGISTRYINDEX - (i))


# thread status
LUA_OK = 0
LUA_YIELD = 1
LUA_ERRRUN = 2
LUA_ERRSYNTAX = 3
LUA_ERRMEM = 4
LUA_ERRGCMM = 5
LUA_ERRERR = 6


lua_State = struct lua_State


#
# basic types
LUA_TNONE = (-1)

LUA_TNIL = 0
LUA_TBOOLEAN = 1
LUA_TLIGHTUSERDATA = 2
LUA_TNUMBER = 3
LUA_TSTRING = 4
LUA_TTABLE = 5
LUA_TFUNCTION = 6
LUA_TUSERDATA = 7
LUA_TTHREAD = 8

LUA_NUMTAGS = 9



# minimum Lua stack available to a C function
LUA_MINSTACK = 20


# predefined values in the registry
LUA_RIDX_MAINTHREAD = 1
LUA_RIDX_GLOBALS = 2
LUA_RIDX_LAST = LUA_RIDX_GLOBALS


# type of numbers in Lua
lua_Number = LUA_NUMBER


# type for integer functions
lua_Integer = LUA_INTEGER

# unsigned integer type
lua_Unsigned = LUA_UNSIGNED

# type for continuation-function contexts
lua_KContext = LUA_KCONTEXT


#
# Type for C functions registered with Lua
# typedef int (*lua_CFunction) (lua_State *L)

#
# Type for continuation functions
# typedef int (*lua_KFunction) (lua_State *L, int status, lua_KContext ctx)


#
# Type for functions that read/write blocks when loading/dumping Lua chunks
# typedef const char * (*lua_Reader) (lua_State *L, void *ud, size_t *sz)

# typedef int (*lua_Writer) (lua_State *L, const void *p, size_t sz, void *ud)


#
# Type for memory-allocation functions
# typedef void * (*lua_Alloc) (void *ud, void *ptr, size_t osize, size_t nsize)



#
# generic extra include file
# #if defined(LUA_USER_H)
from LUA_USER_H import *  # noqa: F403 (it is fine)
# #endif


#
# RCS ident string
lua_ident = [None] * 0  # was char[]


#
# state manipulation
LUA_API lua_State *(lua_Alloc f, void *ud)
def void(L) -> "LUA_API": ...
LUA_API lua_State *(lua_State *L)

def lua_CFunction(L, panicf) -> "LUA_API": ...


LUA_API const lua_Number *(lua_State *L)


#
# basic stack manipulation
def int(L, idx) -> "LUA_API": ...
def int(L) -> "LUA_API": ...
def void(L, idx) -> "LUA_API": ...
def void(L, idx) -> "LUA_API": ...
def void(L, idx, n) -> "LUA_API": ...
def void(L, fromidx, toidx) -> "LUA_API": ...
def int(L, n) -> "LUA_API": ...

def void(from, to, n) -> "LUA_API": ...


#
# access functions (stack -> C)

def int(L, idx) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...
LUA_API const char *(lua_State *L, int tp)

def lua_Number(L, idx, isnum) -> "LUA_API": ...
def lua_Integer(L, idx, isnum) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...
LUA_API const char *(lua_State *L, int idx, size_t *len)
def size_t(L, idx) -> "LUA_API": ...
def lua_CFunction(L, idx) -> "LUA_API": ...
LUA_API void *(lua_State *L, int idx)
LUA_API lua_State *(lua_State *L, int idx)
LUA_API const void *(lua_State *L, int idx)


#
# Comparison and arithmetic functions

LUA_OPADD = 0 /* ORDER TM, ORDER OP */
LUA_OPSUB = 1
LUA_OPMUL = 2
LUA_OPMOD = 3
LUA_OPPOW = 4
LUA_OPDIV = 5
LUA_OPIDIV = 6
LUA_OPBAND = 7
LUA_OPBOR = 8
LUA_OPBXOR = 9
LUA_OPSHL = 10
LUA_OPSHR = 11
LUA_OPUNM = 12
LUA_OPBNOT = 13

def void(L, op) -> "LUA_API": ...

LUA_OPEQ = 0
LUA_OPLT = 1
LUA_OPLE = 2

def int(L, idx1, idx2) -> "LUA_API": ...
def int(L, idx1, idx2, op) -> "LUA_API": ...


#
# push functions (C -> stack)
def void(L) -> "LUA_API": ...
def void(L, n) -> "LUA_API": ...
def void(L, n) -> "LUA_API": ...
LUA_API const char *(lua_State *L, const char *s, size_t len)
LUA_API const char *(lua_State *L, const char *s)
LUA_API const char *(lua_State *L, const char *fmt, va_list argp)
LUA_API const char *(lua_State *L, const char *fmt, ...)
def void(L, fn, n) -> "LUA_API": ...
def void(L, b) -> "LUA_API": ...
def void(L, p) -> "LUA_API": ...
def int(L) -> "LUA_API": ...


#
# get functions (Lua -> stack)
def int(L, name) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...
def int(L, idx, k) -> "LUA_API": ...
def int(L, idx, n) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...
def int(L, idx, n) -> "LUA_API": ...
def int(L, idx, p) -> "LUA_API": ...

def void(L, narr, nrec) -> "LUA_API": ...
LUA_API void *(lua_State *L, size_t sz)
def int(L, objindex) -> "LUA_API": ...
def int(L, idx) -> "LUA_API": ...


#
# set functions (stack -> Lua)
def void(L, name) -> "LUA_API": ...
def void(L, idx) -> "LUA_API": ...
def void(L, idx, k) -> "LUA_API": ...
def void(L, idx, n) -> "LUA_API": ...
def void(L, idx) -> "LUA_API": ...
def void(L, idx, n) -> "LUA_API": ...
def void(L, idx, p) -> "LUA_API": ...
def int(L, objindex) -> "LUA_API": ...
def void(L, idx) -> "LUA_API": ...


#
# 'load' and 'call' functions (load and run Lua code)
def void(L, nargs, nresults, ctx, k) -> "LUA_API": ...
lua_call = lambda L,n,r: lua_callk(L, (n), (r), 0, None)

def int(L, nargs, nresults, errfunc, ctx, k) -> "LUA_API": ...
lua_pcall = lambda L,n,r,f: lua_pcallk(L, (n), (r), (f), 0, None)

def int(L, reader, dt, chunkname, mode) -> "LUA_API": ...

def int(L, writer, data, strip) -> "LUA_API": ...


#
# coroutine functions
def int(L, nresults, ctx, k) -> "LUA_API": ...
def int(L, from, narg) -> "LUA_API": ...
def int(L) -> "LUA_API": ...
def int(L) -> "LUA_API": ...

lua_yield = lambda L,n: lua_yieldk(L, (n), 0, None)


#
# garbage-collection function and options

LUA_GCSTOP = 0
LUA_GCRESTART = 1
LUA_GCCOLLECT = 2
LUA_GCCOUNT = 3
LUA_GCCOUNTB = 4
LUA_GCSTEP = 5
LUA_GCSETPAUSE = 6
LUA_GCSETSTEPMUL = 7
LUA_GCISRUNNING = 9

def int(L, what, data) -> "LUA_API": ...


#
# miscellaneous functions

def int(L) -> "LUA_API": ...

def int(L, idx) -> "LUA_API": ...

def void(L, n) -> "LUA_API": ...
def void(L, idx) -> "LUA_API": ...

def size_t(L, s) -> "LUA_API": ...

def lua_Alloc(L, ud) -> "LUA_API": ...
def void(L, f, ud) -> "LUA_API": ...



#
# {==============================================================
# some useful macros
# ===============================================================

lua_getextraspace = lambda L: (((L) - LUA_EXTRASPACE))

lua_tonumber = lambda L,i: lua_tonumberx(L,(i),None)
lua_tointeger = lambda L,i: lua_tointegerx(L,(i),None)

lua_pop = lambda L,n: lua_settop(L, -(n)-1)

lua_newtable = lambda L: lua_createtable(L, 0, 0)

lua_register = lambda L,n,f: (lua_pushcfunction(L, (f)), lua_setglobal(L, (n)))

lua_pushcfunction = lambda L,f: lua_pushcclosure(L, (f), 0)

lua_isfunction = lambda L,n: (lua_type(L, (n)) == LUA_TFUNCTION)
lua_istable = lambda L,n: (lua_type(L, (n)) == LUA_TTABLE)
lua_islightuserdata = lambda L,n: (lua_type(L, (n)) == LUA_TLIGHTUSERDATA)
lua_isnil = lambda L,n: (lua_type(L, (n)) == LUA_TNIL)
lua_isboolean = lambda L,n: (lua_type(L, (n)) == LUA_TBOOLEAN)
lua_isthread = lambda L,n: (lua_type(L, (n)) == LUA_TTHREAD)
lua_isnone = lambda L,n: (lua_type(L, (n)) == LUA_TNONE)
lua_isnoneornil = lambda L, n: (lua_type(L, (n)) <= 0)

lua_pushliteral = lambda L, s: lua_pushstring(L, "" s)

lua_pushglobaltable = lambda L: None
lua_rawgeti(L, LUA_REGISTRYINDEX, LUA_RIDX_GLOBALS)

lua_tostring = lambda L,i: lua_tolstring(L, (i), None)


lua_insert = lambda L,idx: lua_rotate(L, (idx), 1)

lua_remove = lambda L,idx: (lua_rotate(L, (idx), -1), lua_pop(L, 1))

lua_replace = lambda L,idx: (lua_copy(L, -1, (idx)), lua_pop(L, 1))

# }==============================================================


#
# {==============================================================
# compatibility macros for unsigned conversions
# ===============================================================
# #if defined(LUA_COMPAT_APIINTCASTS)

lua_pushunsigned = lambda L,n: lua_pushinteger(L, (n))
lua_tounsignedx = lambda L,i,is: (lua_tointegerx(L,i,is))
lua_tounsigned = lambda L,i: lua_tounsignedx(L,(i),None)

# #endif
# }==============================================================

#
# {======================================================================
# Debug API
# =======================================================================


#
# Event codes
LUA_HOOKCALL = 0
LUA_HOOKRET = 1
LUA_HOOKLINE = 2
LUA_HOOKCOUNT = 3
LUA_HOOKTAILCALL = 4


#
# Event masks
LUA_MASKCALL = (1 << LUA_HOOKCALL)
LUA_MASKRET = (1 << LUA_HOOKRET)
LUA_MASKLINE = (1 << LUA_HOOKLINE)
LUA_MASKCOUNT = (1 << LUA_HOOKCOUNT)

lua_Debug = struct lua_Debug
/* activation record */


# Functions to be called by the debugger in specific events
# typedef void (*lua_Hook) (lua_State *L, lua_Debug *ar)


def int(L, level, ar) -> "LUA_API": ...
def int(L, what, ar) -> "LUA_API": ...
LUA_API const char *(lua_State *L, const lua_Debug *ar, int n)
LUA_API const char *(lua_State *L, const lua_Debug *ar, int n)
LUA_API const char *(lua_State *L, int funcindex, int n)
LUA_API const char *(lua_State *L, int funcindex, int n)

LUA_API void *(lua_State *L, int fidx, int n)
def void(L, fidx1, n1, fidx2, n2) -> "LUA_API": ...

def void(L, func, mask, count) -> "LUA_API": ...
def lua_Hook(L) -> "LUA_API": ...
def int(L) -> "LUA_API": ...
def int(L) -> "LUA_API": ...


@dataclass  # was a struct
class lua_Debug:
    self.event: "int" = None
    const char *name; /* (n) */
    const char *namewhat; /* (n) 'global', 'local', 'field', 'method' */
    const char *what; /* (S) 'Lua', 'C', 'main', 'tail' */
    const char *source; /* (S) */
    int currentline; /* (l) */
    int linedefined; /* (S) */
    int lastlinedefined; /* (S) */
    unsigned char nups; /* number of upvalues */
    unsigned char nparams;/* number of parameters */
    char isvararg; /* (u) */
    char istailcall; /* (t) */
    char short_src[LUA_IDSIZE]; /* (S) */
    # private part
    struct CallInfo *i_ci
    /* active function */

# }======================================================================


#
# Copyright (C) 1994-2015 Lua.org, PUC-Rio.
#
# Permission is hereby granted, free of charge, to any person obtaining
# a copy of this software and associated documentation files (the
# "Software"), to deal in the Software without restriction, including
# without limitation the rights to use, copy, modify, merge, publish,
# distribute, sublicense, and/or sell copies of the Software, and to
# permit persons to whom the Software is furnished to do so, subject to
# the following conditions:
#
# The above copyright notice and this permission notice shall be
# included in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
# IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
# CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
# TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
# SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.


# #endif
