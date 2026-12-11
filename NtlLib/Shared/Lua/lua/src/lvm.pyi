# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lvm.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lvm.h` (69 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lvm.h,v 2.35 2015/02/20 14:27:53 roberto Exp $
# Lua virtual machine
# See Copyright Notice in lua.h

# #ifndef lvm_h  (preprocessor? i barely know her)
lvm_h = True


from ldo import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from ltm import *  # noqa: F403 (it is fine)


# #if !defined(LUA_NOCVTN2S)
cvt2str = lambda o: ttisnumber(o)
# #else
cvt2str = lambda o: 0 /* no conversion from numbers to strings */
# #endif


# #if !defined(LUA_NOCVTS2N)
cvt2num = lambda o: ttisstring(o)
# #else
cvt2num = lambda o: 0 /* no conversion from strings to numbers */
# #endif


#
# You can define LUA_FLOORN2I if you want to convert floats to integers
# by flooring them (instead of raising an error if they are not
# integral values)
# #if !defined(LUA_FLOORN2I)
LUA_FLOORN2I = 0
# #endif


tonumber = lambda o,n: None
(ttisfloat(o) ? (*(n) = fltvalue(o), 1) : luaV_tonumber_(o,n))

tointeger = lambda o,i: None
(ttisinteger(o) ? (*(i) = ivalue(o), 1) : luaV_tointeger(o,i,LUA_FLOORN2I))

intop = lambda op,v1,v2: l_castU2S(l_castS2Uop l_castS2U(v2))

luaV_rawequalobj = lambda t1,t2: luaV_equalobj(None,t1,t2)


def luaV_equalobj(L, t1, t2) -> "LUAI_FUNC int": ...
def luaV_lessthan(L, l, r) -> "LUAI_FUNC int": ...
def luaV_lessequal(L, l, r) -> "LUAI_FUNC int": ...
def luaV_tonumber_(obj, n) -> "LUAI_FUNC int": ...
def luaV_tointeger(obj, p, mode) -> "LUAI_FUNC int": ...
def luaV_gettable(L, t, key, val) -> "LUAI_FUNC void": ...
def luaV_settable(L, t, key, val) -> "LUAI_FUNC void": ...
def luaV_finishOp(L) -> "LUAI_FUNC void": ...
def luaV_execute(L) -> "LUAI_FUNC void": ...
def luaV_concat(L, total) -> "LUAI_FUNC void": ...
def luaV_div(L, x, y) -> "LUAI_FUNC lua_Integer": ...
def luaV_mod(L, x, y) -> "LUAI_FUNC lua_Integer": ...
def luaV_shiftl(x, y) -> "LUAI_FUNC lua_Integer": ...
def luaV_objlen(L, ra, rb) -> "LUAI_FUNC void": ...

# #endif
