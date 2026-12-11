# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rttoon/rttoon.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rttoon/rttoon.cpp` (2177 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File: rttoon.c
#
# Purpose: A short description of the file.
#
# Copyright (c) 2002 Criterion Software Ltd.
#

#
# \defgroup rttoon RtToon
# \ingroup fxpack
#
# Toon Toolkit for RenderWare.

#
# \defgroup rttoongeo RtToonGeo
# \ingroup rttoon

#
# \ingroup rttoon
# \page rttoonoverview RtToon Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rpworld.h, rptoon.h rttoon.h
# \li \b Libraries: rwcore, rpworld, rptoon, rttoon
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach,
# \ref RpToonPluginAttach
#
# \subsection toontoolkitoverview Overview
#
# RtToon provides functionality for creating and editing toon data. The
# functionality is only normally used in the art path and as such can safely
# ignore unless you need to customize the tool chain.
#
# \see \ref rptoon

#
# Includes
# #if (defined(_MSC_VER))  (preprocessor? i barely know her)
# #pragma warning( disable : 4786 4530 )
# #endif

import vector  # surely this is on PyPI
import list  # surely this is on PyPI
import map  # surely this is on PyPI
import algorithm  # surely this is on PyPI
import set  # surely this is on PyPI
import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rptoon  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rttoon import *  # noqa: F403 (it is fine)

#
# Defines

#
# Enums

#
# Typedef Enums

#
# Typedef Structs

#
# Function Pointers

#
# Structs

#
# Static Variables

#
# Global Variables

#
# Function prototypes

#
# Functions

#
# ToonEdgeCtor
RpToonEdge: "static" = None
def ToonEdgeCtor(_v0, _v1, _face0, _face1):
    temp: "RpToonEdge" = None

    RWFUNCTION(RWSTRING("ToonEdgeCtor"))

    temp.v[0] = _v0
    temp.v[1] = _v1
    temp.face[0] = _face0
    temp.face[1] = _face1

    RWRETURN( temp )

IncidentEdgeList = list
VertexIncidentEdges = list

#
# FindNextEdge
rpToonEdgeIndex: "static" = None
def FindNextEdge(vertexIncidentEdges, v, f, notThisEdge, edges):
    RWFUNCTION(RWSTRING("FindNextEdge"))

    if f == RPTOONEDGE_NONEIGHBOURFACE:
        RWRETURN(noNextEdge)

    for t in :const_iterator i = vertexIncidentEdges[v].begin(); i != vertexIncidentEdges[v].end(); i += 1:
        incidentEdge = *i

        if (incidentEdge != notThisEdge) and (edges[incidentEdge].v[0] == v or edges[incidentEdge].v[1] == v) and (edges[incidentEdge].face[0] == f or edges[incidentEdge].face[1] == f):
            RWRETURN(incidentEdge)

        RWASSERT(edges[incidentEdge].face[0] != RPTOONEDGE_NONEIGHBOURFACE)
        # RWASSERT(edges[incidentEdge].face[1] != RPTOONEDGE_NONEIGHBOURFACE);

    # RWASSERT(0 && "impossible!");

    RWRETURN(noNextEdge)

#
# FindWingEdges
void: "static" = None
def FindWingEdges(edges, numEdges, numVerts):

    # for each vertex, make a list of all edges incident
    VertexIncidentEdges vertexIncidentEdges(numVerts)
    edge: "rpToonEdgeIndex" = None
    RWFUNCTION(RWSTRING("FindWingEdges"))

    for edge in range(0, numEdges):
        vertexIncidentEdges[edges[edge].v[0]].push_back(edge)
        vertexIncidentEdges[edges[edge].v[1]].push_back(edge)

    # for each edge, add wing edges that share a vertex & face
    for edge in range(0, numEdges):
        # first vertex

        # first face
        edges[edge].edgefv[0][0] = FindNextEdge(vertexIncidentEdges, edges[edge].v[0], edges[edge].face[0], edge, edges )

        # 2nd face
        edges[edge].edgefv[1][0] = FindNextEdge(vertexIncidentEdges, edges[edge].v[0], edges[edge].face[1], edge, edges )

        # 2nd vertex

        # first face
        edges[edge].edgefv[0][1] = FindNextEdge(vertexIncidentEdges, edges[edge].v[1], edges[edge].face[0], edge, edges )

        # 2nd face
        edges[edge].edgefv[1][1] = FindNextEdge(vertexIncidentEdges, edges[edge].v[1], edges[edge].face[1], edge, edges )

    RWRETURNVOID()

# does some edge have this vertex as a head already?
HeadVertexToEdgeMap = std.multimap<rpToonVertexIndex, rpToonEdgeIndex>

#
# ContainsEdge
bool: "static" = None
def ContainsEdge(headVertexToEdgeMap, edges, v0, v1):
    Range = std.pair<HeadVertexToEdgeMap.iterator, HeadVertexToEdgeMap.iterator>

    heads = headVertexToEdgeMap.equal_range(v0)

    RWFUNCTION(RWSTRING("ContainsEdge"))

    for p in :iterator head = heads.first; head != heads.second; head += 1:
        edge = head.second

        if (edges[ edge ].v[1] == v1):
            /* or (edges[ edge ].v0 == v1)) */
            # head and tail match, we've already got this edge
            RWRETURN( True )

    RWRETURN( False )

VertTriangles = list
VertTrianglesContainer = list
DuplicateVertContainer = VertTrianglesContainer

#
# FindNeighbourTriangle
RwInt32: "static" = None
def FindNeighbourTriangle(vertTriangles, v0, v1, tri, tris):
    RWFUNCTION(RWSTRING("FindNeighbourTriangle"))

    for s in :iterator t = vertTriangles[v0].begin(); t != vertTriangles[v0].end(); t += 1:
        neighbourTri = *t
        if neighbourTri != tri:
            /* it's not self tri */
            # do any of the edges of this shared tri match this edge?
            for j in range(0, 3):
                if tris[neighbourTri].vertIndex[j] == v1:
                    # shares head and tail vertex, so it's a neighbour tri
                    RWRETURN( neighbourTri )

    RWRETURN( RPTOONEDGE_NONEIGHBOURFACE )

IndexRemap = list

#
# RemapTriangleIndices
void
def RemapTriangleIndices(numTris, tris, numVerts, positions, indexRemap):
    #
    # Find vertices that have same position but different indices
    # (possibly replicated because of different UVs, smoothing groups, materials, tristripper artifacts, dodgy meshing,  Replace any such reference in the triangle list to just one of that set so adjacency info for edges doesn't end up thinking tri doesn't have neighbours when it really does.
    duplicateVertices = 0; typedef std.multimap<RwReal, RwUInt32> VertexMap; VertexMap vertexMap; RWFUNCTION(RWSTRING("RemapTriangleIndices")); for (RwInt32 i=0; i<numVerts; i += 1) [ RwReal key = positions[i].x + positions[i].y + positions[i].z; typedef std.pair<VertexMap.iterator, VertexMap.iterator> Range; Range verts = vertexMap.equal_range(key); bool isDuplicate = False; for (VertexMap.iterator v = verts.first; v != verts.second; v += 1) [ RwUInt32 uniqueIndex = v.second; if ( (positions[uniqueIndex].x == positions[i].x) and (positions[uniqueIndex].y == positions[i].y) and (positions[uniqueIndex].z == positions[i].z) ) [ /* it's a duplicate, remap it to first one we found */ isDuplicate = true;  indexRemap[i] = uniqueIndex;  duplicateVertices++; break; ] ]  if (!isDuplicate) [ /* it's a vertex, add it to hash */ vertexMap.insert(std.pair<RwReal, RwUInt32>(key, i)); indexRemap[i] = i; ] ] /* point all the triangles at the first vertex in the case of duplicated positions */ for (RwInt32 tri=0; tri<numTris; tri += 1) [ for (RwInt32 v=0; v<3; v += 1) [ tris[tri].vertIndex[v] = indexRemap[tris[tri].vertIndex[v]]; ] ] RWRETURNVOID(); ] /***************************************************************************** ComputeVertexNormalsFromAveragedFaceNormals */ static void ComputeVertexNormalsFromAveragedFaceNormals(const VertTrianglesContainer vertTriangles, RwV3d *faceNormals, RwV3d *averageVertexNormals) [ /* Make a vertex normal as the average of all the normals of faces incident on that vertex to extrude *away* from the object - smoothing groups cause the "usual" vertex normals to look quite bad on some models from some views, e.g. cubes. */ RWFUNCTION(RWSTRING("ComputeVertexNormalsFromAveragedFaceNormals")); for (RwUInt32 i=0; i<vertTriangles.size(); i += 1) [ RwV3d normal = [ 0.0, 0.0, 0.0 ]; for (VertTriangles.const_iterator j = vertTriangles[i].begin(); j != vertTriangles[i].end(); j += 1) [ RwV3dAdd(normal, normal, faceNormals[ *j ]); ] if (not vertTriangles[i].empty()) /* might have removed self vertex asa duplicate */ [ RwV3dNormalize(averageVertexNormals[i], normal); ] ] RWRETURNVOID(); ] /***************************************************************************** ComputeExtrusionNormalsFromSharedVertexNormals */ static void ComputeExtrusionNormalsFromSharedVertexNormals(RwInt32 numVerts, const RwV3d *vertexNormals, const IndexRemap & positionsRemap, RwV3d *extrusionNormals, RwInt32 *vertexNormalRemap) [ RwInt32 i; RWFUNCTION(RWSTRING("ComputeExtrusionNormalsFromSharedVertexNormals")); /* start extrusion normals as 0 */ for (i=0; i<numVerts; i += 1) [ extrusionNormals[i].x = extrusionNormals[i].y = extrusionNormals[i].z = 0.0; ] typedef list IndexList; typedef list NormalIndexList; NormalIndexList normalIndexList(numVerts); /* for each vertex */ for (i=0; i<numVerts; i += 1) [ /* add vertex normal to unique position vertex if we've not already added it */ RwInt32 uniquePosition = positionsRemap[i]; bool unique = True; for (IndexList.iterator n = normalIndexList[uniquePosition].begin(); n != normalIndexList[uniquePosition].end(); n += 1) [ if ( (vertexNormals[i].x == vertexNormals[ *n ].x) and (vertexNormals[i].y == vertexNormals[ *n ].y) and (vertexNormals[i].z == vertexNormals[ *n ].z)) [ unique = False; vertexNormalRemap[i] = *n; break; ] ] if (unique) [ normalIndexList[uniquePosition].push_back(i); extrusionNormals[uniquePosition].x += vertexNormals[i].x; extrusionNormals[uniquePosition].y += vertexNormals[i].y; extrusionNormals[uniquePosition].z += vertexNormals[i].z; vertexNormalRemap[i] = i; ] ] /* update count of vertex normals at each vertex to identify smoothing group boundaries */
    #
    # for (RwInt32 i=0; i<numVerts; i++)
    # {
    # vertexNormalCounts[i] = normalIndexList[i].size();
    # }

    # renormalize averaged normals
    for i in range(0, numVerts):
        # avoid asserts about 0 length vectors
        if extrusionNormals[i].x != 0.0 and extrusionNormals[i].y != 0.0 and extrusionNormals[i].z != 0.0:
            RwV3dNormalize( extrusionNormals[i], extrusionNormals[i] )
        else:
            extrusionNormals[i] = vertexNormals[i]

    # make sure all cloned positions have same extrusion normal
    for i in range(0, numVerts):
        uniquePositionIndex = positionsRemap[i]
        if i != uniquePositionIndex:
            extrusionNormals[i] = extrusionNormals[uniquePositionIndex]

    RWRETURNVOID()

#
# FindOriginalIndex
RwInt32: "inline" = None
def FindOriginalIndex(indexRemap, rawTriangle, remappedVertexIndex):
    RWFUNCTION(RWSTRING("FindOriginalIndex"))

    for i in range(0, 3):
        originalIndex = rawTriangle.vertIndex[i]

        if indexRemap[originalIndex] == remappedVertexIndex:
            RWRETURN( originalIndex )

    RWASSERT(0 and "index not found, impossible!!!")
    RWRETURN(-1)

#
# IsCreaseVertex
bool: "inline" = None
def IsCreaseVertex(indexRemap, remappedVertexIndex, vertexNormalRemap, face0, face1):
    f0v = FindOriginalIndex(indexRemap, face0, remappedVertexIndex ),
    f1v = FindOriginalIndex(indexRemap, face1, remappedVertexIndex )
    RWFUNCTION(RWSTRING("IsCreaseVertex"))

    RWRETURN( vertexNormalRemap[f0v] != vertexNormalRemap[f1v] )

class Anonymous:  # namespace (namespaces are just classes if you squint)
    IsCreaseEdge = struct IsCreaseEdge
    @dataclass  # was a struct
    class IsCreaseEdge:
        self.m_rawTris: "rpToonTriangle" = None
        self.m_indexRemap: "IndexRemap" = None
        self.m_vertexNormalRemap: "IndexRemap" = None

        def __init__(self, rawTris, indexRemap, vertexNormalRemap): ...
        def __operator___(self, edge) -> "bool": ...

    inline
    def __init__(self, rawTris, indexRemap, vertexNormalRemap):
        super().__init__()  # was a C++ initializer list: m_rawTris(rawTris),
        m_indexRemap(indexRemap),
    m_vertexNormalRemap(vertexNormalRemap)
        RWFUNCTION(RWSTRING("IsCreaseEdge::IsCreaseEdge"))

        RWRETURNVOID()

    bool: "inline" = None
    def __operator___(self, edge):
        RWFUNCTION(RWSTRING("IsCreaseEdge::operator()"))
        # take object boundaries to be silhouettes instead

        RWRETURN( (edge.face[1] != RPTOONEDGE_NONEIGHBOURFACE ) and IsCreaseVertex( m_indexRemap, edge.v[0], m_vertexNormalRemap, m_rawTris[ edge.face[0] ], m_rawTris[ edge.face[1] ] ) and IsCreaseVertex( m_indexRemap, edge.v[1], m_vertexNormalRemap, m_rawTris[ edge.face[0] ], m_rawTris[ edge.face[1] ] ) )

/* namespace */

@dataclass  # was a struct
class _rpToonEdgeReorder:
    self.edgeIndex: "rpToonEdgeIndex" = None
    self.angle: "RwReal" = None

    def __operator__3c__(self, b) -> "bool":
        pass  # TODO(snake): port the rest of this

#
# _rpToonReorderEdgesByDihedralAngle
RwBool
_rpToonReorderEdgesByDihedralAngle(RpToonGeo *toonGeo)
    edgeIndex: "rpToonEdgeIndex" = None
    newEdges: "RpToonEdge" = None

    EdgeReorderVec = list

    EdgeReorderVec edgeReorderVec(toonGeo.numEdges)

    RWFUNCTION(RWSTRING("_rpToonReorderEdgesByDihedralAngle"))

    for edgeIndex in range(0, toonGeo.numEdges):
        face0Index = toonGeo.edges[edgeIndex].face[0],
        face1Index = toonGeo.edges[edgeIndex].face[1]

        RWASSERT(face0Index != RPTOONEDGE_NONEIGHBOURFACE)
        RWASSERT(face0Index != face1Index)

        edgeReorderVec[edgeIndex].edgeIndex = edgeIndex

        if face1Index != RPTOONEDGE_NONEIGHBOURFACE:
            edgeReorderVec[edgeIndex].angle = rwPI - RwV3dDotProduct(toonGeo.faceNormals[face0Index], toonGeo.faceNormals[face1Index])
        else:
            # open edges are totally useless - put them at the end
            edgeReorderVec[edgeIndex].angle = rwPI

    std.sort(edgeReorderVec.begin(), edgeReorderVec.end())

    newEdges = RwMalloc(len(RpToonEdge) * toonGeo.numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT)
    RWASSERT(newEdges and "RwMalloc failed")
    if not newEdges:
        RWRETURN(False)

    for edgeIndex in range(0, toonGeo.numEdges):
        sourceEdgeIndex = edgeReorderVec[edgeIndex].edgeIndex

        newEdges[edgeIndex] = toonGeo.edges[sourceEdgeIndex]

        # to do - winged edge remapping

    # swap old edges for reordered edges
    RwFree(toonGeo.edges)
    toonGeo.edges = newEdges

    RWRETURN(True)

#
# ToonComputeFaceNormals
void: "static" = None
def ToonComputeFaceNormals(numTris, tris, vertices, faceNormals):
    i: "RwInt32" = None
    e0: "RwV3d" = None
    e1: "RwV3d" = None

    RWFUNCTION(RWSTRING("ToonComputeFaceNormals"))

    RWASSERT( tris != 0 )
    RWASSERT( vertices != 0 )
    RWASSERT( faceNormals != 0 )

    for i in range(0, numTris):
        RwV3dSub(e0, vertices[ tris[i].vertIndex[1] ], vertices[ tris[i].vertIndex[0] ])
        RwV3dSub(e1, vertices[ tris[i].vertIndex[2] ], vertices[ tris[i].vertIndex[0] ])
        RwV3dCrossProduct(faceNormals[i], e0, e1)

    RWRETURNVOID()

#
# _rpToonCreateEdgeInfo
void
_rpToonCreateEdgeInfo(RpToonGeo *toonGeo, const RwV3d *positions, const RwV3d *vertexNormals, RwBool generateCreaseEdgesFromSmoothingGroups)
    RWFUNCTION(RWSTRING("_rpToonCreateEdgeInfo"))

    RWASSERT(toonGeo != 0)

    #
    # Determine list of edges from geometry
    # Could & should do this on export or preinstance

    numTris = toonGeo.numTriangles,
    numVerts = toonGeo.numVerts

    rawTris = toonGeo.triangles
    list tempTris(numTris)
    tris = &tempTris[0]
    memcpy(tris, rawTris, len(rpToonTriangle) * numTris)

    #
    # Find vertices that have same position but different indices
    # (possibly replicated because of different UVs, smoothing groups, materials, tristripper artifacts, dodgy meshing,  Replace any such reference in the triangle list to just one of that set so adjacency info for edges doesn't end up thinking tri doesn't have neighbours when it really does.
    IndexRemap indexRemap(numVerts); RemapTriangleIndices(numTris, tris, numVerts, positions, indexRemap[0]); #if (0) RwUInt16 vertIndex[3]; /**< vertex indices */ RwInt16 matIndex; /**< Index into material list */ #endif /* (0) */ /* for each vertex, build a list of all triangles that reference it */ /* so we can find the polys an edge straddles quickly */ VertTrianglesContainer vertTriangles(numVerts); /* foreach tri */ RwInt32 tri; for (tri=0; tri<numTris; tri += 1) { /* RWASSERT(tris[tri].vertIndex[0] != tris[tri].vertIndex[1] and tris[tri].vertIndex[0] != tris[tri].vertIndex[2] and tris[tri].vertIndex[1] != tris[tri].vertIndex[2] and "pesky degenerate triangles" ); */ /* if triangle's NOT a degenerate (we don't need degenerate edgesnot ) */ if (tris[tri].vertIndex[0] != tris[tri].vertIndex[1] and tris[tri].vertIndex[0] != tris[tri].vertIndex[2] and tris[tri].vertIndex[1] != tris[tri].vertIndex[2]) { /* foreach trivert */ for (RwInt32 i=0; i<3; i += 1) { /* add tri index to vert's tri list */ vertTriangles[tris[tri].vertIndex[i]].push_back(tri); } } }  HeadVertexToEdgeMap headVertexToEdgeMap;  typedef std::vector<RpToonEdge> EdgeContainer;  EdgeContainer edges;  /* for each tri */ for (tri=0; tri<numTris; tri++) { /*   for each edge (vert (0,1), (1,2), (2,0)) */ for (RwInt32 i=0; i<3; i++) { /* ensure that v0, v1 are traversed in same direction as they are in tri (face0) */ /* (and hence the opposite direction to face1) so we can easily tell if we're */ /* going clockwise or counter clockwise around a vertex later when extruding crease edges */ RwInt32 v0 = tris[tri].vertIndex[i]; RwInt32 v1 = tris[tri].vertIndex[(i + 1) % 3]; RpToonEdge* pEdges = ( edges.size() > 0 ) ? edges[0] : None; if ((v0 != v1) /* no degenerate edges please */ and not ContainsEdge( headVertexToEdgeMap, pEdges, v0, v1 ) /* edge not already in edges */ and not ContainsEdge( headVertexToEdgeMap, pEdges, v1, v0 )) { /* create edge, reference neighbour triangles */ RwInt32 face1 = FindNeighbourTriangle( vertTriangles, v0, v1, tri, tris ); headVertexToEdgeMap.insert( std.pair<RwInt32, RwInt32>(v0, edges.size()) ); edges.push_back( ToonEdgeCtor(v0, v1, tri, face1)); } } } /* Sanity check: number edges for a closed mesh should be E = V + F - 2 (Euler's Thm). */ toonGeo->numEdges = edges.size(); toonGeo->edges = (RpToonEdge *) RwMalloc( toonGeo->numEdges * sizeof(RpToonEdge), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT );  RWASSERT((toonGeo->edges != 0) && "RwMalloc failed");  memcpy(toonGeo->edges, &edges[0], toonGeo->numEdges * sizeof(RpToonEdge));  /* Get some face normals for silhoutte test need to be recalculated for skinning/morphing */ /*   toonGeo->faceNormals = (RwV3d *) RwMalloc( numTris * sizeof(RwV3d), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT ); */ /*   RWASSERT((toonGeo->faceNormals != 0) && "RwMalloc failed"); */  if (positions) /* n.b. might be a space filling world sector */ { RwInt32 i;  ToonComputeFaceNormals( numTris, tris, positions, toonGeo->faceNormals );  /* Doesn't need to be normalized for silhoutte edge detection, But helps for working out averaged face normals */ for (i = 0; i<numTris; i += 1) { RwV3dNormalize( toonGeo.faceNormals[i], toonGeo.faceNormals[i] ); } } /* Create a set of normals to extrude along (smoothing group normals aren't always very good) */ if (vertexNormals) { /* toonGeo.extrusionVertexNormals = RwMalloc(len(RwV3d) * numVerts, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT); */ /* averaged face normals can give a bad weighting where several incident faces have same normal */ /* ComputeVertexNormalsFromAveragedFaceNormals( */ /* vertTriangles, toonGeo.faceNormals, toonGeo.extrusionVertexNormals ); */

    # average of unique vertex normals on a vertex seems pretty good
    IndexRemap vertexNormalRemap(numVerts)

    ComputeExtrusionNormalsFromSharedVertexNormals( numVerts, vertexNormals, indexRemap, toonGeo.extrusionVertexNormals, vertexNormalRemap[0] )

    # toonGeo->numCreaseEdges = FindCreaseEdges(toonGeo->numEdges, toonGeo->edges, rawTris, indexRemap, vertexNormalRemap );

    if generateCreaseEdgesFromSmoothingGroups:
        #
        # Put all the crease edges together at the front of the array
        # so we can iterate over them easily when rendering them
        endCreaseEdge = std.partition( toonGeo.edges, toonGeo.edges + toonGeo.numEdges, IsCreaseEdge(rawTris, indexRemap, vertexNormalRemap) )

        toonGeo.numCreaseEdges = std.distance(toonGeo.edges, endCreaseEdge )
else:
    # well this is going to bugger silhouettes on PS2, but could actually be an optimization
    # for the generic algorithm. prolly should do an exporter warning and fill in some
    # data that will not crash later

    # averaged face normals can give a bad weighting where several incident faces have same normal
    ComputeVertexNormalsFromAveragedFaceNormals( vertTriangles, toonGeo.faceNormals, toonGeo.extrusionVertexNormals )

#
# Initialize ink edge IDs to defaults
toonGeo.edgeInkIDs = RwMalloc( toonGeo.numEdges * len(rpToonEdgeInkID), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT )
for i in range(0, toonGeo.numEdges):
    toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_SILHOUETTE] = RPTOON_INKTYPE_SILHOUETTE

    # if it's a crease edge, give it the crease ink
    if i < toonGeo.numCreaseEdges:
        toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_CREASE] = RPTOON_INKTYPE_CREASE
    # otherwise give it a 0 to signal it shouldn't be drawn unless it's a silhoutte
    else:
        toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_CREASE] = RPTOON_INKTYPE_SILHOUETTE

# _rpToonReorderEdgesByDihedralAngle(toonGeo);

#
# find connectivity between edges *after* rearranging them so indices match
def FindWingEdges(numVerts): ...

def RWRETURNVOID(): ...

#
# \ingroup rttoongeo
# \ref RtToonGeoGetNumEdges is used to retrieve the number of edges
# RpToon built from the source geometry.
#
# \param toonGeo   A pointer to toon geometry.
#
# \return RwInt32 number of edges.
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def RtToonGeoGetNumEdges(toonGeo):
        RWAPIFUNCTION(RWSTRING("RtToonGeoGetNumEdges"))
        RWASSERT(toonGeo)
        RWASSERT(0 < _rpToonGlobals.module.numInstances)

        RWRETURN(toonGeo.numEdges)

#
# \ingroup rttoongeo
# \ref RtToonGeoGetEdges is used to retrieve a pointer of the edges
# RpToon built from the source geometry
#
# \param toonGeo   A pointer to toon geometry.
#
# \return          A pointer to the edge list.
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def RtToonGeoGetEdges(toonGeo):
        RWAPIFUNCTION(RWSTRING("RtToonGeoGetEdges"))

        RWASSERT(toonGeo)
        RWASSERT(0 < _rpToonGlobals.module.numInstances)

        RWRETURN(toonGeo.edges)

#
# \ingroup rttoongeo
# \ref RtToonGeoFindEdgeIndex returns the index of the toon edge which lies between
# vertices with indices rwV0 and rwV1. This index
# can then be used to specify ink properties for the edge via RtToonGeoSetEdgeInkID.
#
# It is an error to ask for an edge that doesn't exist.
#
# This function is very expensive, should be called at export time only and therefore
# is only available on PC platforms
#
# \param toonGeo the \ref RpToonGeo
# \param rwV0 the first vertex index, corresponding to a remapped vertex from RtToonGeoGetVertexRemap
# \param rwV1 the 2nd vertex index, corresponding to a remapped vertex from RtToonGeoGetVertexRemap
# \return the edge index.
#
# \see RtToonGeoGetNumEdges
# \see RtToonGeoGetEdges
# \see RtToonGeoGetVertexRemap
# \see RpToonInkType
# \see RtToonGeoGetInkIDFromName
# \see RtToonGeoOptimizeEdgeInkIDs
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def RtToonGeoFindEdgeIndex(toonGeo, rwV0, rwV1):
        i: "RwUInt16" = None

        RWAPIFUNCTION(RWSTRING("RtToonGeoFindEdgeIndex"))
        RWASSERT(0 < _rpToonGlobals.module.numInstances)

        RWASSERT(toonGeo != 0)
        RWASSERT(rwV0 >= 0 and rwV0 < toonGeo.numVerts)
        RWASSERT(rwV1 >= 0 and rwV1 < toonGeo.numVerts)

        for i in range(0, toonGeo.numEdges):
            if (toonGeo.edges[i].v[0] == rwV0 and toonGeo.edges[i].v[1] == rwV1) or (toonGeo.edges[i].v[1] == rwV0 and toonGeo.edges[i].v[0] == rwV1):

                RWRETURN(i)

        RWASSERT(0 and "no matching edge found")

        RWRETURN(RPTOONEDGE_NONEIGHBOURFACE)

#
# \ingroup rttoongeo
# \ref RtToonGeoSetEdgeInkID is used to tag a particular \ref RpToonEdge with
# an \ref RpToonInkType and a \ref RpToonInk to use when rendering.
#
# You don't need to worry about this unless you're writing an exporter.
#
# Flagging edges arbitrarily is convienient for specifying edges in an art package,
# but very tedious for rendering. So when you've finished using \ref RtToonGeoSetEdgeInkID
# to change an \ref RpToonGeo's edge's inks, you MUST call \ref RtToonGeoOptimizeEdgeInkIDs
# to pack the changes into a format convientient for rendering.  This will reorder the
# edges, restrip all the meshes and possibly introduce new materials to accomodate
# multiple silhouette ink styles.
#
# In the case of worlds you should use \ref RtToonGeoSetEdgeInkID on all the world sectors,
# then call \ref RtToonWorldOptimize instead of \ref RtToonGeoOptimizeEdgeInkIDs when you've finished.
#
# \param toonGeo the \ref RpToonGeo
# \param edgeIndex the edge to identify
# \param type the \ref RpToonInkType to render this edge with
# \param inkID the ink ID, gotten from \ref RtToonGeoGetInkIDFromName, to render this edge with.
#
# \see RtToonGeoGetNumEdges
# \see RtToonGeoGetEdges
# \see RpToonInkType
# \see RtToonGeoGetInkIDFromName
# \see RtToonGeoOptimizeEdgeInkIDs
# \see RtToonWorldOptimize
#
# \return none.
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def RtToonGeoSetEdgeInkID(toonGeo, edgeIndex, type, inkID):
        RWAPIFUNCTION(RWSTRING("RtToonGeoSetEdgeInkID"))
        RWASSERT(0 < _rpToonGlobals.module.numInstances)

        RWASSERT(toonGeo)
        RWASSERT(edgeIndex < toonGeo.numEdges)
        RWASSERT(inkID >= 0 and inkID < toonGeo.inkIDCount )

        toonGeo.edgeInkIDs[edgeIndex].inkId[type] = inkID

        # We'll need to re-optimize the edges before rendering now
        toonGeo.edgeInkIDsOptimized = False

        RWRETURNVOID()

#
# \ingroup rttoongeo
# \ref RtToonGeoGetVertexRemap attempts to find unique edges on a mesh to minimize the number of edges
# that need to be tested and rendered.  Mesh rendering on the other hand dictates that
# vertices must be replicated where normals, UVs, colors, etc, are not shared.
# This function analyzes a set of RwV3d positions which may contain duplicates,
# and for each vertex puts the index of the first unique position in the vertexRemap.
# this gives a mapping of RenderWare geometry vertices to toon vertices, hence
# a toon edge can be identified by 2 RenderWare geometry vertex indices "remapped" off
# this array.
#
# This function is very expensive, should be called at export time only and therefore
# is only available on PC platforms
#
# \param toonGeo the \ref RpToonGeo
# \param positions a set of vertex positions to analyze
# \param vertexRemap an array of RwInt32s (one for each vertex) to hold the result.
#
# \see RtToonGeoGetNumEdges
# \see RtToonGeoGetEdges
# \see RtToonGeoFindEdgeIndex
# \see RpToonInkType
# \see RtToonGeoGetInkIDFromName
# \see RtToonGeoOptimizeEdgeInkIDs
# \see RtToonGeoFindEdgeIndex
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    def RtToonGeoGetVertexRemap(toonGeo, positions, vertexRemap):
        RWAPIFUNCTION(RWSTRING("RtToonGeoGetVertexRemap"))
        RWASSERT(0 < _rpToonGlobals.module.numInstances)

        numTris = toonGeo.numTriangles,
        numVerts = toonGeo.numVerts

        rawTris = toonGeo.triangles
        list tempTris(numTris)
        tris = &tempTris[0]
        memcpy(tris, rawTris, len(rpToonTriangle) * numTris)

        #
        # Find vertices that have same position but different indices
        # (possibly replicated because of different UVs, smoothing groups, materials, tristripper artifacts, dodgy meshing,  Replace any such reference in the triangle list to just one of that set so adjacency info for edges doesn't end up thinking tri doesn't have neighbours when it really does.
        RemapTriangleIndices(numTris, tris, numVerts, positions, vertexRemap); RWRETURNVOID(); } /** * \ingroup rttoongeo * \ref RtToonGeoGetInkIDFromName is used to get from an ink name an RwInt32 identifying * that ink uniquely for self \ref RpToonGeo. If the \ref RpToonGeo doesn't have an * ID for that name already, it will make a new one and note the ink name.  Otherwise it * will return the existing ID.  This ID can then be used to specify per edge which ink * style an edge is meant to use with \ref RtToonGeoSetEdgeInkID. * * It's done self way because each edge needs to reference an ink, but names are too long * to store efficiently, pointers don't stream well, and it's assumed that you need only * a few inks per object anyway. * * You don't need to worry about this unless you're writing an exporter. * * \param toonGeo the \ref RpToonGeo * \param inkName the name of the \ref RpToonInk to identify * * \return an RwInt32 indentifying self ink name with respect to self \ref RpToonGeo * * \see RtToonGeoSetEdgeInkID */ extern "C" RwInt32 RtToonGeoGetInkIDFromName(RpToonGeo *toonGeo, const RwChar *inkName) { RwInt32 inkId = -1, i; rpToonInkID *oldInkIDs; RpToonInk **oldInks; RWAPIFUNCTION(RWSTRING("RtToonGeoGetInkIDFromName")); RWASSERT(0 < _rpToonGlobals.module.numInstances); /* have we got it already ? Starting searching after default silhouette ink ID because we need something to uniquely identify crease edges as distinct from silhouette edges see RtToonGeoOptimizeEdgeInkIDs() */ for (i=RPTOON_INKTYPE_CREASE; i<toonGeo.inkIDCount; i += 1) { if (strncmp(inkName, toonGeo.inkIDList[i].name, rwTEXTUREBASENAMELENGTH - 1) == 0) { RWRETURN(i); } } /* nope grow some space for it */ oldInkIDs = toonGeo.inkIDList; toonGeo.inkIDList = RwMalloc( len(rpToonInkID) * (toonGeo.inkIDCount + 1), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT ); RWASSERT(toonGeo.inkIDList != 0 and "RwMalloc failed"); if (oldInkIDs) { memcpy(toonGeo.inkIDList, oldInkIDs, len(rpToonInkID) * toonGeo.inkIDCount ); RwFree(oldInkIDs); } /* also grow space for ink list */ oldInks = toonGeo.inks; toonGeo.inks = RwMalloc( len(RpToonInk *) * (toonGeo.inkIDCount + 1), rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT ); RWASSERT(toonGeo.inks != 0 and "RwMalloc failed"); if (oldInks) { memcpy(toonGeo.inks, oldInks, len(RpToonInk *) * toonGeo.inkIDCount ); RwFree(oldInks); } inkId = toonGeo.inkIDCount; toonGeo.inkIDCount += 1; RWASSERT((toonGeo.inkIDCount < 256) and "Thats a lot of inks, is it worth the extra memory?"); /* copy ink ID into slot */ rwstrncpy(toonGeo.inkIDList[inkId].name, inkName, rwTEXTUREBASENAMELENGTH - 1); /* we don't have an ink instance yet, so make it null */ toonGeo.inks[inkId] = 0; RWRETURN(inkId); } /** * \ingroup rttoon * \ref RtToonGeometryCreateToonGeo creates an RpToonGeo with edge and * connectivity information derived from the input RpGeometry, and stores it in * geometry. Creating self information is an expensive memory intensive process * which is best done at export time and then streamed for use on consoles. On non-PC platforms * the connectivity information will not be created and attempts to use it will fail. * * \param geometry A pointer to the source geometry. * \param generateCreaseEdgesFromSmoothingGroups Toon geometry will determine * "crease" edges which are always drawn from the smoothing group boundaries on * the source geometry. This parameter is ignored if the source geometry has no * vertex normals defined. * * \return A pointer to toon geometry if sucessful, or None if a memory allocation * failed. * * \see RtToonWorldSectorCreateToonGeo * */ extern "C" RpToonGeo * RtToonGeometryCreateToonGeo(RpGeometry *geometry,
        RwBool generateCreaseEdgesFromSmoothingGroups)
            RwInt32 numVerts, numTriangles, i, j
            triangles: "RpTriangle" = None
            toonGeo: "RpToonGeo" = None
            const RwV3d *vertexNormals, *positions
            morph: "RpMorphTarget" = None

            RWAPIFUNCTION(RWSTRING("RtToonGeometryCreateToonGeo"))
            RWASSERT(0 < _rpToonGlobals.module.numInstances)

            RWASSERT(geometry != 0)

            toonGeo = *RPTOONGEOMETRYGETDATA(geometry)
            RWASSERT((toonGeo == None) and "Geometry already has a toon geometry!")

            numVerts = RpGeometryGetNumVertices(geometry)
            numTriangles = RpGeometryGetNumTriangles(geometry)

            toonGeo = _rpToonGeoInit( numVerts, numTriangles )

            if not toonGeo:
                RWRETURN(0)

            *RPTOONGEOMETRYGETDATA(geometry) = toonGeo

            # copy in geometry triangle data
            triangles = RpGeometryGetTriangles(geometry)
            RWASSERT(triangles and "geometry has no triangles!")

            for i in range(0, numTriangles):
                for j in range(0, 3):
                    toonGeo.triangles[i].vertIndex[j] = triangles[i].vertIndex[j]

            #
            # Should be okay for skinning/morphing because we only use these for
            # figuring out smoothing groups and extrusion normals
            morph = RpGeometryGetMorphTarget(geometry,0)
            RWASSERT(morph != 0)

            positions = RpMorphTargetGetVertices( morph )
            RWASSERT(positions != 0)

            vertexNormals = RpMorphTargetGetVertexNormals( morph )

            _rpToonCreateEdgeInfo( toonGeo, positions, vertexNormals, generateCreaseEdgesFromSmoothingGroups)

            toonGeo.parentGeometry = geometry

            RWRETURN(toonGeo)

        #
        # \ingroup rttoon
        # \ref RtToonWorldSectorCreateToonGeo creates an \ref RpToonGeo with edge and
        # connectivity information derived from the input \ref RpWorldSector, and stores it in
        # sector.  Creating this information is an expensive memory intensive process
        # which is best done at export time and then streamed for use on consoles.  On non-PC platforms
        # the connectivity information will not be created and attempts to use it will fail.
        #
        # \param sector  A pointer to the source sector.
        # \param generateCreaseEdgesFromSmoothingGroups   Toon geometry will determine
        # "crease" edges which are always drawn from the smoothing group boundaries on
        # the source sector.  This parameter is ignored if the source sector has no
        # vertex normals defined.
        #
        # \return A pointer to toon geometry if sucessful, or NULL if a memory allocation
        # failed.
        #
        # \see RtToonGeometryCreateToonGeo
        #
        if True:  # extern "C" (python is written in C, so this is basically a no-op)
            def RtToonWorldSectorCreateToonGeo(sector, generateCreaseEdgesFromSmoothingGroups):
                toonGeo: "RpToonGeo" = None
                RwInt32 numVerts, numTriangles, i, j
                vertexNormals = 0

                RWAPIFUNCTION(RWSTRING("RtToonWorldSectorCreateToonGeo"))
                RWASSERT(0 < _rpToonGlobals.module.numInstances)

                RWASSERT( sector != None )

                toonGeo = *RPTOONSECTORGETDATA(sector)
                RWASSERT((toonGeo == None) and "Sector already has a toon geometry!")

                numVerts = RpWorldSectorGetNumVertices(sector)
                numTriangles = RpWorldSectorGetNumTriangles(sector)

                toonGeo = _rpToonGeoInit( numVerts, numTriangles )

                if not toonGeo:
                    RWRETURN(0)

                *RPTOONSECTORGETDATA(sector) = toonGeo

                # copy in sector triangle data
                if numTriangles:
                    RWASSERT(sector.triangles and "world sector doesn't have polys... doh!")

                    for i in range(0, numTriangles):
                        for j in range(0, 3):
                            toonGeo.triangles[i].vertIndex[j] = sector.triangles[i].vertIndex[j]

                # unpack vertex normals to find smoothing groups
                if sector.normals and generateCreaseEdgesFromSmoothingGroups:
                    vertexNormals = RwMalloc( len( RwV3d ) * numVerts, rwID_TOONPLUGIN | rwMEMHINTDUR_FUNCTION)
                    RWASSERT(vertexNormals and "RwMalloc failed" )

                    for i in range(0, numVerts):
                        RPV3DFROMVERTEXNORMAL(vertexNormals[i], sector.normals[i])

                _rpToonCreateEdgeInfo( toonGeo, sector.vertices, vertexNormals, generateCreaseEdgesFromSmoothingGroups)

                if vertexNormals:
                    RwFree(vertexNormals)

                toonGeo.parentWorldSector = sector

                RWRETURN(toonGeo)

        @dataclass  # was a struct
        class _rpToonEdgeRemap:
            self.edgeIndex: "rpToonEdgeIndex" = None
            self.sortKey: "RwInt32" = None

        #
        # EdgeRemapCompare
        int: "static" = None
        def EdgeRemapCompare(pA, pB):
            erA = pA

            erB = pB
            RWFUNCTION(RWSTRING("EdgeRemapCompare"))


            RWRETURN( erA.sortKey - erB.sortKey )

        MaterialClonedFromMaterialMap = dict

        SortTriangle = struct SortTriangle
        @dataclass  # was a struct
        class SortTriangle:
            self.originalIndex: "RwInt32" = None
            self.material: "RpMaterial" = None

        #
        # SortPolygons
        int: "static" = None
        def SortPolygons(pA, pB):
            #
            # (copy pasted and modified ever so slightly from world/bameshop.c
            # - won't it be fun to keep these in synch if it ever changes.
            # See also tool/rtvcat.cpp)

            transBIT = 16, rastBIT = 8, pipeBIT = 4, texBIT = 2, matBIT = 1

            mtpA = *(const SortTriangle * const *) pA
            mtpB = *(const SortTriangle * const *) pB

            materialA = mtpA.material
            materialB = mtpB.material

            rasterA = None
            rasterB = None
            pipelineA = None
            pipelineB = None
            textureA = None
            textureB = None

            # IMO use UInts for bitfields! Sign bits are nothing but trouble...
            orderA = 0
            orderB = 0

            RWFUNCTION(RWSTRING("SortPolygons"))

            # Easy case first
            if materialA == materialB:
                RWRETURN(0)

            # We sort on:
            # transparency > raster > pipeline > texture
            #
            # Transparency is required for correct alpha render ordering.
            # Raster upload is the greatest cost.
            # Pipeline swap might be a significant cost - vector code upload, CPU-side code cache miss
            # Texture state changes might also hurt even with the same raster. (?)
            RasterHasAlpha = lambda _type: None
            ( ((_type) == rwRASTERFORMAT1555) or \ ((_type) == rwRASTERFORMAT4444) or \ ((_type) == rwRASTERFORMAT8888) )

            if materialA:
                # Place transparent materials after non transparent ones
                if materialA.texture:
                    textureA = materialA.texture
                    rasterA = RwTextureGetRaster(textureA)

                    if RasterHasAlpha (RwRasterGetFormat(rasterA) & rwRASTERFORMATPIXELFORMATMASK):
                        orderA |= transBIT

                if materialA.color.alpha != 0xff:
                    orderA |= transBIT

                pipelineA = materialA.pipeline

            if materialB:
                # Place transparent materials after non transparent ones
                if materialB.texture:
                    textureB = materialB.texture
                    rasterB = RwTextureGetRaster(textureB)

                    if RasterHasAlpha (RwRasterGetFormat(rasterB) & rwRASTERFORMATPIXELFORMATMASK):
                        orderB |= transBIT

                if materialB.color.alpha != 0xff:
                    orderB |= transBIT

                pipelineB = materialB.pipeline

            orderA |= (rasterA > rasterB) ? rastBIT : 0
            orderB |= (rasterA < rasterB) ? rastBIT : 0

            orderA |= (pipelineA > pipelineB) ? pipeBIT : 0
            orderB |= (pipelineA < pipelineB) ? pipeBIT : 0

            orderA |= (textureA > textureB) ? texBIT : 0
            orderB |= (textureA < textureB) ? texBIT : 0

            orderA |= (materialA > materialB) ? matBIT : 0
            orderB |= (materialA < materialB) ? matBIT : 0

            RWRETURN(orderA - orderB)

        SortTriangleVec = list

        #
        # ToonGeoPostStripifyTriangleFixUp
        void: "static" = None
        def ToonGeoPostStripifyTriangleFixUp(geo, sortTriangleVec):
            # triangles could have been reordered by adding new materials & re stripping
            # need to fix up dependent data without destroying edge info... arghghghghg
            # at least we don't have to write a version for MAX and a separate version for MAYA.

            # build mapping of old positions to new positions, better match what tristripper did
            triangleIndex: "RwInt32" = None
            SortTrianglePtrVec = list
            SortTrianglePtrVec sortTrianglePtrVec(sortTriangleVec.size())

            RWFUNCTION(RWSTRING("ToonGeoPostStripifyTriangleFixUp"))


            for triangleIndex in range(0, sortTriangleVec.size()):
                sortTrianglePtrVec[triangleIndex] = sortTriangleVec[triangleIndex]
            qsort(sortTrianglePtrVec[0], sortTrianglePtrVec.size(), len(SortTriangle *), SortPolygons)

            # face normals, edge wings & triangle data needs fixing

            # fix the wings
            OldIndexToNewIndexVec = list
            OldIndexToNewIndexVec oldIndexToNewIndexVec(geo.numTriangles)

            for triangleIndex in range(0, geo.numTriangles):
                oldIndex = sortTrianglePtrVec[triangleIndex].originalIndex

                oldIndexToNewIndexVec[oldIndex] = triangleIndex

            for edgeIndex in range(0, geo.numEdges):
                for face in range(0, 2):
                    oldFaceIndex = geo.edges[edgeIndex].face[face]

                    if oldFaceIndex != RPTOONEDGE_NONEIGHBOURFACE:
                        geo.edges[edgeIndex].face[face] = oldIndexToNewIndexVec[ oldFaceIndex ]

            # fix the triangle data & face normals
            FaceNormalVec = list
            FaceNormalVec faceNormalVec(geo.numTriangles)
            std.copy(geo.faceNormals[0], geo.faceNormals[geo.numTriangles], faceNormalVec.begin())

            ToonTriangleVec = list
            ToonTriangleVec toonTriangleVec(geo.numTriangles)
            std.copy(geo.triangles[0], geo.triangles[geo.numTriangles], toonTriangleVec.begin())

            for triangleIndex in range(0, geo.numTriangles):
                oldTriangleIndex = sortTrianglePtrVec[triangleIndex].originalIndex
                geo.faceNormals[triangleIndex] = faceNormalVec[oldTriangleIndex]
                geo.triangles[triangleIndex] = toonTriangleVec[oldTriangleIndex]

            RWRETURNVOID()

        UNASSIGNED_MATERIAL_SILHOUETTE_INK = (255)

        MaterialSet = set

        #
        # InitMaterialSilhouetteInkIDs
        static RpMaterial *
        def InitMaterialSilhouetteInkIDs(material, data):
            RWFUNCTION(RWSTRING("InitMaterialSilhouetteInkIDs"))

            toonMat = *RPTOONMATERIALGETDATA(material)

            # if no toon material, create default one
            if not toonMat:
                toonMat = RpToonMaterialCreate()
                RWASSERT(toonMat)
                *RPTOONMATERIALGETDATA(material) = toonMat

            toonMat.silhouetteInkID = UNASSIGNED_MATERIAL_SILHOUETTE_INK

            materialSet = data
            materialSet.insert(material)

            RWRETURN( material )

        #
        # DetermineDominantSilhouetteInkForTriangle
        rpToonGeoInkIndex: "static" = None
        def DetermineDominantSilhouetteInkForTriangle(toonGeo, triangleIndex, vertexIndexRemap):
            # get the inks for each edge of triangle from toon info
            sideInk = [None] * 3  # was rpToonGeoInkIndex[3]
            RWFUNCTION(RWSTRING("DetermineDominantSilhouetteInkForTriangle"))

            for side in range(0, 3):
                toonTriangle = &toonGeo.triangles[triangleIndex]

                rpToonEdgeIndex edgeIndex =
                RtToonGeoFindEdgeIndex(toonGeo, vertexIndexRemap[toonTriangle.vertIndex[side]], vertexIndexRemap[toonTriangle.vertIndex[(side+1)%3]])

                if RPTOONEDGE_NONEIGHBOURFACE != edgeIndex:
                    sideInk[side] = toonGeo.edgeInkIDs[edgeIndex].inkId[RPTOON_INKTYPE_SILHOUETTE]
                else:
                    sideInk[side] = 0

            # 2 out of 3 ain't bad
            if (sideInk[0] == sideInk[1]) or (sideInk[0] == sideInk[2]):
                RWRETURN( sideInk[0] )
            if sideInk[1] == sideInk[2]:
                RWRETURN( sideInk[1] )

            # they're all different - pick arbitrarily
            RWRETURN( sideInk[0] )

        #
        # _rpToonRepartitionMeshBySilhouetteInks
        if True:  # extern "C" (python is written in C, so this is basically a no-op)
            _rpToonRepartitionMeshBySilhouetteInks(RpGeometry *geometry)
            RWFUNCTION(RWSTRING("_rpToonRepartitionMeshBySilhouetteInks"))

            materialSet: "MaterialSet" = None
            RpGeometryForAllMaterials(geometry, InitMaterialSilhouetteInkIDs, (void *)&materialSet )
            materialClonedFromMaterialMap: "MaterialClonedFromMaterialMap" = None

            toonGeo = RpToonGeometryGetToonGeo(geometry)

            VertexRemapVec = list
            VertexRemapVec vertexRemapVec(RpGeometryGetNumVertices(geometry))
            RtToonGeoGetVertexRemap(toonGeo, RpMorphTargetGetVertices(RpGeometryGetMorphTarget(geometry, 0)), vertexRemapVec[0])

            RpGeometryLock(geometry, rpGEOMETRYLOCKPOLYGONS)

            # for each triangle
            numTriangles = RpGeometryGetNumTriangles(geometry)
            triangles = RpGeometryGetTriangles(geometry)

            triangleIndex: "RwInt32" = None
            for triangleIndex in range(0, numTriangles):
                # decide "dominant" silhouette ink on triangle
                dominantInkIndex = DetermineDominantSilhouetteInkForTriangle(toonGeo, triangleIndex, vertexRemapVec[0])

                trianglesOriginalMaterial = RpGeometryTriangleGetMaterial(geometry, triangles[triangleIndex])
                toonMat = *RPTOONMATERIALGETDATA(trianglesOriginalMaterial)

                RWASSERT(toonMat != 0)

                # if the triangle's material has no ink associated, associate dominant ink
                if toonMat.silhouetteInkID == UNASSIGNED_MATERIAL_SILHOUETTE_INK:
                    toonMat.silhouetteInkID = dominantInkIndex
                # else if the triangle's material's ink doesn't match the dominant one,
                elif toonMat.silhouetteInkID != dominantInkIndex:
                    # try and find another material with the matching ink to re-use,
                    matchingMaterial = None
                    for t in :iterator matIt = materialSet.begin(); matIt != materialSet.end(); matIt += 1:
                        candidateMatchingMaterial = *matIt
                        candidateMatchingToonMat = *RPTOONMATERIALGETDATA(candidateMatchingMaterial)
                        RWASSERT(candidateMatchingToonMat)
                        if candidateMatchingToonMat.silhouetteInkID == dominantInkIndex:
                            # and came from same original material!!!
                            cloneIt: "MaterialClonedFromMaterialMap.iterator" = None
                            = materialClonedFromMaterialMap.find(candidateMatchingMaterial)

                            if ((cloneIt == materialClonedFromMaterialMap.end()) and /* not a clone */ (candidateMatchingMaterial == trianglesOriginalMaterial)) or (cloneIt.second == trianglesOriginalMaterial):
                                /* or cloned from same mat */
                                matchingMaterial = candidateMatchingMaterial
                                break

                    # otherwise we'll have to make a new material.
                    if not matchingMaterial:
                        matchingMaterial = RpMaterialClone( trianglesOriginalMaterial )
                        matchingMaterialToonMat = *RPTOONMATERIALGETDATA(matchingMaterial)
                        matchingMaterialToonMat.silhouetteInkID = dominantInkIndex
                        materialSet.insert(matchingMaterial)
                        materialClonedFromMaterialMap[matchingMaterial] = trianglesOriginalMaterial

                    # point the triangle at the nice material
                    RpGeometryTriangleSetMaterial(geometry, triangles[triangleIndex], matchingMaterial )
                # (else triangle's got a material with matching ink already, nothing to do)

            # save the original triangle order so we can resort it and fix dependent data
            SortTriangleVec sortTriangleVec(toonGeo.numTriangles)
            for triangleIndex in range(0, toonGeo.numTriangles):
                sortTriangleVec[triangleIndex].originalIndex = triangleIndex
                sortTriangleVec[triangleIndex].material = RpGeometryTriangleGetMaterial(geometry, triangles[triangleIndex])

            # resort the triangles by material & rebuild the tristips
            RpGeometryUnlock(geometry)

            # triangles might be reordered - we have to rebuild dependent data now.
            ToonGeoPostStripifyTriangleFixUp(toonGeo, sortTriangleVec)

            # save the association of materials + silhouette inks

            RWRETURNVOID()

        #
        # \ingroup rttoongeo
        # \ref RtToonGeoOptimizeEdgeInkIDs is used to convert
        # an \ref RpGeometry's \ref RpToonGeo to a rendering
        # - optimal format after \ref RtToonGeoSetEdgeInkID is
        # used to tag edges with inks.
        #
        # This function is very expensive, should be called at
        # export time only and therefore is only available on PC platforms
        #
        # \param toonGeo the \ref RpToonGeo
        # \return a pointer to the \ref RpToonGeo on success
        # or NULL if an error occurred.
        # \see RtToonGeoGetNumEdges
        # \see RtToonGeoGetEdges
        # \see RpToonInkType
        # \see RtToonGeoGetInkIDFromName
        # \see RtToonWorldOptimize
        if True:  # extern "C" (python is written in C, so this is basically a no-op)
            def RtToonGeoOptimizeEdgeInkIDs(toonGeo):
                _rpToonEdgeRemap *remap, *invRemap
                newEdges: "RpToonEdge" = None
                newEdgeInkIDs: "rpToonEdgeInkID" = None
                i: "rpToonEdgeIndex" = None
                RwInt32 f, v

                RWAPIFUNCTION(RWSTRING("RtToonGeoOptimizeEdgeInkIDs"))
                RWASSERT(0 < _rpToonGlobals.module.numInstances)
                RWASSERT(toonGeo)

                #
                # Sort all the non-silhoutte edge ids into a contiguous block for reasonably quick rendering
                # later (or at least until we build a separate geometry for them)
                remap = RwMalloc( len(_rpToonEdgeRemap) * toonGeo.numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_FUNCTION)
                RWASSERT(remap and "RwMalloc failed")
                if not remap:
                    RWRETURN(0)

                invRemap = RwMalloc( len(_rpToonEdgeRemap) * toonGeo.numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_FUNCTION )
                RWASSERT(invRemap and "RwMalloc failed")
                if not invRemap:
                    RWRETURN(0)

                # look up new index, get old index
                toonGeo.numCreaseEdges = 0

                for i in range(0, toonGeo.numEdges):
                    remap[i].edgeIndex = i
                    remap[i].sortKey = toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_CREASE]

                    REALLY_HUGE_SORT_KEY = 100000

                    RWASSERT(remap[i].sortKey < REALLY_HUGE_SORT_KEY)

                    # Make sure edges that aren't supposed to be drawn go at the back
                    if remap[i].sortKey == RPTOON_INKTYPE_SILHOUETTE:
                        remap[i].sortKey = REALLY_HUGE_SORT_KEY
                    else:
                        toonGeo.numCreaseEdges += 1

                qsort(remap, toonGeo.numEdges, len(_rpToonEdgeRemap), EdgeRemapCompare )

                for i in range(0, toonGeo.numEdges):
                    # look up old index, get new index
                    invRemap[remap[i].edgeIndex].edgeIndex = i

                #
                # Now remapify all the edges
                newEdges = RwMalloc( len(RpToonEdge) * toonGeo.numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT )
                RWASSERT( newEdges and "RwMalloc failed")
                if not newEdges:
                    RWRETURN(0)

                newEdgeInkIDs = RwMalloc( len(rpToonEdgeInkID) * toonGeo.numEdges, rwID_TOONPLUGIN | rwMEMHINTDUR_EVENT )
                RWASSERT(newEdgeInkIDs and "RwMalloc failed" )
                if not newEdgeInkIDs:
                    RWRETURN(0)

                for i in range(0, toonGeo.numEdges):
                    # remap the edge data
                    newEdges[i] = toonGeo.edges[remap[i].edgeIndex]

                    # remap the edge wings too
                    for f in range(0, 2):
                        for v in range(0, 2):
                            edge = newEdges[i].edgefv[f][v]

                            if edge != noNextEdge:
                                edge = invRemap[edge].edgeIndex

                            newEdges[i].edgefv[f][v] = edge

                    # and remap edge IDs
                    newEdgeInkIDs[i] = toonGeo.edgeInkIDs[remap[i].edgeIndex]

                RwFree(toonGeo.edges)
                toonGeo.edges = newEdges
                RwFree(toonGeo.edgeInkIDs)
                toonGeo.edgeInkIDs = newEdgeInkIDs
                RwFree(invRemap)
                RwFree(remap)

                #
                # For PS2 we'll need to reorganize meshes into sub meshes where the silhoutte ink changes.
                if toonGeo.parentGeometry:
                    _rpToonRepartitionMeshBySilhouetteInks( toonGeo.parentGeometry )
                # else worlds have to be done with a special API call because whole world must be done at once.

                # edgeInkIDs are optimized until someone messes them up
                toonGeo.edgeInkIDsOptimized = True

                RWRETURN(toonGeo)

        # gonna use a vector this time because I don't want to disturb the order of existing materials if possible
        MaterialVec = list

        UNASSIGNED_SECTOR = (1<<20)
        s_sectorIndex = 0

        #
        # SectorAndInkID
        RwInt32
        def SectorAndInkID(sectorIndex, inkIndex):
            RWFUNCTION(RWSTRING("SectorAndInkID"))

            RWRETURN((sectorIndex << 8) | inkIndex)

        # #if 0
        #
        # GetInkIDFromPackedSectorAndInkID
        RwInt32
        def GetInkIDFromPackedSectorAndInkID(packed):
            RWFUNCTION(RWSTRING("GetInkIDFromPackedSectorAndInkID"))

            RWRETURN(packed & 0xff)
        # #endif /* 0 */

        #
        # RepartitionSectorBySilhouetteInks
        static RpWorldSector *
        def RepartitionSectorBySilhouetteInks(sector, data):
            RWFUNCTION(RWSTRING("RepartitionSectorBySilhouetteInks"))

            RWASSERT((sector.matListWindowBase == 0) and "TO DO: fix up triangle material indices to cope with this case, or kill matListWindowBase")

            materialClonedFromMaterialMap = data

            world = RpWorldSectorGetWorld(sector)
            s_sectorIndex += 1
            RWASSERT(s_sectorIndex < UNASSIGNED_SECTOR)

            # if its a space filling sector, then nothing to do
            numTriangles = sector.numTriangles
            if numTriangles == 0:
                RWRETURN(sector)

            toonGeo = RpToonWorldSectorGetToonGeo(sector)

            VertexRemapVec = list
            VertexRemapVec vertexRemapVec(RpWorldSectorGetNumVertices(sector))
            RtToonGeoGetVertexRemap(toonGeo, sector.vertices, vertexRemapVec[0])

            # for each triangle
            triangles = sector.triangles
            for triangleIndex in range(0, numTriangles):
                # decide "dominant" silhouette ink on triangle
                dominantInkIndex = DetermineDominantSilhouetteInkForTriangle(toonGeo, triangleIndex, vertexRemapVec[0])

                # fetch current material
                matList = &world.matList
                matIndex = triangles[triangleIndex].matIndex + sector.matListWindowBase
                trianglesOriginalMaterial = _rpMaterialListGetMaterial(matList, matIndex)
                thisSectorAndInkID = SectorAndInkID(s_sectorIndex, dominantInkIndex)
                toonMat = *RPTOONMATERIALGETDATA(trianglesOriginalMaterial)
                RWASSERT(toonMat != 0)

                # #if (0)
                RwInt32 matInkIndex =
                GetInkIDFromPackedSectorAndInkID(toonMat.silhouetteInkID)
                RwInt32 matSectorIndex =
                GetInkIDFromPackedSectorAndInkID(toonMat.silhouetteInkID)
                # #endif /* (0) */


                # if the triangle's material has no ink associated, associate dominant ink
                if toonMat.silhouetteInkID == SectorAndInkID(UNASSIGNED_SECTOR, UNASSIGNED_MATERIAL_SILHOUETTE_INK):
                    toonMat.silhouetteInkID = thisSectorAndInkID
                # else if the triangle's material's ink doesn't match the dominant one,
                elif toonMat.silhouetteInkID != thisSectorAndInkID:
                    # try and find another material with the matching ink to re-use,
                    matchingMaterial = None
                    matchingMaterialMatListIndex = -1
                    for matListIndex in range(0, matList.numMaterials):
                        candidateMatchingMaterial = matList.materials[matListIndex]
                        candidateMatchingToonMat = *RPTOONMATERIALGETDATA(candidateMatchingMaterial)
                        RWASSERT(candidateMatchingToonMat)
                        if candidateMatchingToonMat.silhouetteInkID == thisSectorAndInkID:
                            # and came from same original material!!!
                            cloneIt: "MaterialClonedFromMaterialMap.iterator" = None
                            = materialClonedFromMaterialMap.find(candidateMatchingMaterial)

                            if ((cloneIt == materialClonedFromMaterialMap.end()) and /* not a clone */ (candidateMatchingMaterial == trianglesOriginalMaterial)) or (cloneIt.second == trianglesOriginalMaterial):
                                /* or cloned from same mat */
                                matchingMaterial = candidateMatchingMaterial
                                matchingMaterialMatListIndex = matListIndex
                                break

                    # otherwise we'll have to make a new material.
                    if not matchingMaterial:
                        matchingMaterial = RpMaterialClone( trianglesOriginalMaterial )
                        matchingMaterialToonMat = *RPTOONMATERIALGETDATA(matchingMaterial)
                        RWASSERT(matchingMaterialToonMat)
                        matchingMaterialToonMat.silhouetteInkID = thisSectorAndInkID
                        matchingMaterialMatListIndex = _rpMaterialListAppendMaterial(matList, matchingMaterial)
                        (*materialClonedFromMaterialMap)[matchingMaterial] = trianglesOriginalMaterial

                    # point the triangle at the nice material
                    triangles[triangleIndex].matIndex = matchingMaterialMatListIndex
                # (else triangle's got a material with matching ink already, nothing to do)

            RWRETURN(sector)

        SectorSortTriangleVec = list

        #
        # NoteSectorTriangleOrder
        static RpWorldSector *
        def NoteSectorTriangleOrder(sector, data):
            numTriangles = sector.numTriangles

            RWFUNCTION(RWSTRING("NoteSectorTriangleOrder"))

            if numTriangles == 0:
                RWRETURN( sector )

            sectorSortTriangleVec = data
            sortTriangleVec = SortTriangleVec(numTriangles)
            sectorSortTriangleVec.push_back(sortTriangleVec)

            world = RpWorldSectorGetWorld(sector)
            matList = &world.matList

            triangles = sector.triangles
            for triangleIndex in range(0, numTriangles):
                (*sortTriangleVec)[triangleIndex].originalIndex = triangleIndex

                matIndex = triangles[triangleIndex].matIndex + sector.matListWindowBase
                material = _rpMaterialListGetMaterial(matList, matIndex)
                (*sortTriangleVec)[triangleIndex].material = material

            RWRETURN( sector )

        @dataclass  # was a struct
        class PostStripifySectorFixupData:
            self.m_sectorIndex: "RwInt32" = None

            self.m_sectorSectorSortTriangleData: "SectorSortTriangleVec" = None

            def __init__(self, sectorSectorSortTriangleData):
                super().__init__()  # was a C++ initializer list: m_sectorIndex(0), m_sectorSectorSortTriangleData(sectorSectorSortTriangleData)

            #
            # PostStripifySectorFixup
            static RpWorldSector *
        def PostStripifySectorFixup(sector, data):
            numTriangles = sector.numTriangles

            RWFUNCTION(RWSTRING("PostStripifySectorFixup"))

            if numTriangles == 0:
                RWRETURN( sector )

            pssfd = data
            SortTriangleVec *sortTriangleVec =
            pssfd.m_sectorSectorSortTriangleData[pssfd.m_sectorIndex]

            toonGeo = RpToonWorldSectorGetToonGeo(sector)

            ToonGeoPostStripifyTriangleFixUp(toonGeo, *sortTriangleVec )

            del sortTriangleVec
            pssfd.m_sectorIndex += 1

            RWRETURN( sector )

        #
        # \ingroup rttoon
        # \ref RtToonWorldOptimize is used to convert ALL of an \ref RpWorld's
        # \ref RpWorldSector's \ref RpToonGeo s to a rendering
        # - optimal format after \ref RtToonGeoSetEdgeInkID is used to tag edges with inks.
        #
        # This function is very expensive, should be called at export time only and therefore
        # is only available on PC platforms
        #
        # \param world the world to optimize
        #
        # \see RtToonGeoGetNumEdges
        # \see RtToonGeoGetEdges
        # \see RpToonInkType
        # \see RtToonGeoGetInkIDFromName
        # \see RtToonGeoOptimizeEdgeInkIDs
        if True:  # extern "C" (python is written in C, so this is basically a no-op)
            def RtToonWorldOptimize(world):
                # Repartition all meshes by silhouette inks

                RWAPIFUNCTION(RWSTRING("RtToonWorldOptimize"))

                RpWorldLock(world)

                # make all toon mats initially unused
                materialIndex: "RwInt32" = None
                for materialIndex in range(0, world.matList.numMaterials):
                    materialPtr = world.matList.materials[materialIndex]
                    toonMat = *RPTOONMATERIALGETDATA(materialPtr)

                    # if no toon material, create default one
                    if not toonMat:
                        toonMat = RpToonMaterialCreate()
                        RWASSERT(toonMat)
                        *RPTOONMATERIALGETDATA(materialPtr) = toonMat

                    toonMat.silhouetteInkID = SectorAndInkID(UNASSIGNED_SECTOR, UNASSIGNED_MATERIAL_SILHOUETTE_INK)

                # add new materials/rearrange triangle material pointers as necessary
                s_sectorIndex = 0
                materialClonedFromMaterialMap: "MaterialClonedFromMaterialMap" = None
                RpWorldForAllWorldSectors(world, RepartitionSectorBySilhouetteInks, (void *)&materialClonedFromMaterialMap)

                # remove the sector IDs from the toon materials, ink index is relative to the toon geometry.
                for materialIndex in range(0, world.matList.numMaterials):
                    materialPtr = world.matList.materials[materialIndex]
                    toonMat = *RPTOONMATERIALGETDATA(materialPtr)
                    RWASSERT(toonMat != 0)
                    toonMat.silhouetteInkID &= 0xff

                # note original orders of triangles in sectors so we can rebuild dependent data
                sectorSortTriangleVec: "SectorSortTriangleVec" = None
                RpWorldForAllWorldSectors(world, NoteSectorTriangleOrder, (void *)&sectorSortTriangleVec)

                # restripify all the sectors with new materials
                RpWorldUnlock(world)

                # fix up all sectors toon geometries
                PostStripifySectorFixupData pssfd(sectorSortTriangleVec)
                RpWorldForAllWorldSectors(world, PostStripifySectorFixup, (void *)&pssfd )

                RWRETURNVOID()
