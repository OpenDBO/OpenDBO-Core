# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lapi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lapi.h` (25 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lapi.h,v 2.9 2015/03/06 19:49:50 roberto Exp $
# Auxiliary functions from Lua API
# See Copyright Notice in lua.h

# #ifndef lapi_h  (preprocessor? i barely know her)
lapi_h = True


from llimits import *  # noqa: F403 (it is fine)
from lstate import *  # noqa: F403 (it is fine)

api_incr_top = lambda L: {L.top += 1; api_check(L, L.top <= L.ci.top,
"stack overflow")
}

adjustresults = lambda L,nres: None

api_checknelems = lambda L,n: api_check(L, (n) < (L.top - L.ci.func),
"not enough elements in the stack")


# #endif
