# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/babinary.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/babinary.h` (165 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : babinary.h                                                    *
# *
# Purpose : Binary file format handling                                   *
# *

# #ifndef RWBINARY_H  (preprocessor? i barely know her)
RWBINARY_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)

# RWPUBLIC
#
# Defines
# #ifndef rwCHUNKHEADERSIZE
rwCHUNKHEADERSIZE = (len(RwUInt32)*3)
# #endif /* rwCHUNKHEADERSIZE */

# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE) || defined(rwBIGENDIAN))
# Binary Portability Functions/Macros
RwMemLittleEndian16 = lambda _m, _s: (_m)
RwMemLittleEndian32 = lambda _m, _s: (_m)
RwMemNative16 = lambda _m, _s: (_m)
RwMemNative32 = lambda _m, _s: (_m)
# #endif /* !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE) || defined(rwBIGENDIAN)) */

# #if (!defined(RWFLOAT32FROMREAL))
RwMemRealToFloat32 = lambda _m, _s: (_m)
# #endif /* (!defined(RWFLOAT32FROMREAL)) */

# #if (!defined(RWREALFROMFLOAT32))
RwMemFloat32ToReal = lambda _m, _s: (_m)
# #endif /* (!defined(RWREALFROMFLOAT32)) */

# Compatibility macro
RwStreamWriteInt = lambda _stream, _ints, _numBytes: None
def RwStreamWriteInt32(_stream, _ints, _numBytes):

    RwStreamReadInt = lambda _stream, _ints, _numBytes: None
    def RwStreamReadInt32(_stream, _ints, _numBytes):

        RwMemLittleEndian = lambda _mem, _size: None
        def RwMemLittleEndian32(_mem, _size):

            RwMemNative = lambda _mem, _size: None
            def RwMemNative32(_mem, _size):

                #
                # Global Types

                RwChunkHeaderInfo = struct RwChunkHeaderInfo
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwstream
# \struct RwChunkHeaderInfo
# Holds data for a chunk header read from a
# stream with \ref RwStreamReadChunkHeaderInfo.
# #endif /* RWADOXYGENEXTERNAL */
@dataclass  # was a struct
class RwChunkHeaderInfo:
    self.type: "RwUInt32" = None
    /**< chunk ID - see \ref RwStreamFindChunk */
    self.length: "RwUInt32" = None
    /**< length of the chunk data in bytes */
    self.version: "RwUInt32" = None
    /**< version of the chunk data.
    * See \ref RwEngineGetVersion. */
    self.buildNum: "RwUInt32" = None
    /**< build number of the RenderWare libraries
    * previously used to stream out the data */
    self.isComplex: "RwBool" = None
    /**< Internal Use */
    # RWPUBLICEND
    # WAS: "TRUE if the chunk contains sub-chunks."
    # NOTE: The "isComplex" field is only ever used by
    # the stream viewer app. Do NOT add Doxygen comments for it.
    # It should not be in RenderWare at all and ought to be deleted.
    # RWPUBLIC

# RWPUBLICEND

#
# Global Variables

# RWPUBLIC
#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Chunk header stuff
    extern RwBool RwStreamFindChunk(RwStream *stream, RwUInt32 type, RwUInt32 *lengthOut, RwUInt32 *versionOut)

    RwStreamWriteChunkHeader = lambda stream, type, size: None
    _rwStreamWriteVersionedChunkHeader( \ stream, type, size, rwLIBRARYCURRENTVERSION, RWBUILDNUMBER)

    extern RwStream *_rwStreamWriteVersionedChunkHeader(RwStream *stream, RwInt32 type, RwInt32 size, RwUInt32 version, RwUInt32 buildNum)

    extern RwStream *RwStreamWriteReal(RwStream *stream, const RwReal *reals, RwUInt32 numBytes)
    extern RwStream *RwStreamWriteInt32(RwStream *stream, const RwInt32 *ints, RwUInt32 numBytes)
    extern RwStream *RwStreamWriteInt16(RwStream *stream, const RwInt16 *ints, RwUInt32 numBytes)

    extern RwStream *RwStreamReadReal(RwStream *stream, RwReal *reals, RwUInt32 numBytes)
    extern RwStream *RwStreamReadInt32(RwStream *stream, RwInt32 *ints, RwUInt32 numBytes)
    extern RwStream *RwStreamReadInt16(RwStream *stream, RwInt16 *ints, RwUInt32 numBytes)

    # Binary Portability Functions
    # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE) || defined(rwBIGENDIAN))
    extern void *RwMemLittleEndian16(void *mem, RwUInt32 size)
    extern void *RwMemLittleEndian32(void *mem, RwUInt32 size)
    extern void *RwMemNative16(void *mem, RwUInt32 size)
    extern void *RwMemNative32(void *mem, RwUInt32 size)
    # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE) || defined(rwBIGENDIAN)) */

    # #if (defined(RWFLOAT32FROMREAL))
    extern void *RwMemRealToFloat32(void *mem, RwUInt32 size)
    # #endif /* (defined(RWFLOAT32FROMREAL)) */

    # #if (defined(RWREALFROMFLOAT32))
    extern void *RwMemFloat32ToReal(void *mem, RwUInt32 size)
    # #else
    # #endif /* (defined(RWREALFROMFLOAT32)) */

    extern RwStream *
    RwStreamReadChunkHeaderInfo(RwStream *stream, RwChunkHeaderInfo *chunkHeaderInfo)

    # RWPUBLICEND

    extern RwBool _rwStreamReadChunkHeader(RwStream *stream, RwUInt32 *type, RwUInt32 *length, RwUInt32 *versionOut, RwUInt32 *buildNumOut)

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWBINARY_H */
