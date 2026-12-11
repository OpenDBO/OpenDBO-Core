# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/world/bameshop.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/world/bameshop.h` (314 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : bameshop.h                                                    *
# *
# Purpose : Mesh optimisation handling functions.                         *
# *

# #ifndef RWMESHOP_H  (preprocessor? i barely know her)
RWMESHOP_H = True

#
# Includes

from bamesh.h__.__Pick_up_RpMeshHeader.meshModule_etc__. import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines

RPTRISTRIPPOLYGONMAXEDGES = 3

#
# \ingroup rpmesh
# \ref RpTriStripMeshCallBack is the callback to generate triangle strips
# when the triangle stripped geometries or world sectors are unlocked.
#
# \param buildMesh pointer to the mesh which the triangle strip will be
# generated from.
# \param data      pointer to user-supplied data to pass to the callback
# function.
#
# \return a pointer to the constructed mesh header.
#
# typedef RpMeshHeader *
(*RpTriStripMeshCallBack) (RpBuildMesh *buildMesh, void *data)



#
# Global types

RpTriStripEdge = struct RpTriStripEdge

RpTriStripPolygon = struct RpTriStripPolygon
#
# \ingroup rpmesh
# \struct RpTriStripPolygon
# This type represents a polygon.
#
# \see RpTriStripPolygonFollowStrip
# \see RpBuildMeshGenerateTriStrip
# \see RpTriStripMeshTunnel
@dataclass  # was a struct
class RpTriStripPolygon:
    self.inEndLink: "RwLLLink" = None
    /**< link for list of polygons joined by fewer than
    2 strip edges */
    self.inUsedLink: "RwLLLink" = None
    /**< link for list of used polygons */
    self.inFreeLink: "RwLLLink" = None
    /**< link for list of free polygons */
    self.numEdges: "RwUInt32" = None
    /**< number of edges */
    self.edges = [None] * RPTRISTRIPPOLYGONMAXEDGES  # was RpTriStripEdge[RPTRISTRIPPOLYGONMAXEDGES]
    /**< polygon edges */
    self.vertIndex = [None] * RPTRISTRIPPOLYGONMAXEDGES  # was RxVertexIndex[RPTRISTRIPPOLYGONMAXEDGES]
    /**< polygon vertex
    indices */
    self.testFrame: "RwUInt32" = None
    /**< used to prevent a tri-strip being counted by
    the cost function more than once */

#
# \ingroup rpmesh
# \struct RpTriStripEdge
# This type represents a polygon edge which may be part of a tri-strip.
#
# \see RpTriStripPolygonFollowStrip
# \see RpBuildMeshGenerateTriStrip
# \see RpTriStripMeshTunnel
@dataclass  # was a struct
class RpTriStripEdge:
    self.inUsedLink: "RwLLLink" = None
    /**< link for list of used edges */
    self.inFreeLink: "RwLLLink" = None
    /**< link for list of free edges */
    self.poly1: "RpTriStripPolygon" = None
    /**< first polygon including self edge */
    self.poly2: "RpTriStripPolygon" = None
    /**< second polygon including self edge or None
    if self edge is only included in one */
    self.vert1: "RxVertexIndex" = None
    /**< index of first vertex of edge */
    self.vert2: "RxVertexIndex" = None
    /**< index of second vertex of edge */
    self.strip: "RwBool" = None
    /**< True if the edge is part of a tri-strip */

RpTriStripMesh = struct RpTriStripMesh
#
# \ingroup rpmesh
# \struct RpTriStripMesh
# This type represents a mesh and the tri-strips it contains.
#
# \see RpBuildMeshGenerateTriStrip
# \see RpTriStripMeshTunnel
@dataclass  # was a struct
class RpTriStripMesh:
    self.numPolygons: "RwUInt32" = None
    /**< the number of polygons in the mesh */
    self.polygonEndList: "RwLinkList" = None
    /**< linked list of polygons joined by fewer
    than 2 strip edges. */
    self.polygonUsedList: "RwLinkList" = None
    /**< linked list of used polygons */
    self.polygonFreeList: "RwLinkList" = None
    /**< linked list of free polygons */
    self.edgeUsedList: "RwLinkList" = None
    /**< linked list of used edges */
    self.edgeFreeList: "RwLinkList" = None
    /**< linked list of free edges */

#
# \ingroup rpmesh
# \ref RpTriStripMeshStripCallBack represents the callback function to
# tri-strip a mesh.
#
# \param  mesh Pointer to the mesh to tri-strip.
# \param  data Pointer to user-supplied data.
#
# \return Returns a pointer to the current mesh if successful or NULL if an
# error occurred.
# typedef RpTriStripMesh *
(*RpTriStripMeshStripCallBack) (RpTriStripMesh *mesh, void *data)

RpTriStripData = struct RpTriStripData
#
# \ingroup rpmesh
# \struct RpTriStripData
# This type represents the data required by the
# \ref RpBuildMeshGenerateTriStrip function to tri-strip a mesh. This data must
# be the user-supplied data passed into RpMeshSetTriStripMethod when using
# \ref RpBuildMeshGenerateTriStrip.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateTriStrip
# \see RpTriStripMeshTunnel
@dataclass  # was a struct
class RpTriStripData:
    self.ignoreWinding: "RwBool" = None
    /**< True to ignore winding order */
    self.stripCB: "RpTriStripMeshStripCallBack" = None
    /**< callback to tri-strip mesh */
    self.data: "void" = None
    /**< data to supply to callback */

#
# \ingroup rpmesh
# \ref RpTriStripCostCallBack represents the callback function used by the
# tunnelling tri-stripper to determine the cost of a tri-strip.
#
# \param  startPolygon Pointer to polygon at the start of the tri-strip.
# \param  testFrame    Value that must be written to the testFrame of all
# polygons in the tri-strip
# \param  data         Pointer to user-supplied data.
#
# \return Returns the cost of the tri-strip.
# typedef RwUInt32
(*RpTriStripCostCallBack) (RpTriStripPolygon *startPolygon, RwUInt32 testFrame, void *data)

RpTriStripTunnelData = struct RpTriStripTunnelData
#
# \ingroup rpmesh
# \struct RpTriStripTunnelData
# This type represents the data required by the
# \ref RpTriStripMeshTunnel function to tri-strip a mesh. This data must
# be the user-supplied data in the RpTriStripData structure passed into
# \ref RpMeshSetTriStripMethod as the user-supplied data when using
# \ref RpTriStripMeshTunnel.
#
# \see RpMeshGetTriStripMethod
# \see RpMeshSetTriStripMethod
# \see RpBuildMeshGenerateTriStrip
# \see RpTriStripMeshTunnel
# \see RpTriStripDefaultCost
@dataclass  # was a struct
class RpTriStripTunnelData:
    self.quality: "RwReal" = None
    /**< Values between 0.1 and 0.5 tend to be fairly quick but
    don't always give the best results. Values greater than 0.5 tend to
    give good results useful for final artwork but can take much longer.
    Large values e.g. 5 allow the length limit to be the limiting factor
    instead. */
    self.lengthLimit: "RwUInt32" = None
    /**< The maximum tunnel length to use. Values between
    10 and 50 tend to be fairly quick but don't always give the best
    results. Values greater than 50 tend to give good results for final
    artwork but can take much longer. Large values e.g. 10000 allow the
    quality to be the limiting factor. */
    self.costCB: "RpTriStripCostCallBack" = None
    /**< callback to determine tri-strip cost */
    self.data: "void" = None
    /**< data to supply to callbacks */


# RWPUBLICEND
RpTriStripTunnel = struct RpTriStripTunnel
@dataclass  # was a struct
class RpTriStripTunnel:
    self.length: "RwUInt32" = None
    /* number of edges in tunnel */
    self.maxLength: "RwUInt32" = None
    /* maximum length of tunnel */
    self.edges: "RpTriStripEdge" = None
    self.polygons: "RpTriStripPolygon" = None
# RWPUBLIC

#
# Global Variables


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    # Tri-strip manipulating functions
    extern RpTriStripPolygon *
    RpTriStripPolygonFollowStrip(RpTriStripPolygon *curr, RpTriStripPolygon *prev)

    # Callback strip costing functions
    RwUInt32: "extern" = None
    RpTriStripDefaultCost(RpTriStripPolygon *startPolygon, RwUInt32 testFrame, void *data)

    # Callback mesh stripping functions
    extern RpTriStripMesh *
    RpTriStripMeshTunnel(RpTriStripMesh *mesh, void *data)

    extern RpTriStripMesh *
    RpTriStripMeshQuick(RpTriStripMesh *mesh, void *data)

    # New callback mesh generating function
    extern RpMeshHeader *
    RpBuildMeshGenerateTriStrip(RpBuildMesh *buildMesh, void *data)

    # Old callback mesh generating functions. Probably obsolete
    extern RpMeshHeader *
    RpBuildMeshGenerateTrivialTriStrip(RpBuildMesh *buildMesh, void *data)

    extern RpMeshHeader *
    RpBuildMeshGenerateDefaultTriStrip(RpBuildMesh *buildmesh, void *data)

    extern RpMeshHeader *
    RpBuildMeshGeneratePreprocessTriStrip(RpBuildMesh *buildmesh, void *data)

    extern RpMeshHeader *
    RpBuildMeshGenerateExhaustiveTriStrip(RpBuildMesh *buildmesh, void *data)

    extern RpMeshHeader *
    RpBuildMeshGenerateDefaultIgnoreWindingTriStrip(RpBuildMesh *buildmesh, void *data)

    extern RpMeshHeader *
    RpBuildMeshGeneratePreprocessIgnoreWindingTriStrip(RpBuildMesh *buildmesh, void *data)

    extern RpMeshHeader *
    RpBuildMeshGenerateExhaustiveIgnoreWindingTriStrip(RpBuildMesh *buildmesh, void *data)

    # Functions to set and get the global mesh tri-strip algorithm
    RwBool: "extern" = None
    RpMeshSetTriStripMethod(RpTriStripMeshCallBack callback, void *data)

    RwBool: "extern" = None
    RpMeshGetTriStripMethod(RpTriStripMeshCallBack *callback, void **data)


    extern RpMeshHeader *
    _rpTriListMeshGenerate(RpBuildMesh *buildMesh, void *data)

    #
    # Optimise the mesh ordering
    # (sort on material and place transparent materials last)
    extern RpMeshHeader *
    _rpMeshOptimise(RpBuildMesh *buildmesh, RwUInt32 flags)

    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */


_rpTriStripMeshTrivialGenerate = lambda _buildMesh, _data: None
def RpBuildMeshGenerateTrivialTriStrip(_buildMesh, _data):

    _rpTriStripMeshDefaultGenerate = lambda _buildmesh, _data: None
    def RpBuildMeshGenerateDefaultTriStrip(_buildmesh, _data):

        _rpTriStripMeshPreprocessGenerate = lambda _buildmesh, _data: None
        def RpBuildMeshGeneratePreprocessTriStrip(_buildmesh, _data):

            _rpTriStripMeshExhaustiveGenerate = lambda _buildmesh, _data: None
            def RpBuildMeshGenerateExhaustiveTriStrip(_buildmesh, _data):

                _rpMeshSetTristripMethod = lambda _callback, _data: None
                def RpMeshSetTriStripMethod(_callback, _data):

                    _rpMeshGetTristripMethod = lambda _callback, _data: None
                    def RpMeshGetTriStripMethod(_callback, _data):
                        pass  # TODO(snake): port the rest of this


                        # RWPUBLICEND


                        # #endif /* RWMESHOP_H */
