# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/batkbin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/batkbin.h` (94 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : batkbin.h                                                     *
# *
# Purpose : Binary tk module handling functions.                          *
# *

# #ifndef RWTKBIN_H  (preprocessor? i barely know her)
RWTKBIN_H = True

#
# Includes

from batkreg import *  # noqa: F403 (it is fine)
from bastream import *  # noqa: F403 (it is fine)

#
# Defines

#
# Global types

#
# Global Variables

# RWPUBLIC

#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Plugin binary stream stuff
    extern RwInt32 _rwPluginRegistryAddPluginStream( RwPluginRegistry *reg, RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
    extern RwInt32 _rwPluginRegistryAddPlgnStrmlwysCB( RwPluginRegistry *reg, RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
    extern RwInt32 _rwPluginRegistryAddPlgnStrmRightsCB( RwPluginRegistry *reg, RwUInt32 pluginID, RwPluginDataChunkRightsCallBack rightsCB)
    extern const RwPluginRegistry *_rwPluginRegistryReadDataChunks(const RwPluginRegistry *reg, RwStream *stream, void *object)
    extern const RwPluginRegistry *_rwPluginRegistryWriteDataChunks(const RwPluginRegistry *reg, RwStream *stream, const void *object)
    extern const RwPluginRegistry *_rwPluginRegistrySkipDataChunks(const RwPluginRegistry * reg, RwStream * stream)
    extern RwInt32 _rwPluginRegistryGetSize(const RwPluginRegistry *reg, const void *object)
    extern const RwPluginRegistry *_rwPluginRegistryInvokeRights(const RwPluginRegistry *reg, RwUInt32 id, void *obj, RwUInt32 extraData)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# Compatibility macros

rwPluginRegistryAddPluginStream = lambda reg, pluginID, readCB, writeCB, getSizeCB: None
_rwPluginRegistryAddPluginStream(reg, pluginID, readCB, writeCB, getSizeCB)
rwPluginRegistryAddPluginStreamAlwaysCB = lambda reg, pluginID, alwaysCB: None
_rwPluginRegistryAddPlgnStrmlwysCB(reg, pluginID, alwaysCB)
rwPluginRegistryReadDataChunks = lambda reg, stream, object: None
_rwPluginRegistryReadDataChunks(reg, stream, object)
rwPluginRegistryWriteDataChunks = lambda reg, stream, object: None
_rwPluginRegistryWriteDataChunks(reg, stream, object)
rwPluginRegistrySkipDataChunks = lambda reg, stream: None
_rwPluginRegistrySkipDataChunks(reg, stream)
rwPluginRegistryGetSize = lambda reg, object: None
_rwPluginRegistryGetSize(reg, object)


# RWPUBLICEND

# #endif /* RWTKBIN_H */
