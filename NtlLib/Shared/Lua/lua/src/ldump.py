# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/ldump.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/ldump.c` (216 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: ldump.c,v 2.36 2015/03/30 15:43:51 roberto Exp $
# save precompiled Lua chunks
# See Copyright Notice in lua.h

ldump_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import stddef  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lundump import *  # noqa: F403 (it is fine)


# typedef struct  (no idea what this block is)
if True:
    L: "lua_State" = None
    writer: "lua_Writer" = None
    data: "void" = None
    strip: "int" = None
    status: "int" = None


#
# All high-level dumps go through DumpVector; you can change it to
# change the endianness of the result
DumpVector = lambda v,n,D: DumpBlock(v,(n)*len((v)[0]),D)

DumpLiteral = lambda s,D: DumpBlock(s, len(s) - len(char), D)


def DumpBlock(b, size, D) -> None:
    if D.status == 0:
        lua_unlock(D.L)
        D.status = (*D.writer)(D.L, b, size, D.data)
        lua_lock(D.L)


DumpVar = lambda x,D: DumpVector(x,1,D)


def DumpByte(y, D) -> None:
    x = y
    DumpVar(x, D)


def DumpInt(x, D) -> None:
    DumpVar(x, D)


def DumpNumber(x, D) -> None:
    DumpVar(x, D)


def DumpInteger(x, D) -> None:
    DumpVar(x, D)


def DumpString(s, D) -> None:
    if s == None:
        DumpByte(0, D)
    else:
        size = tsslen(s) + 1; /* include trailing '\0' */
        str = getstr(s)
        if size < 0xFF:
            DumpByte(cast_int(size), D)
        else:
            DumpByte(0xFF, D)
            DumpVar(size, D)
        DumpVector(str, size - 1, D); /* no need to save '\0' */


def DumpCode(f, D) -> None:
    DumpInt(f.sizecode, D)
    DumpVector(f.code, f.sizecode, D)


def DumpFunction(f, psource, D) -> None: ...

def DumpConstants(f, D) -> None:
    i: "int" = None
    n = f.sizek
    DumpInt(n, D)
    for i in range(0, n):
        o = &f.k[i]
        DumpByte(ttype(o), D)
        match ttype(o):
            case LUA_TNIL:
                break
            case LUA_TBOOLEAN:
                DumpByte(bvalue(o), D)
            break
            case LUA_TNUMFLT:
                DumpNumber(fltvalue(o), D)
            break
            case LUA_TNUMINT:
                DumpInteger(ivalue(o), D)
            break
            case LUA_TSHRSTR:
                case LUA_TLNGSTR:
                    DumpString(tsvalue(o), D)
            break
            case _:
                lua_assert(0)


def DumpProtos(f, D) -> None:
    i: "int" = None
    n = f.sizep
    DumpInt(n, D)
    for i in range(0, n):
        DumpFunction(f.p[i], f.source, D)


def DumpUpvalues(f, D) -> None:
    int i, n = f.sizeupvalues
    DumpInt(n, D)
    for i in range(0, n):
        DumpByte(f.upvalues[i].instack, D)
        DumpByte(f.upvalues[i].idx, D)


def DumpDebug(f, D) -> None:
    int i, n
    n = (D.strip) ? 0 : f.sizelineinfo
    DumpInt(n, D)
    DumpVector(f.lineinfo, n, D)
    n = (D.strip) ? 0 : f.sizelocvars
    DumpInt(n, D)
    for i in range(0, n):
        DumpString(f.locvars[i].varname, D)
        DumpInt(f.locvars[i].startpc, D)
        DumpInt(f.locvars[i].endpc, D)
    n = (D.strip) ? 0 : f.sizeupvalues
    DumpInt(n, D)
    for i in range(0, n):
        DumpString(f.upvalues[i].name, D)


def DumpFunction(f, psource, D) -> None:
    if D.strip or f.source == psource:
        DumpString(None, D); /* no debug info or same source as its parent */
    else:
        DumpString(f.source, D)
    DumpInt(f.linedefined, D)
    DumpInt(f.lastlinedefined, D)
    DumpByte(f.numparams, D)
    DumpByte(f.is_vararg, D)
    DumpByte(f.maxstacksize, D)
    DumpCode(f, D)
    DumpConstants(f, D)
    DumpUpvalues(f, D)
    DumpProtos(f, D)
    DumpDebug(f, D)


def DumpHeader(D) -> None:
    DumpLiteral(LUA_SIGNATURE, D)
    DumpByte(LUAC_VERSION, D)
    DumpByte(LUAC_FORMAT, D)
    DumpLiteral(LUAC_DATA, D)
    DumpByte(len(int), D)
    DumpByte(len(size_t), D)
    DumpByte(len(Instruction), D)
    DumpByte(len(lua_Integer), D)
    DumpByte(len(lua_Number), D)
    DumpInteger(LUAC_INT, D)
    DumpNumber(LUAC_NUM, D)


#
# dump Lua function as precompiled chunk
def luaU_dump(L, f, w, data, strip) -> "int":
    D: "DumpState" = None
    D.L = L
    D.writer = w
    D.data = data
    D.strip = strip
    D.status = 0
    DumpHeader(D)
    DumpByte(f.sizeupvalues, D)
    DumpFunction(f, None, D)
    return D.status
