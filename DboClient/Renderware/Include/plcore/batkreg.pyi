# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/batkreg.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/batkreg.h` (331 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Module  : batkreg.h                                                     *
# *
# Purpose : plugin regsitry                                               *
# *

# #ifndef RWTKREG_H  (preprocessor? i barely know her)
RWTKREG_H = True

#
# Includes

from bastream import *  # noqa: F403 (it is fine)

#
# Defines

# RWPUBLIC

#
# Global Types
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwplugin
# \ref RwPluginDataChunkWriteCallBack represents the function
# registered by \ref RwCameraRegisterPluginStream, etc. as the function that
# writes extension data to a binary stream.
#
# \param  stream   Pointer to the binary stream
#
# \param  binaryLength   A RwInt32 value equal to the binary
# size (in bytes) of the extension data that will be written to the binary
# stream.
#
# \param  object   Pointer to the object containing the extension
# data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the stream
# typedef RwStream *(*RwPluginDataChunkWriteCallBack)(RwStream *stream, RwInt32 binaryLength, const void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginDataChunkReadCallBack represents the function
# registered by \ref RwCameraRegisterPluginStream, etc. as the function that
# reads extension data from a binary stream.
#
# \param  stream   Pointer to the binary stream
#
# \param  binaryLength   A RwInt32 value equal to the binary
# size (in bytes) of the extension data that will be read from a binary
# stream.
#
# \param  object   Pointer to the object containing the extension
# data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the stream
# typedef RwStream *(*RwPluginDataChunkReadCallBack)(RwStream *stream, RwInt32 binaryLength, void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginDataChunkGetSizeCallBack represents the callback
# registered by \ref RwCameraRegisterPluginStream, etc. as the function that
# determines the binary size of the extension data.
#
# \param  object   Pointer to the object containing the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return A RwInt32 value equal to the size in bytes of the plugin extension data.
# typedef RwInt32(*RwPluginDataChunkGetSizeCallBack)(const void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginDataChunkAlwaysCallBack represents the callback
# registered by \ref RwCameraSetStreamAlwaysCallBack, etc. as the
# function that is called after the reading of plugin stream data is
# finished (useful to set up plugin data for plugins that found no
# data in the stream, but that cannot set up the data during the
# \ref RwPluginObjectConstructor callback).
#
# \param  object   Pointer to the object containing the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Returns TRUE if successful, FALSE otherwise.
# typedef RwBool(*RwPluginDataChunkAlwaysCallBack)(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginDataChunkRightsCallBack represents the callback
# registered by RwCameraSetStreamRightsCallBack, etc. as the
# function that is called after the reading of plugin stream data is
# finished, and the object finalised, if and only if the object's rights
# id was equal to that of the plugin registering the call.
# For convience the extension data is passed to the callback.
#
# \param  object   Pointer to the object containing the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \param  extraData     An RwUInt32 writen with the plugin id.
#
# \return Returns TRUE if successful, FALSE otherwise.
# typedef RwBool(*RwPluginDataChunkRightsCallBack)(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject, RwUInt32 extraData)

#
# \ingroup rwplugin
# \ref RwPluginObjectConstructor represents the callback
# registered by \ref RwEngineRegisterPlugin, \ref RwCameraRegisterPlugin, etc.
# as the function that initializes either the global extension data (in the
# case of \ref RwEngineRegisterPlugin) or the object extension data (in all
# other cases). Registered by \ref RwCameraSetStreamAlwaysCallBack, etc.
#
# \param  object   Pointer to the object (global or otherwise)
# that contains the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the
# byte offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the object
# typedef void *(*RwPluginObjectConstructor)(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginObjectCopy represents the callback registered by
# \ref RwCameraRegisterPlugin, etc. as the function that copies the object
# extension data when an object is duplicated.
#
# \param  dstObject   Pointer to the destination object that will
# receive the extension data.
#
# \param  srcObject   Pointer to the source object containing
# extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte offset
# of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the object
# typedef void *(*RwPluginObjectCopy)(void *dstObject, const void *srcObject, RwInt32 offsetInObject, RwInt32 sizeInObject)

#
# \ingroup rwplugin
# \ref RwPluginObjectDestructor represents the callback registered
# by \ref RwEngineRegisterPlugin, \ref RwCameraRegisterPlugin, etc. as the
# function that destroys either the global extension data (in the case of
# \ref RwEngineRegisterPlugin) or the object extension data (in all other
# cases).
#
# \param  object   Pointer to the object (global or otherwise)
# containing the extension data.
#
# \param  offsetInObject   A RwInt32 value equal to the byte
# offset of the extension data in the object.
#
# \param  sizeInObject   A RwInt32 value equal to the size
# (in bytes) of the extension data.
#
# \return Pointer to the object.
# #endif /* RWADOXYGENEXTERNAL */
# typedef void *(*RwPluginObjectDestructor)(void *object, RwInt32 offsetInObject, RwInt32 sizeInObject)

# typedef void *(*RwPluginErrorStrCallBack)(void *)

RwPluginRegistry = struct RwPluginRegistry
RwPluginRegEntry = struct RwPluginRegEntry

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RwPluginRegistry:
    self.sizeOfStruct: "RwInt32" = None
    self.origSizeOfStruct: "RwInt32" = None
    self.maxSizeOfStruct: "RwInt32" = None
    self.staticAlloc: "RwInt32" = None
    self.firstRegEntry: "RwPluginRegEntry" = None
    self.lastRegEntry: "RwPluginRegEntry" = None

@dataclass  # was a struct
class RwPluginRegEntry:
    self.offset: "RwInt32" = None
    self.size: "RwInt32" = None
    self.pluginID: "RwUInt32" = None
    self.readCB: "RwPluginDataChunkReadCallBack" = None
    self.writeCB: "RwPluginDataChunkWriteCallBack" = None
    self.getSizeCB: "RwPluginDataChunkGetSizeCallBack" = None
    self.alwaysCB: "RwPluginDataChunkAlwaysCallBack" = None
    self.rightsCB: "RwPluginDataChunkRightsCallBack" = None
    self.constructCB: "RwPluginObjectConstructor" = None
    self.destructCB: "RwPluginObjectDestructor" = None
    self.copyCB: "RwPluginObjectCopy" = None
    self.errStrCB: "RwPluginErrorStrCallBack" = None
    self.nextRegEntry: "RwPluginRegEntry" = None
    self.prevRegEntry: "RwPluginRegEntry" = None
    self.parentRegistry: "RwPluginRegistry" = None
# #endif /* (!defined(DOXYGEN)) */



#
# Function prototypes

# #ifdef    __cplusplus
extern "C"
    # #endif         /* __cplusplus */

    # RWPUBLICEND

    # Opening/Closing
    RwBool: "extern" = None
    _rwPluginRegistryOpen(void)
    RwBool: "extern" = None
    _rwPluginRegistryClose(void)

    # RWPUBLIC

    # Registering toolkits and allocating memory
    void: "extern" = None
    RwPluginRegistrySetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

    RwBool: "extern" = None
    _rwPluginRegistrySetStaticPluginsSize(RwPluginRegistry * reg, RwInt32 size)
    RwInt32: "extern" = None
    _rwPluginRegistryAddPlugin(RwPluginRegistry * reg, RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
    RwInt32: "extern" = None
    _rwPluginRegistryGetPluginOffset(const RwPluginRegistry *reg, RwUInt32 pluginID)

    # Initializing/De-initializing instances
    const: "extern" = None
    RwPluginRegistry *_rwPluginRegistryInitObject(const RwPluginRegistry * reg, void *object)
    const: "extern" = None
    RwPluginRegistry *_rwPluginRegistryDeInitObject(const RwPluginRegistry * reg, void *object)
    const: "extern" = None
    RwPluginRegistry *_rwPluginRegistryCopyObject(const RwPluginRegistry * reg, void *dstObject, const void *srcObject)

    # #ifdef RWDEBUG
    RwBool: "extern" = None
    _rwPluginRegistryValidateObject(const RwPluginRegistry * reg, const void *object)
    void: "extern" = None
    _rwPluginRegistryPlaceValidationCodes(const RwPluginRegistry * reg, void *object)

    # #endif         /* RWDEBUG */


    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# Compatibility macros

rwPluginRegistryOpen = lambda : None
_rwPluginRegistryOpen()
rwPluginRegistryClose = lambda : None
_rwPluginRegistryClose()
rwPluginRegistrySetStaticPluginsSize = lambda reg, size: None
_rwPluginRegistrySetStaticPluginsSize(reg, size)
rwPluginRegistryAddPlugin = lambda reg, size, pluginID, constructCB, destructCB, copyCB: None
_rwPluginRegistryAddPlugin(reg, size, pluginID, constructCB, destructCB, copyCB)
rwPluginRegistryGetPluginOffset = lambda reg, pluginID: None
_rwPluginRegistryGetPluginOffset(reg, pluginID)
rwPluginRegistryInitObject = lambda reg, object: None
_rwPluginRegistryInitObject(reg, object)
rwPluginRegistryDeInitObject = lambda reg, object: None
_rwPluginRegistryDeInitObject(reg, object)
rwPluginRegistryCopyObject = lambda reg, dstObject, srcObject: None
_rwPluginRegistryCopyObject(reg, dstObject, srcObject)
rwPluginRegistryValidateObject = lambda reg, object: None
_rwPluginRegistryValidateObject(reg, object)

# RWPUBLICEND

# #endif         /* RWTKREG_H */
