# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lzio.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lzio.h` (68 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lzio.h,v 1.30 2014/12/19 17:26:14 roberto Exp $
# Buffered streams
# See Copyright Notice in lua.h


# #ifndef lzio_h  (preprocessor? i barely know her)
lzio_h = True

from lua import *  # noqa: F403 (it is fine)

from lmem import *  # noqa: F403 (it is fine)


EOZ = (-1) /* end of stream */

ZIO = struct Zio

zgetc = lambda z: (((z).n -= 1)>0 ? cast_uchar(*(z).p += 1) : luaZ_fill(z))


@dataclass  # was a struct
class Mbuffer:
    self.buffer: "char" = None
    self.n: "size_t" = None
    self.buffsize: "size_t" = None

luaZ_initbuffer = lambda L, buff: ((buff).buffer = None, (buff).buffsize = 0)

luaZ_buffer = lambda buff: ((buff).buffer)
luaZ_sizebuffer = lambda buff: ((buff).buffsize)
luaZ_bufflen = lambda buff: ((buff).n)

luaZ_buffremove = lambda buff,i: ((buff).n -= (i))
luaZ_resetbuffer = lambda buff: ((buff).n = 0)


luaZ_resizebuffer = lambda L, buff, size: None
((buff).buffer = luaM_reallocvchar(L, (buff).buffer, \ (buff).buffsize, size), \ (buff).buffsize = size)

luaZ_freebuffer = lambda L, buff: luaZ_resizebuffer(L, buff, 0)


def luaZ_openspace(L, buff, n) -> "LUAI_FUNC char": ...
def luaZ_init(L, z, reader, data) -> "LUAI_FUNC void": ...
LUAI_FUNC size_t luaZ_read (ZIO* z, void *b, size_t n); /* read next n bytes */



# --------- Private Part ------------------

@dataclass  # was a struct
class Zio:
    self.n: "size_t" = None
    /* bytes still unread */
    self.p: "char" = None
    /* current position in buffer */
    self.reader: "lua_Reader" = None
    /* reader function */
    self.data: "void" = None
    /* additional data */
    lua_State *L; /* Lua state (for reader) */


def luaZ_fill(z) -> "LUAI_FUNC int": ...

# #endif
