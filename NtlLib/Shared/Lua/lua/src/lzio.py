# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lzio.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lzio.c` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lzio.c,v 1.36 2014/11/02 19:19:04 roberto Exp $
# Buffered streams
# See Copyright Notice in lua.h

lzio_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import string  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from llimits import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)
from lzio import *  # noqa: F403 (it is fine)


def luaZ_fill(z) -> "int":
    size: "size_t" = None
    L = z.L
    buff: "char" = None
    lua_unlock(L)
    buff = z.reader(L, z.data, size)
    lua_lock(L)
    if buff == None or size == 0:
        return EOZ
    z.n = size - 1
    /* discount char being returned */
    z.p = buff
    return cast_uchar(*(z.p += 1))


def luaZ_init(L, z, reader, data) -> None:
    z.L = L
    z.reader = reader
    z.data = data
    z.n = 0
    z.p = None


# --------------------------------------------------------------- read ---
def luaZ_read(z, b, n) -> "size_t":
    while n:
        m: "size_t" = None
        if z.n == 0:
            { /* no bytes in buffer? */
        if luaZ_fill(z) == EOZ:
            /* try to read more */
        return n
        /* no more input
        return number of missing bytes */
        else:
            z.n += 1
            /* luaZ_fill consumed first byte
            put it back */
            z.p -= 1
    m = (n <= z.n) ? n : z.n; /* min. between n and z.n */
    memcpy(b, z.p, m)
    z.n -= m
    z.p += m
    b = b + m
    n -= m
return 0

# ------------------------------------------------------------------------
def luaZ_openspace(L, buff, n) -> "char":
    if n > buff.buffsize:
        if n < LUA_MINBUFFER:
            n = LUA_MINBUFFER
        luaZ_resizebuffer(L, buff, n)
    return buff.buffer
