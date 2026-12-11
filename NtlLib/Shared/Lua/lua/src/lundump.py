# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lundump.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lundump.c` (278 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lundump.c,v 2.41 2014/11/02 19:19:04 roberto Exp $
# load precompiled Lua chunks
# See Copyright Notice in lua.h

lundump_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lfunc import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from lundump import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)


# #if !defined(luai_verifycode)  (preprocessor? i barely know her)
luai_verifycode = lambda L,b,f: /* empty */
# #endif


# typedef struct  (no idea what this block is)
if True:
    L: "lua_State" = None
    Z: "ZIO" = None
    b: "Mbuffer" = None
    name: "char" = None


def error(S, why) -> "l_noret":
    luaO_pushfstring(S.L, "%s: %s precompiled chunk", S.name, why)
    luaD_throw(S.L, LUA_ERRSYNTAX)


#
# All high-level loads go through LoadVector; you can change it to
# adapt to the endianness of the input
LoadVector = lambda S,b,n: LoadBlock(S,b,(n)*len((b)[0]))

def LoadBlock(S, b, size) -> None:
    if luaZ_read(S.Z, b, size) != 0:
        error(S, "truncated")


LoadVar = lambda S,x: LoadVector(S,x,1)


def LoadByte(S) -> "lu_byte":
    x: "lu_byte" = None
    LoadVar(S, x)
    return x


def LoadInt(S) -> "int":
    x: "int" = None
    LoadVar(S, x)
    return x


def LoadNumber(S) -> "lua_Number":
    x: "lua_Number" = None
    LoadVar(S, x)
    return x


def LoadInteger(S) -> "lua_Integer":
    x: "lua_Integer" = None
    LoadVar(S, x)
    return x


def LoadString(S) -> "TString":
    size = LoadByte(S)
    if size == 0xFF:
        LoadVar(S, size)
    if size == 0:
        return None
    else:
        s = luaZ_openspace(S.L, S.b, size -= 1)
        LoadVector(S, s, size)
        return luaS_newlstr(S.L, s, size)


def LoadCode(S, f) -> None:
    n = LoadInt(S)
    f.code = luaM_newvector(S.L, n, Instruction)
    f.sizecode = n
    LoadVector(S, f.code, n)


def LoadFunction(S, f, psource) -> None: ...


def LoadConstants(S, f) -> None:
    i: "int" = None
    n = LoadInt(S)
    f.k = luaM_newvector(S.L, n, TValue)
    f.sizek = n
    for i in range(0, n):
        setnilvalue(f.k[i])
    for i in range(0, n):
        o = &f.k[i]
        t = LoadByte(S)
        match t:
            case LUA_TNIL:
                setnilvalue(o)
            break
            case LUA_TBOOLEAN:
                setbvalue(o, LoadByte(S))
            break
            case LUA_TNUMFLT:
                setfltvalue(o, LoadNumber(S))
            break
            case LUA_TNUMINT:
                setivalue(o, LoadInteger(S))
            break
            case LUA_TSHRSTR:
                case LUA_TLNGSTR:
                    setsvalue2n(S.L, o, LoadString(S))
            break
            case _:
                lua_assert(0)


def LoadProtos(S, f) -> None:
    i: "int" = None
    n = LoadInt(S)
    f.p = luaM_newvector(S.L, n, Proto *)
    f.sizep = n
    for i in range(0, n):
        f.p[i] = None
    for i in range(0, n):
        f.p[i] = luaF_newproto(S.L)
        LoadFunction(S, f.p[i], f.source)


def LoadUpvalues(S, f) -> None:
    int i, n
    n = LoadInt(S)
    f.upvalues = luaM_newvector(S.L, n, Upvaldesc)
    f.sizeupvalues = n
    for i in range(0, n):
        f.upvalues[i].name = None
    for i in range(0, n):
        f.upvalues[i].instack = LoadByte(S)
        f.upvalues[i].idx = LoadByte(S)


def LoadDebug(S, f) -> None:
    int i, n
    n = LoadInt(S)
    f.lineinfo = luaM_newvector(S.L, n, int)
    f.sizelineinfo = n
    LoadVector(S, f.lineinfo, n)
    n = LoadInt(S)
    f.locvars = luaM_newvector(S.L, n, LocVar)
    f.sizelocvars = n
    for i in range(0, n):
        f.locvars[i].varname = None
    for i in range(0, n):
        f.locvars[i].varname = LoadString(S)
        f.locvars[i].startpc = LoadInt(S)
        f.locvars[i].endpc = LoadInt(S)
    n = LoadInt(S)
    for i in range(0, n):
        f.upvalues[i].name = LoadString(S)


def LoadFunction(S, f, psource) -> None:
    f.source = LoadString(S)
    if f.source == None:
        /* no source in dump? */
    f.source = psource
    /* reuse parent's source */
    f.linedefined = LoadInt(S)
    f.lastlinedefined = LoadInt(S)
    f.numparams = LoadByte(S)
    f.is_vararg = LoadByte(S)
    f.maxstacksize = LoadByte(S)
    LoadCode(S, f)
    LoadConstants(S, f)
    LoadUpvalues(S, f)
    LoadProtos(S, f)
    LoadDebug(S, f)


def checkliteral(S, s, msg) -> None:
    char buff[len(LUA_SIGNATURE) + len(LUAC_DATA)]; /* larger than both */
    len = strlen(s)
    LoadVector(S, buff, len)
    if memcmp(s, buff, len) != 0:
        error(S, msg)


def fchecksize(S, size, tname) -> None:
    if LoadByte(S) != size:
        error(S, luaO_pushfstring(S.L, "%s size mismatch in", tname))


checksize = lambda S,t: fchecksize(S,len(t),#t)

def checkHeader(S) -> None:
    checkliteral(S, LUA_SIGNATURE + 1, "not a"); /* 1st char already checked */
    if LoadByte(S) != LUAC_VERSION:
        error(S, "version mismatch in")
    if LoadByte(S) != LUAC_FORMAT:
        error(S, "format mismatch in")
    checkliteral(S, LUAC_DATA, "corrupted")
    checksize(S, int)
    checksize(S, size_t)
    checksize(S, Instruction)
    checksize(S, lua_Integer)
    checksize(S, lua_Number)
    if LoadInteger(S) != LUAC_INT:
        error(S, "endianness mismatch in")
    if LoadNumber(S) != LUAC_NUM:
        error(S, "float format mismatch in")


#
# load precompiled chunk
def luaU_undump(L, Z, buff, name) -> "LClosure":
    S: "LoadState" = None
    cl: "LClosure" = None
    if *name == '@' or *name == '=':
        S.name = name + 1
    elif *name == LUA_SIGNATURE[0]:
        S.name = "binary string"
    else:
        S.name = name
    S.L = L
    S.Z = Z
    S.b = buff
    checkHeader(S)
    cl = luaF_newLclosure(L, LoadByte(S))
    setclLvalue(L, L.top, cl)
    incr_top(L)
    cl.p = luaF_newproto(L)
    LoadFunction(S, cl.p, None)
    lua_assert(cl.nupvalues == cl.p.sizeupvalues)
    luai_verifycode(L, buff, cl.p)
    return cl
