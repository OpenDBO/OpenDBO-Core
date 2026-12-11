# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/d3d8/crease.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rptoon/d3d8/crease.c` (729 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
from edgerender import *  # noqa: F403 (it is fine)

from crease import *  # noqa: F403 (it is fine)
from brutesilhouette import *  # noqa: F403 (it is fine)

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

#
# crease edge rendering

RPTOON_COLINEAR_EDGE_THRESHOLD = -0.8
RPTOON_SHARP_EDGE_THRESHOLD = 0.95
RPTOON_REALLY_SHARP_EDGE_THRESHOLD = 0.999

# project a 2D vertex back to 3D
BackProject = lambda _vertex: None
{ \
(_vertex).x *= (_vertex).z; \
(_vertex).y *= (_vertex).z; \

#
# walk along side of f[0], around v[0] from firstEdge
#
# pivotVertexIndex = firstEdge.v[0]
# currentFaceIndex = firstEdge.face[0]
# edge = firstEdge;
# nextEdge = edge.edgefv[0][0];
#
# do
# {
# //do something with edge
#
# edge = nextEdge;
#
# vsub = (edge.v[0] == pivotVertexIndex) ? 0 : 1;       //want same vertex
# fsub = (edge.face[0] == currentFaceIndex) ? 1 : 0;    //want different face
#
# nextEdge = edge.edgefv[fsub][vsub];
# }
# while (edge != firstEdge && edge != noNextEdge)
#

RwInt32: "static" = None
def FindNextCreaseOrSilhoutteEdge(toonGeo, firstEdge, faceSub, vertexSub):
    pivotVertexIndex: "rpToonVertexIndex" = None
    currentFaceIndex: "rpToonFaceIndex" = None
    edge: "rpToonEdgeIndex" = None

    RWFUNCTION(RWSTRING("FindNextCreaseOrSilhoutteEdge"))
    RWASSERT(vertexSub == 0 or vertexSub == 1)
    RWASSERT(faceSub == 0 or faceSub == 1)

    pivotVertexIndex = toonGeo.edges[firstEdge].v[vertexSub]
    currentFaceIndex = toonGeo.edges[firstEdge].face[faceSub]

    # start by looking at first edge in desired direction
    edge = toonGeo.edges[firstEdge].edgefv[faceSub][vertexSub]

    while edge != noNextEdge and edge != firstEdge:
        vsub: "RwInt32" = None
        fsub: "RwInt32" = None

        if (edge < toonGeo.numCreaseEdges):
            RWRETURN(edge)

        vsub = (toonGeo.edges[edge].v[0] == pivotVertexIndex) ? 0 : 1; /* want same vertex */

        # want different face
        fsub = (toonGeo.edges[edge].face[0] == currentFaceIndex) ? 1 : 0

        currentFaceIndex = toonGeo.edges[edge].face[fsub]

        # move on to next edge around this vertex
        edge = toonGeo.edges[edge].edgefv[fsub][vsub]

    RWRETURN(edge)

void: "static" = None
def ScreenCameraSpaceProjectionProjectPoint(v0p, v0, x, projection, verts, index):
    vertexCached = &(_rpToonD3D8VertexCache[index])

    RWFUNCTION( RWSTRING( "ScreenCameraSpaceProjectionProjectPoint" ) )

    if vertexCached.ink == None:
        RwV3dTransformPoint(v0, verts[index], projection.matrix)

        vertexCached.camspaceInnerVertex = *v0
    else:
        *v0 = vertexCached.camspaceInnerVertex

    if vertexCached.ink != (void *)0xffffffff:
        oov0z: "RwReal" = None

        vertexCached.ink = (void *)0xffffffff

        oov0z = 1.0 / v0.z
        v0p.x = v0.x * oov0z
        v0p.y = v0.y * oov0z

        vertexCached.camspaceOuterVertex = *v0p
    else:
        *v0p = vertexCached.camspaceOuterVertex

    RWRETURNVOID()

void: "static" = None
def ScreenProjectionProjectPoint(v0p, projection, verts, index):
    vertexCached = &(_rpToonD3D8VertexCache[index])

    RWFUNCTION( RWSTRING( "ScreenProjectionProjectPoint" ) )

    if vertexCached.ink == None:
        RwV3dTransformPoint(vertexCached.camspaceInnerVertex, verts[index], projection.matrix)

    if vertexCached.ink != (void *)0xffffffff:
        oov0z: "RwReal" = None

        vertexCached.ink = (void *)0xffffffff

        oov0z = 1.0 / vertexCached.camspaceInnerVertex.z
        v0p.x = vertexCached.camspaceInnerVertex.x * oov0z
        v0p.y = vertexCached.camspaceInnerVertex.y * oov0z

        vertexCached.camspaceOuterVertex = *v0p
    else:
        *v0p = vertexCached.camspaceOuterVertex

    RWRETURNVOID()

REMOVETHISWHENBACKFACEORDERISPRESERVED = True

void: "static" = None
def FindExtrusionOffsetForCreaseEdge(extrusionOffset, normalizedPerpendicular, extrusionLength, toonGeo, edge, faceSub, vertSub, v0p, v1p, ssp, verts):
    wentAlongCWSide: "RwBool" = None
    nextEdge: "rpToonEdgeIndex" = None

    RWFUNCTION(RWSTRING("FindExtrusionOffsetForCreaseEdge"))

    wentAlongCWSide = (faceSub ^ vertSub)

    nextEdge = FindNextCreaseOrSilhoutteEdge(toonGeo, edge, faceSub, vertSub )

    # RWASSERT( nextEdge != noNextEdge && "Impossible! Crease edges should always have another crease or silhoutte" );

    # n.b. caller is responsible for checking this edge isn't a degenerate

    if (nextEdge == edge) or (nextEdge == noNextEdge):
        # this edge is a dead end - just extrude perpendicular to this segment
        *extrusionOffset = *normalizedPerpendicular

        if not faceSub:
            RwV2dScale(extrusionOffset, extrusionOffset, -1.0)
    else:
        # next edge is a crease/silhoutte edge - extrude along bisector of the two edges

        # get projected coordinate of vertex from next edge that isn't part of this one

        #
        # Need to work out two vectors pointing AWAY from the shared vertex between these edges
        # to calculate bisector.  And they must share exactly one vertex or something's wrong!
        # Z
        # /
        # /   <---- next edge
        # Y----X
        #
        # ^
        # |
        # current edge
        v2: "RwUInt32" = None
        const RwV2d *X, *Y
        Zp: "RwV2d" = None
        RwV2d dXY, dXZ, bisector
        dXZLengthSquare: "RwReal" = None

        if toonGeo.edges[nextEdge].v[0] == toonGeo.edges[edge].v[0]:
            v2 = toonGeo.edges[nextEdge].v[1]
            X = v0p
            Y = v1p
        elif toonGeo.edges[nextEdge].v[0] == toonGeo.edges[edge].v[1]:
            v2 = toonGeo.edges[nextEdge].v[1]
            X = v1p
            Y = v0p
        elif toonGeo.edges[nextEdge].v[1] == toonGeo.edges[edge].v[0]:
            v2 = toonGeo.edges[nextEdge].v[0]
            X = v0p
            Y = v1p
        else:
            RWASSERT((toonGeo.edges[nextEdge].v[1] == toonGeo.edges[edge].v[1]) and "edges must share a vertex!")

            v2 = toonGeo.edges[nextEdge].v[0]
            X = v1p
            Y = v0p

        ScreenProjectionProjectPoint( Zp, ssp, verts, v2)

        dXZ.x = Zp.x - X.x
        dXZ.y = Zp.y - X.y

        dXZLengthSquare = RwV2dDotProduct(dXZ, dXZ)

        dXY.x = Y.x - X.x
        dXY.y = Y.y - X.y

        # #if !defined( NOSSEASM )  (preprocessor? i barely know her)
        if _rwIntelSSEsupported():
            _asm
                movss xmm1, dXY.x
                mulss xmm1, xmm1

                movss xmm2, dXY.y
                mulss xmm2, xmm2

                addss xmm1, xmm2

                rsqrtss xmm0, xmm1

                movss xmm1, dXY.x
                mulss xmm1, xmm0

                movss xmm2, dXY.y
                mulss xmm2, xmm0

                movss dXY.x, xmm1
                movss dXY.y, xmm2
        else:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            dXYLength: "RwReal" = None
            RwV2dNormalizeMacro(dXYLength, dXY, dXY)

        if dXZLengthSquare < (RPTOON_REALLY_SMALL_EDGE_THRESHOLD * RPTOON_REALLY_SMALL_EDGE_THRESHOLD):
            #
            # Next edge is degenerate, let's squish this endpoint down to 0 width
            #
            # RwV2d zero = {0,0};
            # extrusionOffset = zero;
            # extrusionLength = 0.0f;
            #
            # Alternatively, could go perpendicular to this edge by a constant length
            RwV2dPerp(extrusionOffset, dXY)

            if wentAlongCWSide:
                extrusionOffset.x = -(extrusionOffset.x)
                extrusionOffset.y = -(extrusionOffset.y)
        else:
            # next edge is not a degenerate
            cosEdgeAngle: "RwReal" = None

            #
            # If edges are too close to 180 degrees apart,
            # we need a special way of doing the bisector that won't get numerical troubles
            # #if !defined( NOSSEASM )
            if _rwIntelSSEsupported():
                _asm
                    movss xmm0, dXZLengthSquare

                    rsqrtss xmm0, xmm0

                    movss xmm1, dXZ.x
                    mulss xmm1, xmm0

                    movss xmm2, dXZ.y
                    mulss xmm2, xmm0

                    movss dXZ.x, xmm1
                    movss dXZ.y, xmm2
            else:
                pass  # TODO(snake): port the rest of this
                # #endif
            if True:  # scoped block (python does not have those, so here is an if)
                dXZLengthInv: "RwReal" = None

                rwInvSqrtMacro(dXZLengthInv, dXZLengthSquare)

                RwV2dScale( dXZ, dXZ, dXZLengthInv)

            cosEdgeAngle = RwV2dDotProduct(dXY,dXZ)

            if cosEdgeAngle < RPTOON_COLINEAR_EDGE_THRESHOLD:
                # #ifdef REMOVETHISWHENBACKFACEORDERISPRESERVED
                length: "RwReal" = None

                #
                # Edges are nearly colinear - take the average of their perpendiculars for a bisector
                # to extrude along..
                RwV2d dXYperp, dXZperp

                RwV2dPerp(dXYperp, dXY)
                RwV2dPerp(dXZperp, dXZ)

                # and flip them to the appropriate direction
                if wentAlongCWSide:
                    dXZperp.x = -dXZperp.x
                    dXZperp.y = -dXZperp.y
                else:
                    dXYperp.x = -dXYperp.x
                    dXYperp.y = -dXYperp.y

                RwV2dAdd(extrusionOffset, dXYperp, dXZperp )
                RwV2dNormalizeMacro(length, extrusionOffset, extrusionOffset)
                # #else
                if True:  # scoped block (python does not have those, so here is an if)
                    #
                    # RwV2d temp;
                    # if (faceSub)
                    # {
                    # RwV2dSub(&temp, v1p, v0p);
                    # }
                    # else
                    # {
                    # RwV2dSub(&temp, v0p, v1p);
                    # }
                    # RwV2dNormalize(&temp, &temp);
                    # RwV2dPerp(&dXYperp, &temp);
                    # extrusionOffset = dXYperp;
                    *extrusionOffset = *normalizedPerpendicular

                    if not faceSub:
                        extrusionOffset.x = -extrusionOffset.x
                        extrusionOffset.y = -extrusionOffset.y
                # #endif
            else:
                if cosEdgeAngle > RPTOON_REALLY_SHARP_EDGE_THRESHOLD:
                    extrusionLength = 0.0
                else:
                    #
                    # Edges are not degenerates & not colinear, try and find a mitre between them
                    # that gives a constant edge width.

                    # magnitude of a cross b is sin of angle betweem them...
                    sinEdgeAngle = dXY.x * dXZ.y - dXY.y * dXZ.x

                    bisectorOnCWSide = (sinEdgeAngle > 0.0)

                    mitreScaleFactor: "RwReal" = None

                    if bisectorOnCWSide == wentAlongCWSide:
                        dXZLength: "RwReal" = None

                        #
                        # its a silhoutte edge and it's less than 90 degrees wide and it's not very sharp
                        # - extrude by right length along silhoutte segment
                        *extrusionOffset = dXZ

                        mitreScaleFactor = RwRealAbs( 1.0 / sinEdgeAngle )
                        # #ifdef REMOVETHISWHENBACKFACEORDERISPRESERVED
                        if bisectorOnCWSide != wentAlongCWSide:
                            extrusionOffset.x = -extrusionOffset.x
                            extrusionOffset.y = -extrusionOffset.y
                        # #endif
                        #
                        # it'd be mad to stretch out longer than the actual edge where trying to follow
                        # so clamp it!
                        rwSqrtMacro(dXZLength, dXZLengthSquare)

                        if mitreScaleFactor * extrusionLength > dXZLength:
                            mitreScaleFactor = dXZLength / extrusionLength

                        #
                        # If there was a sharp edge, limit the scale factor to something sensible.
                        # For outside edges, might want to introduce another line segment along the bisector,
                        # or break the line going perpendicular rather than along the bisector.
                        if cosEdgeAngle > RPTOON_SHARP_EDGE_THRESHOLD:
                            # scale back sharpish corners
                            mitreScaleFactor *= (1.0 - cosEdgeAngle) / (1.0 - RPTOON_SHARP_EDGE_THRESHOLD)

                        # scale corner to have constant edge width
                        extrusionLength *= mitreScaleFactor
                    else:
                        #
                        # If there was a sharp edge, limit the scale factor to something sensible.
                        # For outside edges, might want to introduce another line segment along the bisector,
                        # or break the line going perpendicular rather than along the bisector.
                        if cosEdgeAngle > RPTOON_SHARP_EDGE_THRESHOLD:
                            # scale back sharpish corners
                            mitreScaleFactor = (1.0 - cosEdgeAngle) / (1.0 - RPTOON_SHARP_EDGE_THRESHOLD)
                        else:
                            length: "RwReal" = None
                            cosTheta: "RwReal" = None

                            #
                            # It's a crease edge with a well conditioned bisector, extrude along that

                            RwV2dAdd(bisector, dXY, dXZ )

                            #
                            # Bisector may be on clockwise or counter clockwise side depending which had the smaller angle
                            # We need to match bisector to the direction we went to find the next edge by negating it
                            # if necessary.
                            #
                            # Use cross product test to determine direction,
                            # if dXY x dXZ is out of page, bisector is on cw side, else ccw side
                            # #ifdef REMOVETHISWHENBACKFACEORDERISPRESERVED
                            if bisectorOnCWSide != wentAlongCWSide:
                                bisector.x = -bisector.x
                                bisector.y = -bisector.y
                            # #endif
                            RwV2dNormalizeMacro(length, bisector, bisector)
                            *extrusionOffset = bisector

                            cosTheta = RwV2dDotProduct(bisector, normalizedPerpendicular)
                            mitreScaleFactor = RwRealAbs( 1.0 / cosTheta )

                        # scale corner to have constant edge width
                        extrusionLength *= mitreScaleFactor
                /* Too sharp */
            /* not colinear */
        /* not a degenerate */

    extrusionOffset.x *= extrusionLength
    extrusionOffset.y *= extrusionLength

    RWRETURNVOID()

# crease line render functions - needs the line render code
void
_rpToonCreaseRender(RpToonGeo *toonGeo, const RwV3d *verts, const ScreenSpaceProjection *ssp)
    zBias = RpToonGetCreaseZBias()
    renderInitialized = False
    i: "rpToonEdgeIndex" = None

    RWFUNCTION(RWSTRING("_rpToonCreaseRender"))

    RWASSERT(toonGeo)

    RWASSERT(toonGeo.edgeInkIDsOptimized and "Use RpToonGeoOptimizeEdgeInkIDs before rendering")

    RWASSERT(RpToonGetCreaseZBias() >= 0.0)

    if toonGeo.numCreaseEdges:
        for i in range(0, toonGeo.numCreaseEdges):
            RWASSERT(toonGeo.edges[i].face[0] != RPTOONEDGE_NONEIGHBOURFACE)
            #
            # if (!IsCurrentlySilhouetteEdge(i) #ifdef BRUTEFORCESILHOUETTES && eMinusVdotN[toonGeo->edges[i].face[0]] && ((toonGeo->edges[i].face[1] == RPTOONEDGE_NONEIGHBOURFACE) || eMinusVdotN[toonGeo->edges[i].face[1]]) #endif )
            if _rpToonD3D8IsFrontFace[toonGeo.edges[i].face[0]] or _rpToonD3D8IsFrontFace[toonGeo.edges[i].face[1]]:
                # transform edge endpoints to screen space
                RwV2d v0p, v1p
                RwV3d v0, v1
                vertex0Index = toonGeo.edges[i].v[0]
                vertex1Index = toonGeo.edges[i].v[1]
                ink = toonGeo.inks[toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_CREASE]]

                RWASSERT(ink and "no crease ink specified for crease edge")

                # get projected x & y values for end points, z in camera space
                ScreenCameraSpaceProjectionProjectPoint( v0p, v0, ssp, verts, vertex0Index )

                ScreenCameraSpaceProjectionProjectPoint( v1p, v1, ssp, verts, vertex1Index )

                if FLOATASINT(v0.z) > FLOATASINT(zBias) and FLOATASINT(v1.z) > FLOATASINT(zBias):
                    edgeDelta: "RwV2d" = None
                    edgeLengthSquare: "RwReal" = None

                    RwV2dSub(edgeDelta, v1p, v0p)

                    edgeLengthSquare = RwV2dDotProduct(edgeDelta, edgeDelta)

                    #
                    # To avoid nasty quads that blow up to infinite length,
                    # only draw edge if it's not projected to a degenerate,
                    # also be careful not to use a zbias that will give undefined results when backprojecting!
                    if edgeLengthSquare > (RPTOON_REALLY_SMALL_EDGE_THRESHOLD * RPTOON_REALLY_SMALL_EDGE_THRESHOLD):
                        RwV2d v2, v3
                        perpEdgeDelta: "RwV2d" = None
                        extrusionLength: "RwReal" = None
                        RwV2d extrudeOffset0, extrudeOffset1
                        v0Thickness: "RwReal" = None
                        v1Thickness: "RwReal" = None

                        if renderInitialized == False:
                            _rpToonEdgeRenderPrepareSubmit(2 * (toonGeo.numCreaseEdges - i))

                            renderInitialized = True

                        RwV2dPerp( perpEdgeDelta, edgeDelta )

                        # #if !defined( NOSSEASM )
                        if _rwIntelSSEsupported():
                            _asm
                                movss xmm0, edgeLengthSquare

                                rsqrtss xmm0, xmm0

                                movss xmm1, perpEdgeDelta.x
                                mulss xmm1, xmm0

                                movss xmm2, perpEdgeDelta.y
                                mulss xmm2, xmm0

                                movss perpEdgeDelta.x, xmm1
                                movss perpEdgeDelta.y, xmm2
                        else:
                            pass  # TODO(snake): port the rest of this
                            # #endif
                        if True:  # scoped block (python does not have those, so here is an if)
                            invEdgeLength: "RwReal" = None

                            rwInvSqrtMacro(invEdgeLength, edgeLengthSquare)

                            RwV2dScale( perpEdgeDelta, perpEdgeDelta, invEdgeLength )

                        extrusionLength = ink.farScale_creasefactor

                        # modulate length by vertex thickness
                        v0Thickness = extrusionLength
                        * toonGeo.vertexThicknesses[vertex0Index]
                        * _rpToonComputePerspectiveScale(ink, v0.z )

                        v1Thickness = extrusionLength
                        * toonGeo.vertexThicknesses[vertex1Index]
                        * _rpToonComputePerspectiveScale(ink, v1.z )

                        # bias the z back a little bit to lift it off the poly it's sitting on
                        # wonder if we can get away with D3DRS_POLYGONOFFSETZOFFSET or equivalent, if there is one
                        v0.z -= zBias
                        v1.z -= zBias

                        # back project to get x & y values that will project to original position with the biased z
                        v0.x = v0p.x * v0.z
                        v0.y = v0p.y * v0.z
                        v1.x = v1p.x * v1.z
                        v1.y = v1p.y * v1.z

                        FindExtrusionOffsetForCreaseEdge(extrudeOffset0, perpEdgeDelta, v0Thickness, toonGeo, i, 0, 0, v0p, v1p, ssp, verts)

                        FindExtrusionOffsetForCreaseEdge(extrudeOffset1, perpEdgeDelta, v1Thickness, toonGeo, i, 0, 1, v0p, v1p, ssp, verts)

                        v2.x = v0.x + (extrudeOffset0.x * v0.z)
                        v2.y = v0.y + (extrudeOffset0.y * v0.z)

                        v3.x = v1.x + (extrudeOffset1.x * v1.z)
                        v3.y = v1.y + (extrudeOffset1.y * v1.z)

                        _rpToonEdgeRenderAppendQuad(v0, v1, v2, v3, ink.color)

                        FindExtrusionOffsetForCreaseEdge(extrudeOffset0, perpEdgeDelta, v0Thickness, toonGeo, i, 1, 0, v0p, v1p, ssp, verts)

                        FindExtrusionOffsetForCreaseEdge(extrudeOffset1, perpEdgeDelta, v1Thickness, toonGeo, i, 1, 1, v0p, v1p, ssp, verts)

                        v2.x = v0.x + (extrudeOffset0.x * v0.z)
                        v2.y = v0.y + (extrudeOffset0.y * v0.z)

                        v3.x = v1.x + (extrudeOffset1.x * v1.z)
                        v3.y = v1.y + (extrudeOffset1.y * v1.z)

                        # swap vertex order this time to preserve backface culling
                        _rpToonEdgeRenderAppendQuad(v1, v0, v3, v2, ink.color)

        if renderInitialized:
            _rpToonEdgeRenderSubmit()

    RWRETURNVOID()
