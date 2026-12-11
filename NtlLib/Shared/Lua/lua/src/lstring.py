# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lstring.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lstring.c` (227 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lstring.c,v 2.49 2015/06/01 16:34:37 roberto Exp $
# String table (keeps all strings handled by Lua)
# See Copyright Notice in lua.h

lstring_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lstring import *  # noqa: F403 (it is fine)


MEMERRMSG = "not enough memory"


#
# Lua will use at most ~(2^LUAI_HASHLIMIT) bytes from a string to
# compute its hash
# #if !defined(LUAI_HASHLIMIT)  (preprocessor? i barely know her)
LUAI_HASHLIMIT = 5
# #endif


#
# equality for long strings
def luaS_eqlngstr(a, b) -> "int":
    len = a.u.lnglen
    lua_assert(a.tt == LUA_TLNGSTR and b.tt == LUA_TLNGSTR)
    return (a == b) or /* same instance or... */
    ((len == b.u.lnglen) and /* equal length and ... */ (memcmp(getstr(a), getstr(b), len) == 0)); /* equal contents */


def luaS_hash(str, l, seed) -> "int":
    h = seed ^ cast(unsigned int, l)
    l1: "size_t" = None
    step = (l >> LUAI_HASHLIMIT) + 1
    while True:  # was: for(l1 = l; l1 >= step; l1 -= step)  TODO(snake): figure out what this loop does
        h = h ^ ((h<<5) + (h>>2) + cast_byte(str[l1 - 1]))
    return h


#
# resizes the string table
def luaS_resize(L, newsize) -> None:
    i: "int" = None
    tb = &G(L).strt
    if newsize > tb.size:
        { /* grow table if needed */
    luaM_reallocvector(L, tb.hash, tb.size, newsize, TString *)
    for i in range(tb.size, newsize):
        tb.hash[i] = None
for i in range(0, tb.size):
    { /* rehash */
p = tb.hash[i]
tb.hash[i] = None
while p:
    { /* for each node in the list */
hnext = p.u.hnext
/* save next */
h = lmod(p.hash, newsize); /* position */
p.u.hnext = tb.hash[h]
/* chain it */
tb.hash[h] = p
p = hnext
if newsize < tb.size:
    { /* shrink table if needed */
# vanishing slice should be empty
lua_assert(tb.hash[newsize] == None and tb.hash[tb.size - 1] == None)
luaM_reallocvector(L, tb.hash, tb.size, newsize, TString *)
tb.size = newsize


#
# Clear API string cache. (Entries cannot be empty, so fill them with
# a non-collectable string.)
def luaS_clearcache(g) -> None:
    i: "int" = None
    for i in range(0, STRCACHE_SIZE):
        if iswhite(g.strcache[i][0]):
            /* will entry be collected? */
        g.strcache[i][0] = g.memerrmsg
        /* replace it with something fixed */


#
# Initialize the string table and the string cache
def luaS_init(L) -> None:
    g = G(L)
    i: "int" = None
    luaS_resize(L, MINSTRTABSIZE); /* initial size of string table */
    # pre-create memory-error message
    g.memerrmsg = luaS_newliteral(L, MEMERRMSG)
    luaC_fix(L, obj2gco(g.memerrmsg)); /* it should never be collected */
    for i in range(0, STRCACHE_SIZE):
        /* fill cache with valid strings */
    g.strcache[i][0] = g.memerrmsg



#
# creates a new string object
def createstrobj(L, str, l, tag, h) -> "TString":
    ts: "TString" = None
    o: "GCObject" = None
    totalsize: "size_t" = None
    /* total size of TString object */
    totalsize = sizelstring(l)
    o = luaC_newobj(L, tag, totalsize)
    ts = gco2ts(o)
    ts.hash = h
    ts.extra = 0
    memcpy(getaddrstr(ts), str, l * len(char))
    getaddrstr(ts)[l] = '\0'; /* ending 0 */
    return ts


def luaS_remove(L, ts) -> None:
    tb = &G(L).strt
    p = &tb.hash[lmod(ts.hash, tb.size)]
    while *p != ts:
        /* find previous element */
    p = &(*p).u.hnext
    *p = (*p).u.hnext; /* remove element from its list */
    tb.nuse -= 1


#
# checks whether short string exists and reuses it or creates a new one
def internshrstr(L, str, l) -> "TString":
    ts: "TString" = None
    g = G(L)
    h = luaS_hash(str, l, g.seed)
    list = &g.strt.hash[lmod(h, g.strt.size)]
    while True:  # was: for(ts = *list; ts != NULL; ts = ts->u.hnext)  TODO(snake): figure out what this loop does
        if l == ts.shrlen and (memcmp(str, getstr(ts), l * len(char)) == 0):
            # found!
            if isdead(g, ts):
                /* dead (but not collected yet)? */
            changewhite(ts); /* resurrect it */
            return ts
    if g.strt.nuse >= g.strt.size and g.strt.size <= MAX_INT/2:
        luaS_resize(L, g.strt.size * 2)
        list = g.strt.hash[lmod(h, g.strt.size)]; /* recompute with size */
    ts = createstrobj(L, str, l, LUA_TSHRSTR, h)
    ts.shrlen = cast_byte(l)
    ts.u.hnext = *list
    *list = ts
    g.strt.nuse += 1
    return ts


#
# new string (with explicit length)
def luaS_newlstr(L, str, l) -> "TString":
    if l <= LUAI_MAXSHORTLEN:
        /* short string? */
    return internshrstr(L, str, l)
    else:
        ts: "TString" = None
        if l + 1 > (MAX_SIZE - len(TString))/len(char):
            luaM_toobig(L)
        ts = createstrobj(L, str, l, LUA_TLNGSTR, G(L).seed)
        ts.u.lnglen = l
        return ts


#
# Create or reuse a zero-terminated string, first checking in the
# cache (using the string address as a key). The cache can contain
# only zero-terminated strings, so it is safe to use 'strcmp' to
# check hits.
def luaS_new(L, str) -> "TString":
    i = point2uint(str) % STRCACHE_SIZE; /* hash */
    p = G(L).strcache[i]
    if strcmp(str, getstr(p[0])) == 0:
        /* hit? */
    return p[0]
    /* that it is */
    else:
        { /* normal route */
    s = luaS_newlstr(L, str, strlen(str))
    p[0] = s
    return s


def luaS_newudata(L, s) -> "Udata":
    u: "Udata" = None
    o: "GCObject" = None
    if s > MAX_SIZE - len(Udata):
        luaM_toobig(L)
    o = luaC_newobj(L, LUA_TUSERDATA, sizeludata(s))
    u = gco2u(o)
    u.len = s
    u.metatable = None
    setuservalue(L, u, luaO_nilobject)
    return u
