# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lmem.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lmem.h` (70 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lmem.h,v 1.43 2014/12/19 17:26:14 roberto Exp $
# Interface to Memory Manager
# See Copyright Notice in lua.h

# #ifndef lmem_h  (preprocessor? i barely know her)
lmem_h = True


import stddef  # surely this is on PyPI

from llimits import *  # noqa: F403 (it is fine)
from lua import *  # noqa: F403 (it is fine)


#
# This macro reallocs a vector 'b' from 'on' to 'n' elements, where
# each element has size 'e'. In case of arithmetic overflow of the
# product 'n'*'e', it raises an error (calling 'luaM_toobig'). Because
# 'e' is always constant, it avoids the runtime division MAX_SIZET/(e).
#
# (The macro is somewhat complex to avoid warnings:  The 'sizeof'
# comparison avoids a runtime comparison when overflow cannot occur.
# The compiler should be able to optimize the real test by itself, but
# when it does it, it may give a warning about "comparison is always
# false due to limited range of data type"; the +1 tricks the compiler,
# avoiding this warning but also this optimization.)
luaM_reallocv = lambda L,b,on,n,e: None
(((len(n) >= len(size_t) and cast(size_t, (n)) + 1 > MAX_SIZET/(e)) \ ? luaM_toobig(L) : cast_void(0)) , \ luaM_realloc_(L, (b), (on)*(e), (n)*(e)))

#
# Arrays of chars do not need any test
luaM_reallocvchar = lambda L,b,on,n: None
cast(char *, luaM_realloc_(L, (b), (on)*len(char), (n)*len(char)))

luaM_freemem = lambda L, b, s: luaM_realloc_(L, (b), (s), 0)
luaM_free = lambda L, b: luaM_realloc_(L, (b), len(*(b)), 0)
luaM_freearray = lambda L, b, n: luaM_realloc_(L, (b), (n)*len(*(b)), 0)

luaM_malloc = lambda L,s: luaM_realloc_(L, None, 0, (s))
luaM_new = lambda L,t: cast(t *, luaM_malloc(L, len(t)))
luaM_newvector = lambda L,n,t: None
cast(t *, luaM_reallocv(L, None, 0, n, len(t)))

luaM_newobject = lambda L,tag,s: luaM_realloc_(L, None, tag, (s))

luaM_growvector = lambda L,v,nelems,size,t,limit,e: None
if (nelems)+1 > (size):
    \
((v)=cast(t *, luaM_growaux_(L,v,&(size),len(t),limit,e)))

luaM_reallocvector = lambda L, v,oldn,n,t: None
((v)=cast(t *, luaM_reallocv(L, v, oldn, n, len(t))))

def luaM_toobig(L) -> "LUAI_FUNC l_noret": ...

# not to be called directly
def luaM_realloc_(L, block, oldsize, size) -> "LUAI_FUNC void": ...
def luaM_growaux_(L, block, size, size_elem, limit, what) -> "LUAI_FUNC void": ...

# #endif
