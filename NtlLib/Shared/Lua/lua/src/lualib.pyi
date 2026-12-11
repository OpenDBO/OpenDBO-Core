# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lualib.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lualib.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lualib.h,v 1.44 2014/02/06 17:32:33 roberto Exp $
# Lua standard libraries
# See Copyright Notice in lua.h


# #ifndef lualib_h  (preprocessor? i barely know her)
lualib_h = True

from lua import *  # noqa: F403 (it is fine)



def int(L) -> "LUAMOD_API": ...

LUA_COLIBNAME = "coroutine"
def int(L) -> "LUAMOD_API": ...

LUA_TABLIBNAME = "table"
def int(L) -> "LUAMOD_API": ...

LUA_IOLIBNAME = "io"
def int(L) -> "LUAMOD_API": ...

LUA_OSLIBNAME = "os"
def int(L) -> "LUAMOD_API": ...

LUA_STRLIBNAME = "string"
def int(L) -> "LUAMOD_API": ...

LUA_UTF8LIBNAME = "utf8"
def int(L) -> "LUAMOD_API": ...

LUA_BITLIBNAME = "bit32"
def int(L) -> "LUAMOD_API": ...

LUA_MATHLIBNAME = "math"
def int(L) -> "LUAMOD_API": ...

LUA_DBLIBNAME = "debug"
def int(L) -> "LUAMOD_API": ...

LUA_LOADLIBNAME = "package"
def int(L) -> "LUAMOD_API": ...


# open all previous libraries
def void(L) -> "LUALIB_API": ...



# #if !defined(lua_assert)
lua_assert = lambda x: ((void)0)
# #endif


# #endif
