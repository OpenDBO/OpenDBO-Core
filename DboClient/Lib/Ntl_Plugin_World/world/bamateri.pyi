# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/bamateri.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/bamateri.h` (260 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : bamateri.h                                                    *
# *
# Purpose : Device layer                                                  *
# *

# #ifndef RWMATERI_H  (preprocessor? i barely know her)
RWMATERI_H = True

#
# Includes

import rwcore  # surely this is on PyPI

#
# Defines

# RWPUBLIC

#
# Handling surface materials
# Materials describe how things are to appear when rendered
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Global Types

# RWPUBLICEND
rpMaterialGlobals = struct rpMaterialGlobals
@dataclass  # was a struct
class rpMaterialGlobals:
    self.matFreeList: "RwFreeList" = None

# RWPUBLIC

RpMaterialChunkInfo = struct RpMaterialChunkInfo
_rpMaterial = struct RpMaterialChunkInfo

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpMaterialChunkInfo:
    self.flags: "RwInt32" = None
    /* Material flags - unused currently -
    * for future expansion */
    self.color: "RwRGBA" = None
    /* Color of material. */
    self.unused: "RwInt32" = None
    /* Not used */
    self.textured: "RwBool" = None
    /* Are we textured? */
    self.surfaceProps: "RwSurfaceProperties" = None
    /* Surface properties */
# #endif /* (!defined(DOXYGEN)) */

# #if (!defined(RwMaterialAssign))
RwMaterialAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RwMaterialAssign)) */

#
# \ingroup rpmaterial
# \struct RpMaterial
# Material object. This should be
# considered an opaque type. Use the RpMaterial API functions to access.
RpMaterial = struct RpMaterial

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpMaterial:
    self.texture: "RwTexture" = None
    /**< texture */
    self.color: "RwRGBA" = None
    /**< color */
    self.pipeline: "RxPipeline" = None
    /**< pipeline */
    self.surfaceProps: "RwSurfaceProperties" = None
    /**< surfaceProps */
    self.refCount: "RwInt16" = None
    /* C.f. rwsdk/world/bageomet.h:RpGeometry */
    self.pad: "RwInt16" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpmaterial
# \ref RpMaterialCallBack
# represents the function called from \ref RpGeometryForAllMaterials and
# \ref RpWorldForAllMaterials for all materials referenced by polygons in a
# given geometry. This function should return a pointer to the current
# material to indicate success. The callback may return NULL to terminate
# further callbacks on the materials.
#
# \param  material   Pointer to the current material
# \param  data       Pointer to developer-defined data structure.
#
# \return Pointer to the current material, or NULL to terminate further callbacks.
# typedef RpMaterial *(*RpMaterialCallBack)(RpMaterial *material, void *data)

#
# <macro/inline functionality

RpMaterialAddRefMacro = lambda _material: None
(((_material).refCount += 1), (_material))

RpMaterialAddRefVoidMacro = lambda _material: None
MACRO_START \
{ \
(_material).refCount += 1; \
\
MACRO_STOP


RpMaterialSetColorMacro = lambda _material, _color: None
(RwRGBAAssign(&((_material).color), (_color)), (_material))

RpMaterialGetColorMacro = lambda _material: None
(&((_material).color))

RpMaterialSetSurfacePropertiesMacro = lambda _material, _surfProps: None
(RwSurfacePropertiesAssign(&((_material).surfaceProps), \ (_surfProps)), (_material))

RpMaterialSetSurfacePropertiesVoidMacro = lambda _material, _surfProps: None
MACRO_START \
{ \
RwSurfacePropertiesAssign(&((_material).surfaceProps), \ (_surfProps)); \
\
MACRO_STOP

RpMaterialGetSurfacePropertiesMacro = lambda _material: None
(&((_material).surfaceProps))

RpMaterialGetTextureMacro = lambda _material: None
((_material).texture)


# #if !(defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

RpMaterialAddRef = lambda _material: None
def RpMaterialAddRefMacro(_material):

    RpMaterialSetColor = lambda _material, _color: None
    def RpMaterialSetColorMacro(_material, _color):

        RpMaterialGetColor = lambda _material: None
        def RpMaterialGetColorMacro(_material):

            RpMaterialSetSurfaceProperties = lambda _material, _surfProps: None
            def RpMaterialSetSurfacePropertiesMacro(_material, _surfProps):

                RpMaterialGetSurfaceProperties = lambda _material: None
                def RpMaterialGetSurfacePropertiesMacro(_material):

                    RpMaterialGetTexture = lambda _material: None
                    def RpMaterialGetTextureMacro(_material):

                        # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

                        #
                        # Function prototypes

                        # #ifdef    __cplusplus
                        if True:  # extern "C" (python is written in C, so this is basically a no-op)
                            # #endif                          /* __cplusplus */

                            # RWPUBLICEND

                            # Opening and closing materials
                            extern void *_rpMaterialClose(void *instance, RwInt32 offset, RwInt32 size)
                            extern void *_rpMaterialOpen(void *instance, RwInt32 offset, RwInt32 size)

                            extern RwStream *_rpReadMaterialRights(RwStream *s, RwInt32 len, void *obj, RwInt32 off, RwInt32 size)
                            extern RwStream *_rpWriteMaterialRights(RwStream *s, RwInt32 len, const void *obj, RwInt32 off, RwInt32 size)
                            extern RwInt32 _rpSizeMaterialRights(const void *obj, RwInt32 off, RwInt32 size)

                            # Setting default surface properties - LEGACY-SUPPORT hack for older files
                            extern void _rpMaterialSetDefaultSurfaceProperties( const RwSurfaceProperties *surfaceProps )

                            # RWPUBLIC

                            extern void RpMaterialSetFreeListCreateParams( RwInt32 blockSize, RwInt32 numBlocksToPrealloc )

                            # Creating, destroying and referencing materials
                            extern RpMaterial *RpMaterialCreate(void)
                            extern RwBool RpMaterialDestroy(RpMaterial *material)
                            extern RpMaterial *RpMaterialClone(RpMaterial *material)

                            # Textures
                            extern RpMaterial *RpMaterialSetTexture(RpMaterial *material, RwTexture *texture)


                            # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
                            extern RpMaterial *RpMaterialAddRef(RpMaterial *material)

                            # Textures
                            extern RwTexture *RpMaterialGetTexture(const RpMaterial *material)

                            # Setting and getting colors
                            extern RpMaterial *RpMaterialSetColor(RpMaterial *material, const RwRGBA *color)
                            extern const RwRGBA *RpMaterialGetColor(const RpMaterial *material)

                            # Setting and getting surface properties
                            extern RpMaterial *
                            RpMaterialSetSurfaceProperties(RpMaterial *material, const RwSurfaceProperties *surfaceProperties)

                            extern const RwSurfaceProperties *
                            RpMaterialGetSurfaceProperties(const RpMaterial *material)

                            # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */


                            # Attaching toolkits
                            extern RwInt32 RpMaterialRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
                            extern RwInt32 RpMaterialRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
                            extern RwPluginRegistry *RpMaterialGetRegistry(void)
                            extern RwInt32 RpMaterialSetStreamAlwaysCallBack( RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
                            extern RwInt32 RpMaterialSetStreamRightsCallBack(RwUInt32 pluginID, RwPluginDataChunkRightsCallBack rightsCB)
                            extern RwInt32 RpMaterialGetPluginOffset(RwUInt32 pluginID)
                            extern RwBool RpMaterialValidatePlugins(const RpMaterial *material)

                            # Binary format
                            extern RwUInt32 RpMaterialStreamGetSize(const RpMaterial *material)
                            extern RpMaterial *RpMaterialStreamRead(RwStream *stream)
                            extern const RpMaterial *RpMaterialStreamWrite(const RpMaterial *material, RwStream *stream)
                            extern RpMaterialChunkInfo *
                            _rpMaterialChunkInfoRead(RwStream *stream, RpMaterialChunkInfo *materialChunkInfo, RwInt32 *bytesRead)

                            # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

RpMaterialChunkInfoRead = lambda stream, materialChunkInfo, bytesRead: None
_rpMaterialChunkInfoRead(stream, materialChunkInfo, bytesRead)

# RWPUBLICEND

# #endif /* RWMATERI_H */
