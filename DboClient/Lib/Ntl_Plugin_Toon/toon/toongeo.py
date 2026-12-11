# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/toongeo.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/toongeo.c` (1555 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
from toonink import *  # noqa: F403 (it is fine)
from toonpaint import *  # noqa: F403 (it is fine)
from toonmaterial import *  # noqa: F403 (it is fine)

from toongeo import *  # noqa: F403 (it is fine)

# Global multiplier for toon edge line thickness
TOON_EDGE_THICKNESS_SCALE = 1.8

#
# \defgroup rptoongeo RpToonGeo
# \ingroup rptoon


void: "static" = None
def ToonPerspectiveScaleCoefficientsInit(ink, zMin, zMax):
    RWFUNCTION(RWSTRING("ToonPerspectiveScaleCoefficientsInit"))

    #
    # Creates factored coefficients for
    # perspective scale effect from camera space min & max
    # Z values & perspective scale factor for an object

    ink.perspectiveScale_zMin = zMin

    #
    # back most verts scaled by 1 - s, foremost by 1 + s.
    # not really exciting because only factor of 2 possible.
    # ink->perspectiveScale_a = 1.0f + ink->perspectiveScale;
    # ink->perspectiveScale_b = -2.0f * ink->perspectiveScale / (zMax - zMin);

    #
    # back most verts scaled by 1, front most by s
    ink.perspectiveScale_a = ink.perspectiveScale
    ink.perspectiveScale_b = (1.0 - ink.perspectiveScale) / (zMax - zMin)

    RWRETURNVOID()

void
_rpToonUpdateWorldPerspectiveScale(RpToonGeo *geo)
    RwReal zMin, zMax
    camera: "RwCamera" = None
    inkIndex: "RwInt32" = None
    pixelSize: "RwReal" = None

    RWFUNCTION(RWSTRING("_rpToonUpdateWorldPerspectiveScale"))

    RWASSERT(0 != geo)

    # just use camera's near & far clip planes
    camera = RwCameraGetCurrentCamera()
    RWASSERT(0 != camera)

    zMin = RwCameraGetNearClipPlane(camera)
    zMax = RwCameraGetFarClipPlane(camera)

    pixelSize = 1.0 / RwRasterGetWidth(RwCameraGetRaster(RwCameraGetCurrentCamera()))

    for inkIndex in range(0, geo.inkIDCount):
        ink = geo.inks[inkIndex]

        if ink:
            ToonPerspectiveScaleCoefficientsInit(ink,zMin,zMax)

            # worlds don't need these - 1.0f does nothing
            ink.farScale_factor = pixelSize * ink.overallThickness * TOON_EDGE_THICKNESS_SCALE

            # We draw 2 quads, want it to be as wide as 1 silhoutte quad in total
            ink.farScale_creasefactor = 0.5 * ink.farScale_factor

    RWRETURNVOID()

void
_rpToonUpdateAtomicPerspectiveScale(RpToonGeo *geo, RpAtomic *atomic )
    RwReal zMin, zMax
    camera: "RwCamera" = None
    inkIndex: "RwInt32" = None
    boundSphere: "RwSphere" = None
    RwMatrix invCameraLTM, toCameraSpace
    cameraSpaceCenter: "RwV3d" = None
    proportionBetweenClipPlanes: "RwReal" = None
    pixelSize: "RwReal" = None

    RWFUNCTION(RWSTRING("_rpToonUpdateAtomicPerspectiveScale"))

    # work out min & max z values from object bound sphere
    camera = RwCameraGetCurrentCamera()
    RWASSERT(0 != camera)
    RWASSERT(atomic != 0)
    boundSphere = RpAtomicGetBoundingSphere( atomic )
    RWASSERT(boundSphere != 0)

    # transform bound sphere center into camera space
    RwMatrixInvert(invCameraLTM, RwFrameGetLTM(RwCameraGetFrame(camera)))
    RwMatrixMultiply(toCameraSpace, RwFrameGetLTM(RpAtomicGetFrame(atomic)), invCameraLTM)
    RwV3dTransformPoint(cameraSpaceCenter, boundSphere.center, toCameraSpace)

    zMin = cameraSpaceCenter.z - boundSphere.radius
    zMax = cameraSpaceCenter.z + boundSphere.radius

    proportionBetweenClipPlanes = (cameraSpaceCenter.z - RwCameraGetNearClipPlane(camera))
    / (RwCameraGetFarClipPlane(camera) - RwCameraGetNearClipPlane(camera))

    pixelSize = 1.0 / RwRasterGetWidth(RwCameraGetRaster(RwCameraGetCurrentCamera()))

    for inkIndex in range(0, geo.inkIDCount):
        ink = geo.inks[inkIndex]

        if ink:
            ToonPerspectiveScaleCoefficientsInit(ink,zMin,zMax)

            ink.farScale_factor =
            pixelSize * (1.0 + proportionBetweenClipPlanes * (ink.farScale - 1.0)) * ink.overallThickness * TOON_EDGE_THICKNESS_SCALE

            # We draw 2 quads, want it to be as wide as 1 silhoutte quad in total
            ink.farScale_creasefactor = 0.5 * ink.farScale_factor

    RWRETURNVOID()

RpToonGeo *
_rpToonGeoInit(RwInt32 numVerts, RwInt32 numTriangles)
    i: "RwInt32" = None
    toonGeo: "RpToonGeo" = None

    RWFUNCTION(RWSTRING("_rpToonGeoInit"))

    # make a toon geo struct and stick it on the geometry
    toonGeo = RwMalloc( len(RpToonGeo), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(toonGeo and "RwMalloc failed")

    if not toonGeo:
        RWRETURN(0)

    # make some vertex thicknesses and stick those on the geometry
    toonGeo.vertexThicknesses = RwMalloc( len(RwReal) * numVerts, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT )
    RWASSERT( toonGeo.vertexThicknesses and "RwMalloc failed")
    if not toonGeo.vertexThicknesses:
        RWRETURN(0)

    for i in range(0, numVerts):
        toonGeo.vertexThicknesses[i] = 1.0

    toonGeo.numVerts = numVerts

    # make some space for faces
    toonGeo.numTriangles = numTriangles
    toonGeo.triangles = RwMalloc( len(rpToonTriangle) * numTriangles, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(toonGeo.triangles and "RwMalloc failed")
    if not toonGeo.triangles:
        RWRETURN(0)

    # clean everything else out
    toonGeo.numEdges = 0
    toonGeo.numCreaseEdges = 0
    toonGeo.edges = None

    #
    # Get some face normals for silhoutte test
    # need to be recalculated for skinning/morphing
    toonGeo.faceNormals = RwMalloc( numTriangles * len(RwV3d), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT((toonGeo.faceNormals != 0) and "RwMalloc failed")
    if not toonGeo.faceNormals:
        RWRETURN(0)

    #
    # Create a set of normals to extrude along (smoothing group normals aren't always very good)
    toonGeo.extrusionVertexNormals = RwMalloc(len(RwV3d) * numVerts, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT((toonGeo.extrusionVertexNormals != 0) and "RwMalloc failed")
    if not toonGeo.extrusionVertexNormals:
        RWRETURN(0)

    toonGeo.paint = 0

    toonGeo.defAtomicRenderCallback = None
    toonGeo.defSectorRenderCallback = None
    toonGeo.parentGeometry = None
    toonGeo.parentWorldSector = None
    toonGeo.vertexPositionsDirty = False
    toonGeo.isSkinned = False

    # We always have at least two inks, on for "default" silhoutte & "default" crease
    toonGeo.inkIDCount = 2
    toonGeo.inkIDList = RwMalloc( len(rpToonInkID) * toonGeo.inkIDCount, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(toonGeo.inkIDList and "RwMalloc failed")
    if not toonGeo.inkIDList:
        RWRETURN(0)
    memset(toonGeo.inkIDList, 0, len(rpToonInkID) * toonGeo.inkIDCount )

    toonGeo.inks = RwMalloc( len(RpToonInk *) * toonGeo.inkIDCount, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(toonGeo.inks and "RwMalloc failed")
    if not toonGeo.inks:
        RWRETURN(0)
    memset(toonGeo.inks, 0, len(RpToonInk *) * toonGeo.inkIDCount )

    toonGeo.edgeInkIDs = None

    # default edgeInkIDs are optimized until someone messes them up
    toonGeo.edgeInkIDsOptimized = True

    RWRETURN(toonGeo)

RpToonGeo *
_rpToonGeoDestroy(RpToonGeo *toonGeo)
    RWFUNCTION(RWSTRING("_rpToonGeoDestroy"))

    if toonGeo.triangles:
        RwFree(toonGeo.triangles)
        toonGeo.triangles = 0

    if toonGeo.edges:
        RwFree(toonGeo.edges)
        toonGeo.edges = 0

    if toonGeo.vertexThicknesses:
        RwFree(toonGeo.vertexThicknesses)
        toonGeo.vertexThicknesses = 0

    if toonGeo.faceNormals:
        RwFree(toonGeo.faceNormals)
        toonGeo.faceNormals = 0

    if toonGeo.extrusionVertexNormals:
        RwFree(toonGeo.extrusionVertexNormals)
        toonGeo.extrusionVertexNormals = 0

    if toonGeo.inkIDList:

        RwFree(toonGeo.inkIDList)
        toonGeo.inkIDList = 0

    if toonGeo.inks:
        # decrement ink ref counts
        i: "RwInt32" = None
        for i in range(0, toonGeo.inkIDCount):
            if toonGeo.inks[i]:
                RpToonInkDestroy(toonGeo.inks[i])
                toonGeo.inks[i] = 0
        RwFree(toonGeo.inks)
        toonGeo.inks = 0

    if toonGeo.edgeInkIDs:
        RwFree(toonGeo.edgeInkIDs)
        toonGeo.edgeInkIDs = 0

    if toonGeo.paint:
        RpToonPaintDestroy(toonGeo.paint)

    RwFree(toonGeo)

    RWRETURN(0)

# ---------------------------------------------------------------------------
# -   RpToonGeo Streaming functions                                         -*
# ---------------------------------------------------------------------------

RPTOON_INTERNALTOONGEOSTREAMVERSION = (RwInt32)0xabcd0002

RwInt32
_rpToonGeoSize( const RpToonGeo *toonGeo )
    size = 0

    RWFUNCTION(RWSTRING("_rpToonGeoSize"))

    # internal version stamp
    size += len(RwInt32)

    # Num of vertices.
    size += len(RwInt32)

    # Num of triangles
    size += len(RwInt32)

    # Triangle data
    size += toonGeo.numTriangles * len(rpToonTriangle)

    # Vertex thickness data
    size += toonGeo.numVerts * len(RwReal)

    # Num of edges
    size += len(RwInt32)

    # Num of crease edges
    size += len(RwInt32)

    # Edge connectivity data
    size += toonGeo.numEdges * len(RpToonEdge)

    # Face normals
    size += toonGeo.numTriangles * len(RwV3d)

    # extrusion normals, to be removed?
    size += toonGeo.numVerts * len(RwV3d)

    # Num of ink IDs used on this mesh
    size += len(RwInt32)

    # the ink ID list
    size += toonGeo.inkIDCount * len(rpToonInkID)

    #
    # Ink IDs for each edge in geometry
    size += toonGeo.numEdges * len(rpToonEdgeInkID)

    # default paint
    size += len(rpToonPaintID)

    # default render callback... ooh, weird

    RWRETURN(size)

CHECKSTREAMANDRETURN = lambda success: None
MACRO_START \
{ \
if None == (success):
    \
{ \
RWRETURN(None); \
\
\
MACRO_STOP

RwStream *
_rpToonGeoRead(RwStream *stream, RpToonGeo **toonGeoPtr)
    RwInt32 numVertices, numTriangles, version
    toonGeo: "RpToonGeo" = None
    success: "RwStream" = None

    RWFUNCTION(RWSTRING("_rpToonGeoRead"))

    # internal version stamp
    success = RwStreamReadInt32(stream, (RwInt32 *)&version, len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    if version != RPTOON_INTERNALTOONGEOSTREAMVERSION:
        RWERROR((E_RW_BADVERSION, RWSTRING("Incompatible toon geometry stream version: re-export required")))
        RWRETURN(0)

    # Get the number of vertices.
    success = RwStreamReadInt32( stream, (RwInt32 *)&numVertices, len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    # Get the number of triangles
    success = RwStreamReadInt32( stream, (RwInt32 *)&numTriangles, len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    # allocate a toonGeo structure
    toonGeo = _rpToonGeoInit( numVertices, numTriangles )

    if not toonGeo:
        RWRETURN(0)

    # Triangle data
    if numTriangles:
        success = RwStreamReadInt16(stream, (toonGeo.triangles), len(rpToonTriangle) * toonGeo.numTriangles)
        CHECKSTREAMANDRETURN(success)

    # Vertex thickness data
    if numVertices:
        success = RwStreamReadReal(stream, (toonGeo.vertexThicknesses), len(RwReal) * toonGeo.numVerts)
        CHECKSTREAMANDRETURN(success)

    # Num of edges
    success = RwStreamReadInt32(stream, (RwInt32 *)&(toonGeo.numEdges), len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    # Num of crease edges
    success = RwStreamReadInt32(stream, (RwInt32 *)&(toonGeo.numCreaseEdges), len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    toonGeo.edges = RwMalloc(len(RpToonEdge) * toonGeo.numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT( toonGeo.edges and "RwMalloc failed")
    if not toonGeo.edges:
        RWRETURN(0)

    toonGeo.edgeInkIDs = (rpToonEdgeInkID *)
    RwMalloc(len(rpToonEdgeInkID) * toonGeo.numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT( toonGeo.edgeInkIDs and "RwMalloc failed")
    if not toonGeo.edgeInkIDs:
        RWRETURN(0)

    # Edge connectivity data
    if toonGeo.numEdges:
        success = RwStreamReadInt16(stream, (toonGeo.edges), len(RpToonEdge) * toonGeo.numEdges)
        CHECKSTREAMANDRETURN(success)

    # Face normals
    if numTriangles:
        success = RwStreamReadReal(stream, (toonGeo.faceNormals), len(RwV3d) * toonGeo.numTriangles)
        CHECKSTREAMANDRETURN(success)

    # extrusion normals, to be removed?
    if numVertices:
        success = RwStreamReadReal(stream, (toonGeo.extrusionVertexNormals), len(RwV3d) * toonGeo.numVerts)
        CHECKSTREAMANDRETURN(success)

    # Num of ink IDs used on this mesh
    success = RwStreamReadInt32(stream, (RwInt32 *)&(toonGeo.inkIDCount), len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    # the ink ID list
    if toonGeo.inkIDList:
        RwFree(toonGeo.inkIDList)
    toonGeo.inkIDList = RwMalloc(len(rpToonInkID) * toonGeo.inkIDCount, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(toonGeo.inkIDList and "RwMalloc failed")
    if not toonGeo.inkIDList:
        RWRETURN(0)

    if RwStreamRead( stream, (toonGeo.inkIDList), toonGeo.inkIDCount * len(rpToonInkID)) != toonGeo.inkIDCount * len(rpToonInkID):
        RWASSERT(0 and "didn't read enough bytes from stream")
        RWRETURN(0)

    # Initialize inks to null, it's up to the user to apply them after loading
    if toonGeo.inks:
        RwFree(toonGeo.inks)
    toonGeo.inks = RwMalloc(len(RpToonInk *) * toonGeo.inkIDCount, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(toonGeo.inks and "RwMalloc failed")
    memset(toonGeo.inks, 0, len(RpToonInk*) * toonGeo.inkIDCount )

    # Ink IDs for each edge in geometry
    if toonGeo.numEdges:
        if RwStreamRead( stream, (toonGeo.edgeInkIDs), toonGeo.numEdges * len(rpToonEdgeInkID)) != toonGeo.numEdges * len(rpToonEdgeInkID):
            RWASSERT(0 and "didn't read enough bytes from stream")
            RWRETURN(0)

    # default paint ID
    if RwStreamRead( stream, (toonGeo.defaultPaintID.name), len(rpToonPaintID)) != len(rpToonPaintID):
        RWASSERT(0 and "didn't read enough bytes from stream")
        RWRETURN(0)

    # default render callback... ooh, weird

    *toonGeoPtr = toonGeo

    RWRETURN(success)

RwStream *
_rpToonGeoWrite(RwStream *stream, const RpToonGeo *toonGeo)
    success: "RwStream" = None
    currentVersion = RPTOON_INTERNALTOONGEOSTREAMVERSION

    RWFUNCTION(RWSTRING("_rpToonGeoWrite"))

    #
    # There's no point streaming out unoptimized edges.
    RWASSERT(toonGeo.edgeInkIDsOptimized and "Use RpToonGeoOptimizeEdgeInkIDs before streaming")

    # internal version stamp
    success = RwStreamWriteInt32(stream, (const RwInt32 *)&currentVersion, len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    # Num of vertices.
    success = RwStreamWriteInt32(stream, (const RwInt32 *)&(toonGeo.numVerts), len(RwUInt32))
    CHECKSTREAMANDRETURN(success)

    # Num triangles
    success = RwStreamWriteInt32(stream, (const RwInt32 *)&(toonGeo.numTriangles), len(RwUInt32))
    CHECKSTREAMANDRETURN(success)

    # Triangle data
    success = RwStreamWriteInt16(stream, (toonGeo.triangles), len(rpToonTriangle) * toonGeo.numTriangles)
    CHECKSTREAMANDRETURN(success)

    # Vertex thickness data
    success = RwStreamWriteReal(stream, (toonGeo.vertexThicknesses), len(RwReal) * toonGeo.numVerts)
    CHECKSTREAMANDRETURN(success)

    # Num of edges
    success = RwStreamWriteInt32(stream, (const RwInt32 *)&(toonGeo.numEdges), len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    # Num of crease edges
    success = RwStreamWriteInt32(stream, (const RwInt32 *)&(toonGeo.numCreaseEdges), len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    # Edge connectivity data
    success = RwStreamWriteInt16(stream, (toonGeo.edges), len(RpToonEdge) * toonGeo.numEdges)
    CHECKSTREAMANDRETURN(success)

    # Face normals
    success = RwStreamWriteReal(stream, (toonGeo.faceNormals), len(RwV3d) * toonGeo.numTriangles)
    CHECKSTREAMANDRETURN(success)

    # extrusion normals, to be removed?
    success = RwStreamWriteReal(stream, (toonGeo.extrusionVertexNormals), len(RwV3d) * toonGeo.numVerts)
    CHECKSTREAMANDRETURN(success)

    # Num of ink IDs used on this mesh
    success = RwStreamWriteInt32(stream, (const RwInt32 *)&(toonGeo.inkIDCount), len(RwInt32))
    CHECKSTREAMANDRETURN(success)

    # the ink ID list
    success = RwStreamWrite( stream, (toonGeo.inkIDList), toonGeo.inkIDCount * len(rpToonInkID))
    CHECKSTREAMANDRETURN(success)

    # Ink IDs for each edge in geometry
    success = RwStreamWrite( stream, (toonGeo.edgeInkIDs), toonGeo.numEdges * len(rpToonEdgeInkID))
    CHECKSTREAMANDRETURN(success)

    # default paint ID
    success = RwStreamWrite( stream, (toonGeo.defaultPaintID.name), len(rpToonPaintID))
    CHECKSTREAMANDRETURN(success)

    # default render callback... ooh, weird

    RWRETURN(success)

# ---------------------------------------------------------------------------
# -                     RpToonGeo Ink fiddling functions                     -*
# ---------------------------------------------------------------------------

#
# \ingroup rptoongeo
# \ref RpToonGeoGetSilhouetteInk is used to retrieve the ink used as the
# default for rendering silhouette edges on an \ref RpToonGeo.
#
# \param toonGeo   A pointer to the toon geometry.
#
# \return A \ref RpToonInk.
#
# \see RpToonGeoSetSilhouetteInk
RpToonInk *
def RpToonGeoGetSilhouetteInk(toonGeo):
    RWAPIFUNCTION(RWSTRING("RpToonGeoGetSilhouetteInk"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)
    RWASSERT(toonGeo)
    RWASSERT(toonGeo.inks)

    RWRETURN(toonGeo.inks[RPTOON_INKTYPE_SILHOUETTE])

#
# \ingroup rptoongeo
# \ref RpToonGeoSetSilhouetteInk is used to set a \ref RpToonInk as the default
# ink to use when rendering silhouette edges on the \ref RpToonGeo.  The \ref RpToonGeo
# adds a reference to the ink and destroys it when it is destroyed.  If it had
# a previous ink, that ink is destroyed.
#
# \param toonGeo   A pointer to the toon geometry.
# \param ink       A pointer to the toon ink.
#
# \return none.
#
# \see RpToonGeoGetSilhouetteInk
# \see RpToonInkAddRef
# \see RpToonInkDestroy
void
def RpToonGeoSetSilhouetteInk(toonGeo, ink):
    oldInk: "RpToonInk" = None
    RWAPIFUNCTION(RWSTRING("RpToonGeoSetSilhouetteInk"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    RWASSERT(toonGeo)
    RWASSERT(ink)

    # dec old ink ref count
    oldInk = toonGeo.inks[RPTOON_INKTYPE_SILHOUETTE]

    if oldInk:
        RpToonInkDestroy(oldInk)

    # add ref to new ink
    RpToonInkAddRef(ink)

    # put new ink in the "default" silhouette ink slot
    toonGeo.inks[RPTOON_INKTYPE_SILHOUETTE] = ink
    rwstrcpy(toonGeo.inkIDList[RPTOON_INKTYPE_SILHOUETTE].name, ink.name)

    RWRETURNVOID()

#
# \ingroup rptoongeo
# \ref RpToonGeoGetCreaseInk is used to retrieve the ink used as the
# default for rendering crease edges on an \ref RpToonGeo.
#
# \param toonGeo   A pointer to the toon geometry.
#
# \return A \ref RpToonInk.
#
# \see RpToonGeoSetCreaseInk
RpToonInk *
def RpToonGeoGetCreaseInk(toonGeo):
    RWAPIFUNCTION(RWSTRING("RpToonGeoGetCreaseInk"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)
    RWASSERT(toonGeo)
    RWASSERT(toonGeo.inks)

    RWRETURN(toonGeo.inks[RPTOON_INKTYPE_CREASE])

#
# \ingroup rptoongeo
# \ref RpToonGeoSetCreaseInk is used to set a \ref RpToonInk as the default
# ink to use when rendering crease edges on the \ref RpToonGeo. The \ref RpToonGeo
# adds a reference to the ink and destroys it when it is destroyed.  If it had
# a previous ink, that ink is destroyed.
#
# \param toonGeo   A pointer to the toon geometry.
# \param ink       A pointer to the toon ink.
#
# \return none.
#
# \see RpToonGeoGetCreaseInk
# \see RpToonInkAddRef
# \see RpToonInkDestroy
void
def RpToonGeoSetCreaseInk(toonGeo, ink):
    oldInk: "RpToonInk" = None

    RWAPIFUNCTION(RWSTRING("RpToonGeoSetCreaseInk"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    RWASSERT(toonGeo)
    RWASSERT(ink)

    # dec old ink ref count
    oldInk = toonGeo.inks[RPTOON_INKTYPE_CREASE]

    if oldInk:
        RpToonInkDestroy(oldInk)

    # add ref to new ink
    RpToonInkAddRef(ink)

    # put new ink in the "default" crease ink slot
    toonGeo.inks[RPTOON_INKTYPE_CREASE] = ink
    rwstrcpy(toonGeo.inkIDList[RPTOON_INKTYPE_CREASE].name, ink.name)

    RWRETURNVOID()

#
# \ingroup rptoongeo
# \ref RpToonGeoForAllInkIDs is used to iterate over ink names in a
# \ref RpToonGeo object. The function enumerateInkIDsCallBack is
# called with each ink ID (name) the \ref RpToonGeo stores.
# This is useful if you're writing an editor
# for toon inks, or are looking for a certain ink on an object that
# needs to be treated specially.
#
# \param toonGeo   A pointer to toon geometry.
# \param enumerateInkIDsCallBack     The callback function.
# \param data      data passed on to the callback function.
#
# \see RpToonGeoForAllInkIDsCallBack
#
# \return none.
void
def RpToonGeoForAllInkIDs(toonGeo, enumerateInkIDsCallBack, data):
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpToonGeoForAllInkIDs"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)
    RWASSERT(toonGeo)
    RWASSERT(enumerateInkIDsCallBack)

    for i in range(0, toonGeo.inkIDCount):
        if not (*enumerateInkIDsCallBack)((toonGeo.inkIDList[i].name), data):
            RWRETURNVOID()

    RWRETURNVOID()

#
# \ingroup rptoongeo
# \ref RpToonGeoApplyInksInInkDictionary is used to link named inks in a
# \ref RpToonInkDictionary to a \ref RpToonGeo object.  The \ref RpToonGeo
# checks each ink ID it stores against the contents of the dictionary. If
# a \ref RpToonInk s name matches, it's reference count is incremented and
# the \ref RpToonGeo keeps a direct pointer to that ink.  Next time the \ref RpToonGeo
# is rendered, it will use that ink style.  When the \ref RpToonGeo
# is destroyed, it will destroy the \ref RpToonInk too.
#
# This is different to the way in which \ref RwTexture's in a \ref RwTexDictionary
# are applied to an object to allow you to quickly and easily change
# ink styles on a character without reloading it.
#
# \param toonGeo   A pointer to toon geometry.
# \param inkDictionary     A pointer to an ink dictionary.
#
# \return none.
void
def RpToonGeoApplyInksInInkDictionary(toonGeo, inkDictionary):
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpToonGeoApplyInksInInkDictionary"))

    RWASSERT(toonGeo)
    RWASSERT(inkDictionary)

    # check each inkID entry, if we find a matching ink in dictionary, set it
    for i in range(0, toonGeo.inkIDCount):
        # dec old ink's ref count
        newInk = RpToonInkDictionaryFindNamedInk( inkDictionary, toonGeo.inkIDList[i].name )

        if newInk:
            # dec old ink's ref count
            if toonGeo.inks[i]:
                RpToonInkDestroy(toonGeo.inks[i])

            # and bump new ink's ref count
            RpToonInkAddRef(newInk)

            toonGeo.inks[i] = newInk

    RWRETURNVOID()

# ---------------------------------------------------------------------------
# -                    RpToonGeo Paint fiddling functions                   -*
# ---------------------------------------------------------------------------

#
# \ingroup rptoongeo
# \ref RpToonGeoGetPaint is used to retrieve the paint used as the
# default for rendering a \ref RpToonGeo.
#
# \param toonGeo   A pointer to the toon geometry.
#
# \return A \ref RpToonPaint.
#
# \see RpToonGeoSetPaint
RpToonPaint *
def RpToonGeoGetPaint(toonGeo):
    RWAPIFUNCTION(RWSTRING("RpToonGeoGetPaint"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    RWASSERT(toonGeo != 0)

    RWRETURN(toonGeo.paint)

#
# \ingroup rptoongeo
# \ref RpToonGeoSetPaint is used to set a \ref RpToonPaint as the default
# paint to use when rendering the \ref RpToonGeo.  The \ref RpToonGeo
# adds a reference to the paint and destroys it when it is destroyed.  If it had
# a previous paint, that paint is destroyed.
#
# \param toonGeo   A pointer to the toon geometry.
# \param paint     A pointer to the toon paint.
#
# \return none.
#
# \see RpToonGeoGetPaint
# \see RpToonPaintAddRef
# \see RpToonPaintDestroy
void
def RpToonGeoSetPaint(toonGeo, paint):
    RWAPIFUNCTION(RWSTRING("RpToonGeoSetPaint"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    RWASSERT(toonGeo != 0)
    RWASSERT(paint != 0)

    # put it in the "default" paint slot
    if toonGeo.paint:
        RpToonPaintDestroy(toonGeo.paint)

    toonGeo.paint = paint
    rwstrcpy(toonGeo.defaultPaintID.name, paint.name)

    # add a reference to it
    RpToonPaintAddRef(paint)

    RWRETURNVOID()

static RpMeshHeader *
def GetMeshHeaderForToonGeo(toonGeo):
    meshHeader: "RpMeshHeader" = None

    RWFUNCTION(RWSTRING("GetMeshHeaderForToonGeo"))

    if toonGeo.parentGeometry:
        meshHeader = toonGeo.parentGeometry.mesh
    else:
        RWASSERT(toonGeo.parentWorldSector)
        meshHeader = toonGeo.parentWorldSector.mesh

    RWASSERT( meshHeader )

    RWRETURN(meshHeader)

#
# \ingroup rptoongeo
# \ref RpToonGeoForAllPaintIDs is used to iterate over paint names referenced by a
# \ref RpToonGeo object and any of its materials. The function forAllPaintIDsCallBack is
# called with each paint ID (name) the \ref RpToonGeo stores.
# This is useful if you're writing an editor
# for toon paints, or are looking for a certain paint on an object that
# needs to be treated specially.
#
# \param toonGeo                       A pointer to toon geometry.
# \param forAllPaintIDsCallBack        The callback function.
# \param data                          data passed on to the callback function.
#
# \return none.
#
# \see RpToonGeoForAllPaintIDsCallBack
void
def RpToonGeoForAllPaintIDs(toonGeo, forAllPaintIDsCallBack, data):
    i: "RwInt32" = None
    mesh: "RpMesh" = None
    meshHeader: "RpMeshHeader" = None

    RWAPIFUNCTION(RWSTRING("RpToonGeoForAllPaintIDs"))
    RWASSERT(toonGeo != 0)
    RWASSERT(forAllPaintIDsCallBack != 0)

    if not (*forAllPaintIDsCallBack)(toonGeo.defaultPaintID.name, data):
        RWRETURNVOID()

    # do materials with overrides....
    meshHeader = GetMeshHeaderForToonGeo(toonGeo)

    mesh = (meshHeader + 1)

    while True:  # was: for(i=0; i<meshHeader->numMeshes; i++, mesh++)  TODO(snake): figure out what this loop does
        mat = mesh.material
        toonMat: "RpToonMaterial" = None

        toonMat = *RPTOONMATERIALGETDATA(mat)

        if toonMat and toonMat.overrideGeometryPaint:
            if not (*forAllPaintIDsCallBack)(toonMat.paintName, data):
                RWRETURNVOID()

    RWRETURNVOID()

#
# \ingroup rptoongeo
# \ref RpToonGeoApplyPaintsInPaintDictionary is used to link named paints in a
# \ref RpToonPaintDictionary to a \ref RpToonGeo object.  The \ref RpToonGeo
# checks each paint ID it stores against the contents of the dictionary. If
# a \ref RpToonPaint s name matches, it's reference count is incremented and
# the \ref RpToonGeo keeps a direct pointer to that paint.  Next time the \ref RpToonGeo
# is rendered, it will use that paint style.  When the \ref RpToonGeo
# is destroyed, it will destroy the \ref RpToonPaint too.
#
# This is different to the way in which \ref RwTexture's in a \ref RwTexDictionary
# are applied to an object to allow you to quickly and easily change
# paint styles on a character without reloading it.
#
# \param toonGeo   A pointer to toon geometry.
# \param paintDictionary     A pointer to the paint dictionary.
#
# \return none.
void
def RpToonGeoApplyPaintsInPaintDictionary(toonGeo, paintDictionary):
    #
    # Paste the default paint and all material's paints used in from the dictionary
    # Change this for multiple light support
    # - Each light has a paint dictionary that tells it what each paint looks like to it.
    # - On render we add the effect of each light, looking up each paint on the geometry/material's
    # dictionary to find its contribution???
    paint: "RpToonPaint" = None
    i: "RwInt32" = None
    meshHeader: "RpMeshHeader" = None
    mesh: "RpMesh" = None

    RWAPIFUNCTION(RWSTRING("RpToonGeoApplyPaintsInPaintDictionary"))
    RWASSERT(toonGeo != 0)
    RWASSERT(paintDictionary != 0)

    paint = RpToonPaintDictionaryFindNamedPaint(paintDictionary, toonGeo.defaultPaintID.name)

    if paint:
        if toonGeo.paint:
            RpToonPaintDestroy(toonGeo.paint)

        toonGeo.paint = paint

        RpToonPaintAddRef(paint)

    # do materials with overrides....
    meshHeader = GetMeshHeaderForToonGeo(toonGeo)

    mesh = (meshHeader + 1)

    while True:  # was: for(i=0; i<meshHeader->numMeshes; i++, mesh++)  TODO(snake): figure out what this loop does
        mat = mesh.material
        toonMat: "RpToonMaterial" = None

        toonMat = *RPTOONMATERIALGETDATA(mat)

        if toonMat and toonMat.overrideGeometryPaint:
            paint = RpToonPaintDictionaryFindNamedPaint(paintDictionary, toonMat.paintName)

            toonMat.paint = paint

    RWRETURNVOID()

#
# \ingroup rptoongeo
# \ref RpToonGeoNotifyVertexPositionsDirty is used to tell an \ref RpToonGeo that vertex positions
# have been modified, and dependent information it stores will need to be updated.
# In general, this shouldn't be necessary, but on platforms that chain the render callback
# to do line rendering (PC, GameCube, Xbox), \ref rpdmorph can update the information in a
# way in which the \ref RpToonGeo can't reasonably figure out for itself.  Additional chained
# custom render callbacks can have this effect too.
#
# \param toonGeo   A pointer to toon geometry.
#
# \return none.
void
def RpToonGeoNotifyVertexPositionsDirty(toonGeo):
    RWAPIFUNCTION(RWSTRING("RpToonGeoNotifyVertexPositionsDirty"))
    RWASSERT(toonGeo)
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    toonGeo.vertexPositionsDirty = True

    RWRETURNVOID()

# ---------------------------------------------------------------------------
# -                    RpToonGeoVertexThickness functions                   -*
# ---------------------------------------------------------------------------

#
# \ingroup rptoongeo
# \ref RpToonGeoGetVertexThicknesses is used to gain read only access to
# vertex thickness multipliers stored in a \ref RpToonGeo.
#
# \param toonGeo   A pointer to toon geometry.
#
# \return An array of RwReals.
#
# \see RpToonGeoLockVertexThicknesses
# \see RpToonGeoUnlockVertexThicknesses
const RwReal *
def RpToonGeoGetVertexThicknesses(toonGeo):
    RWAPIFUNCTION(RWSTRING("RpToonGeoGetVertexThicknesses"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    RWASSERT(toonGeo != 0)

    RWRETURN(toonGeo.vertexThicknesses)

#
# \ingroup rptoongeo
# \ref RpToonGeoLockVertexThicknesses is used to begin read/write access to
# vertex thickness multipliers stored in a \ref RpToonGeo.
#
# \param toonGeo   A pointer to toon geometry.
#
# \return An array of RwReals.
#
# \see RpToonGeoGetVertexThicknesses
# \see RpToonGeoUnlockVertexThicknesses
RwReal *
def RpToonGeoLockVertexThicknesses(toonGeo):
    RWAPIFUNCTION(RWSTRING("RpToonGeoLockVertexThicknesses"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    RWASSERT(toonGeo != 0)

    RWRETURN(toonGeo.vertexThicknesses)

#
# \ingroup rptoongeo
# \ref RpToonGeoUnlockVertexThicknesses is used to end read/write access to
# vertex thickness multipliers stored in a \ref RpToonGeo.  The multipliers
# will be reinstanced if necessary for the particular platform.
#
# \param toonGeo   A pointer to toon geometry.
#
# \return none.
#
# \see RpToonGeoGetVertexThicknesses
# \see RpToonGeoLockVertexThicknesses
void
def RpToonGeoUnlockVertexThicknesses(__RWUNUSEDRELEASE__):
    RWAPIFUNCTION(RWSTRING("RpToonGeoUnlockVertexThicknesses"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)

    RWASSERT(toonGeo != 0)

    RWRETURNVOID()

#
# Making toon data for a geometry that has none. The RenderWare toolkit that did it (RtToon, used by
# the exporters) is not shipped, so ModelTool2 had no way to give toon to a model: this builds what
# _rpToonGeoRead would read - the triangles, every edge with the two faces it joins, the face normals
# and the normals the silhouette is pushed out along - with the default silhouette and crease ink slots.
# No crease edges are made: the silhouette is drawn, generateCreaseEdgesFromSmoothingGroups is ignored.

TOONGEN_EMPTY = ((RwUInt32)0xffffffff)

RwUInt32: "static" = None
def ToonGenHashPosition(v):
    bits = v
    return (bits[0] * 73856093) ^ (bits[1] * 19349663) ^ (bits[2] * 83492791)

RwUInt32: "static" = None
def ToonGenHashEdge(a, b):
    return (a * 2654435761) ^ (b * 40503 + 0x9e3779b9)

# weld[i] is the first vertex at the position of vertex i: the texture seams split the vertices,
# the faces on both sides of a seam must still share their edge or the seam draws as an outline
RwBool: "static" = None
def ToonGenWeldVertices(verts, numVerts, weld):
    size = 1
    mask: "RwUInt32" = None
    i: "RwUInt32" = None
    table: "RwUInt32" = None

    while size < numVerts * 2:
        size <<= 1
    mask = size - 1

    table = RwMalloc(len(RwUInt32) * size, rwID_TOONPLUGIN | rwMEMHINTDUR_FUNCTION)
    if not table:
        return False
    memset(table, 0xff, len(RwUInt32) * size)

    for i in range(0, numVerts):
        slot = ToonGenHashPosition(verts[i]) & mask

        while True:  # was: for(;;)  TODO(snake): figure out what this loop does
            j = table[slot]

            if j == TOONGEN_EMPTY:
                table[slot] = i
                weld[i] = i
                break

            if verts[j].x == verts[i].x and verts[j].y == verts[i].y and verts[j].z == verts[i].z:
                weld[i] = j
                break

            slot = (slot + 1) & mask

    RwFree(table)
    return True

RpToonGeo *
def RpToonGeometryCreateToonGeo(geometry, __RWUNUSED__):
    toonGeo = None
    morphTarget: "RpMorphTarget" = None
    verts: "RwV3d" = None
    tris: "RpTriangle" = None
    numVerts: "RwInt32" = None
    numTris: "RwInt32" = None
    numEdges = 0
    i: "RwInt32" = None
    k: "RwInt32" = None
    tableSize = 1
    mask: "RwUInt32" = None
    weld = None
    edgeTable = None
    edges = None

    RWAPIFUNCTION(RWSTRING("RpToonGeometryCreateToonGeo"))
    RWASSERT(0 < _rpToonGlobals.module.numInstances)
    RWASSERT(geometry)

    if not geometry or RpGeometryGetNumMorphTargets(geometry) < 1:
        RWRETURN(None)

    # one already: nothing to make
    if *RPTOONGEOMETRYGETDATA(geometry):
        RWRETURN(*RPTOONGEOMETRYGETDATA(geometry))

    numVerts = RpGeometryGetNumVertices(geometry)
    numTris = RpGeometryGetNumTriangles(geometry)

    # vertices, faces and edges are indexed on 16 bits, 0xffff meaning none
    if numVerts <= 0 or numTris <= 0 or numVerts >= 0xffff or numTris >= 0xffff:
        RWRETURN(None)

    morphTarget = RpGeometryGetMorphTarget(geometry, 0)
    verts = RpMorphTargetGetVertices(morphTarget)
    tris = RpGeometryGetTriangles(geometry)
    if not verts or not tris:
        RWRETURN(None)

    weld = RwMalloc(len(RwUInt32) * numVerts, rwID_TOONPLUGIN | rwMEMHINTDUR_FUNCTION)
    edges = RwMalloc(len(RpToonEdge) * numTris * 3, rwID_TOONPLUGIN | rwMEMHINTDUR_FUNCTION)
    while tableSize < numTris * 6:
        tableSize <<= 1
    mask = tableSize - 1
    edgeTable = RwMalloc(len(RwUInt32) * tableSize, rwID_TOONPLUGIN | rwMEMHINTDUR_FUNCTION)

    if not weld or not edges or not edgeTable or not ToonGenWeldVertices(verts, numVerts, weld):
        raise GotoError('done')  # python does not do goto. we are sorry.
    memset(edgeTable, 0xff, len(RwUInt32) * tableSize)

    # every edge once, with the face on each side
    for i in range(0, numTris):
        for k in range(0, 3):
            a = tris[i].vertIndex[k]
            b = tris[i].vertIndex[(k + 1) % 3]
            wa = weld[a]
            wb = weld[b]
            lo = (wa < wb) ? wa : wb
            hi = (wa < wb) ? wb : wa
            slot: "RwUInt32" = None
            found = -1

            if wa == wb:
                continue
                /* degenerate */

            slot = ToonGenHashEdge(lo, hi) & mask
            while True:  # was: for(;;)  TODO(snake): figure out what this loop does
                e = edgeTable[slot]
                ea: "RwUInt32" = None
                eb: "RwUInt32" = None

                if e == TOONGEN_EMPTY:
                    break

                ea = weld[edges[e].v[0]]
                eb = weld[edges[e].v[1]]
                if ((ea == lo and eb == hi) or (ea == hi and eb == lo)) and edges[e].face[1] == RPTOONEDGE_NONEIGHBOURFACE and edges[e].face[0] != i:
                    found = e
                    break

                # an edge shared by more than two faces gets another entry
                slot = (slot + 1) & mask

            if found >= 0:
                edges[found].face[1] = i
            else:
                edge = &edges[numEdges]

                edge.v[0] = a
                edge.v[1] = b
                edge.face[0] = i
                edge.face[1] = RPTOONEDGE_NONEIGHBOURFACE
                edge.edgefv[0][0] = edge.edgefv[0][1] = noNextEdge
                edge.edgefv[1][0] = edge.edgefv[1][1] = noNextEdge

                edgeTable[slot] = numEdges
                numEdges += 1

    if numEdges <= 0 or numEdges >= 0xffff:
        raise GotoError('done')  # python does not do goto. we are sorry.

    toonGeo = _rpToonGeoInit(numVerts, numTris)
    if not toonGeo:
        raise GotoError('done')  # python does not do goto. we are sorry.

    for i in range(0, numTris):
        toonGeo.triangles[i].vertIndex[0] = tris[i].vertIndex[0]
        toonGeo.triangles[i].vertIndex[1] = tris[i].vertIndex[1]
        toonGeo.triangles[i].vertIndex[2] = tris[i].vertIndex[2]

    toonGeo.numEdges = numEdges
    toonGeo.numCreaseEdges = 0
    toonGeo.edges = RwMalloc(len(RpToonEdge) * numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    toonGeo.edgeInkIDs = RwMalloc(len(rpToonEdgeInkID) * numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    if not toonGeo.edges or not toonGeo.edgeInkIDs:
        _rpToonGeoDestroy(toonGeo)
        toonGeo = None
        raise GotoError('done')  # python does not do goto. we are sorry.
    memcpy(toonGeo.edges, edges, len(RpToonEdge) * numEdges)

    # every edge uses the default inks, which RpToonGeoSetSilhouetteInk / SetCreaseInk fill
    for i in range(0, numEdges):
        toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_SILHOUETTE] = RPTOON_INKTYPE_SILHOUETTE
        toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_CREASE] = RPTOON_INKTYPE_CREASE

    # face normals as the silhouette renderer computes them (front or back facing test)
    for i in range(0, numTris):
        e0: "RwV3d" = None
        e1: "RwV3d" = None

        RwV3dSub(e0, verts[tris[i].vertIndex[1]], verts[tris[i].vertIndex[0]])
        RwV3dSub(e1, verts[tris[i].vertIndex[2]], verts[tris[i].vertIndex[0]])
        RwV3dCrossProduct(toonGeo.faceNormals[i], e0, e1)

    # the silhouette is pushed out along the smoothed normal of the position, the same on both sides of a seam
    memset(toonGeo.extrusionVertexNormals, 0, len(RwV3d) * numVerts)
    for i in range(0, numTris):
        n: "RwV3d" = None

        if RwV3dNormalize(n, toonGeo.faceNormals[i]) <= 0.0:
            continue

        for k in range(0, 3):
            sum = &toonGeo.extrusionVertexNormals[weld[tris[i].vertIndex[k]]]
            RwV3dAdd(sum, sum, n)
    for i in range(0, numVerts):
        n = &toonGeo.extrusionVertexNormals[i]

        *n = toonGeo.extrusionVertexNormals[weld[i]]
        if RwV3dNormalize(n, n) <= 0.0:
            n.x = 0.0
            n.y = 1.0
            n.z = 0.0

    memset(toonGeo.defaultPaintID, 0, len(toonGeo.defaultPaintID))

    toonGeo.parentGeometry = geometry
    toonGeo.parentWorldSector = None
    *RPTOONGEOMETRYGETDATA(geometry) = toonGeo

    done:
        pass  # TODO(snake): port the rest of this
    if weld:
        RwFree(weld)
    if edges:
        RwFree(edges)
    if edgeTable:
        RwFree(edgeTable)

    RWRETURN(toonGeo)
