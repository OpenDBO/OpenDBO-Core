# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/baresour.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/baresour.h` (165 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baresour.h                                                    *
# *
# Purpose : Resource handling                                             *
# *

# #ifndef RWRESOUR_H  (preprocessor? i barely know her)
RWRESOUR_H = True

#
# Includes

from balibtyp import *  # noqa: F403 (it is fine)
from batypes import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC

RWRESOURCESGLOBAL = lambda var: (RWPLUGINOFFSET(rwResourcesGlobals,
RwEngineInstance, resourcesModule.globalsOffset).var)
# RWPUBLICEND

#
# Global Types

# RWPUBLIC
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwresources
# \struct RwResEntry
# RwResEntry object. Instanced data block in resources arena.
# This should be considered an opaque
# type. Use the RwResEntry API functions to access.
# #endif /* RWADOXYGENEXTERNAL */
RwResEntry = struct RwResEntry

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwresources
# \ref RwResEntryDestroyNotify type represents the function
# called from \ref RwResourcesFreeResEntry (and indirectly from
# \ref RwResourcesEmptyArena) immediately before the memory used by the
# specified resources entry is released.
#
# \param  resEntry   Pointer to the instanced data.
# #endif /* RWADOXYGENEXTERNAL */
# typedef void        (*RwResEntryDestroyNotify) (RwResEntry * resEntry)

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwResEntry:
    self.link: "RwLLLink" = None
    /* Node in the list of resource elements */
    self.size: "RwInt32" = None
    /* Size of self node */
    self.owner: "void" = None
    /* Owner of self node */
    RwResEntry **ownerRef; /* Pointer to pointer to self (enables de-alloc) */
    self.destroyNotify: "RwResEntryDestroyNotify" = None
    /* This is called right before destruction */
# #endif /* (!defined(DOXYGEN)) */

rwResources = struct rwResources

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rwResources:
    self.maxSize: "RwInt32" = None
    self.currentSize: "RwInt32" = None
    self.reusageSize: "RwInt32" = None

    self.memHeap: "void" = None

    self.entriesA: "RwLinkList" = None
    self.entriesB: "RwLinkList" = None

    self.freeEntries: "RwLinkList" = None
    self.usedEntries: "RwLinkList" = None


rwResourcesGlobals = struct rwResourcesGlobals
@dataclass  # was a struct
class rwResourcesGlobals:
    self.res: "rwResources" = None
# #endif /* (!defined(DOXYGEN)) */

# RWPUBLICEND

#
# Function prototypes

# RWPUBLIC

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    # Setting the resources arena size
    extern RwBool RwResourcesSetArenaSize(RwUInt32 size)
    extern RwInt32 RwResourcesGetArenaSize(void)
    extern RwInt32 RwResourcesGetArenaUsage(void)
    extern RwBool RwResourcesEmptyArena(void)

    # Allocate
    extern RwResEntry *RwResourcesAllocateResEntry(void *owner, RwResEntry **ownerRef, RwInt32 size, RwResEntryDestroyNotify destroyNotify)
    # Deallocate
    extern RwBool RwResourcesFreeResEntry(RwResEntry * entry)
    # Mark all as unused
    extern void _rwResourcesPurge(void)

    #@{ 20050513 DDonSS : Threadsafe
    # Lock 처리를 위해 Release에서도 Macro가 아닌 함수를 이용하도록 변경
    # #if ((defined(RWDEBUG)) || (defined(RWSUPPRESSINLINE)) || ( defined( USE_THREADSAFE_RESARENA ) ) )
    # Mark as used
    extern RwResEntry *RwResourcesUseResEntry(RwResEntry * entry)
    # #endif /* ((defined(RWDEBUG)) || (defined(RWSUPPRESSINLINE)) || ( defined ( USE_THREADSAFE_RESARENA ) ) ) */
    #@} DDonSS

    resourcesModule: "RwModuleInfo" = None

    # RWPUBLICEND

    # Opening and closing
    extern void *_rwResourcesOpen(void *instance, RwInt32 offset, RwInt32 size)
    extern void *_rwResourcesClose(void *instance, RwInt32 offset, RwInt32 size)

    # RWPUBLIC

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

#@{ 20050513 DDonSS : Threadsafe
# Lock 처리를 위해 Release에서도 Macro가 아닌 함수를 이용하도록 변경
# #if ((!defined(RWDEBUG)) && (!defined(RWSUPPRESSINLINE)) && ( ! defined( USE_THREADSAFE_RESARENA ) ) )
RwResourcesUseResEntry = lambda _ntry: None
((((_ntry).link.next)? \ (rwLinkListRemoveLLLink(&((_ntry).link)), \ rwLinkListAddLLLink(RWRESOURCESGLOBAL(res.usedEntries), \ &((_ntry).link))): \ None), \ (_ntry))
# #endif /* ((!defined(RWDEBUG)) && (!defined(RWSUPPRESSINLINE)) && ( ! defined( USE_THREADSAFE_RESARENA ) ) ) */
#@} DDonSS

# RWPUBLICEND

# #endif                          /* RWRESOUR_H */
