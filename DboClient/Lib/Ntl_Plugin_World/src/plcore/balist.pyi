# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/balist.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/balist.h` (110 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : balist.h                                                      *
# *
# Purpose : list handling for engine                                      *
# *

# #ifndef RWLIST_H  (preprocessor? i barely know her)
RWLIST_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)

#
# Defines

SLIST_STARTSIZE = 20

# RWPUBLIC
#
# Global Types

RwSList = struct RwSList

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwSList:
    self.listElements: "RwUInt8" = None
    self.numElementsFilled: "RwInt32" = None
    self.numElementsAlloced: "RwInt32" = None
    self.entrySize: "RwInt32" = None
# #endif /* (!defined(DOXYGEN) */


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # SList functions
    extern RwSList *_rwSListCreate(RwInt32 size, RwUInt32 hint)
    extern RwBool _rwSListDestroy(RwSList *sList)
    extern RwBool _rwSListDestroyArray(RwUInt8 *array)
    extern void _rwSListDestroyEndEntries(RwSList *sList, RwInt32 amount)
    extern RwBool _rwSListDestroyEntry(RwSList *sList, RwInt32 entry)
    extern void _rwSListEmpty(RwSList *sList)
    extern void *_rwSListGetArray(RwSList *sList)
    extern void *_rwSListGetEntry(RwSList *sList, RwInt32 entry)
    extern void *_rwSListGetNewEntry(RwSList *sList, RwUInt32 hint)
    extern void *_rwSListGetNewEntries(RwSList *sList, RwInt32 entry, RwUInt32 hint)
    extern RwInt32 _rwSListGetNumEntries(const RwSList *sList)
    extern RwBool _rwSListReleaseArray(RwSList *sList)
    extern void *_rwSListToArray(RwSList *sList)
    extern void *_rwSListGetBegin(RwSList *sList)
    extern void *_rwSListGetEnd(RwSList *sList)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Comparibility macros

rwSListCreate = lambda size, hint: None
_rwSListCreate(size, hint)
rwSListDestroy = lambda sList: None
_rwSListDestroy(sList)
rwSListDestroyArray = lambda array: None
_rwSListDestroyArray(array)
rwSListDestroyEndEntries = lambda sList, amount: None
_rwSListDestroyEndEntries(sList, amount)
rwSListDestroyEntry = lambda sList, entry: None
_rwSListDestroyEntry(sList, entry)
rwSListEmpty = lambda sList: None
_rwSListEmpty(sList)
rwSListGetArray = lambda sList: None
_rwSListGetArray(sList)
rwSListGetEntry = lambda sList, entry: None
_rwSListGetEntry(sList, entry)
rwSListGetNewEntry = lambda sList, hint: None
_rwSListGetNewEntry(sList, hint)
rwSListGetNewEntries = lambda sList, entry, hint: None
_rwSListGetNewEntries(sList, entry, hint)
rwSListGetNumEntries = lambda sList: None
_rwSListGetNumEntries(sList)
rwSListReleaseArray = lambda sList: None
_rwSListReleaseArray(sList)
rwSListToArray = lambda sList: None
_rwSListToArray(sList)
rwSListGetBegin = lambda sList: None
_rwSListGetBegin(sList)
rwSListGetEnd = lambda sList: None
_rwSListGetEnd(sList)

# RWPUBLICEND

# #endif /* RWLIST_H */
