# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/ltm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/ltm.h` (76 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: ltm.h,v 2.21 2014/10/25 11:50:46 roberto Exp $
# Tag methods
# See Copyright Notice in lua.h

# #ifndef ltm_h  (preprocessor? i barely know her)
ltm_h = True


from lobject import *  # noqa: F403 (it is fine)


#
# WARNING: if you change the order of this enumeration,
# grep "ORDER TM" and "ORDER OP"
# typedef enum  (no idea what this block is)
if True:
    TM_INDEX,
    TM_NEWINDEX,
    TM_GC,
    TM_MODE,
    TM_LEN,
    TM_EQ, /* last tag method with fast access */
    TM_ADD,
    TM_SUB,
    TM_MUL,
    TM_MOD,
    TM_POW,
    TM_DIV,
    TM_IDIV,
    TM_BAND,
    TM_BOR,
    TM_BXOR,
    TM_SHL,
    TM_SHR,
    TM_UNM,
    TM_BNOT,
    TM_LT,
    TM_LE,
    TM_CONCAT,
    TM_CALL,
    TM_N /* number of elements in the enum */



gfasttm = lambda g,et,e: ((et) == None ? None :
    pass  # TODO(snake): port the rest of this
((et).flags & (1<<(e))) ? None : luaT_gettm(et, e, (g).tmname[e]))

fasttm = lambda l,et,e: gfasttm(G(l), et, e)

ttypename = lambda x: luaT_typenames_[(x) + 1]
objtypename = lambda x: ttypename(ttnov(x))

LUAI_DDEC const char *const luaT_typenames_[LUA_TOTALTAGS]


def luaT_gettm(events, event, ename) -> "LUAI_FUNC const TValue": ...
def luaT_gettmbyobj(L, o, event) -> "LUAI_FUNC const TValue": ...
def luaT_init(L) -> "LUAI_FUNC void": ...

def luaT_callTM(L, f, p1, p2, p3, hasres) -> "LUAI_FUNC void": ...
def luaT_callbinTM(L, p1, p2, res, event) -> "LUAI_FUNC int": ...
def luaT_trybinTM(L, p1, p2, res, event) -> "LUAI_FUNC void": ...
def luaT_callorderTM(L, p1, p2, event) -> "LUAI_FUNC int": ...



# #endif
