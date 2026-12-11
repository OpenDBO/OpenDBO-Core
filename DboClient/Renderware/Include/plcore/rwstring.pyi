# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rwstring.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rwstring.h` (175 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rwstring.h                                                    *
# *
# Purpose : Abstraction API for string functions                          *
# *

# #ifndef RWSTRING_H  (preprocessor? i barely know her)
RWSTRING_H = True

#
# Includes

# For size_t defn
import stdlib  # surely this is on PyPI
import stdarg  # surely this is on PyPI

# #ifdef __ELATE__
import machine.ansi  # surely this is on PyPI
import alloca  # surely this is on PyPI
import stdarg  # surely this is on PyPI
# #endif

# for RwStream
from bastream import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

rwsprintf = RWSRCGLOBAL(stringFuncs).vecSprintf
rwvsprintf = RWSRCGLOBAL(stringFuncs).vecVsprintf
rwstrcpy = RWSRCGLOBAL(stringFuncs).vecStrcpy
rwstrncpy = RWSRCGLOBAL(stringFuncs).vecStrncpy
rwstrcat = RWSRCGLOBAL(stringFuncs).vecStrcat
rwstrncat = RWSRCGLOBAL(stringFuncs).vecStrncat
rwstrrchr = RWSRCGLOBAL(stringFuncs).vecStrrchr
rwstrchr = RWSRCGLOBAL(stringFuncs).vecStrchr
rwstrstr = RWSRCGLOBAL(stringFuncs).vecStrstr
rwstrcmp = RWSRCGLOBAL(stringFuncs).vecStrcmp
rwstrncmp = RWSRCGLOBAL(stringFuncs).vecStrncmp
rwstricmp = RWSRCGLOBAL(stringFuncs).vecStricmp
rwstrlen = RWSRCGLOBAL(stringFuncs).vecStrlen
rwstrupr = RWSRCGLOBAL(stringFuncs).vecStrupr
rwstrlwr = RWSRCGLOBAL(stringFuncs).vecStrlwr
rwstrtok = RWSRCGLOBAL(stringFuncs).vecStrtok
rwsscanf = RWSRCGLOBAL(stringFuncs).vecSscanf

rwstrdup = lambda _result, _string: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
_result = (None); \
\
if (None) != (_string):
    \
{ \
_result = (RwChar *) \
RwMalloc( (rwstrlen(_string) + 1) * \ len(RwChar), \ rwID_STRING | \ rwMEMHINTDUR_EVENT); \
\
if (None) != (_result):
    \
{ \
rwstrcpy(_result, _string); \
\
\
\
while 0:
    pass  # TODO(snake): port the rest of this


    #
    # Global Types

    # typedef int (*vecSprintfFunc)(RwChar *buffer, const RwChar *format, ...) /* __RWFORMAT__(printf, 2, 3) */
# typedef int (*vecVsprintfFunc)(RwChar *buffer, const RwChar *format, va_list argptr)
# typedef RwChar *(*vecStrcpyFunc)(RwChar *dest, const RwChar *srce)
# typedef RwChar *(*vecStrncpyFunc)(RwChar *dest, const RwChar *srce, size_t size)
# typedef RwChar *(*vecStrcatFunc)(RwChar *dest, const RwChar *srce)
# typedef RwChar *(*vecStrncatFunc)(RwChar *dest, const RwChar *srce, size_t size)
# typedef RwChar *(*vecStrrchrFunc)(const RwChar *string, int findThis)
# typedef RwChar *(*vecStrchrFunc)(const RwChar *string, int findThis)
# typedef RwChar *(*vecStrstrFunc)(const RwChar *string, const RwChar *findThis)
# typedef int (*vecStrcmpFunc)(const RwChar *string1, const RwChar *string2)
# typedef int (*vecStrncmpFunc)(const RwChar *string1, const RwChar *string2, size_t max_size)
# typedef int (*vecStricmpFunc)(const RwChar *string1, const RwChar *string2)
# typedef size_t (*vecStrlenFunc)(const RwChar *string)
# typedef RwChar *(*vecStruprFunc)(RwChar *string)
# typedef RwChar *(*vecStrlwrFunc)(RwChar *string)
# typedef RwChar *(*vecStrtokFunc)(RwChar *string, const RwChar *delimit)
# typedef int (*vecSscanfFunc)(const RwChar *buffer, const RwChar *format, ...) /* __RWFORMAT__(scanf, 2, 3) */

RwStringFunctions = struct RwStringFunctions

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwStringFunctions:
    self.vecSprintf: "vecSprintfFunc" = None
    self.vecVsprintf: "vecVsprintfFunc" = None
    self.vecStrcpy: "vecStrcpyFunc" = None
    self.vecStrncpy: "vecStrncpyFunc" = None
    self.vecStrcat: "vecStrcatFunc" = None
    self.vecStrncat: "vecStrncatFunc" = None
    self.vecStrrchr: "vecStrrchrFunc" = None
    self.vecStrchr: "vecStrchrFunc" = None
    self.vecStrstr: "vecStrstrFunc" = None
    self.vecStrcmp: "vecStrcmpFunc" = None
    self.vecStrncmp: "vecStrncmpFunc" = None
    self.vecStricmp: "vecStricmpFunc" = None
    self.vecStrlen: "vecStrlenFunc" = None
    self.vecStrupr: "vecStruprFunc" = None
    self.vecStrlwr: "vecStrlwrFunc" = None
    self.vecStrtok: "vecStrtokFunc" = None
    self.vecSscanf: "vecSscanfFunc" = None
# #endif /* (!defined(DOXYGEN)) */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    RwBool: "extern" = None
    _rwStringOpen(void)

    void: "extern" = None
    _rwStringClose(void)

    RwBool: "extern" = None
    _rwStringDestroy(RwChar * string)

    RwUInt32: "extern" = None
    _rwStringStreamGetSize(const RwChar * string)

    extern const RwChar *
    _rwStringStreamWrite(const RwChar * string, RwStream * stream)

    extern RwChar *
    _rwStringStreamFindAndRead(RwChar *string, RwStream * stream)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWSTRING_H */
