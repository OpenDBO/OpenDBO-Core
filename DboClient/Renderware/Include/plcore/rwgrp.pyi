# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rwgrp.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rwgrp.h` (127 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rwgrp.h                                                       *
# *
# Purpose : Binary file group handling                                    *
# *

# #ifndef RWBRP_H  (preprocessor? i barely know her)
RWGRP_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines
rwCHUNKGROUPMAXNAME = 32

rwCHUNKGROUPVERSION = 0x01

#
# Global Types

RwChunkGroup = struct RwChunkGroup

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwchunkgroup
# \struct RwChunkGroup
# Holds the RenderWare stream group data.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwChunkGroup:
    self.name = [None] * rwCHUNKGROUPMAXNAME + 1  # was RwChar[rwCHUNKGROUPMAXNAME + 1]
    /**< Name identifier for the group. */


# RWPUBLICEND

rwChunkGroupGlobals = struct rwChunkGroupGlobals
@dataclass  # was a struct
class rwChunkGroupGlobals:
    self.groupFList: "RwFreeList" = None

#
# Global Variables

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    # RWPUBLICEND

    #
    # Internal functions.

    extern void *
    _rwChunkGroupOpen(void *instance, RwInt32 __RWUNUSED__ offset , RwInt32 __RWUNUSED__ size )

    extern void *
    _rwChunkGroupClose(void *instance, RwInt32 __RWUNUSED__ offset , RwInt32 __RWUNUSED__ size )

    # RWPUBLIC

    #
    # API Functions.
    void: "extern" = None
    RwChunkGroupSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    extern RwChunkGroup *
    RwChunkGroupCreate( void )

    RwBool: "extern" = None
    RwChunkGroupDestroy( RwChunkGroup *grp )

    extern RwChunkGroup *
    RwChunkGroupBeginStreamRead( RwStream *stream )

    extern RwChunkGroup *
    RwChunkGroupEndStreamRead( RwChunkGroup *grp, RwStream *stream )

    extern const RwChunkGroup *
    RwChunkGroupBeginStreamWrite(const RwChunkGroup *grp, RwStream *stream )

    extern const RwChunkGroup *
    RwChunkGroupEndStreamWrite(const RwChunkGroup *grp, RwStream *stream)

    RwUInt32: "extern" = None
    RwChunkGroupStreamGetSize(const RwChunkGroup *grp)

    extern RwChunkGroup *
    RwChunkGroupSetName( RwChunkGroup *grp, const RwChar * name)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWGRP_H */
