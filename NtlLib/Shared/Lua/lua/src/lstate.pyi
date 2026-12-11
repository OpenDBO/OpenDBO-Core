# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lstate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lstate.h` (226 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lstate.h,v 2.122 2015/06/01 16:34:37 roberto Exp $
# Global State
# See Copyright Notice in lua.h

# #ifndef lstate_h  (preprocessor? i barely know her)
lstate_h = True

from lua import *  # noqa: F403 (it is fine)

from lobject import *  # noqa: F403 (it is fine)
from ltm import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)


#
#
# Some notes about garbage-collected objects: All objects in Lua must
# be kept somehow accessible until being freed, so all objects always
# belong to one (and only one) of these lists, using field 'next' of
# the 'CommonHeader' for the link:
#
# 'allgc': all objects not marked for finalization;
# 'finobj': all objects marked for finalization;
# 'tobefnz': all objects ready to be finalized;
# 'fixedgc': all objects that are not to be collected (currently
# only small strings, such as reserved words).
#


lua_longjmp: "struct" = None
/* defined in ldo.c */



# extra stack space to handle TM calls and some other extras
EXTRA_STACK = 5


BASIC_STACK_SIZE = (2*LUA_MINSTACK)


# kinds of Garbage Collection
KGC_NORMAL = 0
KGC_EMERGENCY = 1 /* gc was forced by an allocation failure */


@dataclass  # was a struct
class stringtable:
    self.hash: "TString" = None
    self.nuse: "int" = None
    /* number of elements */
    self.size: "int" = None


#
# Information about a call.
# When a thread yields, 'func' is adjusted to pretend that the
# top function has only the yielded values in its stack; in that
# case, the actual 'func' value is saved in field 'extra'.
# When a function calls another with a continuation, 'extra' keeps
# the function index so that, in case of errors, the continuation
# function can be called with the correct top.
@dataclass  # was a struct
class CallInfo:
    self.func: "StkId" = None
    /* function index in the stack */
    self.top: "StkId" = None
    /* top for self function */
    struct CallInfo *previous, *next
    /* dynamic call link */
    # union  (no idea what this block is)
    if True:
        struct { /* only for Lua functions */
        base: "StkId" = None
        /* base for self function */
        savedpc: "Instruction" = None
    struct { /* only for C functions */
    self.k: "lua_KFunction" = None
    /* continuation in case of yields */
    self.old_errfunc: "ptrdiff_t" = None
    self.ctx: "lua_KContext" = None
    /* context info. in case of yields */
extra: "ptrdiff_t" = None
nresults: "short" = None
/* expected number of results from self function */
callstatus: "lu_byte" = None


#
# Bits in CallInfo status
CIST_OAH = (1<<0) /* original value of 'allowhook' */
CIST_LUA = (1<<1) /* call is running a Lua function */
CIST_HOOKED = (1<<2) /* call is running a debug hook */
CIST_REENTRY = (1<<3) /* call is running on same invocation of
luaV_execute of previous call */
CIST_YPCALL = (1<<4) /* call is a yieldable protected call */
CIST_TAIL = (1<<5) /* call was tail called */
CIST_HOOKYIELD = (1<<6) /* last hook called yielded */
CIST_LEQ = (1<<7) /* using __lt for __le */

isLua = lambda ci: ((ci).callstatus & CIST_LUA)

# assume that CIST_OAH has offset 0 and that 'v' is strictly 0/1
setoah = lambda st,v: ((st) = ((st) & ~CIST_OAH) | (v))
getoah = lambda st: ((st) & CIST_OAH)


#
# 'global state', shared by all threads of this state
@dataclass  # was a struct
class global_State:
    self.frealloc: "lua_Alloc" = None
    /* function to reallocate memory */
    self.ud: "void" = None
    /* auxiliary data to 'frealloc' */
    self.totalbytes: "lu_mem" = None
    /* number of bytes currently allocated - GCdebt */
    self.GCdebt: "l_mem" = None
    /* bytes allocated not yet compensated by the collector */
    self.GCmemtrav: "lu_mem" = None
    /* memory traversed by the GC */
    self.GCestimate: "lu_mem" = None
    /* an estimate of the non-garbage memory in use */
    self.strt: "stringtable" = None
    /* hash table for strings */
    self.l_registry: "TValue" = None
    self.seed: "int" = None
    /* randomized seed for hashes */
    self.currentwhite: "lu_byte" = None
    self.gcstate: "lu_byte" = None
    /* state of garbage collector */
    self.gckind: "lu_byte" = None
    /* kind of GC running */
    self.gcrunning: "lu_byte" = None
    /* True if GC is running */
    self.allgc: "GCObject" = None
    /* list of all collectable objects */
    self.sweepgc: "GCObject" = None
    /* current position of sweep in list */
    self.finobj: "GCObject" = None
    /* list of collectable objects with finalizers */
    self.gray: "GCObject" = None
    /* list of gray objects */
    self.grayagain: "GCObject" = None
    /* list of objects to be traversed atomically */
    self.weak: "GCObject" = None
    /* list of tables with weak values */
    GCObject *ephemeron; /* list of ephemeron tables (weak keys) */
    self.allweak: "GCObject" = None
    /* list of all-weak tables */
    self.tobefnz: "GCObject" = None
    /* list of userdata to be GC */
    self.fixedgc: "GCObject" = None
    /* list of objects not to be collected */
    struct lua_State *twups
    /* list of threads with open upvalues */
    self.buff: "Mbuffer" = None
    /* temporary buffer for string concatenation */
    self.gcfinnum: "int" = None
    /* number of finalizers to call in each GC step */
    self.gcpause: "int" = None
    /* size of pause between successive GCs */
    self.gcstepmul: "int" = None
    /* GC 'granularity' */
    self.panic: "lua_CFunction" = None
    /* to be called in unprotected errors */
    struct lua_State *mainthread
    self.version: "lua_Number" = None
    /* pointer to version number */
    self.memerrmsg: "TString" = None
    /* memory-error message */
    self.tmname = [None] * TM_N  # was TString[TM_N]
    /* array with tag-method names */
    struct Table *mt[LUA_NUMTAGS]
    /* metatables for basic types */
    TString *strcache[STRCACHE_SIZE][1]
    /* cache for strings in API */


#
# 'per thread' state
@dataclass  # was a struct
class lua_State:
    CommonHeader
    self.status: "lu_byte" = None
    self.top: "StkId" = None
    /* first free slot in the stack */
    self.l_G: "global_State" = None
    self.ci: "CallInfo" = None
    /* call info for current function */
    self.oldpc: "Instruction" = None
    /* last pc traced */
    self.stack_last: "StkId" = None
    /* last free slot in the stack */
    self.stack: "StkId" = None
    /* stack base */
    self.openupval: "UpVal" = None
    /* list of open upvalues in self stack */
    self.gclist: "GCObject" = None
    struct lua_State *twups
    /* list of threads with open upvalues */
    struct lua_longjmp *errorJmp
    /* current error recover point */
    CallInfo base_ci; /* CallInfo for first level (C calling Lua) */
    self.hook: "lua_Hook" = None
    ptrdiff_t errfunc; /* current error handling function (stack index) */
    self.stacksize: "int" = None
    self.basehookcount: "int" = None
    self.hookcount: "int" = None
    self.nny: "short" = None
    /* number of non-yieldable calls in stack */
    self.nCcalls: "short" = None
    /* number of nested C calls */
    self.hookmask: "lu_byte" = None
    self.allowhook: "lu_byte" = None


G = lambda L: (L.l_G)


#
# Union of all collectable objects (only for conversions)
class GCUnion:
    self.gc: "GCObject" = None
    /* common header */
    struct TString ts
    struct Udata u
    union Closure cl
    struct Table h
    struct Proto p
    struct lua_State th
    /* thread */


cast_u = lambda o: cast(union GCUnion *, (o))

# macros to convert a GCObject into a specific value
gco2ts = lambda o: None
check_exp(novariant((o).tt) == LUA_TSTRING, &((cast_u(o)).ts))
gco2u = lambda o: check_exp((o).tt == LUA_TUSERDATA, &((cast_u(o)).u))
gco2lcl = lambda o: check_exp((o).tt == LUA_TLCL, &((cast_u(o)).cl.l))
gco2ccl = lambda o: check_exp((o).tt == LUA_TCCL, &((cast_u(o)).cl.c))
gco2cl = lambda o: None
check_exp(novariant((o).tt) == LUA_TFUNCTION, &((cast_u(o)).cl))
gco2t = lambda o: check_exp((o).tt == LUA_TTABLE, &((cast_u(o)).h))
gco2p = lambda o: check_exp((o).tt == LUA_TPROTO, &((cast_u(o)).p))
gco2th = lambda o: check_exp((o).tt == LUA_TTHREAD, &((cast_u(o)).th))


# macro to convert a Lua object into a GCObject
obj2gco = lambda v: None
check_exp(novariant((v).tt) < LUA_TDEADKEY, (&(cast_u(v).gc)))


# actual number of total bytes allocated
gettotalbytes = lambda g: ((g).totalbytes + (g).GCdebt)

def luaE_setdebt(g, debt) -> "LUAI_FUNC void": ...
def luaE_freethread(L, L1) -> "LUAI_FUNC void": ...
def luaE_extendCI(L) -> "LUAI_FUNC CallInfo": ...
def luaE_freeCI(L) -> "LUAI_FUNC void": ...
def luaE_shrinkCI(L) -> "LUAI_FUNC void": ...


# #endif
