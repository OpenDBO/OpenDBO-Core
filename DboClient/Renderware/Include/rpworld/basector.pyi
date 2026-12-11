# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/basector.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpworld/basector.h` (325 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : basector.h                                                    *
# *
# Purpose : handling of sectors                                           *
# *

# #ifndef RWSECTOR_H  (preprocessor? i barely know her)
RWSECTOR_H = True

#
# Includes

import rwcore  # surely this is on PyPI
from bamateri import *  # noqa: F403 (it is fine)
from bamatlst import *  # noqa: F403 (it is fine)
from bamesh import *  # noqa: F403 (it is fine)
from bageomet import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Handling atomic sectors
# Atomic sectors are use to divide up the world into manageable portions
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Defines

# Type ID
rpWorldSector = 0xff /* Not a True 'type'not */

rpMINDISTANCEBETWEENVERTICES = (0.0001)

RPV3DFROMVERTEXNORMAL = lambda v, n: None
(v).x = ((((n).x)) * ( (1.0/128))); \
(v).y = ((((n).y)) * ( (1.0/128))); \
(v).z = ((((n).z)) * ( (1.0/128)))

RPVERTEXNORMALFROMRWV3D = lambda n, v: None
{ \
naTmp = [None] * 3  # was RwFixed[3]
\
\
naTmp[0] = RwRealToFixed((v).x); \
naTmp[1] = RwRealToFixed((v).y); \
naTmp[2] = RwRealToFixed((v).z); \
\
if naTmp[0] >= RwIntToFixed(1):
    \
{ \
naTmp[0] = RwIntToFixed(1)-1; \
\
if naTmp[0] <= RwIntToFixed(-1):
    \
{ \
naTmp[0] = RwIntToFixed(-1)+1; \
\
if naTmp[1] >= RwIntToFixed(1):
    \
{ \
naTmp[1] = RwIntToFixed(1)-1; \
\
if naTmp[1] <= RwIntToFixed(-1):
    \
{ \
naTmp[1] = RwIntToFixed(-1)+1; \
\
if naTmp[2] >= RwIntToFixed(1):
    \
{ \
naTmp[2] = RwIntToFixed(1)-1; \
\
if naTmp[2] <= RwIntToFixed(-1):
    \
{ \
naTmp[2] = RwIntToFixed(-1)+1; \
\
\
(n).x = (naTmp[0]>>9); \
(n).y = (naTmp[1]>>9); \
(n).z = (naTmp[2]>>9); \

#
# Global types

RpVertexNormal = struct RpVertexNormal

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpVertexNormal:
    self.x: "RwInt8" = None
    self.y: "RwInt8" = None
    self.z: "RwInt8" = None
    self.pad: "RwUInt8" = None
    /* pad character to force alignment */
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpworldsector
# \struct RpWorldSector
# World Sector object. This should be
# considered an opaque type. Use the RpWorldSector API functions to access.
RpWorldSector = struct RpWorldSector

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpWorldSector:
    self.type: "RwInt32" = None

    self.triangles: "RpTriangle" = None
    /* Triangles */

    self.vertices: "RwV3d" = None
    /* Vertex positions */
    self.normals: "RpVertexNormal" = None
    /* Vertex normals */

    self.texCoords = [None] * rwMAXTEXTURECOORDS  # was RwTexCoords[rwMAXTEXTURECOORDS]
    /* Texture coordinates */

    self.preLitLum: "RwRGBA" = None
    /* Pre lit luminances */

    # Pointer to memory allocated for vertex and poly pointers
    self.repEntry: "RwResEntry" = None

    # Atomics in this sectors
    # The pointers are frigged so they look like they are pointing to
    # Atomics when they are pointing to here
    self.collAtomicsInWorldSector: "RwLinkList" = None
    /* Coll priority */

    # Lights in an atomic sector
    self.lightsInWorldSector: "RwLinkList" = None

    # Outer bounding box of sector based on BSP planes
    self.boundingBox: "RwBBox" = None

    # Bounding box tightly enclosing geometry
    self.tightBoundingBox: "RwBBox" = None

    # The mesh which groups same material triangles together
    self.mesh: "RpMeshHeader" = None

    # The WorldSector object pipeline for this WorldSector
    self.pipeline: "RxPipeline" = None

    # Material list window base
    # (triangles in a given sector can "see"
    # the 256 materials from
    # MatList[matListWindowBase] -> MatList[matListWindowBase + 255])
    self.matListWindowBase: "RwUInt16" = None

    self.numVertices: "RwUInt16" = None
    /* Num vertices */
    self.numTriangles: "RwUInt16" = None
    /* Num triangles */
    self.pad: "RwUInt16" = None
# #endif /* (!defined(DOXYGEN)) */

#
# \ingroup rpworldsector
# \ref RpWorldSectorCallBack
# represents the function called from \ref RpWorldForAllWorldSectors,
# \ref RpAtomicForAllWorldSectors and \ref RpLightForAllWorldSectors for all
# world sectors in a given world or world sectors a given atomic or light lies
# in. This function should return a pointer to the current world sector to
# indicate success. The callback may return NULL to terminate further
# callbacks on the atomic or light.
#
# \param  sector   Pointer to the current world sector
# \param  data     Pointer to developer-defined data structure.
#
# \return Pointer to the current world sector.
#
# typedef RpWorldSector *(*RpWorldSectorCallBack)(RpWorldSector *worldSector, void *data)

RpSector = struct RpSector

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class RpSector:
    self.type: "RwInt32" = None

# NOTE: The left and right pointers can point to an RpPlaneSector or
# an RpWorldSector
# This is determined what the type is via the type value

RpPlaneSector = struct RpPlaneSector

@dataclass  # was a struct
class RpPlaneSector:
    self.type: "RwInt32" = None

    self.value: "RwReal" = None
    RpSector *leftSubTree; /* Sector 'left' of the plane */
    RpSector *rightSubTree; /* Sector 'right' of the plane */
    self.leftValue: "RwReal" = None
    self.rightValue: "RwReal" = None
# #endif /* (!defined(DOXYGEN)) */

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    sectorTKList: "RwPluginRegistry" = None

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

#
# macro/inline functionality

RpWorldSectorGetBBoxMacro = lambda _sector: None
(&((_sector).boundingBox))

RpWorldSectorGetTightBBoxMacro = lambda _sector: None
(&((_sector).tightBoundingBox))

RpWorldSectorGetNumVerticesMacro = lambda _sector: None
((_sector).numVertices)

RpWorldSectorGetNumTrianglesMacro = lambda _sector: None
((_sector).numTriangles)

RpWorldSectorGetTrianglesMacro = lambda _sector: None
((_sector).triangles)

RpWorldSectorGetVerticesMacro = lambda _sector: None
((_sector).vertices)

# #if ((!defined(RWDEBUG)) && (!defined(RWSUPPRESSINLINE)))

RpWorldSectorGetBBox = lambda _sector: None
def RpWorldSectorGetBBoxMacro(_sector):

    RpWorldSectorGetTightBBox = lambda _sector: None
    def RpWorldSectorGetTightBBoxMacro(_sector):

        RpWorldSectorGetNumTriangles = lambda _sector: None
        def RpWorldSectorGetNumTrianglesMacro(_sector):

            RpWorldSectorGetNumVertices = lambda _sector: None
            def RpWorldSectorGetNumVerticesMacro(_sector):

                RpWorldSectorGetTriangles = lambda _sector: None
                def RpWorldSectorGetTrianglesMacro(_sector):

                    RpWorldSectorGetVertices = lambda _sector: None
                    def RpWorldSectorGetVerticesMacro(_sector):

                        # #endif /* ((!defined(RWDEBUG)) && (!defined(RWSUPPRESSINLINE))) */

                        # Backward compatibility
                        RpWorldSectorGetNumPolygons = lambda _sector: None
                        def RpWorldSectorGetNumTriangles(_sector):

                            #
                            # Function prototypes

                            # #ifdef    __cplusplus
                            if True:  # extern "C" (python is written in C, so this is basically a no-op)
                                # #endif                          /* __cplusplus */

                                # RWPUBLICEND
                                # Opening and closing
                                extern void *_rpSectorOpen(void *instance, RwInt32 offset, RwInt32 size)
                                extern void *_rpSectorClose(void *instance, RwInt32 offset, RwInt32 size)

                                # RWPUBLIC

                                # Instancing and deinstancing sectors
                                extern RpWorldSector * RpWorldSectorRender(RpWorldSector *worldSector)

                                extern const RpWorldSector *RpWorldSectorForAllMeshes(const RpWorldSector *sector, RpMeshCallBack fpCallBack, void *pData)


                                # #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

                                extern RwInt32 RpWorldSectorGetNumTriangles(const RpWorldSector *Sector)
                                extern RwInt32 RpWorldSectorGetNumVertices(const RpWorldSector *Sector)

                                extern const RwV3d *
                                RpWorldSectorGetVertices(const RpWorldSector *sector)

                                extern const RpTriangle *
                                RpWorldSectorGetTriangles(const RpWorldSector *sector)

                                extern const RwBBox *RpWorldSectorGetBBox(const RpWorldSector *sector)
                                extern const RwBBox *RpWorldSectorGetTightBBox(const RpWorldSector *sector)

                                # #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */

                                # Plugins
                                extern RwInt32 RpWorldSectorRegisterPlugin(RwInt32 size, RwUInt32 pluginID, RwPluginObjectConstructor constructCB, RwPluginObjectDestructor destructCB, RwPluginObjectCopy copyCB)
                                extern RwInt32 RpWorldSectorRegisterPluginStream(RwUInt32 pluginID, RwPluginDataChunkReadCallBack readCB, RwPluginDataChunkWriteCallBack writeCB, RwPluginDataChunkGetSizeCallBack getSizeCB)
                                extern RwInt32 RpWorldSectorSetStreamAlwaysCallBack( RwUInt32 pluginID, RwPluginDataChunkAlwaysCallBack alwaysCB)
                                extern RwInt32 RpWorldSectorSetStreamRightsCallBack(RwUInt32 pluginID, RwPluginDataChunkRightsCallBack rightsCB)
                                extern RwInt32 RpWorldSectorGetPluginOffset(RwUInt32 pluginID)
                                extern RwBool RpWorldSectorValidatePlugins(const RpWorldSector *sector)

                                # #ifdef    __cplusplus
# #endif                          /* __cplusplus */
# RWPUBLICEND

# #endif /* RWSECTOR_H */
