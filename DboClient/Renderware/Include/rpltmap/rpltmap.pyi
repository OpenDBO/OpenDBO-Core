# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpltmap/rpltmap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpltmap/rpltmap.h` (405 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   rpltmap.h                                                  -*
# -                                                                         -*
# -  Purpose :   Lightmap plugin public/internal API                        -*
# -                                                                         -*
# ===========================================================================

# RWPUBLIC

#
# \defgroup rpltmap RpLtMap
# \ingroup lighting
#
# Lightmap Plugin for RenderWare Graphics.

# #ifndef RPLTMAP_H  (preprocessor? i barely know her)
RPLTMAP_H = True

# ===========================================================================
# --- Includes --------------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

# RWPUBLICEND

from rpcriter import *  # noqa: F403 (it is fine)
from rpltmap.rpe import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================

LTMAPMAXPIPES = 3

RPLTMAPMATERIALGETDATA = lambda _mtrl: None
((((_mtrl)) + \ _rpLtMapGlobals.materialOffset))

RPLTMAPMATERIALGETCONSTDATA = lambda _mtrl: None
((((_mtrl)) + \ _rpLtMapGlobals.materialOffset))

RPLTMAPATOMICGETDATA = lambda _atmc: None
((((_atmc)) + \ _rpLtMapGlobals.atomicOffset))

RPLTMAPATOMICGETCONSTDATA = lambda _atmc: None
((((_atmc)) + \ _rpLtMapGlobals.atomicOffset))

RPLTMAPGEOMETRYGETDATA = lambda _gmtr: None
((((_gmtr)) + \ _rpLtMapGlobals.geometryOffset))

RPLTMAPGEOMETRYGETCONSTDATA = lambda _gmtr: None
((((_gmtr)) + \ _rpLtMapGlobals.geometryOffset))

RPLTMAPWORLDSECTORGETDATA = lambda _sctr: None
((((_sctr)) + \ _rpLtMapGlobals.sectorOffset))

RPLTMAPWORLDSECTORGETCONSTDATA = lambda _sctr: None
((((_sctr)) + \ _rpLtMapGlobals.sectorOffset))

RPLTMAPWORLDGETDATA = lambda _wrld: None
((((_wrld)) + \ _rpLtMapGlobals.worldOffset))

RPLTMAPWORLDGETCONSTDATA = lambda _wrld: None
((((_wrld)) + \ _rpLtMapGlobals.worldOffset))

RPLTMAPTEXTUREGETDATA = lambda _txtr: None
((((_txtr)) + \ _rpLtMapGlobals.textureOffset))

RPLTMAPTEXTUREGETCONSTDATA = lambda _txtr: None
((((_txtr)) + \ _rpLtMapGlobals.textureOffset))

RPLTMAPIMAGEFROMTEXTURE = lambda _text: None
( *(RPLTMAPTEXTUREGETDATA(_text)) )

RPLTMAPIMAGEFROMCONSTTEXTURE = lambda _text: None
( *(RPLTMAPTEXTUREGETCONSTDATA(_text)) )



RPLTMAPSAMPLEMAPSET = lambda _map, _x, _y, _s: None
(_map)[((_y) * (_s) + (_x)) >> 0x03] |= (1 << (((_y) * (_s) + (_x)) & 0x07))

RPLTMAPSAMPLEMAPUNSET = lambda _map, _x, _y, _s: None
(_map)[((_y) * (_s) + (_x)) >> 0x03] &= ~(1 << (((_y) * (_s) + (_x)) & 0x07))

RPLTMAPSAMPLEMAPGET = lambda _map, _x, _y, _s: None
((_map)[((_y) * (_s) + (_x)) >> 0x03] & (1 << (((_y) * (_s) + (_x)) & 0x07)))

RPLTMAPSAMPLEMAPSIZE = lambda _x, _y: None
((((_x) * (_y)) + 0x07) >> 0x03)


# The extra 4 bytes are for version number
LTMAPMATERIALSTREAMDATASIZE = True
(rwCHUNKHEADERSIZE + len(LtMapMaterialStreamData))
LTMAPOBJECTSTREAMDATASIZE = True
(rwCHUNKHEADERSIZE + len(LtMapObjectStreamData))
LTMAPWORLDSTREAMDATASIZE = True
(rwCHUNKHEADERSIZE + len(LtMapWorldStreamData))
LTMAPGEOMETRYSTREAMDATASIZE = True
(rwCHUNKHEADERSIZE + len(LtMapGeometryStreamData))

rpLTMAPUNUSEDALPHA = ((RwUInt8)0)
rpLTMAPGREEDILYUSEDALPHA = ((RwUInt8)1)
rpLTMAPUSEDALPHA = ((RwUInt8)2)

# RWPUBLIC

# Used during lightmap illumination (sliver triangles are skipped
# (their texels should be filled by dilate()), because their normals
# can't be accurately calculated)
rpLTMAPDEFAULTSLIVERAREATHRESHOLD = (0.001)

# Used during lightmap UV calculation (polySets may be
# joined on the basis of vertices with equal positions)
rpLTMAPDEFAULTVERTEXWELDTHRESHOLD = (0.1)

rpLTMAPDEFAULTLIGHTMAPSIZE = 128
rpLTMAPMINLIGHTMAPSIZE = 16
rpLTMAPMAXLIGHTMAPSIZE = 512/*?? any better way of determining self ??*/

rpLTMAPMAXPREFIXSTRINGLENGTH = 4

rpLTMAPDEFAULTMAXAREALIGHTSAMPLESPERMESH = 256
# The default tolerance for errors induced by area light ROIs is 1
# (being the smallest difference in lightmap colour values)
rpLTMAPDEFAULTAREALIGHTROICUTOFF = (1.0)


# Misc flags for used in the world plugin data.
rpLTMAPWORLDFLAGLIGHTMAP = 0x01


# RWPUBLICEND

# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================

# RWPUBLIC

#
# \ingroup rpltmap
# \ref RpLtMapStyle
# Flags specifying the rendering style of the lightmap plugin.
#
# \see RpLtMapGetRenderStyle
# \see RpLtMapSetRenderStyle
class RpLtMapStyle(IntEnum):
    rpLTMAPSTYLENASTYLE = 0x0

    rpLTMAPSTYLERENDERBASE = 0x1
    /**< The base texture should be rendered */ = auto()
    rpLTMAPSTYLERENDERLIGHTMAP = 0x2
    /**< The lightmap should be rendered */ = auto()
    rpLTMAPSTYLEPOINTSAMPLE = 0x4
    /**< The lightmap should be point-sampled */ = auto()

    rpLTMAPSTYLEFORCEENUMSIZEINT = 0x7FFFFFFF
RpLtMapStyle = enum RpLtMapStyle

# #if (!defined(DOXYGEN))
rpLtMapSampleMap = struct rpLtMapSampleMap
@dataclass  # was a struct
class rpLtMapSampleMap:
    self.refCount: "RwUInt32" = None
    self.samplePixels: "RwUInt8" = None
# #endif /* (!defined(DOXYGEN)) */

# RWPUBLICEND

LtMapPlatformData = struct LtMapPlatformData
LtMapGlobalPlatform = struct LtMapGlobalPlatform

LtMapGlobals = struct LtMapGlobals
@dataclass  # was a struct
class LtMapGlobals:
    # Offsets
    self.engineOffset: "RwInt32" = None
    self.atomicOffset: "RwInt32" = None
    self.geometryOffset: "RwInt32" = None
    self.sectorOffset: "RwInt32" = None
    self.worldOffset: "RwInt32" = None
    self.materialOffset: "RwInt32" = None
    self.textureOffset: "RwInt32" = None

    # Plugin data
    self.module: "RwModuleInfo" = None
    self.lightMapSize: "RwUInt32" = None
    /* The current default on-creation lightmap resolution.
    * Overridden by per-object values */
    self.renderStyle: "RwUInt32" = None
    /* The current RpLtMapStyle */
    self.prefix = [None] * rpLTMAPMAXPREFIXSTRINGLENGTH + 1  # was RwChar[rpLTMAPMAXPREFIXSTRINGLENGTH + 1]
    /* Default prefix string for lightmaps */
    self.lightMapCount: "RwUInt32" = None
    self.areaLightSampleLimit: "RwUInt32" = None
    /* If an area light mesh has more samples than
    * self, its density gets reduced */
    self.areaLightDensity: "RwReal" = None
    /* This is a convenient way of modifying area
    * light sample density for *all* materials */
    self.areaLightRadius: "RwReal" = None
    /* This is a convenient way of modifying area
    * light falloff for *all* materials */
    RwReal recipAreaLightROICutoff; /* The R.O.I. of area lights (used for culling during * lighting) is defined as the distance at which light
    * intensity is reduced to self value (so dimmer lights
    * have smaller R.O.I.s) */
    RwReal sliverAreaThreshold; /* Used during lightmap illumination (sliver triangles are * skipped (their texels should be filled by dilate()), * because their normals can't be accurately calculated) */
    RwReal vertexWeldThreshold; /* Used during lightmap UV calculation (polySets may be * joined on the basis of vertices with equal positions) */
    # #if (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H))
    self.whiteTex: "RwTexture" = None
    /* Used to replace the base texture for the
    * "lightmap only" renderStyle on PS2 */
    # #endif /* (defined(SKY2_DRVMODEL_H) || defined(NULLSKY_DRVMODEL_H)) */

    self.rasFormat: "RwUInt32" = None
    /* Format used for creating lightmap rasters. */

    # Generic pipes
    self.genericPipes = [None] * 2  # was RxPipeline[2]

    # Platform pipes
    self.platformPipes = [None] * LTMAPMAXPIPES  # was RxPipeline[LTMAPMAXPIPES]

LtMapObjectData = struct LtMapObjectData
@dataclass  # was a struct
class LtMapObjectData:
    self.flags: "RwUInt32" = None
    /* See \ref RtLtMapObjectFlags */
    RwUInt32 numSamples; /* Number of lightmap texels used to light self object (does * NOT include vertex prelights) - used in progressCBs */
    self.lightMapSize: "RwUInt32" = None
    /* Width of lightmap texture to create for self object.
    * object - used in progressCBs. Zero means use
    * the global default value on creation. */
    self.clearCol: "RwUInt8" = None
    self.color: "RwRGBA" = None
    self.lightMap: "RwTexture" = None

    self.sampleMap: "rpLtMapSampleMap" = None

LtMapObjectStreamData = struct LtMapObjectStreamData
@dataclass  # was a struct
class LtMapObjectStreamData:
    self.flags: "RwUInt32" = None
    /* See \ref RtLtMapObjectFlags */
    RwUInt32 numSamples; /* Number of lightmap texels used to light self object (does * NOT include vertex prelights) - used in progressCBs */
    self.lightMapSize: "RwUInt32" = None
    /* Saved per-object in case lightmaps are missing on load and
    * so blank lightmaps of the appropriate size need creating */
    self.lightMapName = [None] * rwTEXTUREBASENAMELENGTH  # was RwChar[rwTEXTUREBASENAMELENGTH]
    /* The name of self atomic's lightmap */

@dataclass  # was a struct
class LtMapGeometryData:
    struct LtMapPolySet *PolySetArray; /* Set by LtMapObjectAllocateUV (). Stops
    * shared geometry being re-lightmapped. */
    self.numSets: "RwInt32" = None
    /* Only valid if PolySetArray != None */
LtMapGeometryStreamData = LtMapGeometryData
/* File/memory are identical */

LtMapWorldData = struct LtMapWorldData
@dataclass  # was a struct
class LtMapWorldData:
    self.flag: "RwUInt32" = None
    /* General purpose flag. */
    self.lightMapDensity: "RwReal" = None
    /* World-space lightmap sample density */

LtMapWorldStreamData = struct LtMapWorldStreamData
@dataclass  # was a struct
class LtMapWorldStreamData:
    self.lightMapDensity: "RwReal" = None
    /* World-space lightmap sample density, multiplied by a per-material value */

LtMapMaterialData = struct LtMapMaterialData
@dataclass  # was a struct
class LtMapMaterialData:
    self.flags: "RwUInt32" = None
    /* See RtLtMapMaterialFlags */
    self.lightMapDensity: "RwReal" = None
    /* Multiplies the world's lightmap density, useful
    * to get large floor areas sampled at a lower rate */
    RwRGBA areaLightColour; /* The color of self area light emitter (it can effectively * be scaled by areaLightRadius) */
    self.areaLightDensity: "RwReal" = None
    /* Multiplies the default world area light density, which is either
    * set in the call to \ref RtLtMapAreaLightGroupCreate() or
    * defaults to twice the world's lightmap sample density. */
    self.areaLightRadius: "RwReal" = None
    /* This multiplies the distance at which an area light gives
    * a certain light contribution (it is combined with the value
    * set by \ref RtLtMapSetAreaLightRadiusModifier) */

# Memory/file structures are identical as of yet
LtMapMaterialStreamData = struct LtMapMaterialData

# This keeps the RwImage used during lighting tightly bound to lightmap textures
LtMapTextureData = RwImage

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================

_rpLtMapGlobals: "LtMapGlobals" = None

rpLtMapDefaultPrefixString = [None] * 0  # was RwChar[]
rpLtMapImageExtension = [None] * 0  # was RwChar[]

# ===========================================================================
# --- Plugin API Functions --------------------------------------------------*
# ===========================================================================

# RWPUBLIC

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # RWPUBLICEND

    extern RwBool _rpLtMapPipelinesCreate(RwUInt32 pipes)
    extern RwBool _rpLtMapPipelinesDestroy(void)

    RwInt32: "extern" = None
    _rpLtMapGeometryNativeSize(const RpGeometry *geometry)
    extern RwStream *
    _rpLtMapGeometryNativeWrite(RwStream *stream, const RpGeometry *geometry)
    extern RwStream *
    _rpLtMapGeometryNativeRead(RwStream *stream, RpGeometry *geometry)

    RwInt32: "extern" = None
    _rpLtMapWorldSectorNativeSize(const RpWorldSector *sector)
    extern RwStream *
    _rpLtMapWorldSectorNativeWrite(RwStream *stream, const RpWorldSector *sector)
    extern RwStream *
    _rpLtMapWorldSectorNativeRead(RwStream *stream, RpWorldSector *sector)

    extern RxPipeline *
    _rpLtMapGetPlatformAtomicPipeline(void)
    extern RxPipeline *
    _rpLtMapGetPlatformWorldSectorPipeline(void)

    RwBool: "extern" = None
    _rpLtMapPlatformPipelinesCreate(void)
    void: "extern" = None
    _rpLtMapPlatformPipelinesDestroy(void)

    extern RwTexture *_rpLtMapClearLightMap(RwTexture *lightMap, RwRGBA *color)

    extern RpWorld *_rpLtMapWorldDestroyAreaLights(RpWorld *world)

    extern rpLtMapSampleMap *
    _rpLtMapSampleMapCreate( RwUInt32 w, RwUInt32 h )

    RwBool: "extern" = None
    _rpLtMapSampleMapDestroy( rpLtMapSampleMap *sMap )

    # RWPUBLIC

    RwBool: "extern" = None
    RpLtMapPluginAttach(void)

    extern RxPipeline *
    RpLtMapGetPlatformAtomicPipeline(void)
    extern RxPipeline *
    RpLtMapGetPlatformWorldSectorPipeline(void)

    RwBool: "extern" = None
    RpLtMapSetRenderStyle(RpLtMapStyle style, RpWorld *world)
    RpLtMapStyle: "extern" = None
    RpLtMapGetRenderStyle(void)

    RwUInt32: "extern" = None
    RpLtMapWorldLightMapsQuery(RpWorld *world)

    extern RwTexture *
    RpLtMapWorldSectorGetLightMap(RpWorldSector *sector)
    extern RpWorldSector *
    RpLtMapWorldSectorSetLightMap(RpWorldSector *sector, RwTexture *lightMap)
    extern RwTexture *
    RpLtMapAtomicGetLightMap(RpAtomic *atomic)
    extern RpAtomic *
    RpLtMapAtomicSetLightMap(RpAtomic *atomic, RwTexture *lightMap)

    extern RwUInt32 RpLtMapGetRasterFormat(void)
    extern RwBool RpLtMapSetRasterFormat(RwUInt32 format)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* RPLTMAP_H */

# RWPUBLICEND
