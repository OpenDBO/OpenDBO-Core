# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgcond/rtgcond.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rtgcond/rtgcond.c` (3190 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# \ingroup rtgcond
# \page rtgcondoverview RtGCond Toolkit Overview
#
# \par Requirements
# \li \b Headers: rwcore.h, rtgcond.h
# \li \b Libraries: rwcore, rpworld, rtgcond, rtwing
# \li \b Plugin \b attachments: \ref RpWorldPluginAttach,
# \subsection gcondoverview Overview
#
# The functions in this toolkit allow geometric (vertex and polygon)
# and attribute (uvs, prelights, etc.) operations in a simple and
# independent manner. Some of the functions make heavy use of the
# winged/half-edge edge data structure (\ref rtwingoverview)
# for the sake of efficiency.


#
# Includes
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rtgcond import *  # noqa: F403 (it is fine)
from rtwing import *  # noqa: F403 (it is fine)


#
# Defines
RWMIN = lambda a,b: (((a) < (b)) ? (a) : (b))
RWMAX = lambda a,b: (((a) > (b)) ? (a) : (b))

#
# Locals
conditioningPipeline = None
GCParams: "RtGCondParameters" = None
GCUserDataCallBacks = [  # initializer list, now a list
    None,
    None,
    None,
    None,
    None,
    ]

GCondMaterialDataOffset = 0

#
# Static data structures
TreePartition = struct TreePartition
@dataclass  # was a struct
class TreePartition:
    # For vertex welding
    self.type: "RwInt32" = None
    self.value: "RwReal" = None

VertexTree = struct VertexTree
@dataclass  # was a struct
class VertexTree:
    # Leaf stored BSP for 'quick' sorting
    self.vertexPointerList: "RtGCondVertex" = None
    self.vplNum: "RwInt32" = None

    self.left: "VertexTree" = None
    self.right: "VertexTree" = None



def GCondRenormalizeNormals(vertexList, numVertices) -> None: ...

#
# Geometry Conditioning Level 0: Tools & Utils
#
# RtGCondDestroyVertexPolygonReference Internal use only. Destroys the braux fields
# in the RtGCondPolygon. Should be called after braux fields have been put
# to use, otherwise it is likely to become quickly invalid.
void
_rtGCondDestroyVertexPolygonReference(RtGCondGeometryList* geometryList)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rtGCondDestroyVertexPolygonReference"))

    # free temp data structure
    for i in range(0, geometryList.numVertices):
        if geometryList.vertices[i].numBrauxIndices != 0:
            RWASSERT(geometryList.vertices[i].brauxIndices)

            RwFree(geometryList.vertices[i].brauxIndices)
            geometryList.vertices[i].brauxIndices = None
            geometryList.vertices[i].numBrauxIndices = 0

    RWRETURNVOID()

#
# RtGCondCreateVertexPolygonReference Internal use only. Calculates the braux fields
# in the RtGCondPolygon. remapper is pointer to optional remapper, NULL otherwise
void
_rtGCondCreateVertexPolygonReference(RtGCondGeometryList* geometryList, RwInt32* remapper)
    RwInt32 i, j, k
    poly: "RtGCondPolygon" = None
    index: "RwInt32" = None


    def RWFUNCTION(_rtGCondCreateVertexPolygonReference):

        # Alloc
        # geometryList->vertices->brauxIndices =
        # (RwInt32*)RwMalloc(sizeof(RwInt32) * geometryList->numVertices, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT);

        # Init
        for j in range(0, geometryList.numVertices):
            geometryList.vertices[j].numBrauxIndices = 0
            geometryList.vertices[j].brauxIndices = None

    # Calculate space required
    for i in range(0, geometryList.numPolygons):
        poly = geometryList.polygons[i]
        for j in range(0, poly.numIndices):
            if not remapper:
                geometryList.vertices[poly.indices[j]].numBrauxIndices += 1
            else:
                geometryList.vertices[remapper[poly.indices[j]]].numBrauxIndices += 1

    # Create space
    for j in range(0, geometryList.numVertices):
        if geometryList.vertices[j].numBrauxIndices > 0:
            geometryList.vertices[j].brauxIndices =
            RwMalloc(len(RwInt32) * geometryList.vertices[j].numBrauxIndices, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT)
            for k in range(0, geometryList.vertices[j].numBrauxIndices):
                # initialize
                geometryList.vertices[j].brauxIndices[k] = -1

    # Reinit
    for j in range(0, geometryList.numVertices):
        geometryList.vertices[j].numBrauxIndices = 0

    # Assign
    for i in range(0, geometryList.numPolygons):
        poly = geometryList.polygons[i]
        for j in range(0, poly.numIndices):
            if not remapper:
                index = geometryList.vertices[poly.indices[j]].numBrauxIndices
                geometryList.vertices[poly.indices[j]].brauxIndices[index] = i
                geometryList.vertices[poly.indices[j]].numBrauxIndices += 1
            else:
                index = geometryList.vertices[remapper[poly.indices[j]]].numBrauxIndices
                geometryList.vertices[remapper[poly.indices[j]]].brauxIndices[index] = i
                geometryList.vertices[remapper[poly.indices[j]]].numBrauxIndices += 1
    RWRETURNVOID()

RwReal: "static" = None
def GCondACos(cs):
    ac: "RwReal" = None

    RWFUNCTION(RWSTRING("GCondACos"))

    if cs >= 0.999995:
        ac = 0.0
    elif cs <= -0.999995:
        ac = 180.0
    else:
        ac = RwACos(cs)
        ac *= 180.0/3.14159265535

    RWRETURN(ac)

#
# \ingroup rtgcond
# \ref RtGCondNormalize normalizes a given vector to high precision
# (using the sqrt function). It also has useful asserts.
#
# \param vec    A pointer to a vector requiring normalizing
#
# \return If the vector is close to being zero-length vector it doesn't
# do anything and returns FALSE, TRUE otherwise.
#
# \see RtGCondColinearVertices
RwBool
def RtGCondNormalize(vec):
    scalar: "RwReal" = None
    lt: "RwReal" = None
    length = RwV3dDotProductMacro(vec, vec)

    RWAPIFUNCTION(RWSTRING("RtGCondNormalize"))

    # #if (defined(RW_USE_SPF))  (preprocessor? i barely know her)
    length = sqrtf(length)
    # #else  /* (defined(RW_USE_SPF)) */
    length = sqrt(length)
    # #endif /* (defined(RW_USE_SPF)) */

    if length >= GCONDR1TOL:
        scalar = 1.0 / length
        RwV3dScale(vec, vec, scalar)

        lt = vec.x * vec.x + vec.y * vec.y + vec.z * vec.z
        RWASSERT(lt > 0.99 and lt < 1.01)
    else:
        # Cannot normalize a zero-length vector
        RWRETURN(False)

    RWRETURN(True)

RwBool: "static" = None
def GCondEqualZero(val, tol):
    RWFUNCTION(RWSTRING("GCondEqualZero"))

    RWRETURN((val <= tol) and (val >= -tol))

RwBool: "static" = None
def GCondPositionEqual(a, b):
    RWFUNCTION(RWSTRING("GCondPositionEqual"))

    RWRETURN(GCondEqualZero(a.x - b.x, GCONDZERO) and GCondEqualZero(a.y - b.y, GCONDZERO) and GCondEqualZero(a.z - b.z, GCONDZERO))

#
# \ingroup rtgcond
# \ref RtGCondLength returns the length of given vector to high precision
# (using the sqrt function), succeeds even if the vector is zero length.
#
# \param vec    A pointer to a vector
#
# \return The length of the vector
RwReal
def RtGCondLength(vec):
    length: "RwReal" = None

    RWAPIFUNCTION(RWSTRING("RtGCondLength"))

    length = RwV3dDotProductMacro(vec, vec)

    # #if (defined(RW_USE_SPF))
    length = (sqrtf(length))
    # #else /* (defined(RW_USE_SPF)) */
    length = (sqrt(length))
    # #endif /* (defined(RW_USE_SPF)) */

    if length < GCONDR1TOL:
        RWRETURN(0.0)

    RWRETURN(length)

#
# \ingroup rtgcond
# \ref RtGCondVectorsEqual compares two vectors to see if they match orthogonally within
# the tolerance.
#
# \param v1 pointer to first vector
# \param v2 pointer to second vector
# \param tol tolerance
#
# \return Returns TRUE if matching, FALSE otherwise.
RwBool
def RtGCondVectorsEqual(v1, v2, tol):
    RWAPIFUNCTION(RWSTRING("RtGCondVectorsEqual"))

    if GCondEqualZero(v1.x - v2.x, tol) and GCondEqualZero(v1.y - v2.y, tol) and GCondEqualZero(v1.z - v2.z, tol):
        RWRETURN(True)
    RWRETURN(False)

#
# \ingroup rtgcond
# \ref RtGCondColinearVertices calculates if the given three vertices are colinear.
#
# \param v1 pointer to first vertex
# \param v2 pointer to second vertex
# \param v3 pointer to third vertex
# \param strictOrder TRUE if a---b---c order assumed, FALSE otherwise (e.g. a---c---b)
# \param tol positional tolerance
#
# \return Returns TRUE if colinear, FALSE otherwise.
#
# \see RtGCondColinearVerticesTol
RwBool
def RtGCondColinearVertices(v1, v2, v3, strictOrder, tol):
    RwV3d e1, e2, n

    RWAPIFUNCTION(RWSTRING("RtGCondColinearVertices"))

    if RtGCondVectorsEqual(v1, v2, GCONDR1TOL) or RtGCondVectorsEqual(v2, v3, GCONDR1TOL) or RtGCondVectorsEqual(v1, v3, GCONDR1TOL):
        RWRETURN(False)

    RwV3dSub(e1, v2, v1)
    RwV3dSub(e2, v3, v2)
    RtGCondNormalize(e1)
    RtGCondNormalize(e2)
    RwV3dCrossProduct(n, e1, e2)

    if tol < GCONDZERO:
        tol = GCONDZERO

    if RtGCondLength(n) <= tol:
        if RwV3dDotProduct(e1, e2) > 0:
            RWRETURN(True); /* a--b -= 1--c -= 1 */
        else:
            RWRETURN(not strictOrder); /* a--c -= 1--b -= 1 */
    RWRETURN(False)

RwReal: "static" = None
def GCondSnap(x, weldThreshold, round):
    RWFUNCTION(RWSTRING("GCondSnap"))

    if weldThreshold == 0.0:
        RWRETURN(x)
    if round == False:
        RWRETURN(x - RwFmod(x, weldThreshold))
    else:
        RWRETURN(x - RwFmod(x, weldThreshold) + weldThreshold / 2.0)

#
# Geometry Conditioning Level 1: Fixers
#
# \ingroup rtgcond
# \ref RtGCondSnapPipelineNode snaps the given vertices to a grid.
#
# \note This should only be used if the side effects are
# appreciated - such as a voxelized geometry appearance if the tolerance
# too high.
#
# \ref RtGCondWeldVerticesPipelineNode should be used for welding near-by neighbors
#
# \param geometryList a pointer to the list of geometry to be snapped
# \param weldThreshold the effective grid resolution
#
# \see RtGCondWeldVerticesPipelineNode
# \see RtGCondSnapUVsPipelineNode
void
def RtGCondSnapPipelineNode(geometryList, weldThreshold):
    i: "RwInt32" = None
    tempVertices = geometryList.vertices

    RWAPIFUNCTION(RWSTRING("RtGCondSnapPipelineNode"))

    i = 0
    while i < geometryList.numVertices:
        tempVertices[i].position.x -= RwFmod(tempVertices[i].position.x, weldThreshold)
        tempVertices[i].position.y -= RwFmod(tempVertices[i].position.y, weldThreshold)
        tempVertices[i].position.z -= RwFmod(tempVertices[i].position.z, weldThreshold)
        i += 1

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondSnapUVsPipelineNode snaps the given vertex uv's to a grid.
# \ref RtGCondWeldVerticesPipelineNode should be used for welding near-by
# vertices with similar uvs.
#
# \param geometryList a pointer to the list of geometry to be snapped
# \param weldThreshold the effective grid resolution
#
# \see RtGCondWeldVerticesPipelineNode
# \see RtGCondSnapPipelineNode
void
def RtGCondSnapUVsPipelineNode(geometryList, weldThreshold):
    RwInt32 i, j
    tempVertices = geometryList.vertices

    RWAPIFUNCTION(RWSTRING("RtGCondSnapUVsPipelineNode"))

    i = 0
    while i < geometryList.numVertices:
        for j in range(0, rwMAXTEXTURECOORDS):
            tempVertices[i].texCoords[j].u -= RwFmod(tempVertices[i].texCoords[j].u, weldThreshold)
            tempVertices[i].texCoords[j].v -= RwFmod(tempVertices[i].texCoords[j].v, weldThreshold)
        i += 1

    RWRETURNVOID()

void: "static" = None
def GCondRenormalizeNormals(vertexList, numVertices):
    # O(): Strictly linear on vertex number
    i: "RwInt32" = None
    temp: "RtGCondVertex" = None

    RWFUNCTION(RWSTRING("GCondRenormalizeNormals"))

    temp = vertexList
    for i in range(0, numVertices):
        RtGCondNormalize(temp.normal)

        temp += 1

    RWRETURNVOID()

RwReal: "static" = None
def GCondAreaOfTriangle(c0, c1, c2):
    area2: "RwReal" = None
    RwV3d e0, e1
    n: "RwV3d" = None

    RWFUNCTION(RWSTRING("GCondAreaOfTriangle"))

    RwV3dSubMacro(e0, c1, c2)
    RwV3dSubMacro(e1, c2, c0)

    RwV3dCrossProductMacro(n, e0, e1)
    area2 = RtGCondLength(n) / 2.0

    RWRETURN(area2)

# #if(defined(GCONDCHECK))
RwBool: "static" = None
def GCondZeroAreaTriangle(c0, c1, c2, areaThreshold):
    RWFUNCTION(RWSTRING("GCondZeroAreaTriangle"))

    RWRETURN(GCondAreaOfTriangle(c0, c1, c2) <= areaThreshold)
# #endif /*(defined(GCONDCHECK))*/

#
# \ingroup rtgcond
# \ref RtGCondAreaOfPolygon finds the area of a polygon
#
# \param geometryList a pointer to the list of geometry containing the polygons
# \param polygon a pointer to the polygon
#
# \return area of the polygon
#
# \see RtGCondCullZeroAreaPolygonsPipelineNode
RwReal
def RtGCondAreaOfPolygon(geometryList, polygon):
    area2 = 0.0
    j: "RwInt32" = None
    v0: "RwV3d" = None
    v1: "RwV3d" = None
    v2: "RwV3d" = None

    RWAPIFUNCTION(RWSTRING("RtGCondAreaOfPolygon"))

    for j in range(2, polygon.numIndices):
        v0 = geometryList.vertices[polygon.indices[0]].position
        v1 = geometryList.vertices[polygon.indices[j-1]].position
        v2 = geometryList.vertices[polygon.indices[j]].position

        area2 += GCondAreaOfTriangle(v0, v1, v2)

    RWRETURN(area2)

RwBool: "static" = None
def GCondZeroAreaPolygon(geometryList, tempPolygons, areaThreshold):
    RWFUNCTION(RWSTRING("GCondZeroAreaPolygon"))

    RWRETURN(RtGCondAreaOfPolygon(geometryList, tempPolygons) <= areaThreshold)

#
# \ingroup rtgcond
# \ref RtGCondCullZeroAreaPolygonsPipelineNode removes all polygons whose
# area is less than the tolerance (then it remaps).
#
# \note This should be treated
# with respect, since applying the filter to a scene stand-alone
# could lead to holes appearing in meshes where slivers once stood
# and if too high, polygons around the tops of fine
# spheres and cones, for example, can go missing. In the former case
# weld vertices first, in the latter, make sure the threshold is
# significantly small, preferably zero.
#
# \param geometryList a pointer to the list of geometry containing the polygons
# \param areaThreshold the area below which polygons are culled
#
# \see RtGCondWeldVerticesPipelineNode
# \see RtGCondRemapVerticesPipelineNode
# \see RtGCondAreaOfPolygon
# \see RtGCondRemoveSliversPipelineNode
void
def RtGCondCullZeroAreaPolygonsPipelineNode(geometryList, areaThreshold):
    # Status: Rewritten...

    # Efficiency: avg: O(n); best: O(n); worst: O(n^2);
    # - where n is number of polygons
    # - worst case assumes memcpy of n elements is O(n)
    bytes: "RwInt32" = None
    i: "RwInt32" = None
    nonZeroAreaTriangle: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RtGCondCullZeroAreaPolygonsPipelineNode"))
    RWASSERT(None != geometryList)

    # Scan polygons looking for zero areas...
    i = 0
    while i < geometryList.numPolygons:
        nonZeroAreaTriangle = not (GCondZeroAreaPolygon(geometryList, geometryList.polygons[i], areaThreshold))

        if not nonZeroAreaTriangle:
            if GCUserDataCallBacks.destroyPolygonUserdata:
                GCUserDataCallBacks.destroyPolygonUserdata(&(geometryList.polygons[i].pUserData))

            # Free the polygon indices before anything else...
            RtGCondFreeIndices(&(geometryList.polygons[i]))

            # Shift all elements after zero area 'left' one...
            bytes = (geometryList.numPolygons - i - 1) * len(RtGCondPolygon)
            memcpy(geometryList.polygons[i], geometryList.polygons[i + 1], bytes)

            geometryList.numPolygons -= 1
        else:
            i += 1

    # Reallocate memory to allow for potentially reduced list size...
    geometryList.polygons = RwRealloc(geometryList.polygons, (geometryList.numPolygons) * len(RtGCondPolygon), rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

    # Cull unused vertices - invalid geometry if there are unused ones left
    RtGCondRemapVerticesPipelineNode(geometryList)

    RWRETURNVOID()

void: "static" = None
def GCondCullTaggedPolygons(geometryList):
    bytes: "RwInt32" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("GCondCullTaggedPolygons"))
    RWASSERT(None != geometryList)

    # Scan polygons...
    i = 0
    while i < geometryList.numPolygons:


        if geometryList.polygons[i].id == -1:
            if GCUserDataCallBacks.destroyPolygonUserdata:
                GCUserDataCallBacks.destroyPolygonUserdata(&(geometryList.polygons[i].pUserData))

            # Free the polygon indices before anything else...
            RtGCondFreeIndices(&(geometryList.polygons[i]))

            # Shift all elements after zero area 'left' one...
            bytes = (geometryList.numPolygons - i - 1) * len(RtGCondPolygon)
            memcpy(geometryList.polygons[i], geometryList.polygons[i + 1], bytes)

            geometryList.numPolygons -= 1
        else:
            i += 1

    # Reallocate memory to allow for potentially reduced list size...
    geometryList.polygons = RwRealloc(geometryList.polygons, (geometryList.numPolygons) * len(RtGCondPolygon), rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

    # Cull unused vertices - invalid geometry if there are unused ones left
    RtGCondRemapVerticesPipelineNode(geometryList)

    RWRETURNVOID()

# 
#
# \ingroup rtgcond
# \ref RtGCondLimitUVsPipelineNode shifts uvs values into the interval
# between the given minimum and maximum values. It tries to preserve
# continuity if possible. There are two ways UV limiting can be done. The
# first is using the standard UV limits which are texture independent, and
# the second is to specify the limits in texels, in which case UV limits
# are calculated by: limitUMin = minUvTexelLimit / textureWidth etc.
# Depending on the texelLimits parameter we'll use the limitUVMin and
# limitUVMax limits passed by the parameters or use \ref
# RtGCondMaterialGetUVLimits function to get already pre-calculated per
# material per UV set texel based UV limits.
#
# \note If the uv range of any polygon is greater than the
# interval, the filter will obviously fail.
#
# \param geometryList a pointer to the list of geometry
# \param limitUVMin minimum allowable uv value
# \param limitUVMax maximum allowable uv value
# \param texelLimits maximum allowable uv value
#
# \see RtGCondMaterialSetUVLimits
# \see RtGCondLimitUVsPipelineNode
# \see RtGCondFixAndFilterGeometryPipeline
void
def RtGCondLimitUVsPipelineNode(geometryList, limitUVMin, limitUVMax, texelLimits):
    # Efficiency: O(n); where n is the number of polygons

    polyIndex: "RwInt32" = None
    rediculousMax = 2 << 15
    rediculousMin = -rediculousMax

    RWAPIFUNCTION(RWSTRING("RtGCondLimitUVsPipelineNode"))

    if limitUVMax - limitUVMin < 1.0:
        RWASSERT(limitUVMax - limitUVMin >= 1.0)
        # No UV limiting done because the given values cannot be honoured
    else:
        # For all polygons
        for polyIndex in range(0, geometryList.numPolygons):
            i: "RwInt32" = None
            v: "RwInt32" = None
            limitUVOffset = [None] * 2  # was RwReal[2]
            uMin = [None] * rwMAXTEXTURECOORDS  # was RwReal[rwMAXTEXTURECOORDS]
            uMax = [None] * rwMAXTEXTURECOORDS  # was RwReal[rwMAXTEXTURECOORDS]
            vMin = [None] * rwMAXTEXTURECOORDS  # was RwReal[rwMAXTEXTURECOORDS]
            vMax = [None] * rwMAXTEXTURECOORDS  # was RwReal[rwMAXTEXTURECOORDS]
            numUVs = 0
            mat: "RpMaterial" = None

            # Get the material for this polygon
            mat = rpMaterialListGetMaterial(geometryList.matList, geometryList.polygons[polyIndex].matIndex)

            for i in range(0, rwMAXTEXTURECOORDS):
                uMin[i] = RwRealMAXVAL
                uMax[i] = RwRealMINVAL
                vMin[i] = RwRealMAXVAL
                vMax[i] = RwRealMINVAL

            # Calculate min & max u & v... For all verts
            for v in range(0, geometryList.polygons[polyIndex].numIndices):
                vertex = &geometryList.vertices[geometryList.polygons[polyIndex].indices[v]]
                j: "RwInt32" = None

                numUVs = geometryList.numUVs
                for j in range(0, numUVs):
                    texCoords = vertex.texCoords[j]
                    if uMin[j] > texCoords.u:
                        uMin[j] = texCoords.u
                    if uMax[j] < texCoords.u:
                        uMax[j] = texCoords.u
                    if vMin[j] > texCoords.v:
                        vMin[j] = texCoords.v
                    if vMax[j] < texCoords.v:
                        vMax[j] = texCoords.v

            # Iterate on all uvs, applying the limit filter
            for i in range(0, numUVs):
                RwInt32 uv, uvRange[2]
                RwReal min[2], max[2]
                RwReal minLimits[2], maxLimits[2]

                # Get the limits. If we are doing texel limiting, get the limits
                # from the materials, if just doing the UV limiting then obey the
                # limits passed by parameters.
                if texelLimits:
                    RtGCondMaterialGetUVLimits(mat, i, minLimits[0], maxLimits[0], minLimits[1], maxLimits[1])
                else:
                    minLimits[0] = minLimits[1] = limitUVMin
                    maxLimits[0] = maxLimits[1] = limitUVMax

                min[0] = uMin[i]
                min[1] = vMin[i]
                max[0] = uMax[i]
                max[1] = vMax[i]
                limitUVOffset[0] = 0.0
                limitUVOffset[1] = 0.0
                uvRange[0] = RwInt32FromRealMacro(maxLimits[0] - minLimits[0])
                uvRange[1] = RwInt32FromRealMacro(maxLimits[1] - minLimits[1])

                for uv in range(0, 2):
                    # first shift triangles outside the range by multiples of the range
                    if min[uv] > maxLimits[uv] and min[uv] < rediculousMax:
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            min[uv] -= uvRange[uv]
                            max[uv] -= uvRange[uv]
                            limitUVOffset[uv] -= uvRange[uv]
                        if not (min[uv] > maxLimits[uv]): break  # end of do-while
                    if max[uv] < minLimits[uv] and max[uv] > rediculousMin:
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            min[uv] += uvRange[uv]
                            max[uv] += uvRange[uv]
                            limitUVOffset[uv] += uvRange[uv]
                        if not (max[uv] < minLimits[uv]): break  # end of do-while
                    # now shift any triangles still stradling the borders by 1 unit at a time
                    if max[uv] > maxLimits[uv] and max[uv] < rediculousMax:
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            min[uv] -= 1.0
                            max[uv] -= 1.0
                            limitUVOffset[uv] -= 1.0
                        if not (max[uv] > maxLimits[uv]): break  # end of do-while
                    if min[uv] < minLimits[uv] and min[uv] > rediculousMin:
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            min[uv] += 1.0
                            max[uv] += 1.0
                            limitUVOffset[uv] += 1.0
                        if not (min[uv] < minLimits[uv]): break  # end of do-while
                for v in range(0, geometryList.polygons[polyIndex].numIndices):
                    vertex = &geometryList.vertices[geometryList.polygons[polyIndex].indices[v]]

                    vertex.texCoords[i].u += limitUVOffset[0]
                    vertex.texCoords[i].v += limitUVOffset[1]
    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondRemapVerticesPipelineNode cross-references polygon indices with vertices,
# if there are any vertices which are not references they are removed, and
# the entire lists is shifted before the polygon indices are remapped.
#
# \param geometryList a pointer to the list of geometry
#
# \see RtGCondCullZeroAreaPolygonsPipelineNode
# \see RtGCondRemoveSliversPipelineNode
void
def RtGCondRemapVerticesPipelineNode(geometryList):
    # The 'remapper'
    # Efficiency: avg: O(n); best: O(n); worst: O(n);
    # - where n is number of polygons
    remapper: "RwInt32" = None
    checkSum = 0, newIndex, i, j
    p: "RtGCondPolygon" = None

    RWAPIFUNCTION(RWSTRING("RtGCondRemapVerticesPipelineNode"))
    RWASSERT(None != geometryList)

    # initialize remapper
    remapper = RwMalloc(len(RwInt32) * geometryList.numVertices, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_FUNCTION)
    memset(remapper, 0, len(RwInt32) * geometryList.numVertices)

    # Maintain array, 1 if index used, 0 else
    # When switching a 0 to a 1 increment counter
    p = geometryList.polygons
    for i in range(0, geometryList.numPolygons):
        for j in range(0, p.numIndices):
            if remapper[p.indices[j]] == 0:
                remapper[p.indices[j]] = 1
                checkSum += 1
        p += 1

    # Do we have unused vertices?
    if checkSum != geometryList.numVertices:
        RtGCondVertex *newVertices, *tempNewVertices
        tempOldVertices: "RtGCondVertex" = None

        # Here, we need to squish vertex array and calculate remapping information!
        newVertices = RwMalloc(len(RtGCondVertex) * checkSum, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

        tempNewVertices = newVertices
        tempOldVertices = geometryList.vertices
        newIndex = 0
        for i in range(0, geometryList.numVertices):
            if remapper[i] == 1:
                # Copy all vertex attributes from old position to new
                *tempNewVertices = *tempOldVertices

                # Vertex remapping
                tempNewVertices.index = newIndex
                remapper[i] = newIndex

                newIndex += 1
                tempNewVertices += 1
            elif GCUserDataCallBacks.destroyVertexUserdata:
                GCUserDataCallBacks.destroyVertexUserdata(tempOldVertices.pUserData)
            tempOldVertices += 1

        RWASSERT(newIndex == checkSum)

        # Polygon index remapping
        p = geometryList.polygons
        for i in range(0, geometryList.numPolygons):
            for j in range(0, p.numIndices):
                p.indices[j] = remapper[p.indices[j]]
            p += 1


        RwFree(geometryList.vertices)
        geometryList.vertices = None

        geometryList.vertices = newVertices
        geometryList.numVertices = checkSum
    RwFree(remapper)
    remapper = None

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondSortVerticesOnMaterialPipelineNode makes sure the vertex list is ordered by
# material.
#
# \param geometryList a pointer to the list of geometry
void
def RtGCondSortVerticesOnMaterialPipelineNode(geometryList):
    # Efficiency: avg: O(n); best: O(n); worst: O(n);
    # - where n is number of polygons
    remapper: "RwInt32" = None
    RwInt32 newIndex, i, j
    p: "RtGCondPolygon" = None
    numMaterials = 0

    RWAPIFUNCTION(RWSTRING("RtGCondSortVerticesOnMaterialPipelineNode"))
    RWASSERT(None != geometryList)

    for j in range(0, geometryList.numVertices):
        if geometryList.vertices[j].matIndex > numMaterials - 1:
            numMaterials = geometryList.vertices[j].matIndex + 1

    # initialize remapper
    remapper = RwMalloc(len(RwInt32) * geometryList.numVertices, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_FUNCTION)
    memset(remapper, 0, len(RwInt32) * geometryList.numVertices)

        RtGCondVertex *newVertices, *tempNewVertices
        tempOldVertices: "RtGCondVertex" = None
        vertIndex = 0

        # Here, we need to squish vertex array and calculate remapping information!
        newVertices = RwMalloc(len(RtGCondVertex) * geometryList.numVertices, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

        tempNewVertices = newVertices
        tempOldVertices = geometryList.vertices
        newIndex = 0


        for i in range(0, numMaterials):
            for j in range(0, geometryList.numVertices):
                if geometryList.vertices[j].matIndex == i:
                    newVertices[vertIndex] = geometryList.vertices[j]
                    remapper[j] = vertIndex
                    vertIndex += 1

        # Polygon index remapping
        p = geometryList.polygons
        for i in range(0, geometryList.numPolygons):
            for j in range(0, p.numIndices):
                p.indices[j] = remapper[p.indices[j]]
            p += 1


        RwFree(geometryList.vertices)
        geometryList.vertices = newVertices
    RwFree(remapper)
    remapper = None

    RWRETURNVOID()

#
# RtGCondCopyVertexInfo copies the data from one vertex to another
# and assigns it a given index.
void
_rtGCondCopyVertexInfo(RtGCondVertex* from, RtGCondVertex* to, RwInt32 index)
    tx: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rtGCondCopyVertexInfo"))

    if GCUserDataCallBacks.cloneVertexUserdata:
        GCUserDataCallBacks.cloneVertexUserdata(to.pUserData, from.pUserData)
    to.position = from.position
    to.normal = from.normal
    to.preLitCol = from.preLitCol
    to.index = index

    for tx in range(0, rwMAXTEXTURECOORDS):
        to.texCoords[tx] = from.texCoords[tx]

    to.matIndex = from.matIndex
    to.pUserData = from.pUserData

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode ensures that vertices
# are not shared between two polygons which have different materials
#
# \param geometryList a pointer to the list of geometry
#
# \see RtGCondUnshareVerticesPipelineNode
void
def RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode(geometryList):
    # Ensure that vertices aren't shared between two polygons
    # which have different materials
    # Efficiency: avg: O(n); best: O(n); worst: O(n^2);
    # - where n is number of polygons
    PreNumVertices: "RwInt32" = None
    newVertexCount = 0, newIndex = 0, currentIndex = 0
    RwInt32 i,j,k,l
    RtGCondPolygon *p, *pS
    v: "RtGCondVertex" = None

    RWAPIFUNCTION(RWSTRING("RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode"))

    PreNumVertices = geometryList.numVertices

    # Get potential new vertex count, and set indices if unset
    p = geometryList.polygons
    for i in range(0, geometryList.numPolygons):
        for j in range(0, p.numIndices):
            if geometryList.vertices[p.indices[j]].matIndex == -1:
                geometryList.vertices[p.indices[j]].matIndex = p.matIndex
            elif geometryList.vertices[p.indices[j]].matIndex != p.matIndex:
                newVertexCount += 1
                # introduce new vertex
        p += 1

    geometryList.vertices = RwRealloc
    (geometryList.vertices, len(RtGCondVertex) * (newVertexCount + PreNumVertices), rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    newVertexCount = 0
    p = geometryList.polygons
    v = geometryList.vertices[PreNumVertices]
    newIndex = 0
    for i in range(0, geometryList.numPolygons):
        for j in range(0, p.numIndices):
            currentIndex = p.indices[j]
            if geometryList.vertices[currentIndex].matIndex != p.matIndex:
                tx: "RwInt32" = None
                # The vertex does not point to the right material,
                # introduce new vertex
                if GCUserDataCallBacks.cloneVertexUserdata:
                    GCUserDataCallBacks.cloneVertexUserdata(v.pUserData, geometryList.vertices[currentIndex].pUserData)
                v.position = geometryList.vertices[currentIndex].position
                v.normal = geometryList.vertices[currentIndex].normal
                v.preLitCol = geometryList.vertices[currentIndex].preLitCol
                v.index = geometryList.numVertices + newIndex

                for tx in range(0, geometryList.numUVs):
                    v.texCoords[tx] = geometryList.vertices[currentIndex].texCoords[tx]

                v.matIndex = geometryList.vertices[currentIndex].matIndex
                v.pUserData = geometryList.vertices[currentIndex].pUserData

                p.indices[j] = geometryList.numVertices + newIndex += 1
                v += 1
                newVertexCount += 1

                # Need to scan for others that exhibit this quality!
                pS = p
                # vS = geometryList->vertices[PreNumVertices];
                for k in range(i, geometryList.numPolygons):
                    for l in range(0, pS.numIndices):
                        # If another vertex, h, shares the old index, o,
                        # and h's matindex differs from its polygon
                        # see if the new vertex, n, is okay and reassign...
                        if (pS.indices[l] == currentIndex) and (geometryList.vertices[pS.indices[l]].matIndex != pS.matIndex) and (geometryList.vertices[pS.indices[l]].matIndex == p.matIndex):
                            pS.indices[l] = p.indices[j]
                            # introduce new vertex
                    pS += 1

        p += 1

    # Need final realloc
    geometryList.numVertices = newVertexCount + PreNumVertices
    geometryList.vertices = RwRealloc
    (geometryList.vertices, len(RtGCondVertex) * geometryList.numVertices, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondUnshareVerticesPipelineNode ensures that no vertices
# are not shared between multiple polygons
#
# \param geometryList a pointer to the list of geometry
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode
RwBool
def RtGCondUnshareVerticesPipelineNode(geometryList):
    newVertexCount = 0, newIndex = 0, currentIndex = 0
    RwInt32 i,j
    p: "RtGCondPolygon" = None
    RtGCondVertex *v, *unsharedVertices

    RWAPIFUNCTION(RWSTRING("RtGCondUnshareVerticesPipelineNode"))

    p = geometryList.polygons
    for i in range(0, geometryList.numPolygons):
        newVertexCount += p.numIndices
        p += 1

    unsharedVertices = RwMalloc( len(RtGCondVertex) * newVertexCount, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    if unsharedVertices == None:
        RWRETURN(False)

    p = geometryList.polygons
    v = unsharedVertices
    newIndex = 0
    for i in range(0, geometryList.numPolygons):
        for j in range(0, p.numIndices):
            tx: "RwInt32" = None

            currentIndex = p.indices[j]
            # Introduce new vertex
            if GCUserDataCallBacks.cloneVertexUserdata:
                GCUserDataCallBacks.cloneVertexUserdata(v.pUserData, geometryList.vertices[currentIndex].pUserData)
            v.position = geometryList.vertices[currentIndex].position
            v.normal = geometryList.vertices[currentIndex].normal
            v.preLitCol = geometryList.vertices[currentIndex].preLitCol
            v.index = newIndex

            for tx in range(0, geometryList.numUVs):
                v.texCoords[tx].u = geometryList.vertices[currentIndex].texCoords[tx].u
                v.texCoords[tx].v = geometryList.vertices[currentIndex].texCoords[tx].v

            # Set unused UVs to 0 as they are used in comparison (that needs sorting out). This a small part-time fix.
            for tx in range(geometryList.numUVs, rwMAXTEXTURECOORDS):
                v.texCoords[tx].u = 0.0
                v.texCoords[tx].v = 0.0

            v.matIndex = geometryList.vertices[currentIndex].matIndex
            v.pUserData = geometryList.vertices[currentIndex].pUserData

            p.indices[j] = newIndex += 1
            v += 1
        p += 1

    RwFree(geometryList.vertices)
    geometryList.numVertices = newVertexCount
    geometryList.vertices = unsharedVertices

    RWRETURN(True)

void: "static" = None
def GCondFindBalancedPartitioner(partition, vertexPointerList, vplNum, weldThreshold):
    # scan vertices for average and find best oriented
    # plane, best balance (ideally would be median of verts, but O(n) required)...
    RwReal x, y, z, xa, xb, xc, ya, yb, yc, za, zb, zc, vx, vy, vz
    temp = None
    i = 0
    offset = True

    RWFUNCTION(RWSTRING("GCondFindBalancedPartitioner"))

    x = 0.0
    y = 0.0
    z = 0.0
    temp = vertexPointerList
    for i in range(0, vplNum):
        x += (*temp).position.x
        y += (*temp).position.y
        z += (*temp).position.z
        temp += 1
    x /= i
    y /= i
    z /= i

    # round position of cands to the midway of the grid-lines. This is
    # to prevent two planes of the different leafs being close to each
    # other, and also have the planes aligned to a grid.
    x = GCondSnap(x, weldThreshold, offset)
    y = GCondSnap(y, weldThreshold, offset)
    z = GCondSnap(z, weldThreshold, offset)

    # scoring
    xa = 0.0
    xb = 0.0
    xc = 0.0
    ya = 0.0
    yb = 0.0
    yc = 0.0
    za = 0.0
    zb = 0.0
    zc = 0.0
    temp = vertexPointerList
    for i in range(0, vplNum):
        # check number of verts either side of partition cands
        if (*temp).position.x < x:
            xa += 1
        elif (*temp).position.x > x:
            xb += 1
        else:
            xc += 1

        if (*temp).position.y < y:
            ya += 1
        elif (*temp).position.y > y:
            yb += 1
        else:
            yc += 1

        if (*temp).position.z < z:
            za += 1
        elif (*temp).position.z > z:
            zb += 1
        else:
            zc += 1

        temp += 1

    # qualifying
    xa > xb ? (vx = ((xb + 1.0) / (xa + 1.0)) - (xc / i)) : (vx = ((xa + 1.0) / (xb + 1.0)) - (xc / i))
    ya > yb ? (vy = ((yb + 1.0) / (ya + 1.0)) - (yc / i)) : (vy = ((ya + 1.0) / (yb + 1.0)) - (yc / i))
    za > zb ? (vz = ((zb + 1.0) / (za + 1.0)) - (zc / i)) : (vz = ((za + 1.0) / (zb + 1.0)) - (zc / i))

    # find and assign winner
    if vx > vy:
        if vx > vz:
            partition.type = 0
            partition.value = x
        else:
            partition.type = 8
            partition.value = z
    else:
        if vy > vz:
            partition.type = 4
            partition.value = y
        else:
            partition.type = 8
            partition.value = z

    RWRETURNVOID()

void: "static" = None
def GCondDestroyVertexTree(tree):
    RWFUNCTION(RWSTRING("GCondDestroyVertexTree"))

    # Check for terminal case.
    if tree == None:
        RWRETURNVOID()

    # Recur children.
    GCondDestroyVertexTree(tree.left)
    GCondDestroyVertexTree(tree.right)

    # Delete the current node.
    if tree.vplNum != 0:
        RwFree(tree.vertexPointerList)
    RwFree(tree)

    RWRETURNVOID()

RwBool: "static" = None
def GCondPreLitColMatch(a, b, preLitThreshold):
    RWFUNCTION(RWSTRING("GCondPreLitColMatch"))

    RWRETURN((RwRealAbs(a.red - b.red) / 255.0 <= preLitThreshold) and (RwRealAbs(a.green - b.green) / 255.0 <= preLitThreshold) and (RwRealAbs(a.blue - b.blue) / 255.0 <= preLitThreshold) and (RwRealAbs(a.alpha - b.alpha) / 255.0 <= preLitThreshold))

static VertexTree*
def GCondCreateVertexTree(vertexPointerList, vplNum, positionalTerminal, weldThreshold, normalWeldThreshold, uvThreshold, preLitThreshold, ignoreMaterials, depth):
    #
    # Build a KD-tree grid aligned and balanced
    # Best/Average/Worst: O(n log n)
    temp = None
    leftVertexList = None
    rightVertexList = None
    mismatchCode = -1
    i = 0, leftVertNum = 0, rightVertNum = 0
    tree = None
    leaf: "RwBool" = None
    partition: "TreePartition" = None

    RWFUNCTION(RWSTRING("GCondCreateVertexTree"))

    # Create the node
    tree = RwMalloc(len(VertexTree), rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT)

    tree.vertexPointerList = vertexPointerList
    tree.vplNum = vplNum

    # COMPARISONS

    leaf = True
    /* Until proved otherwise */
    if (False != leaf) and (vplNum > 1) and (False == positionalTerminal):
        # Positional test
        mismatchCode = 1

        # Divide by balanced plane
        GCondFindBalancedPartitioner(partition, vertexPointerList, vplNum, weldThreshold)

        leaf = False
    if (False != leaf) and (vplNum > 1) and (not ignoreMaterials):
        # Check all verts for material match
        mismatchCode = 0

        temp = vertexPointerList
        for i in range(0, vplNum):
            if (*temp).matIndex != (*vertexPointerList).matIndex:
                leaf = False
                break

            temp += 1

    if (False != leaf) and (vplNum > 1) and (normalWeldThreshold >= 0.0):
        # Check all verts for normal theshold
        mismatchCode = 2

        temp = vertexPointerList
        for i in range(0, vplNum):
            baseIsZero = ((RtGCondLength(&(*vertexPointerList).normal)) < 0.01)
            candIsZero = ((RtGCondLength(&(*temp).normal)) < 0.01)

            if (not baseIsZero and not candIsZero) and (GCondACos(RwV3dDotProduct(&((*vertexPointerList).normal), &((*temp).normal))) > normalWeldThreshold):
                leaf = False
                break
            temp += 1
    if (False != leaf) and (vplNum > 1) and (preLitThreshold >= 0.0):
        # Check all verts for prelit theshold
        mismatchCode = 3

        temp = vertexPointerList
        for i in range(0, vplNum):
            if not GCondPreLitColMatch(&(*temp).preLitCol, &(*vertexPointerList).preLitCol, preLitThreshold):
                leaf = False
                break

            temp += 1
    if (False != leaf) and (vplNum > 1) and (uvThreshold >= 0.0):
        # Check all verts for uv theshold
        mismatchCode = 4

        temp = vertexPointerList
        for i in range(0, vplNum):
            j: "RwInt32" = None
            for j in range(0, rwMAXTEXTURECOORDS):
                if (RwRealAbs((*temp).texCoords[j].u - (*vertexPointerList).texCoords[j].u) > uvThreshold) or (RwRealAbs((*temp).texCoords[j].v - (*vertexPointerList).texCoords[j].v) > uvThreshold):
                    leaf = False
                    break
            if leaf == False:
                break
            temp += 1

    # CONSTRUCTION

    tree.left = None
    tree.right = None

    # non-leaf: filter in vertices into leftVertexList, rightVertexList
    if True != leaf:
        temp = vertexPointerList
        for i in range(0, vplNum):
            pass = False

            match mismatchCode:
                case 0:
                    pass = (*temp).matIndex == (*vertexPointerList).matIndex
                    break
                case 1:
                    pass = GETCOORD((*temp).position, partition.type) < partition.value
                    break
                case 2:
                    baseIsZero = ((RtGCondLength(&(*vertexPointerList).normal)) < 0.01)
                    candIsZero = ((RtGCondLength(&(*temp).normal)) < 0.01)

                    pass =
                    ((baseIsZero or candIsZero) or GCondACos(RwV3dDotProduct(&((*vertexPointerList).normal), &((*temp).normal))) <= normalWeldThreshold)
                    break
                case 3:
                    pass = (GCondPreLitColMatch(&(*temp).preLitCol, &(*vertexPointerList).preLitCol, preLitThreshold))
                    break
                case 4:
                    j: "RwInt32" = None

                    pass = True
                    for j in range(0, rwMAXTEXTURECOORDS):
                        if (RwRealAbs((*temp).texCoords[j].u - (*vertexPointerList).texCoords[j].u) > uvThreshold) or (RwRealAbs((*temp).texCoords[j].v - (*vertexPointerList).texCoords[j].v) > uvThreshold):
                            pass = False
                    break
                case _:
                    RWASSERT(False)

            if pass:
                leftVertexList = RwRealloc(leftVertexList, len(RtGCondVertex*) * (leftVertNum + 1), rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
                leftVertexList[leftVertNum += 1] = *temp
            else:
                rightVertexList = RwRealloc(rightVertexList, len(RtGCondVertex*) * (rightVertNum + 1), rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
                rightVertexList[rightVertNum += 1] = *temp
            temp += 1

        # for each child repeat
        if leftVertNum:
            tree.left = GCondCreateVertexTree(leftVertexList, leftVertNum, rightVertNum == 0, weldThreshold, normalWeldThreshold, uvThreshold, preLitThreshold, ignoreMaterials, depth+1)

        if rightVertNum:
            tree.right = GCondCreateVertexTree(rightVertexList, rightVertNum, leftVertNum == 0, weldThreshold, normalWeldThreshold, uvThreshold, preLitThreshold, ignoreMaterials, depth+1)

    RWRETURN(tree)

PrelitColTot = struct PrelitColTot
@dataclass  # was a struct
class PrelitColTot:
    self.red: "RwInt32" = None
    self.green: "RwInt32" = None
    self.blue: "RwInt32" = None
    self.alpha: "RwInt32" = None

void: "static" = None
def GCondTraverseVertexTree(tree, remapper, tol, remapInfoOnly, averageAttributes):
    RwInt32 i, j
    tempVerts: "RtGCondVertex" = None
    avg = [0.0, 0.0, 0.0]
    normAvg = [0.0, 0.0, 0.0]
    prelitAvg = [0, 0, 0, 0]
    uvAvg = [None] * rwMAXTEXTURECOORDS  # was RwTexCoords[rwMAXTEXTURECOORDS]

    RWFUNCTION(RWSTRING("GCondTraverseVertexTree"))

    if not tree:
        RWRETURNVOID()

    if not remapInfoOnly and averageAttributes:
        for j in range(0, rwMAXTEXTURECOORDS):
            uvAvg[j].u = 0.0
            uvAvg[j].v = 0.0
    if (tree.left == None) and (tree.right == None):
        # leaf
        if tree.vplNum <= 1:
            if tree.vplNum == 1:
                remapper[(*tree.vertexPointerList).index] = (*tree.vertexPointerList).index
            RWRETURNVOID()
        if not remapInfoOnly:
            # All the vertices in this cell are in proximity and should be merged if
            # conditions are okay

            # Calculate the average values
            tempVerts = tree.vertexPointerList
            for i in range(0, tree.vplNum):
                avg.x += (*tempVerts).position.x
                avg.y += (*tempVerts).position.y
                avg.z += (*tempVerts).position.z

                if averageAttributes:
                    normAvg.x += (*tempVerts).normal.x
                    normAvg.y += (*tempVerts).normal.y
                    normAvg.z += (*tempVerts).normal.z

                    prelitAvg.red += (*tempVerts).preLitCol.red
                    prelitAvg.green += (*tempVerts).preLitCol.green
                    prelitAvg.blue += (*tempVerts).preLitCol.blue
                    prelitAvg.alpha += (*tempVerts).preLitCol.alpha

                    for j in range(0, rwMAXTEXTURECOORDS):
                        uvAvg[j].u += (*tempVerts).texCoords[j].u
                        uvAvg[j].v += (*tempVerts).texCoords[j].v
                tempVerts += 1

            avg.x /= tree.vplNum
            avg.y /= tree.vplNum
            avg.z /= tree.vplNum

            if averageAttributes:
                normAvg.x /= tree.vplNum
                normAvg.y /= tree.vplNum
                normAvg.z /= tree.vplNum
                RtGCondNormalize(normAvg)

                prelitAvg.red /= tree.vplNum
                prelitAvg.green /= tree.vplNum
                prelitAvg.blue /= tree.vplNum
                prelitAvg.alpha /= tree.vplNum

                for j in range(0, rwMAXTEXTURECOORDS):
                    uvAvg[j].u /= tree.vplNum
                    uvAvg[j].v /= tree.vplNum

        # We have the average values now assign them to the vertices.
        tempVerts = tree.vertexPointerList
        for i in range(0, tree.vplNum):
            if not remapInfoOnly:
                (*tempVerts).position.x = avg.x
                (*tempVerts).position.y = avg.y
                (*tempVerts).position.z = avg.z

                if averageAttributes:
                    (*tempVerts).normal.x = normAvg.x
                    (*tempVerts).normal.y = normAvg.y
                    (*tempVerts).normal.z = normAvg.z

                    (*tempVerts).preLitCol.red = prelitAvg.red
                    (*tempVerts).preLitCol.green = prelitAvg.green
                    (*tempVerts).preLitCol.blue = prelitAvg.blue
                    (*tempVerts).preLitCol.alpha = prelitAvg.alpha

                    for j in range(0, rwMAXTEXTURECOORDS):
                        uvAvg[j].u /= uvAvg[j].u
                        uvAvg[j].v /= uvAvg[j].v
            remapper[(*tempVerts).index] = (*tree.vertexPointerList).index

            tempVerts += 1
        RWRETURNVOID()
    else:
        # for each child repeat
        GCondTraverseVertexTree(tree.left, remapper, tol, remapInfoOnly, averageAttributes)
        GCondTraverseVertexTree(tree.right, remapper, tol, remapInfoOnly, averageAttributes)

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondWeldVerticesPipelineNode clusters all nearby vertices that
# share near identical normal, uv and preLights, and welds them
# into a single vertex - then remaps the polygons.
#
# \note This function does exactly what it says - this is NOT a
# mesh decimator and should not be used as one! The weldThreshold
# must be smaller than the smallest triangle (in its smallest
# dimension), otherwise the algorithm cannot be guaranteed to be
# correct, and it might lead to holes, tucks and other topological
# oddities that will affect such things as PVS not to mention the
# appearance of the objects in the scene!
#
# \param geometryList        a pointer to the list of geometry
# \param weldThreshold       the positional threshold in 3-space
# \param normalWeldThreshold the normal threshold in degrees
# \param uvThreshold         the UV threshold in uv-units
# \param preLitThreshold     the prelight threshold in range 0..1, r, g
# b and a are all checked against this single value
# \param ignoreMaterials     FALSE by default. Set it to true for non-aesthetic welding, such
# as collision worlds.
# \param remap               TRUE if remapping required, FALSE otherwise. TRUE by default.
# \param implicit            TRUE if the function should only calculate remap information
# only without any action, FALSE otherwise. FALSE by default.
# \param averageAttributes   TRUE if the attributes (normals, uvs, prelights) are to be averaged.
# \note postitions are averaged by default if implicit parameter is FALSE.
#
# \return remap information, (an index to index map). This is of use if implict is TRUE.
#
# \see RtGCondRemapVerticesPipelineNode
RwInt32*
def RtGCondWeldVerticesPipelineNode(geometryList, weldThreshold, normalWeldThreshold, uvThreshold, preLitThreshold, ignoreMaterials, remap, implicit, averageAttributes):
    # Need to pass conditions, e.g. weld iff same normal, or same color, etc.
    tree: "VertexTree" = None
    vpl = RwMalloc(len(RtGCondVertex*) * geometryList.numVertices, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT)
    tmp: "RtGCondVertex" = None
    temp: "RtGCondVertex" = None
    i: "RwInt32" = None
    remapper: "RwInt32" = None
    tempPolygons: "RtGCondPolygon" = None

    RWAPIFUNCTION(RWSTRING("RtGCondWeldVerticesPipelineNode"))


    # Create vertex pointer list - possibly move to data structure?
    tmp = vpl
    temp = geometryList.vertices
    for i in range(0, geometryList.numVertices):
        *tmp += 1 = temp += 1

    # Merge into buckets on offset boundary
    tree = GCondCreateVertexTree(vpl, geometryList.numVertices, False, weldThreshold, normalWeldThreshold, uvThreshold, preLitThreshold, ignoreMaterials, 0)

    # Weld and create remap info
    remapper = RwMalloc(len(RwInt32) * geometryList.numVertices, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_FUNCTION)


    GCondTraverseVertexTree(tree, remapper, weldThreshold, implicit, averageAttributes)

    if remap and not implicit:
        # remapper holds array of indices pointing to representative unique indices,
        # use if to remap polygons, i.e. if vertex 5, 6 and 7 are the same, let all refs
        # to 6 and 7 become 5.
        j: "RwInt32" = None
        i = 0
        tempPolygons = geometryList.polygons
        while i < geometryList.numPolygons:
            j = 0
            while j < tempPolygons.numIndices:
                tempPolygons.indices[j] = remapper[tempPolygons.indices[j]]
                j += 1
            tempPolygons += 1
            i += 1

        RtGCondRemapVerticesPipelineNode(geometryList)
    # RwFree(remapper);

    GCondDestroyVertexTree(tree)
    tree = None

    vpl = None

    if implicit:
        RWRETURN(remapper)
    else:
        RwFree(remapper)
        remapper = None
        RWRETURN(None)

#
# \ingroup rtgcond
# \ref RtGCondBuildNormalsPipelineNode rebuilds the normals for
# the given geometryList. A resulting  vertex normal will be an
# average of all polygon normals, for polygons that reference
# that vertex. Each polygon normal will be used proportional to
# the angle of that polygon marked by that vertex.
#
# \param geometryList A pointer to the list of geometry
void
def RtGCondBuildNormalsPipelineNode(geometryList):
    RwInt32 i, j, vertIndices[3]
    RwReal EFsinTheta, EFcosTheta, angle
    RwV3d edge[2], triNormal, *normals, *currNormal
    RtGCondVertex *v0, *v1, *v2
    currPoly: "RtGCondPolygon" = None

    RWAPIFUNCTION(RWSTRING("RtGCondBuildNormalsPipelineNode"))

    # We need to store an array of last normals assigned, in case,
    # two or more normals from neighbouring polygons all add up to
    # zero length vector, i.e. when a vert is shared between two
    # double-sided polygons.
    normals = RwMalloc(len(RwV3d) * geometryList.numVertices, rwMEMHINTDUR_FUNCTION | rwID_GEOMCONDPLUGIN)

    # Wipe vertex normals and initialise the normals array.
    for i in range(0, geometryList.numVertices):
        currNormal = geometryList.vertices[i].normal
        currNormal.x = currNormal.y = currNormal.z = 0.0
        normals[i].x = normals[i].y = normals[i].z = 0.0

    # Accumulate normal contributions from polygons.
    for i in range(0, geometryList.numPolygons):
        currPoly = geometryList.polygons[i]
        for j in range(0, currPoly.numIndices):
            # Calculate the indices.
            vertIndices[0] = j
            vertIndices[1] = vertIndices[0] + 1
            if vertIndices[1] >= currPoly.numIndices:
                vertIndices[1] = 0
            vertIndices[2] = vertIndices[1] + 1
            if vertIndices[2] >= currPoly.numIndices:
                vertIndices[2] = 0

            # Get the vertices
            v0 = geometryList.vertices[currPoly.indices[vertIndices[0]]]
            v1 = geometryList.vertices[currPoly.indices[vertIndices[1]]]
            v2 = geometryList.vertices[currPoly.indices[vertIndices[2]]]

            # Calculate the edges
            RwV3dSub(edge[0], v1.position, v0.position)
            RwV3dSub(edge[1], v2.position, v1.position)

            # Calculate the triangle normal
            RwV3dCrossProduct(triNormal, edge[0], edge[1])

            # Get the normal length and normalize it.
            EFsinTheta = RtGCondLength(triNormal)
            if EFsinTheta == 0:
                continue
            RtGCondNormalize(triNormal)

            # Save the last assigned normal for this vertex.
            # Do this before it is scaled by the angle.
            normals[currPoly.indices[vertIndices[1]]] = triNormal

            # Calculate internal angles.
            EFcosTheta = -RwV3dDotProduct(edge[1], edge[0])
            angle = RwATan2(EFsinTheta, EFcosTheta)

            # Add the normal to the triangle's vertex.
            RwV3dScale(triNormal, triNormal, angle)
            RwV3dAdd(v1.normal, v1.normal, triNormal)

    # Make vertex normals of unit length
    for i in range(0, geometryList.numVertices):
        currNormal = geometryList.vertices[i].normal

        if not RtGCondNormalize(currNormal):
            # Normalization fails because we have a zero-length vector.
            # Check if we had anything assigned to this vertex, if not
            # it is a vertex which is not used by any polygon and it'll
            # have a zero-length vector for the normal.
            if (normals[i].x != 0.0) or (normals[i].y != 0.0) or (normals[i].z != 0.0):
                *currNormal = normals[i]

    # Free the temp array of normals.
    RwFree(normals)

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondRemoveIdenticalPolygonsPipelineNode removes all but one polygon that
# occupies the exactly same space and has the same material as another -
# this leads to bad welding and z-fighting, and ideally should not be
# in the geometry in the first place.
#
# \param geometryList a pointer to the list of geometry
#
# \see RtGCondCullZeroAreaPolygonsPipelineNode
# \see RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode
# \see RtGCondLimitUVsPipelineNode
# \see RtGCondWeldVerticesPipelineNode
void
def RtGCondRemoveIdenticalPolygonsPipelineNode(geometryList):
    RwInt32 i, jpv, j, ipv, c
    ip: "RtGCondPolygon" = None
    jp: "RtGCondPolygon" = None
    RwBool startMatch, endMatch
    vRemapper: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RtGCondRemoveIdenticalPolygonsPipelineNode"))

    # General Z-code for geometrical identical duplicates.

    vRemapper = RtGCondWeldVerticesPipelineNode(geometryList, GCParams.weldThreshold, -1, -1, -1, /* positional only */ False, True, True, False)
    _rtGCondCreateVertexPolygonReference(geometryList, vRemapper)


    # for ALL polygons
    for i in range(0, geometryList.numPolygons):
        ip = geometryList.polygons[i]

        if ip.id == -1:
            continue

        # For all vertices of the polygon
        # For each polygon attached to vertex, test the rest of the indices
        for c in range(0, ip.numIndices):
            for j in range(0, geometryList.vertices[ip.indices[c]].numBrauxIndices):
                jp = geometryList.polygons[geometryList.vertices[ip.indices[c]].brauxIndices[j]]
                if ip == jp or ip.matIndex != jp.matIndex:
                    # The very same polygon is fine, of course, and diff materials
                    # mean these won't get welded anyhow
                    continue
                startMatch = False
                for jpv in range(0, jp.numIndices):
                    if vRemapper[jp.indices[jpv]] == vRemapper[ip.indices[0]]:
                        startMatch = True
                        break
                if startMatch:
                    endMatch = True
                    for ipv in range(0, ip.numIndices):
                        if vRemapper[jp.indices[jpv]] != vRemapper[ip.indices[ipv]]:
                            endMatch = False
                            break
                        jpv += 1
                        if jpv >= jp.numIndices:
                            jpv = 0
                if startMatch and endMatch:
                    jp.id = -1
    GCondCullTaggedPolygons(geometryList)
    _rtGCondDestroyVertexPolygonReference(geometryList)
    RwFree(vRemapper)
    vRemapper = None

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondRemoveSliversPipelineNode removes slivers and faces with fewer
# than three vertices. Subsequently, it
# remaps removing any unused vertices.
#
# \param geometryList a pointer to the list of geometry
#
# \see RtGCondCullZeroAreaPolygonsPipelineNode
# \see RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode
# \see RtGCondLimitUVsPipelineNode
# \see RtGCondWeldVerticesPipelineNode
void
def RtGCondRemoveSliversPipelineNode(geometryList):
    RwInt32 i, ct, cpo
    ip: "RtGCondPolygon" = None
    RwV3d a, b, c, e, f
    pCheckSum = 0, newIndex
    RtGCondPolygon *newPolygons, *tempNewPolygons
    RtGCondPolygon *tempOldPolygons, *p

    RWAPIFUNCTION(RWSTRING("RtGCondRemoveSliversPipelineNode"))

    # General Z-code for really bad scenes (after bad geometry perturbation):
    # Removes polygons with less than 3 vertices, slivers of the
    # form  *------------+ and of the form  +-----+------+


    # Remove collapsed faces and unused vertices...
    p = geometryList.polygons
    for i in range(0, geometryList.numPolygons):
        if geometryList.polygons[i].numIndices >= 3:
            pCheckSum += 1
        p += 1


    # Here, we need to squish polygon array...
    newPolygons = RwMalloc(len(RtGCondPolygon) * pCheckSum, rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE | rwID_GEOMCONDPLUGIN)

    tempNewPolygons = newPolygons
    tempOldPolygons = geometryList.polygons
    newIndex = 0
    for i in range(0, geometryList.numPolygons):
        if tempOldPolygons.numIndices >= 3:
            # Copy all vertex attributes from old position to new
            *tempNewPolygons = *tempOldPolygons

            newIndex += 1
            tempNewPolygons += 1
        elif tempOldPolygons.numIndices > 0:
            /* Z-code */
            RtGCondFreeIndices(tempOldPolygons)
            if GCUserDataCallBacks.destroyPolygonUserdata:
                GCUserDataCallBacks.destroyPolygonUserdata(tempOldPolygons.pUserData)
        tempOldPolygons += 1
    RWASSERT(newIndex == pCheckSum)

    RwFree(geometryList.polygons)
    geometryList.polygons = newPolygons
    geometryList.numPolygons = pCheckSum

    RtGCondRemapVerticesPipelineNode(geometryList)
    RtGCondCullZeroAreaPolygonsPipelineNode(geometryList, 0.0)



    # Remove slivers...

    # for ALL polygons
    for i in range(0, geometryList.numPolygons):
        ip = geometryList.polygons[i]

        if ip.id == -1:
            continue

        # For all vertices of the polygon
        # For each polygon attached to vertex, test the rest of the indices
        if ip.numIndices == 3:
            for ct in range(0, ip.numIndices):
                cpo = ct + 1
                if cpo == ip.numIndices:
                    cpo = 0

                if GCondPositionEqual(geometryList.vertices[ip.indices[ct]].position, geometryList.vertices[ip.indices[cpo]].position):
                    ip.id = -1
    GCondCullTaggedPolygons(geometryList)



    # Remove awkward slivers...

    # for ALL polygons
    for i in range(0, geometryList.numPolygons):
        ip = geometryList.polygons[i]

        if ip.id == -1:
            continue

        if ip.numIndices == 3:
            # For all vertices of the polygon
            # For each polygon attached to vertex, test the rest of the indices
            a = geometryList.vertices[ip.indices[0]].position
            b = geometryList.vertices[ip.indices[1]].position
            c = geometryList.vertices[ip.indices[2]].position
            RwV3dSub(e, b, a)
            RwV3dSub(f, c, a)
            RtGCondNormalize(e)
            RtGCondNormalize(f)

            if (GCondEqualZero(e.x - f.x, GCONDZERO) and GCondEqualZero(e.y - f.y, GCONDZERO) and GCondEqualZero(e.z - f.z, GCONDZERO)) or (GCondEqualZero(e.x + f.x, GCONDZERO) and GCondEqualZero(e.y + f.y, GCONDZERO) and GCondEqualZero(e.z + f.z, GCONDZERO)):
                ip.id = -1
    GCondCullTaggedPolygons(geometryList)

    RWRETURNVOID()



#
# Geometry Conditioning Controllers

#
# \ingroup rtgcond
# \ref RtGCondFixAndFilterGeometryPipeline a provided, custom pipeline used
# by RenderWare Graphics' \ref rtworldimport under geometry conditioning.
# Comprises a number of pipelined tools (filters and fixers). Prepares
# geometry for polygon welding and platform specific conditioning.
#
# \param geometryList a pointer to the list of geometry
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtGCondCullZeroAreaPolygonsPipelineNode
# \see RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode
# \see RtGCondLimitUVsPipelineNode
# \see RtGCondWeldVerticesPipelineNode
RwBool
def RtGCondFixAndFilterGeometryPipeline(geometryList):
    RWAPIFUNCTION(RWSTRING("RtGCondFixAndFilterGeometryPipeline"))

    # Tidy up the normals - we want them at high precision
    GCondRenormalizeNormals(geometryList.vertices, geometryList.numVertices)

    # Weld vertices - two-passes: the first moves all vertices in unison (which
    # is not possible if there's any constraints) to
    # keep the world sealed, the second then honors the other parameters.
    # this is not a mesh welder as such, it just reduces near identicals,
    # and helps with slivers).
    RtGCondWeldVerticesPipelineNode(geometryList, GCParams.weldThreshold, -1.0, -1.0, -1.0, True, False, False, False)
    RtGCondWeldVerticesPipelineNode(geometryList, 0.0, GCParams.flags & rtGCONDNORMALS ? GCParams.angularThreshold : -1.0, GCParams.flags & rtGCONDTEXTURES ? GCParams.uvThreshold : -1.0, GCParams.flags & rtGCONDPRELIT ? GCParams.preLitThreshold : -1.0, False, True, False, True)

    RtGCondRemoveSliversPipelineNode(geometryList)
    RtGCondRemoveIdenticalPolygonsPipelineNode(geometryList)

    if GCParams.areaThreshold >= 0.0:
        # Cull zero area polygons - no point rendering a load of invisible geometry
        RtGCondCullZeroAreaPolygonsPipelineNode(geometryList, GCParams.areaThreshold)

    # Unshare the vertices. Could fail due to not enough memory.
    if not RtGCondUnshareVerticesPipelineNode(geometryList):
        RWRETURN(False)

    RtGCondLimitUVsPipelineNode(geometryList, GCParams.uvLimitMin, GCParams.uvLimitMax, GCParams.texelLimits)

    # Finally, make sure shared vertices is allowed, this was undone by
    # a call to RtGCondUnshareVerticesPipelineNode
    RtGCondWeldVerticesPipelineNode( geometryList, 0.0, 0.0, 0.0, 0.0, False, True, False, False)

    # Duplicate vertices on material boundaries and sort by material
    RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode(geometryList)
    RtGCondSortVerticesOnMaterialPipelineNode(geometryList)

    RWRETURN(True)

#
# \ingroup rtgcond
# \ref RtGCondGroundUVs shifts uvs values so that the smallest value in u and v
# is in the range [0..1)
#
# \param geometryList a pointer to the list of geometry
#
# \see RtGCondLimitUVsPipelineNode
void
def RtGCondGroundUVs(geometryList):
    # Efficiency: O(n); where n is the number of polygons

    polyIndex: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RtGCondGroundUVs"))

    # For all polygons
    for polyIndex in range(0, geometryList.numPolygons):
        i: "RwInt32" = None
        v: "RwInt32" = None
        limitUVOffset = [None] * 2  # was RwReal[2]
        uMin = [None] * rwMAXTEXTURECOORDS  # was RwReal[rwMAXTEXTURECOORDS]
        uMax = [None] * rwMAXTEXTURECOORDS  # was RwReal[rwMAXTEXTURECOORDS]
        vMin = [None] * rwMAXTEXTURECOORDS  # was RwReal[rwMAXTEXTURECOORDS]
        vMax = [None] * rwMAXTEXTURECOORDS  # was RwReal[rwMAXTEXTURECOORDS]
        numUVs = 0

        for i in range(0, rwMAXTEXTURECOORDS):
            uMin[i] = RwRealMAXVAL
            uMax[i] = RwRealMINVAL
            vMin[i] = RwRealMAXVAL
            vMax[i] = RwRealMINVAL


        # Calculate min & max u & v...
        # For all verts
        for v in range(0, geometryList.polygons[polyIndex].numIndices):
            vertex = &geometryList.vertices[geometryList.polygons[polyIndex].indices[v]]
            j: "RwInt32" = None

            numUVs = geometryList.numUVs
            for j in range(0, numUVs):
                if rwTEXTUREADDRESSWRAP == GCParams.textureMode[j]:
                    texCoords = vertex.texCoords[j]
                    if uMin[j] > texCoords.u:
                        uMin[j] = texCoords.u
                    if uMax[j] < texCoords.u:
                        uMax[j] = texCoords.u
                    if vMin[j] > texCoords.v:
                        vMin[j] = texCoords.v
                    if vMax[j] < texCoords.v:
                        vMax[j] = texCoords.v

        # Iterate on all uvs, applying the limit filter
        for i in range(0, numUVs):
            if rwTEXTUREADDRESSWRAP == GCParams.textureMode[i]:
                uv: "RwInt32" = None
                min = [None] * 2  # was RwReal[2]
                max = [None] * 2  # was RwReal[2]

                min[0] = uMin[i]
                min[1] = vMin[i]
                max[0] = uMax[i]
                max[1] = vMax[i]
                limitUVOffset[0] = 0.0
                limitUVOffset[1] = 0.0

                for uv in range(0, 2):
                    max[uv] -= (RwFloor(min[uv]))
                    limitUVOffset[uv] -= (RwFloor(min[uv]))
                    min[uv] -= (RwFloor(min[uv]))
                for v in range(0, geometryList.polygons[polyIndex].numIndices):
                    vertex = &geometryList.vertices[geometryList.polygons[polyIndex].indices[v]]

                    vertex.texCoords[i].u += limitUVOffset[0]
                    vertex.texCoords[i].v += limitUVOffset[1]

    RWRETURNVOID()

RwInt32: "static" = None
def ImportSortPolygonCmp(a, b):
    paPolygon = a
    pbPolygon = b
    paCentroid = (paPolygon.pInternalData)
    pbCentroid = (pbPolygon.pInternalData)
    dec = 100.0
    /* 10^#Decimal_places */

    RWFUNCTION(RWSTRING("ImportSortPolygonCmp"))

    if (RwInt32FromRealMacro(paCentroid.x * dec - pbCentroid.x * dec)) != 0:
        RWRETURN(RwInt32FromRealMacro(paCentroid.x * dec - pbCentroid.x * dec))
    if (RwInt32FromRealMacro(paCentroid.z * dec - pbCentroid.z * dec)) != 0:
        RWRETURN(RwInt32FromRealMacro(paCentroid.z * dec - pbCentroid.z * dec))
    RWRETURN(RwInt32FromRealMacro(paCentroid.y * dec - pbCentroid.y * dec))


#
# \ingroup rtgcond
# \ref RtGCondDecimateAndWeldGeometryPipeline a provided, custom pipeline used
# by RenderWare Graphics' \ref rtworldimport under geometry conditioning.
# Comprises a number of pipelined tools (welders). Prepares geometry for
# platform specific conditioning.
#
# \param geometryList a pointer to the list of geometry
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtWingCreate
# \see RtWingEdgeDecimation
RwBool
def RtGCondDecimateAndWeldGeometryPipeline(geometryList):
    i: "RwInt32" = None
    wings: "RtWings" = None
    centroids = RwMalloc(len(RwV3d) * geometryList.numPolygons, rwMEMHINTDUR_FUNCTION | rwID_GEOMCONDPLUGIN)

    RWAPIFUNCTION(RWSTRING("RtGCondDecimateAndWeldGeometryPipeline"))

    GCondRenormalizeNormals(geometryList.vertices, geometryList.numVertices)

    # Unshare the vertices. Could fail due to not enough memory.
    if not RtGCondUnshareVerticesPipelineNode(geometryList):
        RWRETURN(False)

    # Prerequiste for super-efficient UV-translation
    RtGCondGroundUVs(geometryList)
    # Make sure we haven't breech any limits by doing this
    RtGCondLimitUVsPipelineNode(geometryList, GCParams.uvLimitMin, GCParams.uvLimitMax, GCParams.texelLimits)

    # Another prerequiste for super-efficient UV-translation
    for i in range(0, geometryList.numPolygons):
        centroids[i].x = (geometryList.vertices[geometryList.polygons[i].indices[0]].position.x + geometryList.vertices[geometryList.polygons[i].indices[1]].position.x + geometryList.vertices[geometryList.polygons[i].indices[2]].position.x) / 3.0
        centroids[i].y = (geometryList.vertices[geometryList.polygons[i].indices[0]].position.y + geometryList.vertices[geometryList.polygons[i].indices[1]].position.y + geometryList.vertices[geometryList.polygons[i].indices[2]].position.y) / 3.0
        centroids[i].z = (geometryList.vertices[geometryList.polygons[i].indices[0]].position.z + geometryList.vertices[geometryList.polygons[i].indices[1]].position.z + geometryList.vertices[geometryList.polygons[i].indices[2]].position.z) / 3.0
        geometryList.polygons[i].pInternalData = (centroids[i])

    qsort(geometryList.polygons, geometryList.numPolygons, len(RtGCondPolygon), ImportSortPolygonCmp)

    RwFree(centroids)
    centroids = None

    # Exit if we failed to create the structure. Probably not enough memory.
    if not RtWingCreate(wings, geometryList):
        RWRETURN(False)

    RtWingEdgeDecimation(wings, geometryList)
    RtWingConvexPartitioning(wings, geometryList, GCParams.convexPartitioningMode)
    RtWingDestroy(wings)

    RtGCondRemoveSliversPipelineNode(geometryList)
    RtGCondCullZeroAreaPolygonsPipelineNode(geometryList, 0.0)
    RtGCondRemapVerticesPipelineNode(geometryList)

    # Finally, make sure shared vertices is allowed, this was undone by
    # a call to RtGCondUnshareVerticesPipelineNode
    RtGCondWeldVerticesPipelineNode( geometryList, 0.0, 0.0, 0.0, 0.0, False, True, False, False)

    # Duplicate vertices on material boundaries and sort by material
    RtGCondUnshareVerticesOnMaterialBoundariesPipelineNode(geometryList)
    RtGCondSortVerticesOnMaterialPipelineNode(geometryList)

    RWRETURN(True)

#
# \ingroup rtgcond
# \ref RtGCondSetGeometryConditioningPipeline sets the geometry conditioning
# pipeline that \ref RtGCondApplyGeometryConditioningPipeline will call.
#
# \param pipeline a pointer to a predefined RtGCondGeometryConditioningPipeline
#
# \see RtGCondGetGeometryConditioningPipeline
# \see RtGCondApplyGeometryConditioningPipeline
# \see RtGCondFixAndFilterGeometryPipeline
# \see RtGCondDecimateAndWeldGeometryPipeline
void
def RtGCondSetGeometryConditioningPipeline(pipeline):
    RWAPIFUNCTION(RWSTRING("RtGCondSetGeometryConditioningPipeline"))

    conditioningPipeline = pipeline

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondGetGeometryConditioningPipeline gets the geometry conditioning
# pipeline that \ref RtGCondApplyGeometryConditioningPipeline will call.
#
# \returns a pointer to the RtGCondGeometryConditioningPipeline
#
# \see RtGCondSetGeometryConditioningPipeline
# \see RtGCondApplyGeometryConditioningPipeline
# \see RtGCondFixAndFilterGeometryPipeline
# \see RtGCondDecimateAndWeldGeometryPipeline
RtGCondGeometryConditioningPipeline
def RtGCondGetGeometryConditioningPipeline():
    RWAPIFUNCTION(RWSTRING("RtGCondGetGeometryConditioningPipeline"))

    RWRETURN(conditioningPipeline)

#
# \ingroup rtgcond
# \ref RtGCondApplyGeometryConditioningPipeline actions the geometry conditioning
# pipeline set by \ref RtGCondSetGeometryConditioningPipeline.
#
# \param geometryList a pointer to the list of geometry
#
# \see RtGCondSetGeometryConditioningPipeline
# \see RtGCondGetGeometryConditioningPipeline
# \see RtGCondFixAndFilterGeometryPipeline
# \see RtGCondDecimateAndWeldGeometryPipeline
void
def RtGCondApplyGeometryConditioningPipeline(geometryList):
    RWAPIFUNCTION(RWSTRING("RtGCondApplyGeometryConditioningPipeline"))

    if conditioningPipeline:
        conditioningPipeline(geometryList)

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondFreeVertices destroys the vertices in the geometry list.
#
# \param geometryList a pointer to the list of geometry
#
# \see RtGCondAllocateVertices
void
def RtGCondFreeVertices(geometryList):
    RWAPIFUNCTION(RWSTRING("RtGCondFreeVertices"))

    RwFree(geometryList.vertices)
    geometryList.vertices = None
    geometryList.numVertices = 0

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondAllocateVertices allocates space for a number of vertices
#
# \param geometryList a pointer to the list of geometry
# \param num the number of vertices to allocate
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtGCondAllocatePolygons
# \see RtGCondFreeVertices
RwBool
def RtGCondAllocateVertices(geometryList, num):
    RWAPIFUNCTION(RWSTRING("RtGCondAllocateVertices"))

    RWASSERT (num > 0)
    geometryList.vertices = RwMalloc(len(RtGCondVertex) * num, rwMEMHINTDUR_FUNCTION | rwID_GEOMCONDPLUGIN | rwMEMHINTFLAG_RESIZABLE)
    if geometryList.vertices == None:
        geometryList.numVertices = 0
        RWRETURN(False)

    geometryList.numVertices = num

    RWRETURN(True)

#
# \ingroup rtgcond
# \ref RtGCondFreePolygons destroys the polygons in the geometry list.
#
# \param geometryList a pointer to the list of geometry
#
# \see RtGCondAllocatePolygons
void
def RtGCondFreePolygons(geometryList):
    RWAPIFUNCTION(RWSTRING("RtGCondFreePolygons"))

    RwFree(geometryList.polygons)
    geometryList.polygons = None
    geometryList.numPolygons = 0

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondAllocatePolygons allocates space for a number of polygons
#
# \param geometryList a pointer to the list of geometry
# \param num the number of polygons to allocate
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtGCondAllocateVertices
# \see RtGCondFreePolygons
RwBool
def RtGCondAllocatePolygons(geometryList, num):
    RWAPIFUNCTION(RWSTRING("RtGCondAllocatePolygons"))

    RWASSERT (num > 0)
    geometryList.polygons = RwMalloc(len(RtGCondPolygon) * num, rwID_GEOMCONDPLUGIN | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
    if geometryList.polygons == None:
        geometryList.numPolygons = 0
        RWRETURN(False)

    geometryList.numPolygons = num

    RWRETURN(True)

#
# \ingroup rtgcond
# \ref RtGCondFreeIndices destroys the indices of the given polygon.
#
# \param polygon a pointer to the polygon
#
# \see RtGCondAllocateIndices
void
def RtGCondFreeIndices(polygon):
    RWAPIFUNCTION(RWSTRING("RtGCondFreeIndices"))

    RWASSERT(polygon)
    RWASSERT(polygon.indices)
    RWASSERT(polygon.numIndices)

    RwFree(polygon.indices)
    polygon.indices = None
    polygon.numIndices = 0

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondAllocateIndices allocates space for a number of indices of a
# polygon.
#
# \param polygon a pointer to the polygon
# \param num the number of indices to allocate
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtGCondReallocateIndices
# \see RtGCondFreeIndices
RwBool
def RtGCondAllocateIndices(polygon, num):
    RWAPIFUNCTION(RWSTRING("RtGCondAllocateIndices"))

    RWASSERT (num > 0)
    polygon.indices = RwMalloc(len(RwInt32) * num, rwMEMHINTDUR_EVENT | rwID_GEOMCONDPLUGIN)
    if polygon.indices == None:
        polygon.numIndices = 0
        RWRETURN(False)

    polygon.numIndices = num

    RWRETURN(True)

#
# \ingroup rtgcond
# \ref RtGCondReallocateIndices reallocates space for a number of indices of a
# polygon.
#
# \param polygon a pointer to the polygon
# \param num the number of indices to allocate
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtGCondAllocateIndices
RwBool
def RtGCondReallocateIndices(polygon, num):
    newIndices: "RwInt32" = None
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RtGCondReallocateIndices"))

    if num > 0:
        newIndices = RwMalloc(len(RwInt32) * num, rwMEMHINTDUR_EVENT | rwID_GEOMCONDPLUGIN)
        if newIndices == None:
            polygon.numIndices = 0
            RWRETURN(False)

        for i in range(0, RWMIN(polygon.numIndices, num)):
            newIndices[i] = polygon.indices[i]
        if polygon.indices != None:
            RwFree(polygon.indices)
        polygon.indices = newIndices
        polygon.numIndices = num
    else:
        if polygon.indices != None:
            RwFree(polygon.indices)
            polygon.indices = None
            polygon.numIndices = 0

    RWRETURN(True)

#
# \ingroup rtgcond
# \ref RtGCondReallocateVertices reallocates space for a number of vertices.
#
# \param geometryList a pointer to the list of geometry
# \param num the number of vertices to reallocate
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtGCondReallocateIndices
# \see RtGCondReallocatePolygons
# \see RtGCondAllocateVertices
RwBool
def RtGCondReallocateVertices(geometryList, num):
    RWAPIFUNCTION(RWSTRING("RtGCondReallocateVertices"))

    RWASSERT(num > 0)

    geometryList.numVertices = num
    geometryList.vertices = RwRealloc(geometryList.vertices, len(RtGCondVertex) * num, rwMEMHINTDUR_EVENT | rwID_GEOMCONDPLUGIN | rwMEMHINTFLAG_RESIZABLE)
    if geometryList.vertices == None:
        geometryList.numVertices = 0
        RWRETURN(False)

    RWRETURN(True)

#
# \ingroup rtgcond
# \ref RtGCondReallocatePolygons reallocates space for a number of polygons.
#
# \param geometryList a pointer to the list of geometry
# \param num the number of polygons to reallocate
#
# \return TRUE if successful, FALSE otherwise
#
# \see RtGCondReallocateIndices
# \see RtGCondReallocateVertices
# \see RtGCondAllocatePolygons
RwBool
def RtGCondReallocatePolygons(geometryList, num):
    newPolygons: "RtGCondPolygon" = None
    RwInt32 i, j

    RWAPIFUNCTION(RWSTRING("RtGCondReallocatePolygons"))

    RWASSERT(num > 0)

    newPolygons = RwMalloc(len(RtGCondPolygon) * num, rwMEMHINTDUR_EVENT | rwID_GEOMCONDPLUGIN | rwMEMHINTFLAG_RESIZABLE)
    if newPolygons == None:
        geometryList.numPolygons = 0
        RWRETURN(False)

    for i in range(0, RWMIN(geometryList.numPolygons, num)):
        newPolygons[i] = geometryList.polygons[i]
        for j in range(0, geometryList.polygons[i].numIndices):
            newPolygons[i].indices[j] = geometryList.polygons[i].indices[j]
    if geometryList.polygons != None:
        RtGCondFreePolygons(geometryList)
    geometryList.polygons = newPolygons
    geometryList.numPolygons = num

    RWRETURN(True)
#
# \ingroup rtgcond
# \ref RtGCondParametersSet is used to set up a list of geometry conditioning
# parameters used by the provided geometry conditioning pipelines.
#
# \param gcParams a pointer to \ref RtGCondParameters
#
# \see RtGCondParametersGet
# \see RtGCondParametersInit
# \see RtGCondFixAndFilterGeometryPipeline
void
def RtGCondParametersSet(gcParams):
    RWAPIFUNCTION(RWSTRING("RtGCondParametersSet"))

    GCParams = gcParams

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondParametersGet is used to get a list of geometry conditioning
# parameters used by the provided geometry conditioning pipelines.
#
# \return a pointer to \ref RtGCondParameters
#
# \see RtGCondParametersSet
# \see RtGCondParametersInit
# \see RtGCondFixAndFilterGeometryPipeline
RtGCondParameters*
def RtGCondParametersGet():
    RWAPIFUNCTION(RWSTRING("RtGCondParametersGet"))

    RWRETURN(GCParams)

#
# \ingroup rtgcond
# \ref RtGCondParametersInit is used to initialize a list of geometry conditioning
# parameters used by the provided geometry conditioning pipelines.
#
# \param gcParams a pointer to \ref RtGCondParameters
#
# \see RtGCondParametersSet
# \see RtGCondParametersGet
# \see RtGCondFixAndFilterGeometryPipeline
void
def RtGCondParametersInit(gcParams):
    i: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RtGCondParametersInit"))

    gcParams.flags = rtGCONDNORMALS | rtGCONDTEXTURES |
    rtGCONDPRELIT
    gcParams.weldThreshold = (RwReal)0.001
    gcParams.angularThreshold = (RwReal)1.0
    gcParams.uvThreshold = (0.5/128.0)
    gcParams.preLitThreshold = (2.0/256.0)
    gcParams.areaThreshold = (RwReal)0.0
    gcParams.uvLimitMin = (RwReal)-16.0
    gcParams.uvLimitMax = (RwReal)16.0
    gcParams.texelLimits = False
    for i in range(0, rwMAXTEXTURECOORDS):
        gcParams.textureMode[i] = rwTEXTUREADDRESSWRAP
    gcParams.polyNormalsThreshold = (RwReal)0.01
    gcParams.polyUVsThreshold = (RwReal)0.01
    gcParams.polyPreLitsThreshold = (RwReal)0.01
    gcParams.decimationMode = 0
    gcParams.decimationPasses = 5
    gcParams.convexPartitioningMode = rtWINGEDGEPARTITIONTACK

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondSetUserdataCallBacks sets user callbacks which are called when
# cloning, interpolation, splitting and destroying operation are processed.
#
# \param cloneVertexUserdataCB the callback for cloning
# \param interpVertexUserdataCB the callback for interpolating
# \param splitPolygonUserdataCB the callback for splitting
# \param destroyVertexUserdataCB the callback for destroying vertices
# \param destroyPolygonUserdataCB the callback for destroying polygons
void
def RtGCondSetUserdataCallBacks(cloneVertexUserdataCB, interpVertexUserdataCB, splitPolygonUserdataCB, destroyVertexUserdataCB, destroyPolygonUserdataCB):
    RWAPIFUNCTION(RWSTRING("RtGCondSetUserdataCallBacks"))

    GCUserDataCallBacks.destroyVertexUserdata =
    destroyVertexUserdataCB
    GCUserDataCallBacks.cloneVertexUserdata =
    cloneVertexUserdataCB
    GCUserDataCallBacks.interpVertexUserdata =
    interpVertexUserdataCB
    GCUserDataCallBacks.destroyPolygonUserdata =
    destroyPolygonUserdataCB
    GCUserDataCallBacks.splitPolygonUserdata =
    splitPolygonUserdataCB

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondMaterialGetUVLimits is used to get already pre-calculated per
# material per UV set texel based UV limits. There are two ways UV limiting
# can be done. The first is using the standard UV limits which are texture
# independent, and the second is to specify the limits in texels, in which
# case UV limits are calculated by: limitUMin = minUvTexelLimit / textureWidth
# etc. Depending on the texelLimits parameter \ref RtGCondLimitUVsPipelineNode
# function will use the limits passed to it by the parameters or use
# this function to get the limits stored in the materials.
#
# \param mat from which to get the texel based UV limits
# \param uvSet for which to query the values
# \param uMin the pointer to the value to receive the min limit in U direction
# \param uMax the pointer to the value to receive the max limit in U direction
# \param vMin the pointer to the value to receive the min limit in V direction
# \param vMax the pointer to the value to receive the max limit in V direction
#
# \see RtGCondMaterialSetUVLimits, RtGCondLimitUVsPipelineNode
void
def RtGCondMaterialGetUVLimits(mat, uvSet, uMin, uMax, vMin, vMax):
    RWAPIFUNCTION(RWSTRING("RtGCondMaterialGetUVLimits"))

    *uMin = GCONDGETCONSTMATERIALDATA(mat).uvLimits[uvSet].u.min
    *uMax = GCONDGETCONSTMATERIALDATA(mat).uvLimits[uvSet].u.max
    *vMin = GCONDGETCONSTMATERIALDATA(mat).uvLimits[uvSet].v.min
    *vMax = GCONDGETCONSTMATERIALDATA(mat).uvLimits[uvSet].v.max

    RWRETURNVOID()

#
# \ingroup rtgcond
# \ref RtGCondMaterialSetUVLimits is used to set already pre-calculated per
# material per UV set texel based UV limits. There are two ways UV limiting
# can be done. The first is using the standard UV limits which are texture
# independent, and the second is to specify the limits in texels, in which
# case UV limits are calculated by: limitUMin = minUvTexelLimit / textureWidth
# etc. Depending on the texelLimits parameter \ref RtGCondLimitUVsPipelineNode
# function will use the limits passed to it by the parameters or get the
# limits stored in the materials.
#
# \param mat to which to store the texel based UV limits
# \param uvSet for which to store the values
# \param uMin value of the min limit in U direction to store
# \param uMax value of the max limit in U direction to store
# \param vMin value of the min limit in V direction to store
# \param vMax value of the max limit in V direction to store
#
# \see RtGCondMaterialGetUVLimits, RtGCondLimitUVsPipelineNode
void
def RtGCondMaterialSetUVLimits(mat, uvSet, uMin, uMax, vMin, vMax):
    RWAPIFUNCTION(RWSTRING("RtGCondMaterialSetUVLimits"))

    GCONDGETMATERIALDATA(mat).uvLimits[uvSet].u.min = uMin
    GCONDGETMATERIALDATA(mat).uvLimits[uvSet].u.max = uMax
    GCONDGETMATERIALDATA(mat).uvLimits[uvSet].v.min = vMin
    GCONDGETMATERIALDATA(mat).uvLimits[uvSet].v.max = vMax

    RWRETURNVOID()

static void *
def GCondMaterialConstructor(object, __RWUNUSED__, __RWUNUSED__):
    i: "RwInt32" = None
    matData = GCONDGETMATERIALDATA(object)

    RWFUNCTION(RWSTRING("GCondMaterialConstructor"))

    for i in range(0, rwMAXTEXTURECOORDS):
        matData.uvLimits[i].u.min = -RwRealMAXVAL
        matData.uvLimits[i].u.max = RwRealMAXVAL
        matData.uvLimits[i].v.min = -RwRealMAXVAL
        matData.uvLimits[i].v.max = RwRealMAXVAL

    RWRETURN(object)

static void *
def GCondMaterialCopy(dstObject, srcObject, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("GCondMaterialCopy"))

    *GCONDGETMATERIALDATA(dstObject) = *GCONDGETCONSTMATERIALDATA(srcObject)

    RWRETURN(dstObject)

#
# \ingroup rtgcond
# \ref RtGCondInitialize is used to initialize the geometry conditioning toolkit
# with the RenderWare Graphics system. The toolkit must be initialized after
# initializing the system with \ref RwEngineInit and calling RpWorldPluginAttach,
# and before opening the system with \ref RwEngineOpen.
#
# \return \ref RwBool, TRUE if successful, FALSE if an error occurs.
#
# \see RwEngineInit
# \see RwEngineOpen
RwBool
def RtGCondInitialize():
    RWAPIFUNCTION(RWSTRING("RtGCondInitialize"))

    # Extend material with uv limit information.
    GCondMaterialDataOffset =
    RpMaterialRegisterPlugin(len(GCondMaterialData), rwID_GEOMCONDPLUGIN, GCondMaterialConstructor, None, GCondMaterialCopy)
    RWASSERT(0 < GCondMaterialDataOffset)
    if GCondMaterialDataOffset <= 0:
        RWRETURN(False)

    RWRETURN(True)
