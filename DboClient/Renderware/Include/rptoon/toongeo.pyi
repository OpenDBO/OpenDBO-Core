# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/toongeo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rptoon/toongeo.h` (356 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: toongeo.h
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

# #ifndef TOONGEO_H  (preprocessor? i barely know her)
TOONGEO_H = True

#
# Includes
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from toonink import *  # noqa: F403 (it is fine)
from toonpaint import *  # noqa: F403 (it is fine)
from toongeo import *  # noqa: F403 (it is fine)

# RWPUBLIC
#
# Defines
RPTOONGEOMETRYGETDATA = lambda geometryInstance: None
((RpToonGeo **) \ ((geometryInstance) + \ _rpToonGlobals.geometryOffset))

RPTOONGEOMETRYGETCONSTDATA = lambda geometryInstance: None
((const RpToonGeo * const *) \ ((geometryInstance) + \ _rpToonGlobals.geometryOffset))

RPTOONSECTORGETDATA = lambda geometryInstance: None
((RpToonGeo **) \ ((geometryInstance) + \ _rpToonGlobals.sectorOffset))

RPTOONSECTORGETCONSTDATA = lambda geometryInstance: None
((const RpToonGeo * const *) \ ((geometryInstance) + \ _rpToonGlobals.sectorOffset))

RPTOONEDGE_NONEIGHBOURFACE = ((RwUInt16)0xffff)
noNextEdge = ((RwUInt16)0xffff)

#
# Enums
#
# \ingroup rptoongeo
# \ref RpToonInkType
#
# Describes how an \ref RpToonInk is interpreted by an \ref RpToonEdge.
#
class RpToonInkType(IntEnum):
    RPTOON_INKTYPE_SILHOUETTE = 0
    /**< Edge will use this ink only when it is a silhouette edge */ = auto()
    RPTOON_INKTYPE_CREASE = auto()
    /**< Edge will become a crease edge and use this ink */ = auto()
    RPTOON_INKTYPE_FORCEENUMSIZEINT = RWFORCEENUMSIZEINT

#
# Typedefs
#
# UInt16 are ever so slightly faster (less cache thrashing I guess) and save quite a bit of space.
# However this limits us to 65535 edges, so roughly (num triangles + num vertices) must be less than that.
rpToonEdgeIndex = RwUInt16
rpToonVertexIndex = RwUInt16
rpToonFaceIndex = RwUInt16
rpToonGeoInkIndex = RwUInt8

#
# Typedef Enums
RpToonInkType = enum RpToonInkType

#
# Typedef Structs
rpToonEdgeInkID = struct rpToonEdgeInkID

#
# \ingroup rptoongeo
# \struct RpToonEdge
#
# Describes a toon edge.
#
RpToonEdge = struct RpToonEdge

rpToonTriangle = struct rpToonTriangle

#
# \ingroup rptoon
# \struct RpToonGeo
#
# Geometry attributes required for toon rendering
# (edges, connectivity information, etc) are stored here.
# This should be considered an opaque type.
# Use the RpToon API functions to access.
#
RpToonGeo = struct RpToonGeo

#
# Function Pointers
#
# \ingroup rptoongeo
# \ref RpToonGeoForAllInkIDsCallBack
# represents the function called from \ref RpToonGeoForAllInkIDs
# for all ink IDs in a given \ref RpToonGeo. This function should
# return the current ink ID to indicate success. The callback may return
# NULL to terminate further callbacks on the \ref RpToonGeo.
#
# \param  inkId  The inks name.
#
# \param  data   User-defined data pointer.
#
# \return Pointer to the current inkId or NULL
#
# \see RpToonGeoForAllInkIDs
# typedef const char *(RpToonGeoForAllInkIDsCallBack)(const char *inkId, void *data)

#
# \ingroup rptoongeo
# \ref RpToonGeoForAllPaintIDs
# represents the function called from \ref RpToonGeoForAllPaintIDs
# for all paint IDs in a given \ref RpToonGeo. This function should
# return the current paint ID to indicate success. The callback may return
# NULL to terminate further callbacks on the \ref RpToonGeo.
#
# \param  paintId  The paints name.
#
# \param  data   User-defined data pointer.
#
# \return Pointer to the current paintId or NULL
#
# \see RpToonGeoForAllPaintIDs
# typedef const char *(RpToonGeoForAllPaintIDsCallBack)(const char *paintId, void *data)

#
# Structs
# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpToonEdgeInkID:
    self.inkId = [None] * 2  # was rpToonGeoInkIndex[2]
# #endif /* (!defined(DOXYGEN)) */

@dataclass  # was a struct
class RpToonEdge:
    self.v = [None] * 2  # was RwUInt16[2]
    /**< index of vertex end points */
    self.face = [None] * 2  # was RwUInt16[2]
    /**< index of faces straddled, RPTOONEDGE_NONEIGHBOURFACE if one is missing */
    RwUInt16 edgefv[2][2]
    /**< Internal use */

# #if (!defined(DOXYGEN))
@dataclass  # was a struct
class rpToonTriangle:
    self.vertIndex = [None] * 3  # was rpToonVertexIndex[3]
    /* vertex indices */

#
# Extend geometries to hold info for silhoutte determination/tracking
# (face normals, edge connectivity, previous silhoutte) vertex weighting for
# lines user defined edges associations of inks to edges.
@dataclass  # was a struct
class RpToonGeo:
    # Summary of data from world sector/geometry so we don't need two sets of code to deal with it...
    self.numVerts: "RwInt32" = None
    self.numTriangles: "RwInt32" = None
    self.triangles: "rpToonTriangle" = None
    /* might be able to ditch self if we fixed rp world sector or did a nasty hack */

    # object this thing came from so we can find materials easily
    self.parentGeometry: "RpGeometry" = None
    self.parentWorldSector: "RpWorldSector" = None

    # stored render callbacks for chaining
    self.defAtomicRenderCallback: "RpAtomicCallBackRender" = None
    self.defSectorRenderCallback: "RpWorldSectorCallBackRender" = None

    #
    # Evil hackery to allow D3D8 (and others perhaps?) to pick up skinned vertex positions for line drawing
    # Set to TRUE by skintoon.lib pipeline attach, left FALSE by default.
    self.isSkinned: "RwBool" = None

    #
    # i.e. face normals will need to be recomputed since someone's messed with them and they're letting us know.
    # Seems kind of dorky but I can't really think of a better way right now...
    self.vertexPositionsDirty: "RwBool" = None

    # count of unique edges determine from mesh
    self.numEdges: "RwInt32" = None

    # count of hard edges (determined from smoothing groups or user assigned)
    self.numCreaseEdges: "RwInt32" = None

    #
    # Edge connectivity data used by exporters & generic renderer
    # All crease edges are stored at the front of the array so we can find them easily
    # and check whether an edge is a crease edge or not without storing extra flags
    self.edges: "RpToonEdge" = None

    # one weight for each vertex in model to affect thickness of lines crossing it
    self.vertexThicknesses: "RwReal" = None

    # map ink names used on edges in this geometry to ink IDs (and Inks) - this bit's streamed
    self.inkIDCount: "RwInt32" = None
    self.inkIDList: "rpToonInkID" = None

    # instances of inks matched to inkIDList above
    self.inks: "RpToonInk" = None

    # Ink IDs for each edge in geometry - streamed
    self.edgeInkIDs: "rpToonEdgeInkID" = None

    # so we can scream at exporter if it messes around with edges without optimizing them after
    self.edgeInkIDsOptimized: "RwBool" = None

    # name of paint to use for whole object if materials don't specify otherwise - this is streamed
    self.defaultPaintID: "rpToonPaintID" = None

    # instance of paint
    self.paint: "RpToonPaint" = None

    #
    # rpToonGeoPlatformData platformData;

    # generic edge renderer stuff, should be removed for other platforms

    # store these for checking front/back facing silhoutte edge test
    self.faceNormals: "RwV3d" = None

    #
    # store these for direction to extrude silhoutte edges along,
    # can look nicer than ordinary vertex normals
    self.extrusionVertexNormals: "RwV3d" = None
# #endif /* (!defined(DOXYGEN)) */
# RWPUBLICEND

# RWPUBLIC
# #ifdef     __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif  /* __cplusplus */
    # RWPUBLICEND

    #
    # Global Variables

    # RWPUBLIC
    #
    # Function prototypes
    # RWPUBLICEND

    extern void _rpToonUpdateWorldPerspectiveScale(RpToonGeo *geo)
    extern void _rpToonUpdateAtomicPerspectiveScale(RpToonGeo *geo, RpAtomic *atomic)

    # RWPUBLIC
    extern RpToonGeo *_rpToonGeoInit(RwInt32 numVerts, RwInt32 numTriangles)
    # RWPUBLICEND
    extern RpToonGeo *_rpToonGeoDestroy(RpToonGeo *toonGeo)

    # #if defined(PLATFORM_NATIVE)
    extern RwInt32 _rpToonGeoNativeSize(const RpToonGeo *toonGeo)
    extern RwStream *_rpToonGeoNativeWrite(RwStream *stream, const RpToonGeo *toonGeo)
    extern RwStream *_rpToonGeoNativeRead(RwStream *stream, RpToonGeo **toonGeo)
    # #endif /* defined(PLATFORM_NATIVE) */

    extern RwInt32 _rpToonGeoSize(const RpToonGeo *toonGeo)
    extern RwStream *_rpToonGeoRead(RwStream *stream, RpToonGeo **toonGeoPtr)
    extern RwStream *_rpToonGeoWrite(RwStream *stream, const RpToonGeo *toonGeo)

    # RWPUBLIC
    # INK
    # Get & Set Silhouette Ink
    extern RpToonInk *RpToonGeoGetSilhouetteInk(const RpToonGeo *toonGeo)
    extern void RpToonGeoSetSilhouetteInk(RpToonGeo *toonGeo, RpToonInk *ink)

    # Get & Set Crease Ink
    extern RpToonInk *RpToonGeoGetCreaseInk(const RpToonGeo *toonGeo)
    extern void RpToonGeoSetCreaseInk(RpToonGeo *toonGeo, RpToonInk *ink)

    # For all Ink IDs
    void: "extern" = None
    RpToonGeoForAllInkIDs(const RpToonGeo *toonGeo, RpToonGeoForAllInkIDsCallBack *forAllInkIDsCallBack, void *data)

    # Apply Inks in Ink dictionary
    void: "extern" = None
    RpToonGeoApplyInksInInkDictionary(RpToonGeo *toonGeo, const RpToonInkDictionary *inkDictionary)



    # PAINT
    # Get & Set Paint
    extern RpToonPaint *
    RpToonGeoGetPaint(RpToonGeo *toonGeo)
    void: "extern" = None
    RpToonGeoSetPaint(RpToonGeo *toonGeo, RpToonPaint *paint)

    # For all Paint IDs
    extern void RpToonGeoForAllPaintIDs(const RpToonGeo *toonGeo, RpToonGeoForAllPaintIDsCallBack *forAllPaintIDsCallBack, void *data)

    # Apply Paints in Paint dictionary
    void: "extern" = None
    RpToonGeoApplyPaintsInPaintDictionary(RpToonGeo *toonGeo, const RpToonPaintDictionary *paintDictionary)

    void: "extern" = None
    RpToonGeoNotifyVertexPositionsDirty(RpToonGeo *toonGeo)

    # 
    # Get Vertex Thinkness
    extern const RwReal *
    RpToonGeoGetVertexThicknesses(RpToonGeo *toonGeo)

    # Lock & Unlock Vertex Thickness
    extern RwReal *RpToonGeoLockVertexThicknesses(RpToonGeo *toonGeo)
    extern void RpToonGeoUnlockVertexThicknesses(RpToonGeo *toonGeo)
    # RWPUBLICEND

    # RWPUBLIC
    # #ifdef    __cplusplus
# #endif /* __cplusplus */
# RWPUBLICEND

# #endif /* TOONGEO_H */
