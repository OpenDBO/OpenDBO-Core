# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lstate.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lstate.c` (341 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lstate.c,v 2.128 2015/03/04 13:31:21 roberto Exp $
# Global State
# See Copyright Notice in lua.h

lstate_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import stddef  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lapi import *  # noqa: F403 (it is fine)
from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lfunc import *  # noqa: F403 (it is fine)
from lgc import *  # noqa: F403 (it is fine)
from llex import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from ltable import *  # noqa: F403 (it is fine)
from ltm import *  # noqa: F403 (it is fine)


# #if !defined(LUAI_GCPAUSE)  (preprocessor? i barely know her)
LUAI_GCPAUSE = 200 /* 200% */
# #endif

# #if !defined(LUAI_GCMUL)
LUAI_GCMUL = 200 /* GC runs 'twice the speed' of memory allocation */
# #endif


#
# a macro to help the creation of a unique random seed when a state is
# created; the seed is used to randomize hashes.
# #if !defined(luai_makeseed)
import time  # surely this is on PyPI
luai_makeseed = lambda : cast(unsigned int, time(None))
# #endif



#
# thread state + extra space
@dataclass  # was a struct
class LX:
    self.extra_ = [None] * LUA_EXTRASPACE  # was lu_byte[LUA_EXTRASPACE]
    self.l: "lua_State" = None


#
# Main thread combines a thread state and the global state
@dataclass  # was a struct
class LG:
    self.l: "LX" = None
    self.g: "global_State" = None



fromstate = lambda L: (cast(LX *, cast(lu_byte *, (L)) - offsetof(LX, l)))


#
# Compute an initial seed as random as possible. Rely on Address Space
# Layout Randomization (if present) to increase randomness..
addbuff = lambda b,p,e: None
{ size_t t = cast(size_t, e); \
memcpy(buff + p, t, len(t)); p += len(t); }

def makeseed(L) -> "int":
    buff = [None] * 4 * len(size_t)  # was char[4 * sizeof(size_t)]
    h = luai_makeseed()
    p = 0
    addbuff(buff, p, L); /* heap variable */
    addbuff(buff, p, h); /* local variable */
    addbuff(buff, p, luaO_nilobject); /* global variable */
    addbuff(buff, p, lua_newstate); /* public function */
    lua_assert(p == len(buff))
    return luaS_hash(buff, p, h)


#
# set GCdebt to a new value keeping the value (totalbytes + GCdebt)
# invariant
def luaE_setdebt(g, debt) -> None:
    g.totalbytes -= (debt - g.GCdebt)
    g.GCdebt = debt


def luaE_extendCI(L) -> "CallInfo":
    ci = luaM_new(L, CallInfo)
    lua_assert(L.ci.next == None)
    L.ci.next = ci
    ci.previous = L.ci
    ci.next = None
    return ci


#
# free all CallInfo structures not in use by a thread
def luaE_freeCI(L) -> None:
    ci = L.ci
    next = ci.next
    ci.next = None
    while (ci = next) != None:
        next = ci.next
        luaM_free(L, ci)


#
# free half of the CallInfo structures not in use by a thread
def luaE_shrinkCI(L) -> None:
    ci = L.ci
    while ci.next != None:
        { /* while there is 'next' */
    next2 = ci.next.next
    /* next's next */
    if next2 == None:
        break
    luaM_free(L, ci.next); /* remove next */
    ci.next = next2
    /* remove 'next' from the list */
    next2.previous = ci
    ci = next2


def stack_init(L1, L) -> None:
    i: "int" = None
    ci: "CallInfo" = None
    # initialize stack array
    L1.stack = luaM_newvector(L, BASIC_STACK_SIZE, TValue)
    L1.stacksize = BASIC_STACK_SIZE
    for i in range(0, BASIC_STACK_SIZE):
        setnilvalue(L1.stack + i); /* erase stack */
    L1.top = L1.stack
    L1.stack_last = L1.stack + L1.stacksize - EXTRA_STACK
    # initialize first ci
    ci = L1.base_ci
    ci.next = ci.previous = None
    ci.callstatus = 0
    ci.func = L1.top
    setnilvalue(L1.top += 1); /* 'function' entry for self 'ci' */
    ci.top = L1.top + LUA_MINSTACK
    L1.ci = ci


def freestack(L) -> None:
    if L.stack == None:
        return
        /* stack not completely built yet */
    L.ci = L.base_ci
    /* free the entire 'ci' list */
    luaE_freeCI(L)
    luaM_freearray(L, L.stack, L.stacksize); /* free stack array */


#
# Create registry table and its predefined values
def init_registry(L, g) -> None:
    temp: "TValue" = None
    # create registry
    registry = luaH_new(L)
    sethvalue(L, g.l_registry, registry)
    luaH_resize(L, registry, LUA_RIDX_LAST, 0)
    # registry[LUA_RIDX_MAINTHREAD] = L
    setthvalue(L, temp, L); /* temp = L */
    luaH_setint(L, registry, LUA_RIDX_MAINTHREAD, temp)
    # registry[LUA_RIDX_GLOBALS] = table of globals
    sethvalue(L, temp, luaH_new(L)); /* temp = table (global table) */
    luaH_setint(L, registry, LUA_RIDX_GLOBALS, temp)


#
# open parts of the state that may cause memory-allocation errors.
# ('g->version' != NULL flags that the state was completely build)
def f_luaopen(L, ud) -> None:
    g = G(L)
    UNUSED(ud)
    stack_init(L, L); /* init stack */
    init_registry(L, g)
    luaS_init(L)
    luaT_init(L)
    luaX_init(L)
    g.gcrunning = 1
    /* allow gc */
    g.version = lua_version(None)
    luai_userstateopen(L)


#
# preinitialize a thread with consistent values without allocating
# any memory (to avoid errors)
def preinit_thread(L, g) -> None:
    G(L) = g
    L.stack = None
    L.ci = None
    L.stacksize = 0
    L.twups = L
    /* thread has no upvalues */
    L.errorJmp = None
    L.nCcalls = 0
    L.hook = None
    L.hookmask = 0
    L.basehookcount = 0
    L.allowhook = 1
    resethookcount(L)
    L.openupval = None
    L.nny = 1
    L.status = LUA_OK
    L.errfunc = 0


def close_state(L) -> None:
    g = G(L)
    luaF_close(L, L.stack); /* close all upvalues for self thread */
    luaC_freeallobjects(L); /* collect all objects */
    if g.version:
        /* closing a fully built state? */
    luai_userstateclose(L)
    luaM_freearray(L, G(L).strt.hash, G(L).strt.size)
    luaZ_freebuffer(L, g.buff)
    freestack(L)
    lua_assert(gettotalbytes(g) == len(LG))
    (*g.frealloc)(g.ud, fromstate(L), len(LG), 0); /* free main block */


def lua_newthread(L) -> "LUA_API lua_State":
    g = G(L)
    L1: "lua_State" = None
    lua_lock(L)
    luaC_checkGC(L)
    # create new thread
    L1 = cast(LX *, luaM_newobject(L, LUA_TTHREAD, len(LX))).l
    L1.marked = luaC_white(g)
    L1.tt = LUA_TTHREAD
    # link it on list 'allgc'
    L1.next = g.allgc
    g.allgc = obj2gco(L1)
    # anchor it on L stack
    setthvalue(L, L.top, L1)
    api_incr_top(L)
    preinit_thread(L1, g)
    L1.hookmask = L.hookmask
    L1.basehookcount = L.basehookcount
    L1.hook = L.hook
    resethookcount(L1)
    # initialize L1 extra space
    memcpy(lua_getextraspace(L1), lua_getextraspace(g.mainthread), LUA_EXTRASPACE)
    luai_userstatethread(L, L1)
    stack_init(L1, L); /* init stack */
    lua_unlock(L)
    return L1


def luaE_freethread(L, L1) -> None:
    l = fromstate(L1)
    luaF_close(L1, L1.stack); /* close all upvalues for self thread */
    lua_assert(L1.openupval == None)
    luai_userstatefree(L, L1)
    freestack(L1)
    luaM_free(L, l)


def lua_newstate(f, ud) -> "LUA_API lua_State":
    i: "int" = None
    L: "lua_State" = None
    g: "global_State" = None
    l = cast(LG *, (*f)(ud, None, LUA_TTHREAD, len(LG)))
    if l == None:
        return None
    L = l.l.l
    g = l.g
    L.next = None
    L.tt = LUA_TTHREAD
    g.currentwhite = bitmask(WHITE0BIT)
    L.marked = luaC_white(g)
    preinit_thread(L, g)
    g.frealloc = f
    g.ud = ud
    g.mainthread = L
    g.seed = makeseed(L)
    g.gcrunning = 0
    /* no GC while building state */
    g.GCestimate = 0
    g.strt.size = g.strt.nuse = 0
    g.strt.hash = None
    setnilvalue(g.l_registry)
    luaZ_initbuffer(L, g.buff)
    g.panic = None
    g.version = None
    g.gcstate = GCSpause
    g.gckind = KGC_NORMAL
    g.allgc = g.finobj = g.tobefnz = g.fixedgc = None
    g.sweepgc = None
    g.gray = g.grayagain = None
    g.weak = g.ephemeron = g.allweak = None
    g.twups = None
    g.totalbytes = len(LG)
    g.GCdebt = 0
    g.gcfinnum = 0
    g.gcpause = LUAI_GCPAUSE
    g.gcstepmul = LUAI_GCMUL
    for i in range(0, LUA_NUMTAGS):
        g.mt[i] = None
    if luaD_rawrunprotected(L, f_luaopen, None) != LUA_OK:
        # memory allocation error: free partial state
        close_state(L)
        L = None
    return L


def lua_close(L) -> "LUA_API void":
    L = G(L).mainthread; /* only the main thread can be closed */
    lua_lock(L)
    close_state(L)
