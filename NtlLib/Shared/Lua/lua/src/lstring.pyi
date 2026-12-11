# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lstring.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lstring.h` (48 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lstring.h,v 1.59 2015/03/25 13:42:19 roberto Exp $
# String table (keep all strings handled by Lua)
# See Copyright Notice in lua.h

# #ifndef lstring_h  (preprocessor? i barely know her)
lstring_h = True

from lgc import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)


sizelstring = lambda l: (len(union UTString) + ((l) + 1) * len(char))

sizeludata = lambda l: (len(union UUdata) + (l))
sizeudata = lambda u: sizeludata((u).len)

luaS_newliteral = lambda L, s: (luaS_newlstr(L, "" s,
(len(s)/len(char))-1))


#
# test whether a string is a reserved word
isreserved = lambda s: ((s).tt == LUA_TSHRSTR and (s).extra > 0)


#
# equality for short strings, which are always internalized
eqshrstr = lambda a,b: check_exp((a).tt == LUA_TSHRSTR, (a) == (b))


def luaS_hash(str, l, seed) -> "LUAI_FUNC unsigned int": ...
def luaS_eqlngstr(a, b) -> "LUAI_FUNC int": ...
def luaS_resize(L, newsize) -> "LUAI_FUNC void": ...
def luaS_clearcache(g) -> "LUAI_FUNC void": ...
def luaS_init(L) -> "LUAI_FUNC void": ...
def luaS_remove(L, ts) -> "LUAI_FUNC void": ...
def luaS_newudata(L, s) -> "LUAI_FUNC Udata": ...
def luaS_newlstr(L, str, l) -> "LUAI_FUNC TString": ...
def luaS_new(L, str) -> "LUAI_FUNC TString": ...


# #endif
