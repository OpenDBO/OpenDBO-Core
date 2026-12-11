# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttoc.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rttoc.h` (106 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rttoc.h                                                          *
# *
# Purpose : Table Of Contents (TOC)                                          *
# *

# #ifndef RTTOC_H  (preprocessor? i barely know her)
RTTOC_H = True

#
# \defgroup rttoc RtTOC
# \ingroup streaming
#
# Table Of Contents (TOC) - creating a TOC for a stream.

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)

from rpcriter import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global Types

_rtTOCGUID = struct _rtTOCGUID
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class _rtTOCGUID:
    self.data1: "RwUInt32" = None
    self.data2: "RwUInt16" = None
    self.data3: "RwUInt16" = None
    self.data4 = [None] * 8  # was RwUInt8[8]
# #endif /* (!defined(DOXYGEN)) */

RtTOCEntry = struct RtTOCEntry
#
# \ingroup rttoc
# \struct RtTOCEntry
#
# A Table Of Contents (TOC) entry structure.
@dataclass  # was a struct
class RtTOCEntry:
    self.id: "RwCorePluginID" = None
    /**< Chunk ID */
    self.gid: "RwUInt32" = None
    /**< Game ID */
    self.offset: "RwUInt32" = None
    /**< Offset, in bytes, of the entry's \e chunk
    * \e header (including the TOC) from the start
    * of the file */
    self.guid: "_rtTOCGUID" = None
    /**< GUID, assigned by the RenderWare Graphics
    * exporters */

RtTOC = struct RtTOC

#
# \ingroup rttoc
# \struct RtTOC
#
# Table Of Contents (TOC) structure.
@dataclass  # was a struct
class RtTOC:
    self.numEntries: "RwInt32" = None
    /**< Number of entries */
    self.entry = [None] * 1  # was RtTOCEntry[1]
    /**< Entry */

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Create/Destroy
    extern RtTOC *RtTOCCreate(RwStream *stream)
    extern void RtTOCDestroy(RtTOC *toc)

    # Access
    extern RwInt32 RtTOCGetNumEntries(const RtTOC *toc)
    extern RtTOCEntry *RtTOCGetEntry(RtTOC *toc, RwInt32 entry)

    # Serialization
    extern RwUInt32 RtTOCStreamGetSize(const RtTOC *toc)
    extern const RtTOC *RtTOCStreamWrite(RtTOC *toc, RwStream *stream)
    extern RtTOC *RtTOCStreamRead(RwStream *stream)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# #endif /* RTTOC_H */
