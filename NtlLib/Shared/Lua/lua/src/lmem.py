# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lmem.py

Python module, lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lmem.c` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lmem.c,v 1.91 2015/03/06 19:45:54 roberto Exp $
# Interface to Memory Manager
# See Copyright Notice in lua.h

lmem_c = True
LUA_CORE = True

from lprefix import *  # noqa: F403 (it is fine)


import stddef  # surely this is on PyPI

from lua import *  # noqa: F403 (it is fine)

from ldebug import *  # noqa: F403 (it is fine)
from ldo import *  # noqa: F403 (it is fine)
from lgc import *  # noqa: F403 (it is fine)
from lmem import *  # noqa: F403 (it is fine)
from lobject import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)



#
# About the realloc function:
# void * frealloc (void *ud, void *ptr, size_t osize, size_t nsize);
# ('osize' is the old size, 'nsize' is the new size)
#
# * frealloc(ud, NULL, x, s) creates a new block of size 's' (no
# matter 'x').
#
# * frealloc(ud, p, x, 0) frees the block 'p'
# (in this specific case, frealloc must return NULL);
# particularly, frealloc(ud, NULL, 0, 0) does nothing
# (which is equivalent to free(NULL) in ISO C)
#
# frealloc returns NULL if it cannot create or reallocate the area
# (any reallocation to an equal or smaller size cannot fail!)



MINSIZEARRAY = 4


def luaM_growaux_(L, block, size, size_elems, limit, what) -> None:
    newblock: "void" = None
    newsize: "int" = None
    if *size >= limit/2:
        { /* cannot double it? */
    if *size >= limit:
        /* cannot grow even a little? */
    luaG_runerror(L, "too many %s (limit is %d)", what, limit)
    newsize = limit
    /* still have at least one free place */
else:
    newsize = (*size)*2
    if newsize < MINSIZEARRAY:
        newsize = MINSIZEARRAY
        /* minimum size */
newblock = luaM_reallocv(L, block, *size, newsize, size_elems)
*size = newsize
/* update only when everything else is OK */
return newblock


def luaM_toobig(L) -> "l_noret":
    luaG_runerror(L, "memory allocation error: block too big")



#
# generic allocation routine.
def luaM_realloc_(L, block, osize, nsize) -> None:
    newblock: "void" = None
    g = G(L)
    realosize = (block) ? osize : 0
    lua_assert((realosize == 0) == (block == None))
    # #if defined(HARDMEMTESTS)  (preprocessor? i barely know her)
    if nsize > realosize and g.gcrunning:
        luaC_fullgc(L, 1); /* force a GC whenever possible */
    # #endif
    newblock = (*g.frealloc)(g.ud, block, osize, nsize)
    if newblock == None and nsize > 0:
        lua_assert(nsize > realosize); /* cannot fail when shrinking a block */
        if g.version:
            { /* is state fully built? */
        luaC_fullgc(L, 1); /* try to free some memory... */
        newblock = (*g.frealloc)(g.ud, block, osize, nsize); /* try again */
    if newblock == None:
        luaD_throw(L, LUA_ERRMEM)
lua_assert((nsize == 0) == (newblock == None))
g.GCdebt = (g.GCdebt + nsize) - realosize
return newblock
