# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lapi.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lapi.c` (1276 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lapi.c,v 2.249 2015/04/06 12:23:48 roberto Exp $
# Lua API
# See Copyright Notice in lua.h

lapi_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import stdarg  # surely this is on PyPI
import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from lapi import *  # noqa: F403 (it is fine)
from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lfunc import *  # noqa: F403 (it is fine)
from lgc import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)
from ltable import *  # noqa: F403 (it is fine)
from ltm import *  # noqa: F403 (it is fine)
from lundump import *  # noqa: F403 (it is fine)
from lvm import *  # noqa: F403 (it is fine)



const char lua_ident[] =
"$LuaVersion: " LUA_COPYRIGHT " $"
"$LuaAuthors: " LUA_AUTHORS " $"


# value at a non-valid index
NONVALIDVALUE = cast(TValue *, luaO_nilobject)

# corresponding test
isvalid = lambda o: ((o) != luaO_nilobject)

# test for pseudo index
ispseudo = lambda i: ((i) <= LUA_REGISTRYINDEX)

# test for upvalue
isupvalue = lambda i: ((i) < LUA_REGISTRYINDEX)

# test for valid but not pseudo index
isstackindex = lambda i, o: (isvalid(o) and not ispseudo(i))

api_checkvalidindex = lambda l,o: api_check(l, isvalid(o), "invalid index")

api_checkstackindex = lambda l, i, o: None
api_check(l, isstackindex(i, o), "index not in the stack")


def index2addr(L, idx) -> "TValue":
    ci = L.ci
    if idx > 0:
        o = ci.func + idx
        api_check(L, idx <= ci.top - (ci.func + 1), "unacceptable index")
        if o >= L.top:
            return NONVALIDVALUE
        else:
            return o
    elif not ispseudo(idx):
        { /* negative index */
    api_check(L, idx != 0 and -idx <= L.top - (ci.func + 1), "invalid index")
    return L.top + idx
elif idx == LUA_REGISTRYINDEX:
    return &G(L).l_registry
else:
    { /* upvalues */
idx = LUA_REGISTRYINDEX - idx
api_check(L, idx <= MAXUPVAL + 1, "upvalue index too large")
if ttislcf(ci.func):
    /* light C function? */
return NONVALIDVALUE
/* it has no upvalues */
else:
    func = clCvalue(ci.func)
    return (idx <= func.nupvalues) ? func.upvalue[idx-1] : NONVALIDVALUE


#
# to be called by 'lua_checkstack' in protected mode, to grow stack
# capturing memory errors
def growstack(L, ud) -> None:
    size = *ud
    luaD_growstack(L, size)


def lua_checkstack(L, n) -> "LUA_API int":
    res: "int" = None
    ci = L.ci
    lua_lock(L)
    api_check(L, n >= 0, "negative 'n'")
    if L.stack_last - L.top > n:
        /* stack large enough? */
    res = 1
    /* yes
    check is OK */
    else:
        { /* no
        need to grow stack */
    inuse = cast_int(L.top - L.stack) + EXTRA_STACK
    if inuse > LUAI_MAXSTACK - n:
        /* can grow without overflow? */
    res = 0
    /* no */
    else:
        /* try to grow stack */
    res = (luaD_rawrunprotected(L, growstack, n) == LUA_OK)
if res and ci.top < L.top + n:
    ci.top = L.top + n
    /* adjust frame top */
lua_unlock(L)
return res


def lua_xmove(from, to, n) -> "LUA_API void":
    i: "int" = None
    if from == to:
        return
    lua_lock(to)
    api_checknelems(from, n)
    api_check(from, G(from) == G(to), "moving among independent states")
    api_check(from, to.ci.top - to.top >= n, "not enough elements to move")
    from.top -= n
    for i in range(0, n):
        setobj2s(to, to.top, from.top + i)
        api_incr_top(to)
    lua_unlock(to)


def lua_atpanic(L, panicf) -> "LUA_API lua_CFunction":
    old: "lua_CFunction" = None
    lua_lock(L)
    old = G(L).panic
    G(L).panic = panicf
    lua_unlock(L)
    return old


def lua_version(L) -> "LUA_API const lua_Number":
    version = LUA_VERSION_NUM
    if L == None:
        return &version
    else:
        return G(L).version



#
# basic stack manipulation


#
# convert an acceptable stack index into an absolute index
def lua_absindex(L, idx) -> "LUA_API int":
    return (idx > 0 or ispseudo(idx))
    ? idx
    super().__init__()  # was a C++ initializer list: cast_int(L->top - L->ci->func) + idx


def lua_gettop(L) -> "LUA_API int":
    return cast_int(L.top - (L.ci.func + 1))


def lua_settop(L, idx) -> "LUA_API void":
    func = L.ci.func
    lua_lock(L)
    if idx >= 0:
        api_check(L, idx <= L.stack_last - (func + 1), "new top too large")
        while L.top < (func + 1) + idx:
            setnilvalue(L.top += 1)
        L.top = (func + 1) + idx
    else:
        api_check(L, -(idx+1) <= (L.top - (func + 1)), "invalid new top")
        L.top += idx+1; /* 'subtract' index (index is negative) */
    lua_unlock(L)


#
# Reverse the stack segment from 'from' to 'to'
# (auxiliary to 'lua_rotate')
def reverse(L, from, to) -> None:
    while True:  # was: for(; from < to; from++, to--)  TODO(snake): figure out what this loop does
        temp: "TValue" = None
        setobj(L, temp, from)
        setobjs2s(L, from, to)
        setobj2s(L, to, temp)


#
# Let x = AB, where A is a prefix of length 'n'. Then,
# rotate x n == BA. But BA == (A^r . B^r)^r.
def lua_rotate(L, idx, n) -> "LUA_API void":
    StkId p, t, m
    lua_lock(L)
    t = L.top - 1
    /* end of stack segment being rotated */
    p = index2addr(L, idx); /* start of segment */
    api_checkstackindex(L, idx, p)
    api_check(L, (n >= 0 ? n : -n) <= (t - p + 1), "invalid 'n'")
    m = (n >= 0 ? t - n : p - n - 1); /* end of prefix */
    reverse(L, p, m); /* reverse the prefix with length 'n' */
    reverse(L, m + 1, t); /* reverse the suffix */
    reverse(L, p, t); /* reverse the entire segment */
    lua_unlock(L)


def lua_copy(L, fromidx, toidx) -> "LUA_API void":
    TValue *fr, *to
    lua_lock(L)
    fr = index2addr(L, fromidx)
    to = index2addr(L, toidx)
    api_checkvalidindex(L, to)
    setobj(L, to, fr)
    if isupvalue(toidx):
        /* function upvalue? */
    luaC_barrier(L, clCvalue(L.ci.func), fr)
    # LUA_REGISTRYINDEX does not need gc barrier
    # (collector revisits it before finishing collection)
    lua_unlock(L)


def lua_pushvalue(L, idx) -> "LUA_API void":
    lua_lock(L)
    setobj2s(L, L.top, index2addr(L, idx))
    api_incr_top(L)
    lua_unlock(L)



#
# access functions (stack -> C)


def lua_type(L, idx) -> "LUA_API int":
    o = index2addr(L, idx)
    return (isvalid(o) ? ttnov(o) : LUA_TNONE)


def lua_typename(L, t) -> "LUA_API const char":
    UNUSED(L)
    api_check(L, LUA_TNONE <= t and t < LUA_NUMTAGS, "invalid tag")
    return ttypename(t)


def lua_iscfunction(L, idx) -> "LUA_API int":
    o = index2addr(L, idx)
    return (ttislcf(o) or (ttisCclosure(o)))


def lua_isinteger(L, idx) -> "LUA_API int":
    o = index2addr(L, idx)
    return ttisinteger(o)


def lua_isnumber(L, idx) -> "LUA_API int":
    n: "lua_Number" = None
    o = index2addr(L, idx)
    return tonumber(o, n)


def lua_isstring(L, idx) -> "LUA_API int":
    o = index2addr(L, idx)
    return (ttisstring(o) or cvt2str(o))


def lua_isuserdata(L, idx) -> "LUA_API int":
    o = index2addr(L, idx)
    return (ttisfulluserdata(o) or ttislightuserdata(o))


def lua_rawequal(L, index1, index2) -> "LUA_API int":
    o1 = index2addr(L, index1)
    o2 = index2addr(L, index2)
    return (isvalid(o1) and isvalid(o2)) ? luaV_rawequalobj(o1, o2) : 0


def lua_arith(L, op) -> "LUA_API void":
    lua_lock(L)
    if op != LUA_OPUNM and op != LUA_OPBNOT:
        api_checknelems(L, 2); /* all other operations expect two operands */
    else:
        { /* for unary operations, add fake 2nd operand */
    api_checknelems(L, 1)
    setobjs2s(L, L.top, L.top - 1)
    api_incr_top(L)
# first operand at top - 2, second at top - 1; result go to top - 2
luaO_arith(L, op, L.top - 2, L.top - 1, L.top - 2)
L.top -= 1
/* remove second operand */
lua_unlock(L)


def lua_compare(L, index1, index2, op) -> "LUA_API int":
    StkId o1, o2
    i = 0
    lua_lock(L); /* may call tag method */
    o1 = index2addr(L, index1)
    o2 = index2addr(L, index2)
    if isvalid(o1) and isvalid(o2):
        match op:
            case LUA_OPEQ:
                i = luaV_equalobj(L, o1, o2)
                break
            case LUA_OPLT:
                i = luaV_lessthan(L, o1, o2)
                break
            case LUA_OPLE:
                i = luaV_lessequal(L, o1, o2)
                break
            case _:
                api_check(L, 0, "invalid option")
    lua_unlock(L)
    return i


def lua_stringtonumber(L, s) -> "LUA_API size_t":
    sz = luaO_str2num(s, L.top)
    if sz != 0:
        api_incr_top(L)
    return sz


def lua_tonumberx(L, idx, pisnum) -> "LUA_API lua_Number":
    n: "lua_Number" = None
    o = index2addr(L, idx)
    isnum = tonumber(o, n)
    if not isnum:
        n = 0
        /* call to 'tonumber' may change 'n' even if it fails */
    if pisnum:
        *pisnum = isnum
    return n


def lua_tointegerx(L, idx, pisnum) -> "LUA_API lua_Integer":
    res: "lua_Integer" = None
    o = index2addr(L, idx)
    isnum = tointeger(o, res)
    if not isnum:
        res = 0
        /* call to 'tointeger' may change 'n' even if it fails */
    if pisnum:
        *pisnum = isnum
    return res


def lua_toboolean(L, idx) -> "LUA_API int":
    o = index2addr(L, idx)
    return not l_isfalse(o)


def lua_tolstring(L, idx, len) -> "LUA_API const char":
    o = index2addr(L, idx)
    if not ttisstring(o):
        if not cvt2str(o):
            { /* not convertible? */
        if len != None:
            *len = 0
        return None
    lua_lock(L); /* 'luaO_tostring' may create a string */
    luaC_checkGC(L)
    o = index2addr(L, idx); /* previous call may reallocate the stack */
    luaO_tostring(L, o)
    lua_unlock(L)
if len != None:
    *len = vslen(o)
return svalue(o)


def lua_rawlen(L, idx) -> "LUA_API size_t":
    o = index2addr(L, idx)
    match ttype(o):
        case LUA_TSHRSTR:
            return tsvalue(o).shrlen
        case LUA_TLNGSTR:
            return tsvalue(o).u.lnglen
        case LUA_TUSERDATA:
            return uvalue(o).len
        case LUA_TTABLE:
            return luaH_getn(hvalue(o))
        case _:
            return 0


def lua_tocfunction(L, idx) -> "LUA_API lua_CFunction":
    o = index2addr(L, idx)
    if ttislcf(o):
        return fvalue(o)
    elif ttisCclosure(o):
        return clCvalue(o).f
    else:
        return None
        /* not a C function */


def lua_touserdata(L, idx) -> "LUA_API void":
    o = index2addr(L, idx)
    match ttnov(o):
        case LUA_TUSERDATA:
            return getudatamem(uvalue(o))
        case LUA_TLIGHTUSERDATA:
            return pvalue(o)
        case _:
            return None


def lua_tothread(L, idx) -> "LUA_API lua_State":
    o = index2addr(L, idx)
    return (not ttisthread(o)) ? None : thvalue(o)


def lua_topointer(L, idx) -> "LUA_API const void":
    o = index2addr(L, idx)
    match ttype(o):
        case LUA_TTABLE:
            return hvalue(o)
        case LUA_TLCL:
            return clLvalue(o)
        case LUA_TCCL:
            return clCvalue(o)
        case LUA_TLCF:
            return cast(void *, cast(size_t, fvalue(o)))
        case LUA_TTHREAD:
            return thvalue(o)
        case LUA_TUSERDATA:
            return getudatamem(uvalue(o))
        case LUA_TLIGHTUSERDATA:
            return pvalue(o)
        case _:
            return None



#
# push functions (C -> stack)


def lua_pushnil(L) -> "LUA_API void":
    lua_lock(L)
    setnilvalue(L.top)
    api_incr_top(L)
    lua_unlock(L)


def lua_pushnumber(L, n) -> "LUA_API void":
    lua_lock(L)
    setfltvalue(L.top, n)
    api_incr_top(L)
    lua_unlock(L)


def lua_pushinteger(L, n) -> "LUA_API void":
    lua_lock(L)
    setivalue(L.top, n)
    api_incr_top(L)
    lua_unlock(L)


def lua_pushlstring(L, s, len) -> "LUA_API const char":
    ts: "TString" = None
    lua_lock(L)
    luaC_checkGC(L)
    ts = luaS_newlstr(L, s, len)
    setsvalue2s(L, L.top, ts)
    api_incr_top(L)
    lua_unlock(L)
    return getstr(ts)


def lua_pushstring(L, s) -> "LUA_API const char":
    lua_lock(L)
    if s == None:
        setnilvalue(L.top)
    else:
        ts: "TString" = None
        luaC_checkGC(L)
        ts = luaS_new(L, s)
        setsvalue2s(L, L.top, ts)
        s = getstr(ts); /* internal copy's address */
    api_incr_top(L)
    lua_unlock(L)
    return s


def lua_pushvfstring(L, fmt, argp) -> "LUA_API const char":
    ret: "char" = None
    lua_lock(L)
    luaC_checkGC(L)
    ret = luaO_pushvfstring(L, fmt, argp)
    lua_unlock(L)
    return ret


def lua_pushfstring(L, fmt, *args) -> "LUA_API const char":
    ret: "char" = None
    argp: "va_list" = None
    lua_lock(L)
    luaC_checkGC(L)
    va_start(argp, fmt)
    ret = luaO_pushvfstring(L, fmt, argp)
    va_end(argp)
    lua_unlock(L)
    return ret


def lua_pushcclosure(L, fn, n) -> "LUA_API void":
    lua_lock(L)
    if n == 0:
        setfvalue(L.top, fn)
    else:
        cl: "CClosure" = None
        api_checknelems(L, n)
        api_check(L, n <= MAXUPVAL, "upvalue index too large")
        luaC_checkGC(L)
        cl = luaF_newCclosure(L, n)
        cl.f = fn
        L.top -= n
        while n -= 1:
            setobj2n(L, cl.upvalue[n], L.top + n)
            # does not need barrier because closure is white
        setclCvalue(L, L.top, cl)
    api_incr_top(L)
    lua_unlock(L)


def lua_pushboolean(L, b) -> "LUA_API void":
    lua_lock(L)
    setbvalue(L.top, (b != 0)); /* ensure that True is 1 */
    api_incr_top(L)
    lua_unlock(L)


def lua_pushlightuserdata(L, p) -> "LUA_API void":
    lua_lock(L)
    setpvalue(L.top, p)
    api_incr_top(L)
    lua_unlock(L)


def lua_pushthread(L) -> "LUA_API int":
    lua_lock(L)
    setthvalue(L, L.top, L)
    api_incr_top(L)
    lua_unlock(L)
    return (G(L).mainthread == L)



#
# get functions (Lua -> stack)


def lua_getglobal(L, name) -> "LUA_API int":
    reg = hvalue(G(L).l_registry)
    gt: "TValue" = None
    /* global table */
    lua_lock(L)
    gt = luaH_getint(reg, LUA_RIDX_GLOBALS)
    setsvalue2s(L, L.top, luaS_new(L, name))
    api_incr_top(L)
    luaV_gettable(L, gt, L.top - 1, L.top - 1)
    lua_unlock(L)
    return ttnov(L.top - 1)


def lua_gettable(L, idx) -> "LUA_API int":
    t: "StkId" = None
    lua_lock(L)
    t = index2addr(L, idx)
    luaV_gettable(L, t, L.top - 1, L.top - 1)
    lua_unlock(L)
    return ttnov(L.top - 1)


def lua_getfield(L, idx, k) -> "LUA_API int":
    t: "StkId" = None
    lua_lock(L)
    t = index2addr(L, idx)
    setsvalue2s(L, L.top, luaS_new(L, k))
    api_incr_top(L)
    luaV_gettable(L, t, L.top - 1, L.top - 1)
    lua_unlock(L)
    return ttnov(L.top - 1)


def lua_geti(L, idx, n) -> "LUA_API int":
    t: "StkId" = None
    lua_lock(L)
    t = index2addr(L, idx)
    setivalue(L.top, n)
    api_incr_top(L)
    luaV_gettable(L, t, L.top - 1, L.top - 1)
    lua_unlock(L)
    return ttnov(L.top - 1)


def lua_rawget(L, idx) -> "LUA_API int":
    t: "StkId" = None
    lua_lock(L)
    t = index2addr(L, idx)
    api_check(L, ttistable(t), "table expected")
    setobj2s(L, L.top - 1, luaH_get(hvalue(t), L.top - 1))
    lua_unlock(L)
    return ttnov(L.top - 1)


def lua_rawgeti(L, idx, n) -> "LUA_API int":
    t: "StkId" = None
    lua_lock(L)
    t = index2addr(L, idx)
    api_check(L, ttistable(t), "table expected")
    setobj2s(L, L.top, luaH_getint(hvalue(t), n))
    api_incr_top(L)
    lua_unlock(L)
    return ttnov(L.top - 1)


def lua_rawgetp(L, idx, p) -> "LUA_API int":
    t: "StkId" = None
    k: "TValue" = None
    lua_lock(L)
    t = index2addr(L, idx)
    api_check(L, ttistable(t), "table expected")
    setpvalue(k, cast(void *, p))
    setobj2s(L, L.top, luaH_get(hvalue(t), k))
    api_incr_top(L)
    lua_unlock(L)
    return ttnov(L.top - 1)


def lua_createtable(L, narray, nrec) -> "LUA_API void":
    t: "Table" = None
    lua_lock(L)
    luaC_checkGC(L)
    t = luaH_new(L)
    sethvalue(L, L.top, t)
    api_incr_top(L)
    if narray > 0 or nrec > 0:
        luaH_resize(L, t, narray, nrec)
    lua_unlock(L)


def lua_getmetatable(L, objindex) -> "LUA_API int":
    obj: "TValue" = None
    mt: "Table" = None
    res = 0
    lua_lock(L)
    obj = index2addr(L, objindex)
    match ttnov(obj):
        case LUA_TTABLE:
            mt = hvalue(obj).metatable
        break
        case LUA_TUSERDATA:
            mt = uvalue(obj).metatable
        break
        case _:
            mt = G(L).mt[ttnov(obj)]
        break
    if mt != None:
        sethvalue(L, L.top, mt)
        api_incr_top(L)
        res = 1
    lua_unlock(L)
    return res


def lua_getuservalue(L, idx) -> "LUA_API int":
    o: "StkId" = None
    lua_lock(L)
    o = index2addr(L, idx)
    api_check(L, ttisfulluserdata(o), "full userdata expected")
    getuservalue(L, uvalue(o), L.top)
    api_incr_top(L)
    lua_unlock(L)
    return ttnov(L.top - 1)


#
# set functions (stack -> Lua)


def lua_setglobal(L, name) -> "LUA_API void":
    reg = hvalue(G(L).l_registry)
    gt: "TValue" = None
    /* global table */
    lua_lock(L)
    api_checknelems(L, 1)
    gt = luaH_getint(reg, LUA_RIDX_GLOBALS)
    setsvalue2s(L, L.top, luaS_new(L, name))
    api_incr_top(L)
    luaV_settable(L, gt, L.top - 1, L.top - 2)
    L.top -= 2
    /* pop value and key */
    lua_unlock(L)


def lua_settable(L, idx) -> "LUA_API void":
    t: "StkId" = None
    lua_lock(L)
    api_checknelems(L, 2)
    t = index2addr(L, idx)
    luaV_settable(L, t, L.top - 2, L.top - 1)
    L.top -= 2
    /* pop index and value */
    lua_unlock(L)


def lua_setfield(L, idx, k) -> "LUA_API void":
    t: "StkId" = None
    lua_lock(L)
    api_checknelems(L, 1)
    t = index2addr(L, idx)
    setsvalue2s(L, L.top, luaS_new(L, k))
    api_incr_top(L)
    luaV_settable(L, t, L.top - 1, L.top - 2)
    L.top -= 2
    /* pop value and key */
    lua_unlock(L)


def lua_seti(L, idx, n) -> "LUA_API void":
    t: "StkId" = None
    lua_lock(L)
    api_checknelems(L, 1)
    t = index2addr(L, idx)
    setivalue(L.top, n)
    api_incr_top(L)
    luaV_settable(L, t, L.top - 1, L.top - 2)
    L.top -= 2
    /* pop value and key */
    lua_unlock(L)


def lua_rawset(L, idx) -> "LUA_API void":
    o: "StkId" = None
    t: "Table" = None
    lua_lock(L)
    api_checknelems(L, 2)
    o = index2addr(L, idx)
    api_check(L, ttistable(o), "table expected")
    t = hvalue(o)
    setobj2t(L, luaH_set(L, t, L.top-2), L.top-1)
    invalidateTMcache(t)
    luaC_barrierback(L, t, L.top-1)
    L.top -= 2
    lua_unlock(L)


def lua_rawseti(L, idx, n) -> "LUA_API void":
    o: "StkId" = None
    t: "Table" = None
    lua_lock(L)
    api_checknelems(L, 1)
    o = index2addr(L, idx)
    api_check(L, ttistable(o), "table expected")
    t = hvalue(o)
    luaH_setint(L, t, n, L.top - 1)
    luaC_barrierback(L, t, L.top-1)
    L.top -= 1
    lua_unlock(L)


def lua_rawsetp(L, idx, p) -> "LUA_API void":
    o: "StkId" = None
    t: "Table" = None
    k: "TValue" = None
    lua_lock(L)
    api_checknelems(L, 1)
    o = index2addr(L, idx)
    api_check(L, ttistable(o), "table expected")
    t = hvalue(o)
    setpvalue(k, cast(void *, p))
    setobj2t(L, luaH_set(L, t, k), L.top - 1)
    luaC_barrierback(L, t, L.top - 1)
    L.top -= 1
    lua_unlock(L)


def lua_setmetatable(L, objindex) -> "LUA_API int":
    obj: "TValue" = None
    mt: "Table" = None
    lua_lock(L)
    api_checknelems(L, 1)
    obj = index2addr(L, objindex)
    if ttisnil(L.top - 1):
        mt = None
    else:
        api_check(L, ttistable(L.top - 1), "table expected")
        mt = hvalue(L.top - 1)
    match ttnov(obj):
        case LUA_TTABLE:
            hvalue(obj).metatable = mt
            if mt:
                luaC_objbarrier(L, gcvalue(obj), mt)
                luaC_checkfinalizer(L, gcvalue(obj), mt)
            break
        case LUA_TUSERDATA:
            uvalue(obj).metatable = mt
            if mt:
                luaC_objbarrier(L, uvalue(obj), mt)
                luaC_checkfinalizer(L, gcvalue(obj), mt)
            break
        case _:
            G(L).mt[ttnov(obj)] = mt
            break
    L.top -= 1
    lua_unlock(L)
    return 1


def lua_setuservalue(L, idx) -> "LUA_API void":
    o: "StkId" = None
    lua_lock(L)
    api_checknelems(L, 1)
    o = index2addr(L, idx)
    api_check(L, ttisfulluserdata(o), "full userdata expected")
    setuservalue(L, uvalue(o), L.top - 1)
    luaC_barrier(L, gcvalue(o), L.top - 1)
    L.top -= 1
    lua_unlock(L)


#
# 'load' and 'call' functions (run Lua code)


checkresults = lambda L,na,nr: None
api_check(L, (nr) == LUA_MULTRET or (L.ci.top - L.top >= (nr) - (na)), \ "results from function overflow current stack size")


def lua_callk(L, nargs, nresults, ctx, k) -> "LUA_API void":
    func: "StkId" = None
    lua_lock(L)
    api_check(L, k == None or not isLua(L.ci), "cannot use continuations inside hooks")
    api_checknelems(L, nargs+1)
    api_check(L, L.status == LUA_OK, "cannot do calls on non-normal thread")
    checkresults(L, nargs, nresults)
    func = L.top - (nargs+1)
    if k != None and L.nny == 0:
        { /* need to prepare continuation? */
    L.ci.u.c.k = k
    /* save continuation */
    L.ci.u.c.ctx = ctx
    /* save context */
    luaD_call(L, func, nresults, 1); /* do the call */
else:
    /* no continuation or no yieldable */
luaD_call(L, func, nresults, 0); /* just do the call */
adjustresults(L, nresults)
lua_unlock(L)



#
# Execute a protected call.
struct CallS { /* data to 'f_call' */
func: "StkId" = None
nresults: "int" = None


def f_call(L, ud) -> None:
    struct CallS *c = cast(struct CallS *, ud)
    luaD_call(L, c.func, c.nresults, 0)



def lua_pcallk(L, nargs, nresults, errfunc, ctx, k) -> "LUA_API int":
    struct CallS c
    status: "int" = None
    func: "ptrdiff_t" = None
    lua_lock(L)
    api_check(L, k == None or not isLua(L.ci), "cannot use continuations inside hooks")
    api_checknelems(L, nargs+1)
    api_check(L, L.status == LUA_OK, "cannot do calls on non-normal thread")
    checkresults(L, nargs, nresults)
    if errfunc == 0:
        func = 0
    else:
        o = index2addr(L, errfunc)
        api_checkstackindex(L, errfunc, o)
        func = savestack(L, o)
    c.func = L.top - (nargs+1); /* function to be called */
    if k == None or L.nny > 0:
        { /* no continuation or no yieldable? */
    c.nresults = nresults
    /* do a 'conventional' protected call */
    status = luaD_pcall(L, f_call, c, savestack(L, c.func), func)
else:
    { /* prepare continuation (call is already protected by 'resume') */
ci = L.ci
ci.u.c.k = k
/* save continuation */
ci.u.c.ctx = ctx
/* save context */
# save information for error recovery
ci.extra = savestack(L, c.func)
ci.u.c.old_errfunc = L.errfunc
L.errfunc = func
setoah(ci.callstatus, L.allowhook); /* save value of 'allowhook' */
ci.callstatus |= CIST_YPCALL
/* function can do error recovery */
luaD_call(L, c.func, nresults, 1); /* do the call */
ci.callstatus &= ~CIST_YPCALL
L.errfunc = ci.u.c.old_errfunc
status = LUA_OK
/* if it is here, there were no errors */
adjustresults(L, nresults)
lua_unlock(L)
return status


def lua_load(L, reader, data, chunkname, mode) -> "LUA_API int":
    z: "ZIO" = None
    status: "int" = None
    lua_lock(L)
    if not chunkname:
        chunkname = "?"
    luaZ_init(L, z, reader, data)
    status = luaD_protectedparser(L, z, chunkname, mode)
    if status == LUA_OK:
        { /* no errors? */
    f = clLvalue(L.top - 1); /* get newly created function */
    if f.nupvalues >= 1:
        { /* does it have an upvalue? */
    # get global table from registry
    reg = hvalue(G(L).l_registry)
    gt = luaH_getint(reg, LUA_RIDX_GLOBALS)
    # set global table as 1st upvalue of 'f' (may be LUA_ENV)
    setobj(L, f.upvals[0].v, gt)
    luaC_upvalbarrier(L, f.upvals[0])
lua_unlock(L)
return status


def lua_dump(L, writer, data, strip) -> "LUA_API int":
    status: "int" = None
    o: "TValue" = None
    lua_lock(L)
    api_checknelems(L, 1)
    o = L.top - 1
    if isLfunction(o):
        status = luaU_dump(L, getproto(o), writer, data, strip)
    else:
        status = 1
    lua_unlock(L)
    return status


def lua_status(L) -> "LUA_API int":
    return L.status


#
# Garbage-collection function

def lua_gc(L, what, data) -> "LUA_API int":
    res = 0
    g: "global_State" = None
    lua_lock(L)
    g = G(L)
    match what:
        case LUA_GCSTOP:
            g.gcrunning = 0
            break
        case LUA_GCRESTART:
            luaE_setdebt(g, 0)
            g.gcrunning = 1
            break
        case LUA_GCCOLLECT:
            luaC_fullgc(L, 0)
            break
        case LUA_GCCOUNT:
            # GC values are expressed in Kbytes: #bytes/2^10
            res = cast_int(gettotalbytes(g) >> 10)
            break
        case LUA_GCCOUNTB:
            res = cast_int(gettotalbytes(g) & 0x3ff)
            break
        case LUA_GCSTEP:
            debt = 1
            /* =1 to signal that it did an actual step */
            oldrunning = g.gcrunning
            g.gcrunning = 1
            /* allow GC to run */
            if data == 0:
                luaE_setdebt(g, -GCSTEPSIZE); /* to do a "small" step */
                luaC_step(L)
            else:
                { /* add 'data' to total debt */
            debt = cast(l_mem, data) * 1024 + g.GCdebt
            luaE_setdebt(g, debt)
            luaC_checkGC(L)
        g.gcrunning = oldrunning; /* restore previous state */
        if debt > 0 and g.gcstate == GCSpause:
            /* end of cycle? */
        res = 1
        /* signal it */
        break
    case LUA_GCSETPAUSE:
        res = g.gcpause
        g.gcpause = data
        break
    case LUA_GCSETSTEPMUL:
        res = g.gcstepmul
        if data < 40:
            data = 40
            /* avoid ridiculous low values (and 0) */
        g.gcstepmul = data
        break
    case LUA_GCISRUNNING:
        res = g.gcrunning
        break
    case _:
        res = -1
        /* invalid option */
lua_unlock(L)
return res



#
# miscellaneous functions


def lua_error(L) -> "LUA_API int":
    lua_lock(L)
    api_checknelems(L, 1)
    luaG_errormsg(L)
    # code unreachable; will unlock when control actually leaves the kernel
    return 0
    /* to avoid warnings */


def lua_next(L, idx) -> "LUA_API int":
    t: "StkId" = None
    more: "int" = None
    lua_lock(L)
    t = index2addr(L, idx)
    api_check(L, ttistable(t), "table expected")
    more = luaH_next(L, hvalue(t), L.top - 1)
    if more:
        api_incr_top(L)
    else:
        /* no more elements */
    L.top -= 1
    /* remove key */
    lua_unlock(L)
    return more


def lua_concat(L, n) -> "LUA_API void":
    lua_lock(L)
    api_checknelems(L, n)
    if n >= 2:
        luaC_checkGC(L)
        luaV_concat(L, n)
    elif n == 0:
        { /* push empty string */
    setsvalue2s(L, L.top, luaS_newlstr(L, "", 0))
    api_incr_top(L)
# else n == 1; nothing to do
lua_unlock(L)


def lua_len(L, idx) -> "LUA_API void":
    t: "StkId" = None
    lua_lock(L)
    t = index2addr(L, idx)
    luaV_objlen(L, L.top, t)
    api_incr_top(L)
    lua_unlock(L)


def lua_getallocf(L, ud) -> "LUA_API lua_Alloc":
    f: "lua_Alloc" = None
    lua_lock(L)
    if ud:
        *ud = G(L).ud
    f = G(L).frealloc
    lua_unlock(L)
    return f


def lua_setallocf(L, f, ud) -> "LUA_API void":
    lua_lock(L)
    G(L).ud = ud
    G(L).frealloc = f
    lua_unlock(L)


def lua_newuserdata(L, size) -> "LUA_API void":
    u: "Udata" = None
    lua_lock(L)
    luaC_checkGC(L)
    u = luaS_newudata(L, size)
    setuvalue(L, L.top, u)
    api_incr_top(L)
    lua_unlock(L)
    return getudatamem(u)



def aux_upvalue(fi, n, val, owner, uv) -> "char":
    match ttype(fi):
        case LUA_TCCL:
            { /* C closure */
        f = clCvalue(fi)
        if not (1 <= n and n <= f.nupvalues):
            return None
        *val = f.upvalue[n-1]
        if owner:
            *owner = f
        return ""
    case LUA_TLCL:
        { /* Lua closure */
    f = clLvalue(fi)
    name: "TString" = None
    p = f.p
    if not (1 <= n and n <= p.sizeupvalues):
        return None
    *val = f.upvals[n-1].v
    if uv:
        *uv = f.upvals[n - 1]
    name = p.upvalues[n-1].name
    return (name == None) ? "(*no name)" : getstr(name)
case _:
    return None
    /* not a closure */


def lua_getupvalue(L, funcindex, n) -> "LUA_API const char":
    name: "char" = None
    val = None
    /* to avoid warnings */
    lua_lock(L)
    name = aux_upvalue(index2addr(L, funcindex), n, val, None, None)
    if name:
        setobj2s(L, L.top, val)
        api_incr_top(L)
    lua_unlock(L)
    return name


def lua_setupvalue(L, funcindex, n) -> "LUA_API const char":
    name: "char" = None
    val = None
    /* to avoid warnings */
    owner = None
    uv = None
    fi: "StkId" = None
    lua_lock(L)
    fi = index2addr(L, funcindex)
    api_checknelems(L, 1)
    name = aux_upvalue(fi, n, val, owner, uv)
    if name:
        L.top -= 1
        setobj(L, val, L.top)
        if owner:
            luaC_barrier(L, owner, L.top)
        elif uv:
            luaC_upvalbarrier(L, uv)
    lua_unlock(L)
    return name


def getupvalref(L, fidx, n, pf) -> "UpVal":
    f: "LClosure" = None
    fi = index2addr(L, fidx)
    api_check(L, ttisLclosure(fi), "Lua function expected")
    f = clLvalue(fi)
    api_check(L, (1 <= n and n <= f.p.sizeupvalues), "invalid upvalue index")
    if pf:
        *pf = f
    return &f.upvals[n - 1]
    /* get its upvalue pointer */


def lua_upvalueid(L, fidx, n) -> "LUA_API void":
    fi = index2addr(L, fidx)
    match ttype(fi):
        case LUA_TLCL:
            { /* lua closure */
        return *getupvalref(L, fidx, n, None)
    case LUA_TCCL:
        { /* C closure */
    f = clCvalue(fi)
    api_check(L, 1 <= n and n <= f.nupvalues, "invalid upvalue index")
    return &f.upvalue[n - 1]
case _:
    api_check(L, 0, "closure expected")
    return None


def lua_upvaluejoin(L, fidx1, n1, fidx2, n2) -> "LUA_API void":
    f1: "LClosure" = None
    up1 = getupvalref(L, fidx1, n1, f1)
    up2 = getupvalref(L, fidx2, n2, None)
    luaC_upvdeccount(L, *up1)
    *up1 = *up2
    (*up1).refcount += 1
    if upisopen(*up1):
        (*up1).u.open.touched = 1
    luaC_upvalbarrier(L, *up1)
