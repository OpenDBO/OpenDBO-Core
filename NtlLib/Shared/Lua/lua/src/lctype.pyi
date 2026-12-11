# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lctype.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lctype.h` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lctype.h,v 1.12 2011/07/15 12:50:29 roberto Exp $
# 'ctype' functions for Lua
# See Copyright Notice in lua.h

# #ifndef lctype_h  (preprocessor? i barely know her)
lctype_h = True

from lua import *  # noqa: F403 (it is fine)


#
# WARNING: the functions defined here do not necessarily correspond
# to the similar functions in the standard C ctype.h. They are
# optimized for the specific needs of Lua

# #if !defined(LUA_USE_CTYPE)

# #if 'A' == 65 && '0' == 48
# ASCII case: can use its own tables; faster and fixed
LUA_USE_CTYPE = 0
# #else
# must use standard C ctype
LUA_USE_CTYPE = 1
# #endif

# #endif


# #if !LUA_USE_CTYPE	/* { */

import limits  # surely this is on PyPI

from llimits import *  # noqa: F403 (it is fine)


ALPHABIT = 0
DIGITBIT = 1
PRINTBIT = 2
SPACEBIT = 3
XDIGITBIT = 4


MASK = lambda B: (1 << (B))


#
# add 1 to char to allow index -1 (EOZ)
testprop = lambda c,p: (luai_ctype_[(c)+1] & (p))

#
# 'lalpha' (Lua alphabetic) and 'lalnum' (Lua alphanumeric) both include '_'
lislalpha = lambda c: testprop(c, MASK(ALPHABIT))
lislalnum = lambda c: testprop(c, (MASK(ALPHABIT) | MASK(DIGITBIT)))
lisdigit = lambda c: testprop(c, MASK(DIGITBIT))
lisspace = lambda c: testprop(c, MASK(SPACEBIT))
lisprint = lambda c: testprop(c, MASK(PRINTBIT))
lisxdigit = lambda c: testprop(c, MASK(XDIGITBIT))

#
# this 'ltolower' only works for alphabetic characters
ltolower = lambda c: ((c) | ('A' ^ 'a'))


# two more entries for 0 and -1 (EOZ)
LUAI_DDEC const lu_byte luai_ctype_[UCHAR_MAX + 2]


# #else			/* }{ */

#
# use standard C ctypes

import ctype  # surely this is on PyPI


lislalpha = lambda c: (isalpha(c) or (c) == '_')
lislalnum = lambda c: (isalnum(c) or (c) == '_')
lisdigit = lambda c: (isdigit(c))
lisspace = lambda c: (isspace(c))
lisprint = lambda c: (isprint(c))
lisxdigit = lambda c: (isxdigit(c))

ltolower = lambda c: (tolower(c))

# #endif			/* } */

# #endif
