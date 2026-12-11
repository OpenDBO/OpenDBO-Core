# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtltmap/rtltmap.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtltmap/rtltmap.h` (829 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# ===========================================================================
# -                                                                         -*
# -  Module  :   rtltmap.h                                                  -*
# -                                                                         -*
# -  Purpose :   Lightmap toolkit public API                                -*
# -                                                                         -*
# ===========================================================================

# RWPUBLIC

#
# \defgroup rtltmap RtLtMap
# \ingroup lighting
#
# Lightmap Generation Toolkit for RenderWare.

# #ifndef RTLTMAP_H  (preprocessor? i barely know her)
RTLTMAP_H = True

# ===========================================================================
# --- Includes --------------------------------------------------------------*
# ===========================================================================

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpltmap import *  # noqa: F403 (it is fine)

# RWPUBLICEND

from rpcriter import *  # noqa: F403 (it is fine)
from rtltmap.rpe import *  # noqa: F403 (it is fine)

# ===========================================================================
# --- Global Defines --------------------------------------------------------*
# ===========================================================================

# These three are used in post-processing summed area light contributions
rtLTMAPRECIPLOG2 = (1.4426950409)
rtLTMAPMINLIGHTSUM = (1.0000)
rtLTMAPMAXLIGHTSUM = (1024.0)



# ===========================================================================
# --- Global Types ----------------------------------------------------------*
# ===========================================================================

# RWPUBLIC

#
# \ingroup rtltmap
# \ref RtLtMapIlluminateSampleCallBack is the callback to be called, from
# within \ref RtLtMapIlluminate, for groups of samples in the objects
# currently being illuminated.
#
# For lightmapped objects, samples are grouped on a per-polygon basis and
# for vertex-lit objects, samples are grouped on a per-object basis (see
# \ref RtLtMapObjectFlags).
#
# This callback will receive an array of color values to fill in, each
# representing one sample in the current object - this may correspond to
# a texel in the current object's lightmap or the prelight color of a
# vertex, depending on whether the object is lightmapped and/or vertex-lit.
# It will receive positions (in world-space) for each sample and the normal
# vector (again, in world-space) of each sample (normals are interpolated
# across polygons for non-flat-shaded materials. See \ref RtLtMapMaterialFlags).
# For lightmap samples (not vertex-lighting samples), it will receive
# barycentric coordinates within the current polygon.  It will also receive
# a list of RpLights affecting the current object.
#
# The barycentric coordinates may be used, for example, to allow a callback
# to easily import existing lighting data (e.g from previously generated
# lightmaps in a different format, or from an art package with lighting
# functionality).
#
# NOTE: The alpha channel of the RwRGBA results array must NOT be modified.
# These values are used internally and their modification may result in
# unwanted visual artifacts in the resulting lighting solution.
#
# The default RtLtMapIlluminateSampleCallBacks supplied with RtLtMap is
# \ref RtLtMapDefaultSampleCallBack. This callback performs point and area
# lighting (the area lights use are those passed to \ref RtLtMapIlluminate).
#
# \param  results          A pointer to an array of \ref RwRGBA sample color values
# \param  samplePositions  A pointer to an array of \ref RwV3d values specifying the
# world-space positions of each of the samples in the results array
# \param  baryCoords       A pointer to an array of \ref RwV3d values specifying the
# barycentric coordinates (within the current polygon) of
# each of the samples in the results array
# \param  numSamples       The length of the results, samplePositions, baryCoords and normals arrays
# \param  lights           An array of pointers to \ref RpLight's affecting the current object
# \param  numLights        The length of the lights array
# \param  normals          A pointer to an array of \ref RwV3d values specifying the
# world-space, unit normals of each of the samples in the results array
#
# \return A pointer to the results array on success, NULL otherwise
#
# \see RtLtMapIlluminate
# \see RtLtMapIlluminateVisCallBack
# \see RtLtMapIlluminateProgressCallBack
# typedef RwRGBA *(*RtLtMapIlluminateSampleCallBack)(RwRGBA        *results, RwV3d         *samplePositions, RwV3d         *baryCoords, RwUInt32       numSamples, RpLight      **lights, RwUInt32       numLights, RwV3d         *normals)

#
# \ingroup rtltmap
# \ref RtLtMapIlluminateVisCallBack is the callback to be called, from
# within \ref RtLtMapIlluminate, to determine the visibility between a
# sample and a light.
#
# This callback is called for all samples in the current
# \ref RtLtMapLightingSession and for each light source which may
# potentially affect each of those samples (this may not be all the
# lights in the scene, as some hierarchical culling is performed).
# Each sample may represent a texel in the current object's lightmap
# or the prelight color of a vertex, depending on whether the object
# is lightmapped and/or vertex-lit (see \ref RtLtMapObjectFlags).
#
# The callback will receive a pointer to the world of the current
# \ref RtLtMapLightingSession (this may be used to perform intersection
# tests), the world-space position of the sample, the world-space
# position of the light, a pointer to a light and a pointer to an
# \ref RwRGBAReal result value.
#
# If the light pointer is NULL, this means that the current light
# is an area light (as opposed to an \ref RpLight), of an internal
# format. The area lights use are those passed to \ref RtLtMapIlluminate.
#
# The callback should return FALSE to signify that the light is wholly
# occluded w.r.t the sample position, otherwise it should return TRUE.
# Partial degrees of (color-frequency-dependent) occlusion may be
# expressed by modifying the RwRGBAReal value. This defaults to bright
# white but may be reduced to signify that the light from the light
# source should be attenuated. This could be used to take into account
# light-filtering objects in the scene (such as colored glass or fog).
#
# The default RtLtMapIlluminateVisCallBack supplied with RtLtMap is
# \ref RtLtMapDefaultVisCallBack. This callback performs visibility
# tests using the line-intersection tests from \ref rtintersection. It tests
# for occlusion by RpWorldSectors and RpAtomics and it respects the
# relevant \ref RtLtMapObjectFlags and \ref RtLtMapMaterialFlags but it
# does not filter light; visibility is determined to be either one or zero.
#
# \param  world      The world of the current RtLtMapLightingSession
# \param  result     An RwRGBAReal value to attentuate this light's
# contribution to the current sample
# \param  samplePos  The world-space positiuon of the sample
# \param  lightPos   The world-space positiuon of the light
# \param  light      A pointer to the light (NULL if it is an are light)
#
# \return TRUE if the light is visible from the sample, FALSE if it is occluded
#
# \see RtLtMapIlluminate
# \see RtLtMapIlluminateSampleCallBack
# \see RtLtMapIlluminateProgressCallBack
# typedef RwBool (*RtLtMapIlluminateVisCallBack)(RpWorld    *world, RwRGBAReal *result, RwV3d      *samplePos, RwV3d      *lightPos, RpLight    *light)

#
# \ingroup rtltmap
# \ref RtLtMapIlluminateProgressCallBack is the callback to be called, from
# within \ref RtLtMapIlluminate, to allow a user to track lighting progress.
#
# The progress callback will be called at several stages during lighting,
# with a different 'message' parameter value used at each stage (see
# \ref RtLtMapProgressMessage). It will be called at the very start of
# lighting (for a given \ref RtLtMapLightingSession), before any samples
# are lit. It will also be called at the very end of lighting, after all
# samples have been lit. It will be called before and after each lighting
# 'slice' (see \ref RtLtMapIlluminate) and also after each group of
# samples have been lit.
#
# For lightmapped objects, samples are grouped on a per-polygon basis and
# for vertex-lit objects, samples are grouped on a per-object basis (see
# \ref RtLtMapObjectFlags).
#
# The progress callback will receive a RwReal value specifying the percentage
# of samples already lit in the current \ref RtLtMapLightingSession (see
# \ref RtLtMapLightingSessionGetNumSamples).
#
# By returning FALSE, the progress callback may cause early termination of
# the current lighting 'slice' (this may be used, for example, to keep
# the time spent lighting each slice fairly constant).
#
# There is no default progress callback supplied with RtLtMap.
#
# \param  message  A \ref RtLtMapProgressMessage identifying the stage
# of the current call to the progress callback
# \param  value    The percentage of samples already lit in the
# current \ref RtLtMapLightingSession
#
# \return FALSE to immediately terminate lighting, otherwise TRUE
#
# \see RtLtMapIlluminate
# \see RtLtMapIlluminateSampleCallBack
# \see RtLtMapIlluminateVisCallBack
# typedef RwBool (*RtLtMapIlluminateProgressCallBack)(RwInt32 message, RwReal value)


#
# \ingroup rtltmap
# \ref RtLtMapLightMapProcessCallBack is the callback to be called, from
# within \ref RtLtMapLightingSessionLightMapProcess, to allow a lightmap
# to be process after a lighting session.
#
# For some platform, the lightmap needs to be converted before it can be
# used during rendering. This function allows a post process operation to
# be performed on the lightmaps before it can be used.
#
# The actual operation is platform specific.
#
# The callback is only called for lightmaps that were updated from the
# last lighting session.
#
# \param  lightmap A pointer to the input lightmap data.
#
# \return A pointer to the lightmap on success, NULL otherwise.
#
# \see RtLtMapIlluminate
# \see RtLtMapLightingSessionLightMapProcess
# \see RtLtMapGetLightMapProcessCallBack
# \see RtLtMapSetLightMapProcessCallBack
# \see RtLtMapSkyLightMapMakeDarkMap
# typedef RwTexture *(*RtLtMapLightMapProcessCallBack)(RwTexture *lightmap)

# RWPUBLICEND

# ===========================================================================
# --- Toolkit Types ---------------------------------------------------------*
# ===========================================================================

# RWPUBLIC

#
# \ingroup rtltmap
# \ref RtLtMapProgressMessage is an enumerated type identifying the different
# stages at which the \ref RtLtMapIlluminateProgressCallBack may be called
# from within \ref RtLtMapIlluminate.
#
# \see RtLtMapIlluminateProgressCallBack
# \see RtLtMapIlluminate
class RtLtMapProgressMessage(IntEnum):
    rtLTMAPPROGRESSNAMESSAGE = 0

    rtLTMAPPROGRESSSTART = 1
    /**< This is issued at the beginning of = auto()
    *   an incremental lighting session */ = auto()
    rtLTMAPPROGRESSSTARTSLICE = 2
    /**< This is issued at the beginning of every = auto()
    *   slice in an incremental lighting session */ = auto()
    rtLTMAPPROGRESSUPDATE = 3
    /**< This is issued after the lighting of each = auto()
    *   lightmapped triangle or vertex-lit object */ = auto()
    rtLTMAPPROGRESSENDSLICE = 4
    /**< This is issued at the end of every slice = auto()
    *   in an incremental lighting session */ = auto()
    rtLTMAPPROGRESSEND = 5
    /**< This is issued at the end of an = auto()
    *   incremental lighting session */ = auto()

    rtLTMAPPROGRESSFORCEENUMSIZEINT = 0x7FFFFFFF
RtLtMapProgressMessage = enum RtLtMapProgressMessage

RtLtMapLightingSession = struct RtLtMapLightingSession
#
# \ingroup rtltmap
# \struct RtLtMapLightingSession
# The RtLtMapLightingSession structure holds information to be passed to
# \ref RtLtMapIlluminate. It is used to parameterize the lighting process.
#
# The RtLtMapLightingSession structure encapsulates a set of objects and
# keeps track of the proportion of samples, within that set, that have already
# been lit by calls to \ref RtLtMapIlluminate. Each call performs lighting for
# one 'slice' of the whole 'session'. If the camera member is non-NULL, it is
# important that the camera is not moved between lighting slices.
#
# The RtLtMapLightingSession is also passed to
# \ref RtLtMapLightMapsCreate, \ref RtLtMapLightMapsClear,
# \ref RtLtMapLightMapsDestroy and \ref RtLtMapAreaLightGroupCreate,
# though not all of the session structure's member will be used in
# each of these cases.
#
# \see RtLtMapIlluminate
# \see RtLtMapLightMapsCreate
# \see RtLtMapLightMapsClear
# \see RtLtMapLightMapsDestroy
# \see RtLtMapAreaLightGroupCreate
@dataclass  # was a struct
class RtLtMapLightingSession:
    self.world: "RpWorld" = None
    /**< This world is that in which collisions are performed
    * during illumination (for the purposes of lighting
    * visibility determination) */
    self.camera: "RwCamera" = None
    /**< An optional pointer to a camera. The camera's frustum
    * may be used to cull objects and/or triangles from the
    * set of those to be processed. */
    self.sectorList: "RpWorldSector" = None
    /**< An optional array of \ref RpWorldSector pointers,
    * specifying which sectors in the world to light. If
    * self is None, then all sectors in the world (or those
    * inside the optional camera's frustum) will be lit. */
    self.numSectors: "RwInt32" = None
    /**< The length of the sectorList array. If self is set to
    * '-1' then none of the sectors in the world will be lit. */
    self.atomicList: "RpAtomic" = None
    /**< An optional array of \ref RpAtomic pointers,
    * specifying which atomics to light. If self is None
    * then all atomics in the world (or those inside the
    * optional camera's frustum) will be lit. */
    self.numAtomics: "RwInt32" = None
    /**< The length of the atomicList array. If self is set to
    * '-1' then none of the atomics in the world will be lit. */
    self.totalSamples: "RwUInt32" = None
    /**< This specifies how many lightmap samples will be lit in
    * total for the world specified (self is filled in by
    * \ref RtLtMapIlluminate, not the calling function).
    */
    self.startObj: "RwUInt32" = None
    /**< Lighting for the current slice should begin with self
    * object. It is the user's responsibility to increment self
    * value after each slice to process the next slice of objects.
    */
    self.numObj: "RwUInt32" = None
    /**< This specifies how many objects should be processed for the
    * current slice.
    * If it is set to zero, then all objects will be processed.
    */
    self.totalObj: "RwUInt32" = None
    /**< This specifies how many objects needs to be processed
    * for the current session.
    * Internal use only.
    */

    self.numTriNVert: "RwUInt32" = None
    /**< Internal use only. */
    self.totalTriNVert: "RwUInt32" = None
    /**< Internal use only. */
    self.invTotalTriNVert: "RwReal" = None
    /**< Internal use only. */

    self.lightMapImg: "RwImage" = None
    /**< Internal use only. */
    self.lightMap: "RwTexture" = None
    /**< Internal use only. */
    self.sampleMap: "rpLtMapSampleMap" = None
    /**< Internal use only. */
    self.superSample: "RwUInt32" = None
    /**< This specifies the supersampling value for self current
    * lighting session. */
    self.sampleCallBack: "RtLtMapIlluminateSampleCallBack" = None
    /**< A \ref RtLtMapIlluminateSampleCallBack
    * to use during lighting. If self is left
    * None, the default callback will be used. */
    self.visCallBack: "RtLtMapIlluminateVisCallBack" = None
    /**< A \ref RtLtMapIlluminateVisCallBack
    * to use during lighting. If self is left
    * None, the default callback will be used. */
    self.progressCallBack: "RtLtMapIlluminateProgressCallBack" = None
    /**< A \ref RtLtMapIlluminateProgressCallBack
    * to use during lighting. If self is left
    * None, no progress callback will be used. */

#
# \ingroup rtltmap
# \ref RtLtMapMaterialFlags is an enumerated type specifying the different
# lightmap-related flags which may be applied to materials. These values
# will be taken into consideration within \ref RtLtMapIlluminate.
#
# \see RtLtMapMaterialGetFlags
# \see RtLtMapMaterialSetFlags
# \see RtLtMapMaterialGetAreaLightColor
# \see RtLtMapMaterialSetAreaLightColor
# \see RtLtMapMaterialGetLightMapDensityModifier
# \see RtLtMapMaterialSetLightMapDensityModifier
# \see RtLtMapMaterialGetAreaLightDensityModifier
# \see RtLtMapMaterialSetAreaLightDensityModifier
# \see RtLtMapMaterialSetAreaLightRadiusModifier
# \see RtLtMapMaterialGetAreaLightRadiusModifier
# \see RtLtMapIlluminate
# \see RtLtMapAreaLightGroupCreate
# \see RtLtMapIlluminateVisCallBack
class RtLtMapMaterialFlags(IntEnum):
    rtLTMAPMATERIALNAFLAG = 0

    rtLTMAPMATERIALLIGHTMAP = 1
    /**< This material should be lightmapped = auto()
    *   [for non-lightmapped materials within lightmapped objects = auto()
    *    texel values will be set to (0 = auto()
    0 = auto()
    0) (or (255 = auto()
    255 = auto()
    255) if = auto()
    *    the rtLTMAPMATERIALAREALIGHT flag is present = auto()
    so that light- = auto()
    *    emitting textures appear as bright as the light which they are = auto()
    *    emittering) and the mesh may be 'shrunk' in UV-space so as not = auto()
    *    to waste lightmap texels] */ = auto()
    rtLTMAPMATERIALAREALIGHT = 2
    /**< This material is an area light emitter = auto()
    *   (see \ref RtLtMapAreaLightGroupCreate) */ = auto()
    rtLTMAPMATERIALNOSHADOW = 4
    /**< This material does not block light */ = auto()
    rtLTMAPMATERIALSKY = 8
    /**< This material blocks everything but directional = auto()
    *   lights = auto()
    to allow sky polygons to occlude geometry = auto()
    *   and yet emit directional light (sky or sun light = auto()
    *   being as if cast from an infinite distance) */ = auto()
    rtLTMAPMATERIALFLATSHADE = 16
    /**< This material will be lit as if flat-shaded = auto()
    *   (polygon normals will be used during illumination) */ = auto()

    rtLTMAPMATERIALVERTEXLIGHT = 32
    /**< This material will be lit at vertices */ = auto()
    rtLTMAPMATERIALFLAGFORCEENUMSIZEINT = 0x7FFFFFFF
RtLtMapMaterialFlags = enum RtLtMapMaterialFlags

#
# \ingroup rtltmap
# RtLtMapObjectFlags is an enumerated type specifying the different
# lightmap-related flags which may be applied to world sectors and
# atomics. These values will be taken into consideration within
# \ref RtLtMapLightMapsCreate and \ref RtLtMapIlluminate.
#
# \see RtLtMapAtomicGetFlags
# \see RtLtMapAtomicSetFlags
# \see RtLtMapWorldSectorGetFlags
# \see RtLtMapWorldSectorSetFlags
# \see RtLtMapLightMapsCreate
# \see RtLtMapIlluminate
# \see RtLtMapIlluminateVisCallBack
class RtLtMapObjectFlags(IntEnum):
    rtLTMAPOBJECTNAFLAG = 0

    rtLTMAPOBJECTLIGHTMAP = 1
    /**< This object is to be lightmapped */ = auto()
    rtLTMAPOBJECTVERTEXLIGHT = 2
    /**< This object's vertex prelight colors should = auto()
    be lit within \ref RtLtMapIlluminate. */ = auto()
    rtLTMAPOBJECTNOSHADOW = 4
    /**< This object does not cast shadows (useful = auto()
    for example = auto()
    for moving objects for which dynamic shadows are to be rendered - such as doors) */ = auto()
    rtLTMAPOBJECTFLAGFORCEENUMSIZEINT = 0x7FFFFFFF
RtLtMapObjectFlags = enum RtLtMapObjectFlags

# Area-lighting stuff:


RtLtMapAreaLightGroup = struct RtLtMapAreaLightGroup

#
# \ingroup rtltmap
# \struct RtLtMapAreaLightGroup
# RtLtMapAreaLightGroup is a structure which acts as a container
# for area lights created by a call to \ref RtLtMapAreaLightGroupCreate.
# The containers may be chained and passed to \ref RtLtMapIlluminate.
# Each container has an optional pointer to a RwFrame which is used to
# transform the contained area lights relative to the world of the current
# \ref RtLtMapLightingSession and relative to each other (such that, for
# example, lights from multiple worlds, which are connected by portals,
# or which are composed of atomics and not world sectors, may be used
# within a single call to \ref RtLtMapIlluminate).
#
# \see RtLtMapAreaLightGroupCreate
# \see RtLtMapAreaLightGroupDestroy
# \see RtLtMapIlluminate
# \see RtLtMapIlluminateVisCallBack
@dataclass  # was a struct
class RtLtMapAreaLightGroup:
    self.meshes: "RwSList" = None
    /**< A list of hierarchically-grouped area lights */
    RwFrame *frame; /**< An pointer to a frame (owned by something else)
    * whose LTM specifies the coordinate system of self container,
    * relative to the world of the current \ref RtLtMapLightingSession. */
    self.next: "RtLtMapAreaLightGroup" = None
    /**< A pointer for chaining are light groups together */

# Area light triangles are grouped by source mesh (this may change)
LtMapAreaLightMesh = struct LtMapAreaLightMesh

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class LtMapAreaLightMesh:
    self.flags: "RwUInt32" = None
    /* To hold hierarchical visibility culling flags,
    * relevant to the object/triangle *currently* being lit. */
    self.material: "RpMaterial" = None
    /* The emitter material, containing color, etc */
    self.sphere: "RwSphere" = None
    /* Each mesh has an associated center and radius */
    self.ROI: "RwReal" = None
    /* Centered on the above sphere, the R.O.I. of the
    * samples in self mesh (a conservative estimate) */
    self.triangles: "RwSList" = None
    /* A list of the area light triangles in self mesh */

# Area light samples are grouped by source triangle
LtMapAreaLight = struct LtMapAreaLight
@dataclass  # was a struct
class LtMapAreaLight:
    self.flags: "RwUInt16" = None
    /* To hold hierarchical visibility culling flags,
    * relevant to the object/triangle *currently* being lit. */
    self.numSamples: "RwUInt16" = None
    /* Number of area light samples in self triangle */
    RwReal areaPerSample; /* (triangleArea / numSamples) for self triangle */
    self.plane: "RwPlane" = None
    /* This 'area light' is a triangle, self is its plane. */
    RwSphere sphere; /* This bounds the triangle's points in world-space (it's * not worth storing 3 points, coarse culling is fine) */
    RwV3d *lights; /* Array of area light sample positions (in world-space) */
# #endif /* (!defined(DOXYGEN)) */


#
# \ingroup rtltmapps2
# \ref RtLtMapSkyLumCalcCallBack is the callback to be called, from
# within \ref RtLtMapSkyBaseTextureProcess, to allow a user to select the
# function to process the textures for rendering on the PlayStation 2.
#
# The function is called for each span of a full color image, or for the
# CLUT in a palettised image, to compute the luminance and stores it in
# the alpha component of the texel.
#
# \param  scanline  A pointer to a scanline of \ref RwRGBA data.
# \param  width     Width of the scanline, in pixels.
#
# \return A pointer to the scanline on success, NULL otherwise.
#
# \see RtLtMapSkyBaseTextureProcess
# \see RtLtMapSkyLightingSessionBaseTexturesProcess
# \see RtLtMapSkyLightMapMakeDarkMap
# \see RtLtMapSkyLumCalcMaxCallBack
# \see RtLtMapSkyLumCalcSigmaCallBack
# \see RtLtMapSkySetLumCalcCallBack
# \see RtLtMapSkyGetLumCalcCallBack
# typedef RwRGBA *(*RtLtMapSkyLumCalcCallBack)(RwRGBA *scanline, RwUInt32 width )



# RWPUBLICEND

# This is used to generate lists of atomics/sectors for RtLtMapLightMapsCreate,
# RtLtMapIlluminate and RtLtMapAreaLightGroupCreate
LtMapSessionInfo = struct LtMapSessionInfo
@dataclass  # was a struct
class LtMapSessionInfo:
    self.localSectors: "RwSList" = None
    self.localAtomics: "RwSList" = None
    self.numAtomics: "RwUInt32" = None
    self.numSectors: "RwUInt32" = None
    self.useCamera: "RwBool" = None
    self.session: "RtLtMapLightingSession" = None

# These are per-area-light-triangle flags which are used during light
# processing so that hierarchical visibility-checks can be done on lights
# (back-face and ROI culling of objects/triangles w.r.t lights or lights
# w.r.t triangles, etc, etc, etc). Every flag, when set, means "culled",
# so only triangles with zero-bitfields are visible. The flags are updated
class RtLtMapALTriVisFlags(IntEnum):
    rtLTMAPALTRIVISNAFLAG = 0

    rtLTMAPALTRIVIS_BFC_WRTWORLDPOLY = 1
    /* The current lightmapped polygon is = auto()
    * behind this area light triangle. = auto()
    * OR = auto()
    * This area light triangle is behind = auto()
    * the current lightmapped polygon. */ = auto()

    rtLTMAPALTRIVISFORCENUMSIZEINT = 0x7FFFFFFF
RtLtMapALTriVisFlags = enum RtLtMapALTriVisFlags

# These are per-area-light-mesh flags which are used during light
# processing so that hierarchical visibility-checks can be done on lights
# (back-face and ROI culling of objects/triangles w.r.t lights or lights
# w.r.t triangles, etc, etc, etc). Every flag, when set, means "culled",
# so only area light meshes with zero-bitfields are visible.
class RtLtMapALMeshVisFlags(IntEnum):
    rtLTMAPALMESHVISNAFLAG = 0

    rtLTMAPALMESHVIS_TRI_OUTSIDE_ROI = 1
    /* The current lightmapped polygon is outside = auto()
    * the R.O.I. of this area light mesh */ = auto()
    rtLTMAPALMESHVIS_OBJ_NONVIS = 2
    /* The current lightmapped object is outside = auto()
    * the R.O.I. of this area light mesh = auto()
    * OR = auto()
    * The current lightmapped object is not visible = auto()
    * from this area light mesh (and vice versa) */ = auto()

    rtLTMAPALMESHVISFORCENUMSIZEINT = 0x7FFFFFFF
RtLtMapALMeshVisFlags = enum RtLtMapALMeshVisFlags

# ===========================================================================
# --- Toolkit API Functions -------------------------------------------------*
# ===========================================================================

# RWPUBLIC

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # RWPUBLICEND

    extern RwV3d *
    _rtLtMapLMWCRenderTriangle(RwV3d *wcpos, RwV2d *tri, RwV3d *vWC)
    void: "extern" = None
    _rtLtMapLMRGBRenderTriangle(RwImage *ipImage, RwV2d *tri, RwRGBA *colors)
    RwBool: "extern" = None
    _rtLtMapALWCRenderTriangle(RwSList *list, RwV2d *tri, RwV3d *vWC)

    extern LtMapSessionInfo *
    _rtLtMapLightingSessionInfoCreate(LtMapSessionInfo *sessionInfo, RtLtMapLightingSession *session, RwBool useCamera)
    RwBool: "extern" = None
    _rtLtMapLightingSessionInfoDestroy(LtMapSessionInfo *sessionInfo)

    # #if 0
    extern void _rtLtMapSetupWorldUVs(RpWorld *world)
    # #endif

    extern RwRGBA *
    _rtLtMapIlluminateSamples(RwV3d *samplePositions, RwV3d *sampleNormals, RwRGBA *results, RwUInt32 numSamples, RtLtMapLightingSession *session, RtLtMapAreaLightGroup *lights)


    extern RwChar *
    _rtLtMapNameGen(RwChar *result, RwBool addExt)

    # RWPUBLIC

    # Lightmap creation functionality:
    extern RtLtMapLightingSession *
    RtLtMapLightMapsCreate(RtLtMapLightingSession *session, RwReal density, RwRGBA *color)

    void: "extern" = None
    RtLtMapLightMapsDestroy(RtLtMapLightingSession *session)
    extern RpAtomic *
    RtLtMapAtomicLightMapDestroy(RpAtomic *atomic)
    extern RpWorldSector *
    RtLtMapWorldSectorLightMapDestroy(RpWorldSector *sector)

    RwReal: "extern" = None
    RtLtMapGetVertexWeldThreshold(void)
    RwBool: "extern" = None
    RtLtMapSetVertexWeldThreshold(RwReal threshold)

    RwUInt32: "extern" = None
    RtLtMapLightMapGetDefaultSize(void)
    RwBool: "extern" = None
    RtLtMapLightMapSetDefaultSize(RwUInt32 size)

    RwUInt32: "extern" = None
    RtLtMapAtomicGetLightMapSize(RpAtomic *atomic)
    extern RpAtomic *
    RtLtMapAtomicSetLightMapSize(RpAtomic *atomic, RwUInt32 size)
    RwUInt32: "extern" = None
    RtLtMapWorldSectorGetLightMapSize(RpWorldSector *sector)
    extern RpWorldSector *
    RtLtMapWorldSectorSetLightMapSize(RpWorldSector *sector, RwUInt32 size)

    RwUInt32: "extern" = None
    RtLtMapAtomicGetFlags(RpAtomic *atomic)
    extern RpAtomic *
    RtLtMapAtomicSetFlags(RpAtomic *atomic, RwUInt32 flags)
    RwUInt32: "extern" = None
    RtLtMapWorldSectorGetFlags(RpWorldSector *sector)
    extern RpWorldSector *
    RtLtMapWorldSectorSetFlags(RpWorldSector *sector, RwUInt32 flags)


    # Lightmap illumination functionality:
    RwInt32: "extern" = None
    RtLtMapIlluminate(RtLtMapLightingSession *session, RtLtMapAreaLightGroup *lights, RwUInt32 superSample)

    RwReal: "extern" = None
    RtLtMapGetSliverAreaThreshold(void)
    RwBool: "extern" = None
    RtLtMapSetSliverAreaThreshold(RwReal threshold)

    extern RwRGBA *
    RtLtMapDefaultSampleCallBack(RwRGBA *results, RwV3d *samplePositions, RwV3d * baryCoords __RWUNUSED__, RwUInt32 numSamples, RpLight **lights, RwUInt32 numLights, RwV3d *normals)

    RwBool: "extern" = None
    RtLtMapDefaultVisCallBack(RpWorld *world, RwRGBAReal *result __RWUNUSED__, RwV3d *samplePos, RwV3d *lightPos, RpLight *light)

    void: "extern" = None
    RtLtMapSetVisCallBackCollisionScalar(RwReal scalar)

    RwReal: "extern" = None
    RtLtMapGetVisCallBackCollisionScalar(void)

    extern RtLtMapLightingSession *
    RtLtMapLightingSessionInitialize(RtLtMapLightingSession *session, RpWorld *world)

    extern RtLtMapLightingSession *
    RtLtMapLightingSessionDeInitialize(RtLtMapLightingSession *session)

    RwInt32: "extern" = None
    RtLtMapLightingSessionGetNumSamples(RtLtMapLightingSession *session)
    RwInt32: "extern" = None
    RtLtMapWorldSectorGetNumSamples(RpWorldSector *sector)
    RwInt32: "extern" = None
    RtLtMapAtomicGetNumSamples(RpAtomic *atomic)

    extern RtLtMapLightingSession *
    RtLtMapImagesPurge(RtLtMapLightingSession *session)
    extern RpAtomic *
    RtLtMapAtomicImagePurge(RpAtomic *atomic)
    extern RpWorldSector *
    RtLtMapWorldSectorImagePurge(RpWorldSector *sector)

    extern RtLtMapLightingSession *
    RtLtMapLightMapsClear(RtLtMapLightingSession *session, RwRGBA *color)
    extern RpAtomic *
    RtLtMapAtomicLightMapClear(RpAtomic *atomic, RwRGBA *color)
    extern RpWorldSector *
    RtLtMapWorldSectorLightMapClear(RpWorldSector *sector, RwRGBA *color)


    # Material/area-lighting functionality:
    extern RtLtMapAreaLightGroup *
    RtLtMapAreaLightGroupCreate(RtLtMapLightingSession *session, RwReal density)
    RwBool: "extern" = None
    RtLtMapAreaLightGroupDestroy(RtLtMapAreaLightGroup *lights)

    RwUInt32: "extern" = None
    RtLtMapMaterialGetFlags(RpMaterial *material)
    extern RpMaterial *
    RtLtMapMaterialSetFlags(RpMaterial *material, RwUInt32 flags)

    RwReal: "extern" = None
    RtLtMapMaterialGetLightMapDensityModifier(RpMaterial *material)
    extern RpMaterial *
    RtLtMapMaterialSetLightMapDensityModifier(RpMaterial *material, RwReal modifier)

    RwRGBA: "extern" = None
    RtLtMapMaterialGetAreaLightColor(RpMaterial *material)
    extern RpMaterial *
    RtLtMapMaterialSetAreaLightColor(RpMaterial *material, RwRGBA color)

    RwReal: "extern" = None
    RtLtMapMaterialGetAreaLightDensityModifier(RpMaterial *material)
    extern RpMaterial *
    RtLtMapMaterialSetAreaLightDensityModifier(RpMaterial *material, RwReal modifier)

    RwReal: "extern" = None
    RtLtMapMaterialGetAreaLightRadiusModifier(RpMaterial *material)
    extern RpMaterial *
    RtLtMapMaterialSetAreaLightRadiusModifier(RpMaterial *material, RwReal modifier)

    RwUInt32: "extern" = None
    RtLtMapGetMaxAreaLightSamplesPerMesh(void)
    RwBool: "extern" = None
    RtLtMapSetMaxAreaLightSamplesPerMesh(RwUInt32 maxSamples)
    RwReal: "extern" = None
    RtLtMapGetAreaLightDensityModifier(void)
    RwBool: "extern" = None
    RtLtMapSetAreaLightDensityModifier(RwReal modifier)
    RwReal: "extern" = None
    RtLtMapGetAreaLightRadiusModifier(void)
    RwBool: "extern" = None
    RtLtMapSetAreaLightRadiusModifier(RwReal modifier)
    RwReal: "extern" = None
    RtLtMapGetAreaLightErrorCutoff(void)
    RwBool: "extern" = None
    RtLtMapSetAreaLightErrorCutoff(RwReal tolerance)


    # Texture-saving functionality:
    extern RwTexDictionary *
    RtLtMapTexDictionaryCreate(RtLtMapLightingSession *session)

    extern const RwChar *
    RtLtMapGetDefaultPrefixString(void)
    RwBool: "extern" = None
    RtLtMapSetDefaultPrefixString(RwChar *string)

    RwUInt32: "extern" = None
    RtLtMapGetLightMapCounter(void)
    RwBool: "extern" = None
    RtLtMapSetLightMapCounter(RwUInt32 value)

    # Light map process functionality:
    extern RwBool RtLtMapSetLightMapProcessCallBack(RtLtMapLightMapProcessCallBack cback)
    extern RtLtMapLightMapProcessCallBack RtLtMapGetLightMapProcessCallBack( void )

    extern RtLtMapLightingSession *
    RtLtMapLightingSessionLightMapProcess(RtLtMapLightingSession *session)

    # PS2-specific functionality:
    extern RwTexture *RtLtMapSkyLightMapMakeDarkMap(RwTexture *lightMap)

    extern RwTexture *RtLtMapSkyBaseTextureProcess(RwTexture *texture)
    extern RpAtomic *RtLtMapSkyAtomicBaseTexturesProcess(RpAtomic *atomic)

    extern RpWorldSector *
    RtLtMapSkyWorldSectorBaseTexturesProcess(RpWorldSector *sector)

    extern RtLtMapLightingSession *
    RtLtMapSkyLightingSessionBaseTexturesProcess(RtLtMapLightingSession *session)

    extern RwRGBA *RtLtMapSkyLumCalcMaxCallBack( RwRGBA *scanline, RwUInt32 width )
    extern RwRGBA *RtLtMapSkyLumCalcSigmaCallBack( RwRGBA *scanline, RwUInt32 width )
    extern RwRGBA *RtLtMapSkyLumResetCallBack( RwRGBA *scanline, RwUInt32 width )

    extern RwBool RtLtMapSkySetLumCalcCallBack(RtLtMapSkyLumCalcCallBack cback)
    extern RtLtMapSkyLumCalcCallBack RtLtMapSkyGetLumCalcCallBack( void )

    extern RwReal RtLtMapWorldCalculateDensity(RpWorld *world)
    extern RwReal RtLtMapAtomicCalculateDensity(RpAtomic *atomic)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* RTLTMAP_H */

# RWPUBLICEND
