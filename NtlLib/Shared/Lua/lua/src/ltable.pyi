# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/ltable.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/ltable.h` (54 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: ltable.h,v 2.20 2014/09/04 18:15:29 roberto Exp $
# Lua tables (hash)
# See Copyright Notice in lua.h

# #ifndef ltable_h  (preprocessor? i barely know her)
ltable_h = True

from lobject import *  # noqa: F403 (it is fine)


gnode = lambda t,i: (&(t).node[i])
gval = lambda n: (&(n).i_val)
gnext = lambda n: ((n).i_key.nk.next)


# 'const' to avoid wrong writings that can mess up field 'next'
gkey = lambda n: cast(const TValue*, (&(n).i_key.tvk))

wgkey = lambda n: (&(n).i_key.nk)

invalidateTMcache = lambda t: ((t).flags = 0)


# returns the key, given the value of a table entry
keyfromval = lambda v: None
(gkey(cast(Node *, cast(char *, (v)) - offsetof(Node, i_val))))


def luaH_getint(t, key) -> "LUAI_FUNC const TValue": ...
def luaH_setint(L, t, key, value) -> "LUAI_FUNC void": ...
def luaH_getstr(t, key) -> "LUAI_FUNC const TValue": ...
def luaH_get(t, key) -> "LUAI_FUNC const TValue": ...
def luaH_newkey(L, t, key) -> "LUAI_FUNC TValue": ...
def luaH_set(L, t, key) -> "LUAI_FUNC TValue": ...
def luaH_new(L) -> "LUAI_FUNC Table": ...
def luaH_resize(L, t, nasize, nhsize) -> "LUAI_FUNC void": ...
def luaH_resizearray(L, t, nasize) -> "LUAI_FUNC void": ...
def luaH_free(L, t) -> "LUAI_FUNC void": ...
def luaH_next(L, t, key) -> "LUAI_FUNC int": ...
def luaH_getn(t) -> "LUAI_FUNC int": ...


# #if defined(LUA_DEBUG)
def luaH_mainposition(t, key) -> "LUAI_FUNC Node": ...
def luaH_isdummy(n) -> "LUAI_FUNC int": ...
# #endif


# #endif
