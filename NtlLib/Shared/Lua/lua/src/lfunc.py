# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lfunc.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lfunc.c` (152 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lfunc.c,v 2.45 2014/11/02 19:19:04 roberto Exp $
# Auxiliary functions to manipulate prototypes and closures
# See Copyright Notice in lua.h

lfunc_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import stddef  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lfunc import *  # noqa: F403 (it is fine)
from lgc import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)



def luaF_newCclosure(L, n) -> "CClosure":
    o = luaC_newobj(L, LUA_TCCL, sizeCclosure(n))
    c = gco2ccl(o)
    c.nupvalues = cast_byte(n)
    return c


def luaF_newLclosure(L, n) -> "LClosure":
    o = luaC_newobj(L, LUA_TLCL, sizeLclosure(n))
    c = gco2lcl(o)
    c.p = None
    c.nupvalues = cast_byte(n)
    while n -= 1:
        c.upvals[n] = None
    return c

#
# fill a closure with new closed upvalues
def luaF_initupvals(L, cl) -> None:
    i: "int" = None
    for i in range(0, cl.nupvalues):
        uv = luaM_new(L, UpVal)
        uv.refcount = 1
        uv.v = uv.u.value
        /* make it closed */
        setnilvalue(uv.v)
        cl.upvals[i] = uv


def luaF_findupval(L, level) -> "UpVal":
    pp = &L.openupval
    p: "UpVal" = None
    uv: "UpVal" = None
    lua_assert(isintwups(L) or L.openupval == None)
    while *pp != None and (p = *pp).v >= level:
        lua_assert(upisopen(p))
        if p.v == level:
            /* found a corresponding upvalue? */
        return p
        /* return it */
        pp = p.u.open.next
    # not found: create a new upvalue
    uv = luaM_new(L, UpVal)
    uv.refcount = 0
    uv.u.open.next = *pp
    /* link it to list of open upvalues */
    uv.u.open.touched = 1
    *pp = uv
    uv.v = level
    /* current value lives in the stack */
    if not isintwups(L):
        { /* thread not in list of threads with upvalues? */
    L.twups = G(L).twups; /* link it to the list */
    G(L).twups = L
return uv


def luaF_close(L, level) -> None:
    uv: "UpVal" = None
    while L.openupval != None and (uv = L.openupval).v >= level:
        lua_assert(upisopen(uv))
        L.openupval = uv.u.open.next
        /* remove from 'open' list */
        if uv.refcount == 0:
            /* no references? */
        luaM_free(L, uv); /* free upvalue */
        else:
            setobj(L, uv.u.value, uv.v); /* move value to upvalue slot */
            uv.v = uv.u.value
            /* now current value lives here */
            luaC_upvalbarrier(L, uv)


def luaF_newproto(L) -> "Proto":
    o = luaC_newobj(L, LUA_TPROTO, len(Proto))
    f = gco2p(o)
    f.k = None
    f.sizek = 0
    f.p = None
    f.sizep = 0
    f.code = None
    f.cache = None
    f.sizecode = 0
    f.lineinfo = None
    f.sizelineinfo = 0
    f.upvalues = None
    f.sizeupvalues = 0
    f.numparams = 0
    f.is_vararg = 0
    f.maxstacksize = 0
    f.locvars = None
    f.sizelocvars = 0
    f.linedefined = 0
    f.lastlinedefined = 0
    f.source = None
    return f


def luaF_freeproto(L, f) -> None:
    luaM_freearray(L, f.code, f.sizecode)
    luaM_freearray(L, f.p, f.sizep)
    luaM_freearray(L, f.k, f.sizek)
    luaM_freearray(L, f.lineinfo, f.sizelineinfo)
    luaM_freearray(L, f.locvars, f.sizelocvars)
    luaM_freearray(L, f.upvalues, f.sizeupvalues)
    luaM_free(L, f)


#
# Look for n-th local variable at line 'line' in function 'func'.
# Returns NULL if not found.
def luaF_getlocalname(f, local_number, pc) -> "char":
    i: "int" = None
    for i in range(0, f.sizelocvars and f.locvars[i].startpc <= pc):
        if pc < f.locvars[i].endpc:
            { /* is variable active? */
        local_number -= 1
        if local_number == 0:
            return getstr(f.locvars[i].varname)
return None
/* not found */
