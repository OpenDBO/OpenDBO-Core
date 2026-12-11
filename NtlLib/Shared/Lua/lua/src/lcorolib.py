# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lcorolib.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lcorolib.c` (169 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lcorolib.c,v 1.9 2014/11/02 19:19:04 roberto Exp $
# Coroutine Library
# See Copyright Notice in lua.h

lcorolib_c = True
LUA_LIB = True

from lprefix import *  # noqa: F403 (it is fine)


import stdlib  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lauxlib import *  # noqa: F403 (it is fine)
from lualib import *  # noqa: F403 (it is fine)


def getco(L) -> "lua_State":
    co = lua_tothread(L, 1)
    luaL_argcheck(L, co, 1, "thread expected")
    return co


def auxresume(L, co, narg) -> "int":
    status: "int" = None
    if not lua_checkstack(co, narg):
        lua_pushliteral(L, "too many arguments to resume")
        return -1
        /* error flag */
    if lua_status(co) == LUA_OK and lua_gettop(co) == 0:
        lua_pushliteral(L, "cannot resume dead coroutine")
        return -1
        /* error flag */
    lua_xmove(L, co, narg)
    status = lua_resume(co, L, narg)
    if status == LUA_OK or status == LUA_YIELD:
        nres = lua_gettop(co)
        if not lua_checkstack(L, nres + 1):
            lua_pop(co, nres); /* remove results anyway */
            lua_pushliteral(L, "too many results to resume")
            return -1
            /* error flag */
        lua_xmove(co, L, nres); /* move yielded values */
        return nres
    else:
        lua_xmove(co, L, 1); /* move error message */
        return -1
        /* error flag */


def luaB_coresume(L) -> "int":
    co = getco(L)
    r: "int" = None
    r = auxresume(L, co, lua_gettop(L) - 1)
    if r < 0:
        lua_pushboolean(L, 0)
        lua_insert(L, -2)
        return 2
        /* return False + error message */
    else:
        lua_pushboolean(L, 1)
        lua_insert(L, -(r + 1))
        return r + 1
        /* return True + 'resume' returns */


def luaB_auxwrap(L) -> "int":
    co = lua_tothread(L, lua_upvalueindex(1))
    r = auxresume(L, co, lua_gettop(L))
    if r < 0:
        if lua_isstring(L, -1):
            { /* error object is a string? */
        luaL_where(L, 1); /* add extra info */
        lua_insert(L, -2)
        lua_concat(L, 2)
    return lua_error(L); /* propagate error */
return r


def luaB_cocreate(L) -> "int":
    NL: "lua_State" = None
    luaL_checktype(L, 1, LUA_TFUNCTION)
    NL = lua_newthread(L)
    lua_pushvalue(L, 1); /* move function to top */
    lua_xmove(L, NL, 1); /* move function from L to NL */
    return 1


def luaB_cowrap(L) -> "int":
    luaB_cocreate(L)
    lua_pushcclosure(L, luaB_auxwrap, 1)
    return 1


def luaB_yield(L) -> "int":
    return lua_yield(L, lua_gettop(L))


def luaB_costatus(L) -> "int":
    co = getco(L)
    if L == co:
        lua_pushliteral(L, "running")
    else:
        match lua_status(co):
            case LUA_YIELD:
                lua_pushliteral(L, "suspended")
            break
            case LUA_OK:
                ar: "lua_Debug" = None
                if lua_getstack(co, 0, ar) > 0:
                    /* does it have frames? */
                lua_pushliteral(L, "normal"); /* it is running */
                elif lua_gettop(co) == 0:
                    lua_pushliteral(L, "dead")
                else:
                    lua_pushliteral(L, "suspended"); /* initial state */
                break
            case _:
                /* some error occurred */
            lua_pushliteral(L, "dead")
            break
    return 1


def luaB_yieldable(L) -> "int":
    lua_pushboolean(L, lua_isyieldable(L))
    return 1


def luaB_corunning(L) -> "int":
    ismain = lua_pushthread(L)
    lua_pushboolean(L, ismain)
    return 2


co_funcs = [  # initializer list, now a list
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ,
    ]



def luaopen_coroutine(L) -> "LUAMOD_API int":
    luaL_newlib(L, co_funcs)
    return 1
