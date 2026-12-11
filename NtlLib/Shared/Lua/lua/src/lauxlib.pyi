# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lauxlib.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lauxlib.h` (257 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lauxlib.h,v 1.128 2014/10/29 16:11:17 roberto Exp $
# Auxiliary functions for building Lua libraries
# See Copyright Notice in lua.h


# #ifndef lauxlib_h  (preprocessor? i barely know her)
lauxlib_h = True


import stddef  # surely this is on PyPI
import stdio  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)



# extra error code for 'luaL_load'
LUA_ERRFILE = (LUA_ERRERR+1)


@dataclass  # was a struct
class luaL_Reg:
    self.name: "char" = None
    self.func: "lua_CFunction" = None


LUAL_NUMSIZES = (len(lua_Integer)*16 + len(lua_Number))

def void(L, ver, sz) -> "LUALIB_API": ...
luaL_checkversion = lambda L: None
luaL_checkversion_(L, LUA_VERSION_NUM, LUAL_NUMSIZES)

def int(L, obj, e) -> "LUALIB_API": ...
def int(L, obj, e) -> "LUALIB_API": ...
LUALIB_API const char *(lua_State *L, int idx, size_t *len)
def int(L, arg, extramsg) -> "LUALIB_API": ...
LUALIB_API const char *(lua_State *L, int arg, size_t *l)
LUALIB_API const char *(lua_State *L, int arg, const char *def, size_t *l)
def lua_Number(L, arg) -> "LUALIB_API": ...
def lua_Number(L, arg, def) -> "LUALIB_API": ...

def lua_Integer(L, arg) -> "LUALIB_API": ...
def lua_Integer(L, arg, def) -> "LUALIB_API": ...

def void(L, sz, msg) -> "LUALIB_API": ...
def void(L, arg, t) -> "LUALIB_API": ...
def void(L, arg) -> "LUALIB_API": ...

def int(L, tname) -> "LUALIB_API": ...
def void(L, tname) -> "LUALIB_API": ...
LUALIB_API void *(lua_State *L, int ud, const char *tname)
LUALIB_API void *(lua_State *L, int ud, const char *tname)

def void(L, lvl) -> "LUALIB_API": ...
def int(L, fmt, *args) -> "LUALIB_API": ...

def int(L, arg, def, lst) -> "LUALIB_API": ...

def int(L, stat, fname) -> "LUALIB_API": ...
def int(L, stat) -> "LUALIB_API": ...

# pre-defined references
LUA_NOREF = (-2)
LUA_REFNIL = (-1)

def int(L, t) -> "LUALIB_API": ...
def void(L, t, ref) -> "LUALIB_API": ...

def int(L, filename, mode) -> "LUALIB_API": ...

luaL_loadfile = lambda L,f: luaL_loadfilex(L,f,None)

def int(L, buff, sz, name, mode) -> "LUALIB_API": ...
def int(L, s) -> "LUALIB_API": ...

LUALIB_API lua_State *(void)

def lua_Integer(L, idx) -> "LUALIB_API": ...

LUALIB_API const char *(lua_State *L, const char *s, const char *p, const char *r)

def void(L, l, nup) -> "LUALIB_API": ...

def int(L, idx, fname) -> "LUALIB_API": ...

def void(L, L1, msg, level) -> "LUALIB_API": ...

def void(L, modname, openf, glb) -> "LUALIB_API": ...

#
# ===============================================================
# some useful macros
# ===============================================================


luaL_newlibtable = lambda L,l: None
lua_createtable(L, 0, len(l)/len((l)[0]) - 1)

luaL_newlib = lambda L,l: None
(luaL_checkversion(L), luaL_newlibtable(L,l), luaL_setfuncs(L,l,0))

luaL_argcheck = lambda L, cond,arg,extramsg: None
(((cond) or luaL_argerror(L, (arg), (extramsg))))
luaL_checkstring = lambda L,n: (luaL_checklstring(L, (n), None))
luaL_optstring = lambda L,n,d: (luaL_optlstring(L, (n), (d), None))

luaL_typename = lambda L,i: lua_typename(L, lua_type(L,(i)))

luaL_dofile = lambda L, fn: None
(luaL_loadfile(L, fn) or lua_pcall(L, 0, LUA_MULTRET, 0))

luaL_dostring = lambda L, s: None
(luaL_loadstring(L, s) or lua_pcall(L, 0, LUA_MULTRET, 0))

luaL_getmetatable = lambda L,n: (lua_getfield(L, LUA_REGISTRYINDEX, (n)))

luaL_opt = lambda L,f,n,d: (lua_isnoneornil(L,(n)) ? (d) : f(L,(n)))

luaL_loadbuffer = lambda L,s,sz,n: luaL_loadbufferx(L,s,sz,n,None)


#
# {======================================================
# Generic Buffer manipulation
# =======================================================

@dataclass  # was a struct
class luaL_Buffer:
    self.b: "char" = None
    /* buffer address */
    self.size: "size_t" = None
    /* buffer size */
    self.n: "size_t" = None
    /* number of characters in buffer */
    self.L: "lua_State" = None
    self.initb = [None] * LUAL_BUFFERSIZE  # was char[LUAL_BUFFERSIZE]
    /* initial buffer */


luaL_addchar = lambda B,c: None
(((B).n < (B).size or luaL_prepbuffsize((B), 1)), \ ((B).b[(B).n += 1] = (c)))

luaL_addsize = lambda B,s: ((B).n += (s))

def void(L, B) -> "LUALIB_API": ...
LUALIB_API char *(luaL_Buffer *B, size_t sz)
def void(B, s, l) -> "LUALIB_API": ...
def void(B, s) -> "LUALIB_API": ...
def void(B) -> "LUALIB_API": ...
def void(B) -> "LUALIB_API": ...
def void(B, sz) -> "LUALIB_API": ...
LUALIB_API char *(lua_State *L, luaL_Buffer *B, size_t sz)

luaL_prepbuffer = lambda B: luaL_prepbuffsize(B, LUAL_BUFFERSIZE)

# }======================================================



#
# {======================================================
# File handles for IO library
# =======================================================

#
# A file handle is a userdata with metatable 'LUA_FILEHANDLE' and
# initial structure 'luaL_Stream' (it may contain other fields
# after that initial structure).

LUA_FILEHANDLE = "FILE*"


@dataclass  # was a struct
class luaL_Stream:
    FILE *f; /* stream (None for incompletely created streams) */
    lua_CFunction closef; /* to close stream (None for closed streams) */

# }======================================================



# compatibility with old module system
# #if defined(LUA_COMPAT_MODULE)

def void(L, modname, sizehint) -> "LUALIB_API": ...
def void(L, libname, l, nup) -> "LUALIB_API": ...

luaL_register = lambda L,n,l: (luaL_openlib(L,(n),(l),0))

# #endif


#
# {==================================================================
# "Abstraction Layer" for basic report of messages and errors
# ===================================================================

# print a string
# #if !defined(lua_writestring)
lua_writestring = lambda s,l: fwrite((s), len(char), (l), stdout)
# #endif

# print a newline and flush the output
# #if !defined(lua_writeline)
lua_writeline = lambda : (lua_writestring("\n", 1), fflush(stdout))
# #endif

# print an error message
# #if !defined(lua_writestringerror)
lua_writestringerror = lambda s,p: None
(fprintf(stderr, (s), (p)), fflush(stderr))
# #endif

# }==================================================================


#
# {============================================================
# Compatibility with deprecated conversions
# =============================================================
# #if defined(LUA_COMPAT_APIINTCASTS)

luaL_checkunsigned = lambda L,a: (luaL_checkinteger(L,a))
luaL_optunsigned = lambda L,a,d: None
(luaL_optinteger(L,a,(d)))

luaL_checkint = lambda L,n: (luaL_checkinteger(L, (n)))
luaL_optint = lambda L,n,d: (luaL_optinteger(L, (n), (d)))

luaL_checklong = lambda L,n: (luaL_checkinteger(L, (n)))
luaL_optlong = lambda L,n,d: (luaL_optinteger(L, (n), (d)))

# #endif
# }============================================================



# #endif
