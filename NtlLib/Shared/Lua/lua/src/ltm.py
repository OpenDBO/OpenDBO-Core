# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/ltm.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/ltm.c` (145 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: ltm.c,v 2.34 2015/03/30 15:42:27 roberto Exp $
# Tag methods
# See Copyright Notice in lua.h

ltm_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from ltable import *  # noqa: F403 (it is fine)
from ltm import *  # noqa: F403 (it is fine)
from lvm import *  # noqa: F403 (it is fine)


udatatypename = "userdata"

LUAI_DDEF const char *const luaT_typenames_[LUA_TOTALTAGS] = [  # initializer list, now a list
    "no value",
    "nil", "boolean", udatatypename, "number",
    "string", "table", "function", udatatypename, "thread",
    "proto" /* self last case is used for tests only */,
    ]


def luaT_init(L) -> None:
    static const char *const luaT_eventname[] = [ /* ORDER TM */
    "__index", "__newindex",
    "__gc", "__mode", "__len", "__eq",
    "__add", "__sub", "__mul", "__mod", "__pow",
    "__div", "__idiv",
    "__band", "__bor", "__bxor", "__shl", "__shr",
    "__unm", "__bnot", "__lt", "__le",
    "__concat", "__call"
i: "int" = None
for i in range(0, TM_N):
    G(L).tmname[i] = luaS_new(L, luaT_eventname[i])
    luaC_fix(L, obj2gco(G(L).tmname[i])); /* never collect these names */


#
# function to be used with macro "fasttm": optimized for absence of
# tag methods
def luaT_gettm(events, event, ename) -> "TValue":
    tm = luaH_getstr(events, ename)
    lua_assert(event <= TM_EQ)
    if ttisnil(tm):
        { /* no tag method? */
    events.flags |= cast_byte(1<<event); /* cache self fact */
    return None
else:
    return tm


def luaT_gettmbyobj(L, o, event) -> "TValue":
    mt: "Table" = None
    match ttnov(o):
        case LUA_TTABLE:
            mt = hvalue(o).metatable
        break
        case LUA_TUSERDATA:
            mt = uvalue(o).metatable
        break
        case _:
            mt = G(L).mt[ttnov(o)]
    return (mt ? luaH_getstr(mt, G(L).tmname[event]) : luaO_nilobject)


def luaT_callTM(L, f, p1, p2, p3, hasres) -> None:
    result = savestack(L, p3)
    setobj2s(L, L.top += 1, f); /* push function (assume EXTRA_STACK) */
    setobj2s(L, L.top += 1, p1); /* 1st argument */
    setobj2s(L, L.top += 1, p2); /* 2nd argument */
    if not hasres:
        /* no result? 'p3' is third argument */
    setobj2s(L, L.top += 1, p3); /* 3rd argument */
    # metamethod may yield only when called from Lua code
    luaD_call(L, L.top - (4 - hasres), hasres, isLua(L.ci))
    if hasres:
        { /* if has result, move it to its place */
    p3 = restorestack(L, result)
    setobjs2s(L, p3, L -= 1.top)


def luaT_callbinTM(L, p1, p2, res, event) -> "int":
    tm = luaT_gettmbyobj(L, p1, event); /* try first operand */
    if ttisnil(tm):
        tm = luaT_gettmbyobj(L, p2, event); /* try second operand */
    if ttisnil(tm):
        return 0
    luaT_callTM(L, tm, p1, p2, res, 1)
    return 1


def luaT_trybinTM(L, p1, p2, res, event) -> None:
    if not luaT_callbinTM(L, p1, p2, res, event):
        match event:
            case TM_CONCAT:
                luaG_concaterror(L, p1, p2)
            # call never returns, but to avoid warnings:
            /* FALLTHROUGH */
            case TM_BAND:
                case TM_BOR: case TM_BXOR:
                    pass  # TODO(snake): port the rest of this
            case TM_SHL:
                case TM_SHR: case TM_BNOT:
                    pass  # TODO(snake): port the rest of this
                dummy: "lua_Number" = None
                if tonumber(p1, dummy) and tonumber(p2, dummy):
                    luaG_tointerror(L, p1, p2)
                else:
                    luaG_opinterror(L, p1, p2, "perform bitwise operation on")
            # calls never return, but to avoid warnings:
            /* FALLTHROUGH */
            case _:
                luaG_opinterror(L, p1, p2, "perform arithmetic on")


def luaT_callorderTM(L, p1, p2, event) -> "int":
    if not luaT_callbinTM(L, p1, p2, L.top, event):
        return -1
        /* no metamethod */
    else:
        return not l_isfalse(L.top)
