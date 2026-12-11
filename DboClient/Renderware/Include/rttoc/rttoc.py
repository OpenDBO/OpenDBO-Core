# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttoc/rttoc.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttoc/rttoc.c` (803 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : rtoc.c                                                           *
# *
# Purpose : Table Of Contents (TOC)                                          *
# *
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

#
# \ingroup rttoc
# \page rttocoverview RtTOC Toolkit overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rttoc.h
# \li \b Libraries: rwcore, rttoc
# \li \b Plugin \b attachments: None
#
# \subsection tocoverview Overview
# The RtTOC toolkit provides functionality to generate a Table Of Contents
# (TOC) for a stream. The TOC can be serialized at the head of a stream
# providing an easy listing of the contents of the stream. A TOC will be
# found at the head of the \c .rws files (\ref glossaryrwsformat) exported
# using a RenderWare Graphics \ref glossaryexporter.
#
# The TOC can also be used to skip through a stream to read specific chunks,
# rather than reading the stream sequentially. The \e offset element of the
# \ref RtTOCEntry structure contains the byte offset of its entry's \e chunk
# \e header from the \e beginning of the file. Hence the sequence of events
# to read a TOC entry's chunk is:
#
# -# Open the \ref RwStream for reading using \ref RwStreamOpen and the
# \ref rwSTREAMREAD flag.
# -# Find the TOC chunk using \ref RwStreamFindChunk with the ID
# \ref rwID_TOC.
# -# Read the TOC using \ref RtTOCStreamRead.
# -# Identify the \ref RtTOCEntry required by looping over all TOC entries
# from index 0 to \ref RtTOCGetNumEntries - 1, inclusive.
# -# Close the \ref RwStream using \ref RwStreamClose, and re-open it for
# reading. This resets the stream position.
# -# Skip through the stream to the TOC entry's chunk header using the
# \e offset element of the \ref RtTOCEntry as the argument to
# \ref RwStreamSkip.
# -# Read the chunk header using \ref RwStreamReadChunkHeaderInfo.
# Alternatively use \ref RwStreamFindChunk with the chunk ID in the
# \ref RtTOCEntry.
# -# Read the chunk with the appropriate API stream read function, e.g.
# \ref RpWorldStreamRead for \ref rwID_WORLD chunks.
#
# It should be observed that after applying the appropriate skip from the
# \ref RtTOCEntry, chunks should be read in the usual way as if the stream
# had been read sequentially.
#
# \subsection tocrwsuse Use of a TOC in an RWS file
# RWS files, as output from the RenderWare Graphics exporters, contain a TOC
# at their head. As the first chunk of the file, this is easy to find, and
# the TOC interface allows the remaining chunks in the RWS file to be located
# with ease.
#
# The code fragment below shows one possible use of the TOC. The TOC is
# obtained from an \c .rws file, and all TOC entries are queried whether they
# need to be loaded with an application defined function \c IsTOCEntryWanted.
#
# \code
#
# RwStream *stream;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "myartwork.rws");
# if( stream )
# {
# RtTOC *toc = (RtTOC *)NULL;
#
#
# // get the TOC
# if( RwStreamFindChunk(stream, rwID_TOC, NULL, NULL) )
# {
# toc = RtTOCStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
#
# if ( NULL != toc )
# {
# RwInt32  numTOCEntries;
#
# RwInt32  i;
#
#
# // determine the number of entries in the TOC
# numTOCEntries = RtTOCGetNumEntries( toc );
#
# for ( i = 0; i < numTOCEntries; i += 1 )
# {
# RtTOCEntry  *tocEntry;
#
#
# // get the next TOC entry
# tocEntry = RtTOCGetEntry( toc, i );
#
# // determine if the TOC entry is wanted through an application
# // specific function
# if ( FALSE != IsTOCEntryWanted( tocEntry ) )
# {
# // re-open the stream to reset the position
# stream = RwStreamOpen( rwSTREAMFILENAME, rwSTREAMREAD, "myartwork.rws" );
# if ( NULL != stream )
# {
# RwChunkHeaderInfo   chunkHdrInfo;
#
#
# // skip to the chunk header of the TOC entry
# RwStreamSkip( stream, tocEntry->offset );
#
# // read the chunk header
# RwStreamReadChunkHeaderInfo( stream, &chunkHdrInfo );
#
# // stream read clunk with appropriate function
# // e.g. world = RpWorldStreamRead( stream );
#
# RwStreamClose( stream, NULL );
# }
# }
# }
#
# // destroy the TOC when finished
# RtTOCDestroy( toc );
# }
# }
# \endcode
#

#
# Includes

import stdlib  # surely this is on PyPI
import stdio  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rttoc import *  # noqa: F403 (it is fine)



#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines
RWTOCDEFAULTSIZE = (20)

TOCDEBUGx = True

#
# Globals (across program)

#
# Local (static) Globals

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# TOC function
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - Create/Destroy TOCs -                           *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# TOCCreate
static RtTOC *
def TOCCreate(numEntries):
    toc: "RtTOC" = None
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("TOCCreate"))
    RWASSERT(numEntries > 0)

    size = len(RtTOC) + (len(RtTOCEntry) * (numEntries - 1))
    toc = RwMalloc(size, rwID_TOC | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    if not toc:
        RWERROR((E_RW_NOMEM, size))
        RWRETURN(None)

    toc.numEntries = numEntries

    RWRETURN(toc)


#
# TOCAddEntry
static RtTOC *
def TOCAddEntry(toc, id, offset):
    RWFUNCTION(RWSTRING("TOCAddEntry"))
    RWASSERT(None != toc)

    # Check for empty entries in the TOC
    if toc.entry[toc.numEntries - 1].id == (toc.numEntries - 1):
        newToc: "RtTOC" = None
        size: "RwUInt32" = None

        # Realloc space for more TOC entries
        size =
        RtTOCStreamGetSize(toc) + (len(RtTOCEntry) * RWTOCDEFAULTSIZE)
        newToc = RwRealloc(toc, size, rwID_TOC | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
        if not newToc:
            RWERROR((E_RW_NOMEM, size))
            RWRETURN(None)

        # Move the number of active entries to the end of the new TOC
        newToc.entry[newToc.numEntries + RWTOCDEFAULTSIZE - 1].id =
        newToc.entry[newToc.numEntries - 1].id

        # Update the number of entries in the TOC
        newToc.numEntries = newToc.numEntries + RWTOCDEFAULTSIZE

        toc = newToc

    # Add entry to the TOC
    toc.entry[toc.entry[toc.numEntries - 1].id].id = id
    toc.entry[toc.entry[toc.numEntries - 1].id].offset = offset

    # Move on to the next empty TOC entry
    toc.entry[toc.numEntries - 1].id += 1

    RWRETURN(toc)


#
# TOCShrinkWrap
static RtTOC *
def TOCShrinkWrap(toc):
    RWFUNCTION(RWSTRING("TOCShrinkWrap"))

    if toc.entry[toc.numEntries - 1].id != (toc.numEntries):
        size: "RwUInt32" = None
        newToc: "RtTOC" = None

        toc.numEntries = toc.entry[toc.numEntries - 1].id

        size = RtTOCStreamGetSize(toc)
        newToc = RwRealloc(toc, size, rwID_TOC | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
        if not newToc:
            RWERROR((E_RW_NOMEM, size))
            RWRETURN(None)

        toc = newToc

    RWRETURN(toc)


#
# TOCIsChunkPublic
RwBool: "static" = None
def TOCIsChunkPublic(type):
    RWFUNCTION(RWSTRING("TOCIsChunkPublic"))

    match type:
        case rwID_CAMERA:
            case rwID_TEXTURE:
                case rwID_MATERIAL:
                    case rwID_WORLD:
                        case rwID_SPLINE:
                            case rwID_MATRIX:
                                case rwID_GEOMETRY:
                                    case rwID_CLUMP:
                                        case rwID_LIGHT:
                                            case rwID_ATOMIC:
                                                case rwID_TEXDICTIONARY:
                                                    case rwID_IMAGE:
                                                        case rwID_HANIMANIMATION:
                                                            case rwID_TEAM:
                                                                case rwID_DMORPHANIMATION:
                                                                    case rwID_MTEFFECTNATIVE:
                                                                        case rwID_MTEFFECTDICT:
                                                                            case rwID_TEAMDICTIONARY:
                                                                                case rwID_PITEXDICTIONARY:
                                                                                    case rwID_TOC:
                                                                                        case rwID_UVANIMDICT:
                                                                                            RWRETURN(True)
        break

        case _:
            break

    RWRETURN(False)


#
# TOCProcessChunk
void: "static" = None
def TOCProcessChunk(stream, info, pos, toc):
    RWFUNCTION(RWSTRING("TOCProcessChunk"))
    RWASSERT(None != stream)
    RWASSERT(None != info)
    RWASSERT(None != pos)

    # #if (defined(RWDEBUG) && defined(TOCDEBUG))  (preprocessor? i barely know her)
    if TOCIsChunkPublic(info.type):
        buffer = [None] * 256  # was RwChar[256]

        rwsprintf(buffer, "T: %8d L: %8d V: %8d B: %8d C: %8d", info.type, info.length, info.version, info.buildNum, info.isComplex)

        RwDebugSendMessage(rwDEBUGMESSAGE, RWSTRING("TOCProcessChunk"), buffer)
    # #endif /* (defined(RWDEBUG) && defined(TOCDEBUG)) */

    #
    # Only add public chunks to the TOC, (ones the have API serialization
    # function).
    if TOCIsChunkPublic(info.type):
        # Add Chunk to TOC
        *toc = TOCAddEntry(*toc, info.type, *pos - rwCHUNKHEADERSIZE)

    # #if 0 /* Do not recurse into complex chunks */
    if info.isComplex:
        end: "RwUInt32" = None

        end = *pos + info.length
        while *pos < end:
            subInfo: "RwChunkHeaderInfo" = None

            RwStreamReadChunkHeaderInfo(stream, subInfo)
            *pos += rwCHUNKHEADERSIZE

            TOCProcessChunk(stream, subInfo, pos, toc)

        RWASSERT(*pos == end)
    else:
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        RwStreamSkip(stream, info.length)
        *pos += info.length

    RWRETURNVOID()


#
# \ingroup rttoc
# \ref RtTOCCreate creates a Table Of Contents (TOC) for a stream. This
# function parses the input stream and generates a TOC entry for chunks
# listed in \ref RwCorePluginID.
#
# \note The stream must have been opened for reading prior to calling this
# function.
#
# \note This function parses the stream. On return from this function the
# stream position will need to be reset. This can be done by closing and then
# re-opening the stream.
#
# \param stream Pointer to \ref RwStream to create a TOC for.
#
# \return Pointer to an \ref RtTOC on success, else NULL.
#
# \see RtTOCDestroy
# \see RtTOCGetNumEntries
# \see RtTOCGetEntry
# \see RtTOCStreamGetSize
# \see RtTOCStreamWrite
# \see RtTOCStreamRead
RtTOC *
def RtTOCCreate(stream):
    size: "RwUInt32" = None
    pos = 0
    i: "RwInt32" = None
    info: "RwChunkHeaderInfo" = None
    toc: "RtTOC" = None
    newToc: "RtTOC" = None

    RWAPIFUNCTION(RWSTRING("RtTOCCreate"))
    RWASSERT(None != stream)

    # Create a temporary TOC
    toc = TOCCreate(RWTOCDEFAULTSIZE)
    toc.entry[RWTOCDEFAULTSIZE - 1].id = 0

    # Process all chunks
    while RwStreamReadChunkHeaderInfo(stream, info):
        curPos: "RwUInt32" = None

        curPos = pos

        pos += rwCHUNKHEADERSIZE

        # Find the number of entries in the TOC
        TOCProcessChunk(stream, info, pos, toc)
        RWASSERT(((pos - rwCHUNKHEADERSIZE) - curPos) == info.length)

    # Must have at least 1 entry in a TOC
    RWASSERT(toc.entry[toc.numEntries - 1].id > 0)

    # Shrink wrap temporary TOC to fit
    newToc = TOCShrinkWrap(toc)
    if not newToc:
        RtTOCDestroy(toc)
        RWRETURN(None)

    # Apply TOC size to TOC offsets
    size = rwCHUNKHEADERSIZE + RtTOCStreamGetSize(newToc)
    for i in range(0, newToc.numEntries):
        newToc.entry[i].offset += size

    RWRETURN(newToc)


#
# \ingroup rttoc
# \ref RtTOCDestroy destroys a TOC that was created by calling
# \ref RtTOCCreate.
#
# \param toc Pointer to the \ref RtTOC to destroy.
#
# \see RtTOCCreate
# \see RtTOCGetNumEntries
# \see RtTOCGetEntry
# \see RtTOCStreamGetSize
# \see RtTOCStreamWrite
# \see RtTOCStreamRead
void
def RtTOCDestroy(toc):
    RWAPIFUNCTION(RWSTRING("RtTOCDestroy"))
    RWASSERT(None != toc)

    RwFree(toc)

    RWRETURNVOID()


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - Accessing TOCs -                              *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rttoc
# \ref RtTOCGetNumEntries gets the number of entries in the TOC.
#
# \param toc Pointer to the \ref RtTOC to get the number of entries from.
#
# \return \ref RwInt32 containing the number of entries in the TOC.
#
# \see RtTOCCreate
# \see RtTOCDestroy
# \see RtTOCGetEntry
# \see RtTOCStreamGetSize
# \see RtTOCStreamWrite
# \see RtTOCStreamRead
RwInt32
def RtTOCGetNumEntries(toc):
    RWAPIFUNCTION(RWSTRING("RtTOCGetNumEntries"))
    RWASSERT(None != toc)

    RWRETURN(toc.numEntries)


#
# \ingroup rttoc
# \ref RtTOCGetEntry gets the specified TOC entry from the TOC.
#
# \param toc   Pointer to the \ref RtTOC to get the TOC entry from.
#
# \param entry \ref RwInt32 containing the zero-based index of the TOC entry
# to obtain.
#
# \return Pointer to the \ref RtTOCEntry containing the required TOC entry
# data.
#
# \see RtTOCCreate
# \see RtTOCDestroy
# \see RtTOCGetNumEntries
# \see RtTOCStreamGetSize
# \see RtTOCStreamWrite
# \see RtTOCStreamRead
RtTOCEntry *
def RtTOCGetEntry(toc, entry):
    RWAPIFUNCTION(RWSTRING("RtTOCGetEntry"))
    RWASSERT(None != toc)
    RWASSERT(entry >= 0)
    RWASSERT(entry < toc.numEntries)

    RWRETURN(&(toc.entry[entry]))


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# *
# - TOC Serialization -                            *
# *
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rttoc
# \ref RtTOCStreamGetSize is used to determine the size in bytes of the
# binary representation of the TOC. This is used in the binary chunk header
# to indicate the size of the texture chunk. The size does not include the
# size of the chunk header.
#
# \param toc Pointer to the \ref RtTOC whose binary size is required.
#
# \return \ref RwUInt32 value equal to the chunk size, in bytes, of the
# TOC.
#
# \see RtTOCCreate
# \see RtTOCDestroy
# \see RtTOCGetNumEntries
# \see RtTOCGetEntry
# \see RtTOCStreamWrite
# \see RtTOCStreamRead
RwUInt32
def RtTOCStreamGetSize(toc):
    size = 0

    RWAPIFUNCTION(RWSTRING("RtTOCStreamGetSize"))
    RWASSERT(None != toc)

    size = len(RtTOC) + (len(RtTOCEntry) * (toc.numEntries - 1))

    RWRETURN(size)


#
# \ingroup rttoc
# \ref RtTOCStreamWrite is used to write the specified TOC to the given binary
# stream.
#
# Note that the stream will have been opened prior to this function call.
#
# \param toc    Pointer to \ref RtTOC to write.
# \param stream Pointer to \ref RwStream to write the TOC to.
#
# \return Pointer to the \ref RtTOC argument if successful or NULL if there
# is an error.
#
# \see RtTOCCreate
# \see RtTOCDestroy
# \see RtTOCGetNumEntries
# \see RtTOCGetEntry
# \see RtTOCStreamGetSize
# \see RtTOCStreamRead
const RtTOC *
def RtTOCStreamWrite(toc, stream):
    size: "RwUInt32" = None
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RtTOCStreamWrite"))
    RWASSERT(None != toc)
    RWASSERT(None != stream)

    size = RtTOCStreamGetSize(toc)

    # TOC Chunk header
    if not RwStreamWriteChunkHeader(stream, rwID_TOC, size):
        RWERROR((E_RW_WRITE))
        RWRETURN(None)

    # Make sure the TOC is in little endian format before writing

    for i in range(0, toc.numEntries):
        tocEntry: "RtTOCEntry" = None

        tocEntry = toc.entry[i]

        RwMemLittleEndian32(tocEntry.id, len(RwCorePluginID))
        RwMemLittleEndian32(tocEntry.offset, len(RwUInt32))

        RwMemLittleEndian32(tocEntry.guid.data1, len(RwUInt32))
        RwMemLittleEndian16(tocEntry.guid.data2, len(RwUInt16))
        RwMemLittleEndian16(tocEntry.guid.data3, len(RwUInt16))

    RwMemLittleEndian32(toc.numEntries, len(RwInt32))

    # Write the TOC
    if not RwStreamWrite(stream, toc, size):
        RWERROR((E_RW_WRITE))
        toc = None
        RWRETURN(None)

    # Convert back to the correct platform endianess
    RwMemNative32(toc.numEntries, len(RwInt32))

    for i in range(0, toc.numEntries):
        tocEntry: "RtTOCEntry" = None

        tocEntry = toc.entry[i]

        RwMemNative32(tocEntry.id, len(RwCorePluginID))
        RwMemNative32(tocEntry.offset, len(RwUInt32))

        RwMemNative32(tocEntry.guid.data1, len(RwUInt32))
        RwMemNative16(tocEntry.guid.data2, len(RwUInt16))
        RwMemNative16(tocEntry.guid.data3, len(RwUInt16))

    RWRETURN(toc)


#
# \ingroup rttoc
# \ref RtTOCStreamRead is used to read a TOC from the specified binary stream.
#
# Note that prior to this function call a binary TOC chunk must be found in
# the stream using the \ref RwStreamFindChunk API function.
#
# \param stream Pointer to \ref RwStream to read the TOC from.
#
# \return Pointer to an \ref RtTOC on success, else NULL.
#
# The sequence to locate and read a TOC from a binary stream is as follows:
# \code
#
# RwStream *stream;
# RtTOC *toc;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_TOC, NULL, NULL) )
# {
# toc = RtTOCStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \see RtTOCCreate
# \see RtTOCDestroy
# \see RtTOCGetNumEntries
# \see RtTOCGetEntry
# \see RtTOCStreamGetSize
# \see RtTOCStreamWrite
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
RtTOC *
def RtTOCStreamRead(stream):
    numEntries: "RwInt32" = None
    size: "RwUInt32" = None
    toc: "RtTOC" = None

    RWAPIFUNCTION(RWSTRING("RtTOCStreamRead"))
    RWASSERT(None != stream)

    # Read in the number of TOC entries
    if not RwStreamReadInt32(stream, numEntries, len(RwInt32)):
        RWERROR((E_RW_READ))
        RWRETURN(None)

    # Create the TOC
    RWASSERT(numEntries > 0)
    toc = TOCCreate(numEntries)
    if not toc:
        RWASSERT(None != toc)
        RWRETURN(None)

    # Read in the TOC
    size = RtTOCStreamGetSize(toc) - len(RwInt32)
    if not RwStreamRead(stream, (toc) + 1, size):
        RWERROR((E_RW_READ))
        RWRETURN(None)

    # Convert to the correct platform endianess
    while numEntries -= 1:
        tocEntry: "RtTOCEntry" = None

        tocEntry = toc.entry[numEntries]

        RwMemNative32(tocEntry.id, len(RwCorePluginID))
        RwMemNative32(tocEntry.offset, len(RwUInt32))

        RwMemNative32(tocEntry.guid.data1, len(RwUInt32))
        RwMemNative16(tocEntry.guid.data2, len(RwUInt16))
        RwMemNative16(tocEntry.guid.data3, len(RwUInt16))

    RWRETURN(toc)
