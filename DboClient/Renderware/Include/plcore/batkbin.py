# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/batkbin.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/plcore/batkbin.c` (534 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Handling binary core module representations.
# Core modules provide a very basic RenderWare implementation.  Thus module
# enhances that implmentation to permit serialising of core objects to binary
# streams.
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from batype import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)
from babinary import *  # noqa: F403 (it is fine)
from batkreg import *  # noqa: F403 (it is fine)

from batkbin import *  # noqa: F403 (it is fine)


#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines

#
# Globals (across program)

#
# Local (static) Globals

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Plugin Binary Data Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwPluginRegistryAddPluginStream
#
# On entry   : Registry to add to
# : Plugin ID (32 bit number)
# : read, write and getsize stream callbacks
# On exit    : Offset into structure of reserved memory

RwInt32
_rwPluginRegistryAddPluginStream(RwPluginRegistry * reg, RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
    entry: "RwPluginRegEntry" = None

    RWFUNCTION(RWSTRING("_rwPluginRegistryAddPluginStream"))
    RWASSERT(reg)

    # Search for pluginID in the registry list
    entry = reg.firstRegEntry
    while entry:
        if entry.pluginID == pluginID:
            break
        entry = entry.nextRegEntry

    if entry:
        # Fill in the binary stream stuff

        entry.readCB = readCB
        entry.writeCB = writeCB
        entry.getSizeCB = getSizeCB

        RWRETURN(entry.offset)

    # Not in the list
    RWRETURN(-1)

#
# _rwPluginRegistryAddPlgnStrmlwysCB
#
# On entry   : Registry to add to
# : Plugin ID (32 bit number)
# : always stream callback
# On exit    : Offset into structure of reserved memory

RwInt32
_rwPluginRegistryAddPlgnStrmlwysCB( RwPluginRegistry * reg, RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
    entry: "RwPluginRegEntry" = None

    RWFUNCTION(RWSTRING("_rwPluginRegistryAddPlgnStrmlwysCB"))
    RWASSERT(reg)

    # Search for pluginID in the registry list
    entry = reg.firstRegEntry
    while entry:
        if entry.pluginID == pluginID:
            break
        entry = entry.nextRegEntry

    if entry:
        # Fill in the binary stream stuff

        # For now, we're filling the alwaysCB or the others, not both.
        # Not sure what the deal is with NULL callbacks, so I didn't
        # combine this with _rwPluginRegistryAddPluginStream using NULL
        # to mean "callback not present"
        entry.alwaysCB = alwaysCB

        RWRETURN(entry.offset)

    # Not in the list
    RWRETURN(-1)

#
# _rwPluginRegistryAddPlgnStrmRightsCB
#
# On entry   : Registry to add to
# : Plugin ID (32 bit number)
# : rights stream callback
# On exit    : Offset into structure of reserved memory
RwInt32
_rwPluginRegistryAddPlgnStrmRightsCB(RwPluginRegistry *reg, RwUInt32 pluginID, RwPluginDataChunkRightsCallBack rightsCB)
    entry: "RwPluginRegEntry" = None

    RWFUNCTION(RWSTRING("_rwPluginRegistryAddPlgnStrmRightsCB"))
    RWASSERT(reg)

    # Search for pluginID in the registry list
    entry = reg.firstRegEntry
    while entry:
        if entry.pluginID == pluginID:
            break
        entry = entry.nextRegEntry

    if entry:

        entry.rightsCB = rightsCB

        RWRETURN(entry.offset)

    # Not in the list
    RWRETURN(-1)
#
# rwPluginRegistryReadDataChunk
#
# On entry   : Registry to read data chunk for
# : Stream to read data chunk from
# : Pointer to object into which to read data
# On exit    : Registry pointer

const RwPluginRegistry *
_rwPluginRegistryReadDataChunks(const RwPluginRegistry * reg, RwStream * stream, void *object)
    RwUInt32 length, version

    RWFUNCTION(RWSTRING("_rwPluginRegistryReadDataChunks"))
    RWASSERT(reg)
    RWASSERT(stream)
    RWASSERT(object)

    # #ifdef RWDEBUG  (preprocessor? i barely know her)
    if not _rwPluginRegistryValidateObject(reg, object):
        RWMESSAGE((RWSTRING("Object plugin memory is corrupt before reading binary data")))
    # #endif /* RWDEBUG */

    # Find the extension chunk and get its length
    if not RwStreamFindChunk(stream, rwID_EXTENSION, length, version):
        RWRETURN(None)

    if (version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION):
        entry: "RwPluginRegEntry" = None
        # Read a chunk from the stream.  If we can identify it as one for a registered
        # plugin, then allow the plugin to read it, else skip it
        while length > 0:
            # Read a chunk header
            RwUInt32 readType, readLength

            if not _rwStreamReadChunkHeader(stream, readType, readLength, None, None):
                RWRETURN(None)

            # Search for chunkID in the registry list
            entry = reg.firstRegEntry
            while entry:
                if entry.pluginID == readType:
                    break
                entry = entry.nextRegEntry

            if entry and entry.readCB:
                if not entry.readCB(stream, readLength, object, entry.offset, entry.size):
                    # Failed to read, return fail
                    RWRETURN(None)
            else:
                # #ifdef RWDEBUG
                if True:  # scoped block (python does not have those, so here is an if)
                    tmpStr = [None] * 128  # was RwChar[128]
                    RwUInt32 venderID, objectID

                    venderID = GETVENDORID(readType)
                    objectID = GETOBJECTID(readType)

                    rwsprintf(tmpStr, RWSTRING("Plugin [Vendor ID 0x%x, Object ID 0x%x] ") RWSTRING("data found but not attached. ") RWSTRING("Data will be skipped and not read. "), venderID, objectID)

                    RWMESSAGE((tmpStr))

                # #endif /* RWDEBUG */
                if not RwStreamSkip(stream, readLength):
                    RWRETURN(None)

            length -= (readLength + rwCHUNKHEADERSIZE)

        # #ifdef RWDEBUG
        if not _rwPluginRegistryValidateObject(reg, object):
            RWMESSAGE((RWSTRING("Object plugin memory is corrupt after reading binary data")))
        # #endif /* RWDEBUG */

        # Call alwaysCBs for all the plugins (including those
        # poor ickle 'uns that didn't get any data to read)
        entry = reg.firstRegEntry
        while entry:
            if entry.alwaysCB:
                if not entry.alwaysCB(object, entry.offset, entry.size):
                    # Failure, return fail
                    RWRETURN(None)
            entry = entry.nextRegEntry

        RWRETURN(reg)
    else:
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

#
# _rwPluginRegistryInvokeRights
#
# On entry   : Registry to invoke the rights callback for
# : Plugin ID to select rights callback
# : Pointer to object
# On exit    : Registry pointer

const RwPluginRegistry*
_rwPluginRegistryInvokeRights(const RwPluginRegistry *reg, RwUInt32 id, void *obj, RwUInt32 extraData)
    entry: "RwPluginRegEntry" = None

    RWFUNCTION(RWSTRING("_rwPluginRegistryInvokeRights"))
    RWASSERT(reg)

    entry = reg.firstRegEntry
    while entry:
        if entry.pluginID == id:
            break
        entry = entry.nextRegEntry
    if (entry) and (entry.rightsCB):
        if not entry.rightsCB(obj, entry.offset, entry.size, extraData):
            RWRETURN(None)
        RWRETURN(reg)
    else:
        RWRETURN(None)
#
# _rwPluginRegistryGetSize
#
# On entry   : Registry to size up chunk for
# : Object to size up chunk within
# On exit    : Size of data chunks for all regsistered toolkits

RwInt32
_rwPluginRegistryGetSize(const RwPluginRegistry * reg, const void *object)
    size = 0
    entry: "RwPluginRegEntry" = None

    RWFUNCTION(RWSTRING("_rwPluginRegistryGetSize"))
    RWASSERT(reg)

    # #ifdef RWDEBUG
    if not _rwPluginRegistryValidateObject(reg, object):
        RWMESSAGE((RWSTRING("Object plugin memory is corrupt before calculating binary size")))
    # #endif /* RWDEBUG */

    # Go through the list of toolkits and call each one to get a size
    entry = reg.firstRegEntry
    while entry:
        thisSize: "RwInt32" = None

        if entry.getSizeCB:
            thisSize = entry.getSizeCB(object, entry.offset, entry.size)

            # If we get a negative size, we'll skip this plugin - it's obviously just stupid
            if thisSize > 0:
                # Add it on, and don't forget the header which isn't included in the size
                size += (thisSize + rwCHUNKHEADERSIZE)

        entry = entry.nextRegEntry

    # #ifdef RWDEBUG
    if not _rwPluginRegistryValidateObject(reg, object):
        RWMESSAGE((RWSTRING("Object plugin memory is corrupt after calculating binary size")))
    # #endif /* RWDEBUG */

    RWRETURN(size)

#
# _rwPluginRegistryWriteDataChunks
#
# On entry   : Registry to write data chunks for
# : Stream to write data chunks out to
# : Object to size up chunk within
# On exit    : Size of data chunk for all regsistered toolkits

const RwPluginRegistry *
_rwPluginRegistryWriteDataChunks(const RwPluginRegistry * reg, RwStream * stream, const void *object)
    entry: "RwPluginRegEntry" = None

    RWFUNCTION(RWSTRING("_rwPluginRegistryWriteDataChunks"))
    RWASSERT(reg)
    RWASSERT(stream)

    # #ifdef RWDEBUG
    if not _rwPluginRegistryValidateObject(reg, object):
        RWMESSAGE((RWSTRING("Object plugin memory is corrupt before writing binary data")))
    # #endif /* RWDEBUG */

    # Extension data chunk header
    if not RwStreamWriteChunkHeader(stream, rwID_EXTENSION, _rwPluginRegistryGetSize(reg, object)):
        RWRETURN(None)

    # Go though the list of toolkits and call each one to write out its data
    entry = reg.firstRegEntry
    while entry:
        if entry.getSizeCB and entry.writeCB:
            size = entry.getSizeCB(object, entry.offset, entry.size)

            # If we get a negative size, we'll skip this plugin - it's obviously just stupid
            if size > 0:
                # Write out a header using the size
                if not RwStreamWriteChunkHeader(stream, entry.pluginID, size):
                    RWRETURN(None)

                # Then write out the data block
                if not entry.writeCB(stream, size, object, entry.offset, entry.size):
                    RWRETURN(None)

        entry = entry.nextRegEntry

    # #ifdef RWDEBUG
    if not _rwPluginRegistryValidateObject(reg, object):
        RWMESSAGE((RWSTRING("Object plugin memory is corrupt after writing binary data")))
    # #endif /* RWDEBUG */

    # All done
    RWRETURN(reg)

#
# _rwPluginRegistrySkipDataChunks
#
# On entry   : Registry to skip data chunk for
# : Stream to read data chunk from
# : Pointer to object into which to read data
# On exit    : Registry pointer

const RwPluginRegistry *
_rwPluginRegistrySkipDataChunks(const RwPluginRegistry * reg, RwStream * stream)
    length: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwPluginRegistrySkipDataChunks"))
    RWASSERT(reg)
    RWASSERT(stream)

    # Since we are skipping, and not interpretting these chunks, we don't
    # care about version numbers
    # Find the extension chunk and get its length
    if not RwStreamFindChunk(stream, rwID_EXTENSION, length, None):
        RWRETURN(None)

    # Read a chunk from the stream, and then skip it.
    while length > 0:
        # Read a chunk header
        readLength: "RwUInt32" = None

        if not _rwStreamReadChunkHeader(stream, None, readLength, None, None):
            RWRETURN(None)

        if not RwStreamSkip(stream, readLength):
            RWRETURN(None)

        length -= (readLength + rwCHUNKHEADERSIZE)

    RWRETURN(reg)
