# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/ldebug.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/ldebug.h` (40 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: ldebug.h,v 2.14 2015/05/22 17:45:56 roberto Exp $
# Auxiliary functions from Debug Interface module
# See Copyright Notice in lua.h

# #ifndef ldebug_h  (preprocessor? i barely know her)
ldebug_h = True


from lstate import *  # noqa: F403 (it is fine)


pcRel = lambda pc, p: (cast(int, (pc) - (p).code) - 1)

getfuncline = lambda f,pc: (((f).lineinfo) ? (f).lineinfo[pc] : -1)

resethookcount = lambda L: (L.hookcount = L.basehookcount)


def luaG_typeerror(L, o, opname) -> "LUAI_FUNC l_noret": ...
def luaG_concaterror(L, p1, p2) -> "LUAI_FUNC l_noret": ...
def luaG_opinterror(L, p1, p2, msg) -> "LUAI_FUNC l_noret": ...
def luaG_tointerror(L, p1, p2) -> "LUAI_FUNC l_noret": ...
def luaG_ordererror(L, p1, p2) -> "LUAI_FUNC l_noret": ...
def luaG_runerror(L, fmt, *args) -> "LUAI_FUNC l_noret": ...
def luaG_addinfo(L, msg, src, line) -> "LUAI_FUNC const char": ...
def luaG_errormsg(L) -> "LUAI_FUNC l_noret": ...
def luaG_traceexec(L) -> "LUAI_FUNC void": ...


# #endif
