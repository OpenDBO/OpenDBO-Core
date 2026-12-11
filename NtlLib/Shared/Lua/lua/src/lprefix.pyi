# -*- coding: utf-8 -*-
"""
NtlLib/Shared/Lua/lua/src/lprefix.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/Lua/lua/src/lprefix.h` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# $Id: lprefix.h,v 1.2 2014/12/29 16:54:13 roberto Exp $
# Definitions for Lua code that must come before any other header file
# See Copyright Notice in lua.h

# #ifndef lprefix_h  (preprocessor? i barely know her)
lprefix_h = True


#
# Allows POSIX/XSI stuff
# #if !defined(LUA_USE_C89)	/* { */

# #if !defined(_XOPEN_SOURCE)
_XOPEN_SOURCE = 600
# #elif _XOPEN_SOURCE == 0
# #undef _XOPEN_SOURCE  /* use -D_XOPEN_SOURCE=0 to undefine it */
# #endif

#
# Allows manipulation of large files in gcc and some other compilers
# #if !defined(LUA_32BITS) && !defined(_FILE_OFFSET_BITS)
_LARGEFILE_SOURCE = 1
_FILE_OFFSET_BITS = 64
# #endif

# #endif				/* } */


#
# Windows stuff
# #if defined(_WIN32) 	/* { */

# #if !defined(_CRT_SECURE_NO_WARNINGS)
_CRT_SECURE_NO_WARNINGS = /* avoid warnings about ISO C functions */
# #endif

# #endif			/* } */

# #endif
