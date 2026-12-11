# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtdict/rtdict.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtdict/rtdict.h` (305 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef RTDICT_H  (preprocessor? i barely know her)
RTDICT_H = True

import rtdict.rpe__________.__automatically_generated_header_file__.  # surely this is on PyPI

# Doxygen plugin groups.

#
# \defgroup rtdict RtDict
# \ingroup dictionarytools
#
# Dictionary Toolkit for RenderWare Graphics.


#
# Includes

import rwplcore  # surely this is on PyPI

# RWPUBLIC

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # #ifdef _RWDLL
    RTDICTSCHEMADECLARE = lambda schema: extern __declspecRtDictSchema schema;
    # #else
    RTDICTSCHEMADECLARE = lambda schema: extern RtDictSchema schema;
    # #endif

    #
    # \ingroup rtdict
    # Typedef for struct \ref RtDictSchema.
    RtDictSchema = struct RtDictSchema

    #
    # \ingroup rtdict
    # Typedef for struct \ref RtDict.
    RtDict = struct RtDict

    #
    # \ingroup rtdict
    # Typedef for dictionary entries
    RtDictEntryType = void

    #
    # \ingroup rtdict
    # Typedef for dictionary entries
    RtDictEntryConstType = const void

    #
    # \ingroup rtdict
    # The following callbacks are needed for each dictionary schema.
    # See \ref RtDictSchema.
    #
    #
    # \ref RtDictEntryAddRefCallBack
    # defines a callback function for registering that the caller has a
    # reference to a particular entry.
    #
    # \param Entry the entry of which to increment the reference count
    #
    # \return The entry
    # typedef void *(RtDictEntryAddRefCallBack)(RtDictEntryType entry)

    #
    # \ingroup rtdict
    # \ref RtDictEntryDestroyCallBack
    # defines a callback function for destroying an entry in the dictionary.
    #
    # \param entry The entry to be destroyed
    #
    # \return Unused, \ref RwBool to match most RenderWare object destruction
    # functions
    # typedef RwBool (RtDictEntryDestroyCallBack)(RtDictEntryType entry)

    #
    # \ingroup rtdict
    # \ref RtDictEntryGetNameCallBack
    # defines a callback function to get the name of an entry in the
    # dictionary.
    #
    # \param Entry The entry
    #
    # \return A pointer to the name
    # typedef const RwChar *(RtDictEntryGetNameCallBack)(RtDictEntryConstType entry)

    #
    # \ingroup rtdict
    # \ref RtDictEntryStreamGetSizeCallBack
    # gets the streamable size of an entry in the dictionary.
    #
    # \param entry The entry
    #
    # \return The size of the entry when streamed
    # typedef RwUInt32 (RtDictEntryStreamGetSizeCallBack)(RtDictEntryConstType entry)

    #
    # \ingroup rtdict
    # \ref RtDictEntryStreamReadCallBack
    # reads a new entry from a stream. This function
    # should return a pointer to a freshly allocated and initialized entry,
    # with a nominal reference count of 1 (which will be assigned to the
    # dictionary).
    #
    # \param stream The stream to read from
    #
    # \return A pointer to the new entry on success; NULL on failure.
    # typedef RtDictEntryType (RtDictEntryStreamReadCallBack)(RwStream *stream)

    #
    # \ingroup rtdict
    # \ref RtDictStreamReadCompatibilityCallBack
    # enables older dictionaries to be retrofitted to use the new generic
    # dictionary code. This callback is for internal use.
    #
    # \param stream The stream to read from
    #
    # \return A pointer to the new dictionary on success; NULL on failure.
    # typedef RtDict *(RtDictStreamReadCompatibilityCallBack)(RwStream *stream)

    #
    # \ingroup rtdict
    # \ref RtDictEntryStreamWriteCallBack
    # writes an entry of the dictionary to a stream.
    #
    # \param entry The entry to write
    # \param stream The stream to write to
    #
    # \return The entry on success; NULL on failure.
    # typedef const RtDictEntryType (RtDictEntryStreamWriteCallBack)(RtDictEntryConstType entry, RwStream *stream)


    #
    # The following callbacks are used by utility functions that work with dictionaries
    # See \ref RtDictSchema and \ref RtDict.

    #
    # \ingroup rtdict
    # \ref RtDictCallBack
    # is to be applied to each dictionary in a \ref RtDictSchema.
    #
    # \param dictionary The dictionary to apply the callback to
    # \param data User supplied data
    #
    # \return The dictionary the callback was applied to.
    # \see RtDictSchemaForAllDictionaries
    # typedef RtDict *(RtDictCallBack)(RtDict *dictionary, void *data)

    #
    # \ingroup rtdict
    # \ref RtDictEntryCallBack
    # is to be applied to each entry in a dictionary.
    #
    # \param entry The entry to apply the callback to
    # \param data User supplied data
    #
    # \return The entry the callback was applied to.
    # \see RtDictForAllEntries
    # typedef RtDictEntryType (RtDictEntryCallBack)(RtDictEntryType entry, void *data)

    #
    # \ingroup rtdict
    # \struct RtDict
    # A container of objects; objects which may be obtained by name. A dictionary
    # is always created and managed via a schema object, \ref RtDictSchema.
    #
    # \see RtDictSchema
    # \see RtDictSchemaCreateDict
    # \see RtDictSchemaStreamReadDict
    @dataclass  # was a struct
    class RtDict:
        self.schema: "RtDictSchema" = None
        # < The schema that defines the layout of the dictionary.
        self.entries: "RwSList" = None
        # < The entries held within the dictionary.

    #
    # \ingroup rtdict
    # \struct RtDictSchema
    # Defines the layout and management functions for a dictionary, or set of
    # dictionaries. Maintains a 'current' dictionary for each layout. Provides a
    # way of creating, or streaming in, dictionaries.
    #
    # \see RtDict
    @dataclass  # was a struct
    class RtDictSchema:
        self.name: "RwChar" = None
        # < Name of the schema.  Handy for debugging.
        self.dictChunkType: "RwUInt32" = None
        # < Chunk type of the dictionary in a stream
        self.entryChunkType: "RwUInt32" = None
        # < Chunk type of the dictionary entries in a stream
        self.compatibilityVersion: "RwUInt32" = None
        # < Used for inner version checking when streaming in dictionaries. If
        # < the dictionary's version is less than this, \ref streamReadCompatibilityCB
        # < will be used for reading in the contents.
        self.dictionaries: "RwSList" = None
        # < List of dictionaries that have been created using this layout
        self.current: "RtDict" = None
        # < Current dictionary of this layout type
        self.addRefCB: "RtDictEntryAddRefCallBack" = None
        # < Callback used to register that the dictionary has a reference to an entry
        self.destroyCB: "RtDictEntryDestroyCallBack" = None
        # < Callback used to register that the dictionary no longer has a reference to an entry
        self.getNameCB: "RtDictEntryGetNameCallBack" = None
        # < Callback used to obtain the name of an entry
        self.streamGetSizeCB: "RtDictEntryStreamGetSizeCallBack" = None
        # < Callback used to obtain the size of an entry
        self.streamReadCB: "RtDictEntryStreamReadCallBack" = None
        # < Callback used to stream in an entry
        self.streamReadCompatibilityCB: "RtDictStreamReadCompatibilityCallBack" = None
        # < Callback used to stream in an old version of the dictionary. For internal use; may be set to NULL
        self.streamWriteCB: "RtDictEntryStreamWriteCallBack" = None
        # < Callback used to stream out an entry

    # Dictionary schema functions
    extern RtDictSchema *
    RtDictSchemaInit(RtDictSchema *schema)

    RwBool: "extern" = None
    RtDictSchemaDestruct(RtDictSchema *schema)

    extern RtDict *
    RtDictSchemaStreamReadDict(RtDictSchema *schema, RwStream *stream)

    extern RtDict *
    RtDictSchemaCreateDict(RtDictSchema *schema)

    extern RtDictSchema *
    RtDictSchemaAddDict(RtDictSchema *schema, RtDict *dict)

    extern RtDictSchema *
    RtDictSchemaRemoveDict(RtDictSchema *schema, RtDict *dict)

    RwBool: "extern" = None
    RtDictSchemaForAllDictionaries(RtDictSchema *schema, RtDictCallBack *callback, RtDictEntryType data)

    extern RtDict *
    RtDictSchemaGetCurrentDict(RtDictSchema *schema)

    extern RtDictSchema *
    RtDictSchemaSetCurrentDict(RtDictSchema *schema, RtDict *dict)

    # Dictionary functions
    RwBool: "extern" = None
    RtDictDestroy(RtDict *dictionary)

    RtDictEntryType: "extern" = None
    RtDictAddEntry(RtDict *dictionary, RtDictEntryType entry)

    RtDictEntryType: "extern" = None
    RtDictFindNamedEntry(RtDict *dictionary, const RwChar *name)

    extern const RtDict *
    RtDictForAllEntries(const RtDict *dictionary, RtDictEntryCallBack *callBack, RtDictEntryType data)

    extern RtDict *
    RtDictRemoveEntry(RtDict *dictionary, RtDictEntryType entry)

    extern const RtDict *
    RtDictStreamWrite(const RtDict *dictionary, RwStream *stream)

    RwUInt32: "extern" = None
    RtDictStreamGetSize(const RtDict *dictionary)

    # RWPUBLICEND

    # Stealth
    extern RtDict *
    _rtDictSchemaInitDict(RtDictSchema *schema, RtDict *dictionary)

    RwBool: "extern" = None
    _rtDictDestruct(RtDict *dictionary)


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


# #endif /* RTDICT_H */
