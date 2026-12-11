# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lundump.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lundump.h` (34 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lundump.h,v 1.44 2014/06/19 18:27:20 roberto Exp $
# load precompiled Lua chunks
# See Copyright Notice in lua.h

# #ifndef lundump_h  (preprocessor? i barely know her)
lundump_h = True

from llimits import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)


# data to catch conversion errors
LUAC_DATA = "\x19\x93\r\n\x1a\n"

LUAC_INT = 0x5678
LUAC_NUM = cast_num(370.5)

MYINT = lambda s: (s[0]-'0')
LUAC_VERSION = (MYINT(LUA_VERSION_MAJOR)*16+MYINT(LUA_VERSION_MINOR))
LUAC_FORMAT = 0 /* self is the official format */

# load one chunk; from lundump.c
def luaU_undump(L, Z, buff, name) -> "LUAI_FUNC LClosure": ...

# dump one chunk; from ldump.c
def luaU_dump(L, f, w, data, strip) -> "LUAI_FUNC int": ...

# #endif
