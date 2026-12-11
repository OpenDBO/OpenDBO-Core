# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/bastream.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/bastream.h` (266 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Module  : bastream.h                                                    *
# *
# Purpose : Stream handling                                               *
# *

# #ifndef RWSTREAM_H  (preprocessor? i barely know her)
RWSTREAM_H = True

#
# Includes

from bamemory import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

rwSTREAMSTACKSIZE = 512

#@{ 20050509 DDonSS
# if (RwFseek(fp, offset, SEEK_CUR))를 위해 추가
# #ifndef SEEK_SET
SEEK_SET = 0 /* Seek from beginning of file. */
SEEK_CUR = 1 /* Seek from current position. */
SEEK_END = 2 /* Set file pointer to EOF plus "offset" */
# #endif
#@} DDonSS

#
# Global Types

#
# \ingroup rwstream
# \ref RwStreamType
# This type represents the different types of stream that
# can be used.
# See API section \ref rwstream
class RwStreamType(IntEnum):
    rwNASTREAM = 0
    /**<Invalid stream type */ = auto()
    rwSTREAMFILE = auto()
    /**<File */ = auto()
    rwSTREAMFILENAME = auto()
    /**<File name */ = auto()
    rwSTREAMMEMORY = auto()
    /**<Memory*/ = auto()
    rwSTREAMCUSTOM = auto()
    /**<Custom */ = auto()
    rwSTREAMTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwStreamType = enum RwStreamType

#
# \ingroup rwstream
# \ref RwStreamAccessType
# This type represents the options available for
# accessing a stream when it is opened.
# See API section \ref rwstream
class RwStreamAccessType(IntEnum):
    rwNASTREAMACCESS = 0
    /**<Invalid stream access */ = auto()
    rwSTREAMREAD = auto()
    /**<Read */ = auto()
    rwSTREAMWRITE = auto()
    /**<Write */ = auto()
    rwSTREAMAPPEND = auto()
    /**<Append */ = auto()
    rwSTREAMACCESSTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwStreamAccessType = enum RwStreamAccessType

# Memory stream
#
# \ingroup rwstream
# \struct RwStreamMemory
# This should be considered an opaque type.
# Use the RwStream API functions to access.
RwStreamMemory = struct RwStreamMemory
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwStreamMemory:
    self.position: "RwUInt32" = None
    /* Current 'memory' position 0 is first byte */
    self.nSize: "RwUInt32" = None
    /* Space allocated currently */
    self.memBlock: "RwUInt8" = None
    /* Current memory block pointer */
# #endif /* (!defined(DOXYGEN)) */


RwStreamFile = union RwStreamFile
#
# \ingroup rwstream
# \union RwStreamFile
# This type is used to represent a file pointer for
# accessing data on disk through the stream mechanism.
# See API section \ref rwstream.
class RwStreamFile:
    self.fpFile: "void" = None
    /**< file pointer */
    self.constfpFile: "void" = None
    /**< const file pointer */


# Custom stream function pointer types
# typedef             RwBool(*rwCustomStreamFnClose) (void *data)
# typedef             RwUInt32(*rwCustomStreamFnRead) (void *data, void *buffer, RwUInt32 length)
# typedef             RwBool(*rwCustomStreamFnWrite) (void *data, const void *buffer,  RwUInt32 length)
# typedef             RwBool(*rwCustomStreamFnSkip) (void *data,  RwUInt32 offset)

# Custom stream
#
# \ingroup rwstream
# \struct  RwStreamCustom
# This should be considered an opaque type.
# Use the RwStream API functions to access.
RwStreamCustom = struct RwStreamCustom
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwStreamCustom:
    self.sfnclose: "rwCustomStreamFnClose" = None
    self.sfnread: "rwCustomStreamFnRead" = None
    self.sfnwrite: "rwCustomStreamFnWrite" = None
    self.sfnskip: "rwCustomStreamFnSkip" = None
    self.data: "void" = None
# #endif /* (!defined(DOXYGEN)) */

# Stream

RwStreamUnion = union RwStreamUnion
#
# \ingroup rwstream
# \union RwStreamUnion
# The union of all supported stream types
class RwStreamUnion:
    self.memory: "RwStreamMemory" = None
    /**< memory */
    self.file: "RwStreamFile" = None
    /**< file */
    self.custom: "RwStreamCustom" = None
    /**< custom */

#
# \ingroup rwstream
# \struct RwStream
# Binary stream for reading or writing object data.
# This should be considered an opaque type.
# Use the RwStream API functions to access.
RwStream = struct RwStream
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwStream:
    self.type: "RwStreamType" = None
    self.accessType: "RwStreamAccessType" = None
    self.position: "RwInt32" = None
    self.Type: "RwStreamUnion" = None
    self.rwOwned: "RwBool" = None
# #endif /* (!defined(DOXYGEN)) */


RwMemory = struct RwMemory
#
# \ingroup rwstream
# \struct RwMemory
# This type represents a block of allocated memory.
# It is used to specify an area of memory connected to a stream of type
# rwSTREAMMEMORY.
# \see \ref rwstream
@dataclass  # was a struct
class RwMemory:
    self.start: "RwUInt8" = None
    /**< Starting address. */
    self.length: "RwUInt32" = None
    /**< Length in bytes. */

# RWPUBLICEND

rwStreamGlobals = struct rwStreamGlobals
@dataclass  # was a struct
class rwStreamGlobals:
    self.streamFreeList: "RwFreeList" = None

# RWPUBLIC

#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif                          /* __cplusplus */

    void: "extern" = None
    RwStreamSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    # Open/Close streams

    extern RwStream *
    _rwStreamInitialize(RwStream *stream, RwBool rwOwned, RwStreamType type, RwStreamAccessType accessType, const void *pData)

    extern RwStream *
    RwStreamOpen(RwStreamType type, RwStreamAccessType accessType, const void *pData)

    RwBool: "extern" = None
    RwStreamClose(RwStream * stream, void *pData)


    # Stream read/write
    RwUInt32: "extern" = None
    RwStreamRead(RwStream * stream, void *buffer, RwUInt32 length)

    extern RwStream *
    RwStreamWrite(RwStream * stream, const void *buffer, RwUInt32 length)


    # Stream skipping
    extern RwStream *
    RwStreamSkip(RwStream * stream, RwUInt32 offset)


    # RWPUBLICEND

    # Opening and closing stream module
    extern void *
    _rwStreamModuleOpen(void *instance, RwInt32 offset, RwInt32 size)

    extern void *
    _rwStreamModuleClose(void *instance, RwInt32 offset, RwInt32 size)


    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif                          /* RWSTREAM_H */
