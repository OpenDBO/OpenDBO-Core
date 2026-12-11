# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/ldo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/ldo.h` (47 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: ldo.h,v 2.22 2015/05/22 17:48:19 roberto Exp $
# Stack and Call structure of Lua
# See Copyright Notice in lua.h

# #ifndef ldo_h  (preprocessor? i barely know her)
ldo_h = True


from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)


luaD_checkstack = lambda L,n: if (L.stack_last - L.top <= (n))
luaD_growstack(L, n); else condmovestack(L)


incr_top = lambda L: {L.top += 1; luaD_checkstack(L,0);}

savestack = lambda L,p: ((p) - L.stack)
restorestack = lambda L,n: ((L.stack + (n)))


# type of protected functions, to be ran by 'runprotected'
# typedef void (*Pfunc) (lua_State *L, void *ud)

def luaD_protectedparser(L, z, name, mode) -> "LUAI_FUNC int": ...
def luaD_hook(L, event, line) -> "LUAI_FUNC void": ...
def luaD_precall(L, func, nresults) -> "LUAI_FUNC int": ...
def luaD_call(L, func, nResults, allowyield) -> "LUAI_FUNC void": ...
def luaD_pcall(L, func, u, oldtop, ef) -> "LUAI_FUNC int": ...
def luaD_poscall(L, firstResult, nres) -> "LUAI_FUNC int": ...
def luaD_reallocstack(L, newsize) -> "LUAI_FUNC void": ...
def luaD_growstack(L, n) -> "LUAI_FUNC void": ...
def luaD_shrinkstack(L) -> "LUAI_FUNC void": ...

def luaD_throw(L, errcode) -> "LUAI_FUNC l_noret": ...
def luaD_rawrunprotected(L, f, ud) -> "LUAI_FUNC int": ...

# #endif
