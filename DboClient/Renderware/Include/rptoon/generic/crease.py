# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/generic/crease.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rptoon/generic/crease.c` (574 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Power level of this module: over 9000 lines per second (interpreted).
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
from genericedgerender import *  # noqa: F403 (it is fine)

from crease import *  # noqa: F403 (it is fine)

#
# Generic crease edge rendering

RPTOON_COLINEAR_EDGE_THRESHOLD = -0.8
RPTOON_SHARP_EDGE_THRESHOLD = 0.95
RPTOON_REALLY_SHARP_EDGE_THRESHOLD = 0.999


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

        if toonGeo.edges[edge].face[0] == currentFaceIndex:
            fsub = 1
        else:
            fsub = 0

        currentFaceIndex = toonGeo.edges[edge].face[fsub]

        # move on to next edge around this vertex
        edge = toonGeo.edges[edge].edgefv[fsub][vsub]

    RWRETURN(edge)


REMOVETHISWHENBACKFACEORDERISPRESERVED = True

void: "static" = None
def FindExtrusionOffsetForCreaseEdge(extrusionOffset, normalizedPerpendicular, extrusionLength, toonGeo, edge, faceSub, vertSub, v0p, v1p, ssp, verts, degenerateEdgeLength):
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
        v2: "RwInt32" = None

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


        const RwV2d *X, *Y
        Z: "RwV3d" = None
        Zp: "RwV2d" = None
        RwV2d dXY, dXZ, bisector
        dXZLength: "RwReal" = None
        dXYLength: "RwReal" = None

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

        ScreenSpaceProjectionProjectPoint( Zp, Z, ssp, verts[v2] )

        dXZ.x = Zp.x - X.x
        dXZ.y = Zp.y - X.y

        dXZLength = RwV2dLength(dXZ)

        dXY.x = Y.x - X.x
        dXY.y = Y.y - X.y

        dXYLength = RwV2dLength(dXY)
        RwV2dScale( dXY, dXY, 1.0 / dXYLength)


        if dXZLength < degenerateEdgeLength:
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
                RwV2dScale(extrusionOffset, extrusionOffset, -1.0)
        else:
            # next edge is not a degenerate
            cosEdgeAngle: "RwReal" = None

            #
            # If edges are too close to 180 degrees apart,
            # we need a special way of doing the bisector that won't get numerical troubles

            RwV2dScale( dXZ, dXZ, 1.0 / dXZLength)

            cosEdgeAngle = RwV2dDotProduct(dXY,dXZ)

            if cosEdgeAngle < RPTOON_COLINEAR_EDGE_THRESHOLD:
                # #ifdef REMOVETHISWHENBACKFACEORDERISPRESERVED  (preprocessor? i barely know her)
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
                RwV2dNormalize(extrusionOffset, extrusionOffset)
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
                #
                # Edges are not degenerates & not colinear, try and find a mitre between them
                # that gives a constant edge width.

                # magnitude of a cross b is sin of angle betweem them...
                sinEdgeAngle = dXY.x * dXZ.y - dXY.y * dXZ.x

                bisectorOnCWSide = sinEdgeAngle > 0.0

                mitreScaleFactor: "RwReal" = None

                if bisectorOnCWSide == wentAlongCWSide:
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
                    if mitreScaleFactor * extrusionLength > dXZLength:
                        mitreScaleFactor = dXZLength / extrusionLength
                else:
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
                    RwV2dNormalize(bisector, bisector)
                    *extrusionOffset = bisector

                    cosTheta = RwV2dDotProduct(bisector, normalizedPerpendicular)
                    mitreScaleFactor = RwRealAbs( 1.0 / cosTheta )

                    if cosEdgeAngle > RPTOON_SHARP_EDGE_THRESHOLD:
                        # angle is very sharp, mitre correcting scale factor will be way too big
                        mitreScaleFactor = 1.0
                        RwV2dNormalize( extrusionOffset, extrusionOffset )

                #
                # If there was a sharp edge, limit the scale factor to something sensible.
                # For outside edges, might want to introduce another line segment along the bisector,
                # or break the line going perpendicular rather than along the bisector.
                if cosEdgeAngle > RPTOON_SHARP_EDGE_THRESHOLD:
                    # reign in degnerately nasty sharp corners
                    if cosEdgeAngle > RPTOON_REALLY_SHARP_EDGE_THRESHOLD:
                        mitreScaleFactor = 0.0
                    # scale back sharpish corners
                    else:
                        mitreScaleFactor *= (1.0 - cosEdgeAngle) / (1.0 - RPTOON_SHARP_EDGE_THRESHOLD)

                # scale corner to have constant edge width
                extrusionLength *= mitreScaleFactor

            /* not colinear */
        /* not a degenerate */

    extrusionOffset.x *= extrusionLength
    extrusionOffset.y *= extrusionLength

    RWRETURNVOID()

# crease line render functions - needs the generic line render code
void
_rpToonCreaseRender(RpToonGeo *toonGeo, const RwV3d *verts, const RwMatrix *transform)
    numCreaseVerts = 0
    verticesEnd = _rpToonGenericVertexBuffer
    degenerateEdgeLength = RPTOON_REALLY_SMALL_EDGE_THRESHOLD
    i: "rpToonEdgeIndex" = None
    ssp: "ScreenSpaceProjection" = None

    RWFUNCTION(RWSTRING("_rpToonCreaseRender"))

    _rpToonScreenSpaceProjectionInit( ssp, transform )

    RWASSERT(toonGeo)

    RWASSERT(toonGeo.edgeInkIDsOptimized and "Use RpToonGeoOptimizeEdgeInkIDs before rendering")

    for i in range(0, toonGeo.numCreaseEdges):
        RWASSERT(toonGeo.edges[i].face[0] != RPTOONEDGE_NONEIGHBOURFACE)
        #
        # if (!IsCurrentlySilhouetteEdge(i) #ifdef BRUTEFORCESILHOUETTES && eMinusVdotN[toonGeo->edges[i].face[0]] && ((toonGeo->edges[i].face[1] == RPTOONEDGE_NONEIGHBOURFACE) || eMinusVdotN[toonGeo->edges[i].face[1]]) #endif )
        if True:  # scoped block (python does not have those, so here is an if)
            zBias = RpToonGetCreaseZBias()
            extrusionLength: "RwReal" = None

            # transform edge endpoints to screen space
            RwV2d v0p, v1p
            RwV3d v0, v1, v2, v3
            perpEdgeDelta: "RwV2d" = None
            edgeLength: "RwReal" = None
            edgeDelta: "RwV2d" = None
            rpToonVertexIndex vertex0Index, vertex1Index

            ink = toonGeo.inks[toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_CREASE]]
            RWASSERT(ink and "no crease ink specified for crease edge")
            extrusionLength = ink.farScale_creasefactor

            # get projected x & y values for end points, z in camera space
            vertex0Index = toonGeo.edges[i].v[0]
            vertex1Index = toonGeo.edges[i].v[1]
            ScreenSpaceProjectionProjectPoint( v0p, v0, ssp, verts[vertex0Index] )
            ScreenSpaceProjectionProjectPoint( v1p, v1, ssp, verts[vertex1Index] )
            RwV2dSub( edgeDelta, v1p, v0p )

            edgeLength = RwV2dLength(edgeDelta)

            #
            # To avoid nasty quads that blow up to infinite length,
            # only draw edge if it's not projected to a degenerate,
            # also be careful not to use a zbias that will give undefined results when backprojecting!
            if edgeLength > degenerateEdgeLength and v0.z > zBias and v1.z > zBias:
                RwV2d extrudeOffset0, extrudeOffset1
                ooEdgeLength: "RwReal" = None
                normalizedPerpEdgeDelta: "RwV2d" = None
                v0Thickness: "RwReal" = None
                v1Thickness: "RwReal" = None

                RwV2dPerp( perpEdgeDelta, edgeDelta )

                ooEdgeLength = 1.0 / edgeLength

                RwV2dScale( normalizedPerpEdgeDelta, perpEdgeDelta, ooEdgeLength )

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
                v0.x = v0p.x
                v0.y = v0p.y
                v1.x = v1p.x
                v1.y = v1p.y

                BackProject( v0 )
                BackProject( v1 )

                FindExtrusionOffsetForCreaseEdge( extrudeOffset0, normalizedPerpEdgeDelta, v0Thickness, toonGeo, i, 0, 0, v0p, v1p, ssp, verts, degenerateEdgeLength )

                FindExtrusionOffsetForCreaseEdge( extrudeOffset1, normalizedPerpEdgeDelta, v1Thickness, toonGeo, i, 0, 1, v0p, v1p, ssp, verts, degenerateEdgeLength )

                v2.x = v0p.x + extrudeOffset0.x
                v2.y = v0p.y + extrudeOffset0.y

                v3.x = v1p.x + extrudeOffset1.x
                v3.y = v1p.y + extrudeOffset1.y

                v2.z = v0.z
                v3.z = v1.z
                BackProject( v2 )
                BackProject( v3 )

                verticesEnd =
                _rpToonGenericEdgeRenderAppendIm3dQuad( verticesEnd, v0, v1, v2, v3, ink.color )

                FindExtrusionOffsetForCreaseEdge( extrudeOffset0, normalizedPerpEdgeDelta, v0Thickness, toonGeo, i, 1, 0, v0p, v1p, ssp, verts, degenerateEdgeLength )

                FindExtrusionOffsetForCreaseEdge( extrudeOffset1, normalizedPerpEdgeDelta, v1Thickness, toonGeo, i, 1, 1, v0p, v1p, ssp, verts, degenerateEdgeLength)

                v2.x = v0p.x + extrudeOffset0.x
                v2.y = v0p.y + extrudeOffset0.y

                v3.x = v1p.x + extrudeOffset1.x
                v3.y = v1p.y + extrudeOffset1.y

                v2.z = v0.z
                v3.z = v1.z
                BackProject( v2 )
                BackProject( v3 )

                # swap vertex order this time to preserve backface culling
                verticesEnd =
                _rpToonGenericEdgeRenderAppendIm3dQuad( verticesEnd, v1, v0, v3, v2, ink.color )

    numCreaseVerts =
    (verticesEnd - _rpToonGenericVertexBuffer) / len(RwIm3DVertex)

    _rpToonGenericEdgeRenderSubmit(numCreaseVerts, rwPRIMTYPETRILIST )

    RWRETURNVOID()
