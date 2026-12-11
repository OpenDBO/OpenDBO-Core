# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rptoon/d3d8/brutesilhouette.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rptoon/d3d8/brutesilhouette.c` (813 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Brute force CPU based silhouette edge detection
from d3d8 import *  # noqa: F403 (it is fine)

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
from edgerender import *  # noqa: F403 (it is fine)

from brutesilhouette import *  # noqa: F403 (it is fine)

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))


_rpToonD3D8VertexCache = None

_rpToonD3D8IsFrontFace = None
/* scratch area for dot product tests */

OneInkCoef1 = 0.0
OneInkCoef2 = 0.0

UseVertexShader = False

# #if !defined( NOSSEASM )  (preprocessor? i barely know her)
static const __declspec(align(16)) RwReal Zero = 0.

UseSSE = False
# #endif

#
# _rpToonBruteSilhouetteInit
void
_rpToonBruteSilhouetteInit(void)
    d3dCaps: "D3DCAPS8" = None

    RWFUNCTION(RWSTRING("_rpToonBruteSilhouetteInit"))

    _rpToonD3D8VertexCache = RwMalloc(RPTOON_MAX_VERTICES * len(_rpToonVertexCache), rwID_TOONPLUGIN | rwMEMHINTDUR_GLOBAL)
    RWASSERT((_rpToonD3D8VertexCache != 0) and "RwMalloc failed")

    _rpToonD3D8IsFrontFace = RwMalloc(RPTOON_MAX_FACES * len(RwUInt8), rwID_TOONPLUGIN | rwMEMHINTDUR_GLOBAL)
    RWASSERT((_rpToonD3D8IsFrontFace != 0) and "RwMalloc failed")

    d3dCaps = RwD3D8GetCaps()

    if (d3dCaps.VertexShaderVersion & 0xFFFF) >= 0x0101 and (d3dCaps.PixelShaderVersion & 0xFFFF) >= 0x0101:
        UseVertexShader = True

    # #if !defined( NOSSEASM )
    UseSSE = _rwIntelSSEsupported()
    # #endif

    RWRETURNVOID()

void
_rpToonBruteSilhouetteClean()
    RWFUNCTION(RWSTRING("_rpToonBruteSilhouetteClean"))

    RwFree(_rpToonD3D8IsFrontFace)
    RwFree(_rpToonD3D8VertexCache)

    RWRETURNVOID()

void: "static" = None
_rpToonUpdateSilhouetteEdges(const RpToonGeo *toonGeo, const RwV3d *verts, const RwMatrix *transform)
    i: "RwInt32" = None
    camera: "RwCamera" = None
    cameraFrame: "RwFrame" = None
    eyePosInObjectSpace: "RwV3d" = None

    RWFUNCTION(RWSTRING("_rpToonUpdateSilhouetteEdges"))
    RWASSERT(0 != toonGeo)
    RWASSERT(0 != verts)

    RWASSERT(toonGeo.numVerts <= RPTOON_MAX_VERTICES)
    RWASSERT(toonGeo.numTriangles <= RPTOON_MAX_VERTICES)

    # Early out
    if toonGeo.numVerts == 0 or toonGeo.numTriangles == 0:
        RWRETURNVOID()

    camera = RwCameraGetCurrentCamera()
    RWASSERT(0 != camera)

    cameraFrame = RwCameraGetFrame(camera)
    RWASSERT(0 != cameraFrame)

    # get eye in object space minus vertex position for each vertex
    if transform != None:
        invLTM: "RwMatrix" = None

        RwMatrixInvert(invLTM, transform)

        # Transform camera position in to object space
        RwV3dTransformPoint(eyePosInObjectSpace, RwMatrixGetPos(RwFrameGetLTM(cameraFrame)), invLTM)
    else:
        eyePosInObjectSpace = *RwMatrixGetPos(RwFrameGetLTM(cameraFrame))

    # Calc eye - vertex vector
    for i in range(0, toonGeo.numVerts):
        RwV3dSub(_rpToonD3D8VertexCache[i].camspaceInnerVertex, eyePosInObjectSpace, verts[i])

        _rpToonD3D8VertexCache[i].ink = None

    # Calc normal dot (eye - vertex) for each face
    RWASSERT(toonGeo.faceNormals != 0)

    # #if !defined( NOSSEASM )
    if UseSSE:
        normals: "RwV3d" = None

        normals = toonGeo.faceNormals

        for i in range(0, toonGeo.numTriangles):
            position: "RwV3d" = None

            position = &(_rpToonD3D8VertexCache[toonGeo.triangles[i].vertIndex[0]].camspaceInnerVertex)

            _asm
                mov edi, position
                mov esi, normals

                movss xmm0, [edi + 0]
                movss xmm1, [edi + 4]
                movss xmm2, [edi + 8]

                movss xmm3, [esi + 0]
                movss xmm4, [esi + 4]
                movss xmm5, [esi + 8]

                mulss xmm0, xmm3
                mulss xmm1, xmm4
                mulss xmm2, xmm5

                addss xmm0, xmm1

                mov edi, _rpToonD3D8IsFrontFace

                addss xmm0, xmm2

                add edi, i

                ucomiss xmm0, Zero

                al: "setnbe" = None

                add esi, 12

                mov [edi], al
                mov normals, esi
    else:
        pass  # TODO(snake): port the rest of this
        # #endif
    if True:  # scoped block (python does not have those, so here is an if)
        for i in range(0, toonGeo.numTriangles):
            dot: "RwReal" = None

            dot =
            RwV3dDotProduct( _rpToonD3D8VertexCache[toonGeo.triangles[i].vertIndex[0]].camspaceInnerVertex, toonGeo.faceNormals[i])
            _rpToonD3D8IsFrontFace[i] = (FLOATASINT(dot) > 0); /* Get the sign of the dot product */

    RWRETURNVOID()

#
# Fast2DTransformVector
void: "static" = None
def Fast2DTransformVector(pointsOut, pointsIn, matrix):
    RWFUNCTION(RWSTRING("Fast2DTransformVector"))
    RWASSERT(pointsOut)
    RWASSERT(pointsIn)
    RWASSERT(matrix)

    pointsOut.x = ((pointsIn.x) * (matrix.right.x)) +
    ((pointsIn.y) * (matrix.up.x)) +
    ((pointsIn.z) * (matrix.at.x))

    pointsOut.y = ((pointsIn.x) * (matrix.right.y)) +
    ((pointsIn.y) * (matrix.up.y)) +
    ((pointsIn.z) * (matrix.at.y))

    RWRETURNVOID()

void: "static" = None
def ComputeSilhouetteRibVertexPositions(camspaceInnerVertex, camspaceOuterVertex, vertexThicknesses, objectSpaceInnerVertexPosition, objectSpaceInnerVertexNormal, ssp, ink):
    cameraSpaceNormal: "RwV2d" = None

    screenSpaceNormalLengthSquare: "RwReal" = None
    screenSpaceNormalLengthInv: "RwReal" = None

    scale: "RwReal" = None

    RWFUNCTION(RWSTRING("ComputeSilhouetteRibVertexPositions"))

    # generate screenspace & camera space positions for inner vertex from object space position
    RwV3dTransformPoint(camspaceInnerVertex, objectSpaceInnerVertexPosition, ssp.matrix)

    # generate screenspace & camera space positions for outer vertex from object space position
    Fast2DTransformVector(cameraSpaceNormal, objectSpaceInnerVertexNormal, ssp.matrix)

    # start with the object level user scale factor & accumulate more scale factors for per vertex effect
    scale = ink.farScale_factor

    # multiply in vertex level user scale factors to generate the desired 2d length
    if ink.perspectiveScale_b != 0.0:
        scale *= vertexThicknesses * (ink.perspectiveScale_a + ink.perspectiveScale_b * (camspaceInnerVertex.z - ink.perspectiveScale_zMin))
    else:
        scale *= vertexThicknesses * ink.perspectiveScale_a

    # Decrease with distance
    scale *= camspaceInnerVertex.z

    screenSpaceNormalLengthSquare = RwV2dDotProduct(cameraSpaceNormal, cameraSpaceNormal)

    if screenSpaceNormalLengthSquare > (RPTOON_REALLY_SMALL_EDGE_THRESHOLD * RPTOON_REALLY_SMALL_EDGE_THRESHOLD):
        # #if !defined( NOSSEASM )
        if UseSSE:
            _asm
                movss xmm0, screenSpaceNormalLengthSquare
                rsqrtss xmm0, xmm0
                movss xmm1, scale
                mulss xmm1, xmm0
                movss scale, xmm1
        else:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            rwInvSqrtMacro(screenSpaceNormalLengthInv, screenSpaceNormalLengthSquare)

            scale *= screenSpaceNormalLengthInv

    # now desired 2d position of rib's outer vertex and back project
    camspaceOuterVertex.x = camspaceInnerVertex.x + (cameraSpaceNormal.x * scale)
    camspaceOuterVertex.y = camspaceInnerVertex.y + (cameraSpaceNormal.y * scale)

    RWRETURNVOID()

void: "static" = None
def ReComputeSilhouetteRibVertexPositions(camspaceOuterVertex, vertexThicknesses, camspaceInnerVertex, objectSpaceInnerVertexNormal, ssp, ink):
    cameraSpaceNormal: "RwV2d" = None

    screenSpaceNormalLengthSquare: "RwReal" = None
    screenSpaceNormalLengthInv: "RwReal" = None

    scale: "RwReal" = None

    RWFUNCTION(RWSTRING("ReComputeSilhouetteRibVertexPositions"))

    # generate screenspace & camera space positions for outer vertex from object space position
    Fast2DTransformVector(cameraSpaceNormal, objectSpaceInnerVertexNormal, ssp.matrix)

    # start with the object level user scale factor & accumulate more scale factors for per vertex effect
    scale = ink.farScale_factor

    screenSpaceNormalLengthSquare = RwV2dDotProduct(cameraSpaceNormal, cameraSpaceNormal)

    if screenSpaceNormalLengthSquare > (RPTOON_REALLY_SMALL_EDGE_THRESHOLD * RPTOON_REALLY_SMALL_EDGE_THRESHOLD):
        # #if !defined( NOSSEASM )
        if UseSSE:
            _asm
                movss xmm0, screenSpaceNormalLengthSquare
                rsqrtss xmm0, xmm0
                movss xmm1, scale
                mulss xmm1, xmm0
                movss scale, xmm1
        else:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            rwInvSqrtMacro(screenSpaceNormalLengthInv, screenSpaceNormalLengthSquare)

            scale *= screenSpaceNormalLengthInv

    # multiply in vertex level user scale factors to generate the desired 2d length
    scale *= vertexThicknesses * _rpToonComputePerspectiveScale(ink, camspaceInnerVertex.z )

    # Decrease with distance
    scale *= camspaceInnerVertex.z

    # now desired 2d position of rib's outer vertex and back project
    camspaceOuterVertex.x = camspaceInnerVertex.x + (cameraSpaceNormal.x * scale)
    camspaceOuterVertex.y = camspaceInnerVertex.y + (cameraSpaceNormal.y * scale)

    RWRETURNVOID()

void: "static" = None
def ComputeFlatSilhouetteRibVertexPositions(camspaceInnerVertex, camspaceOuterVertex, vertexThicknesses, objectSpaceInnerVertexPosition, objectSpaceInnerVertexNormal, ssp):
    cameraSpaceNormal: "RwV2d" = None

    screenSpaceNormalLengthSquare: "RwReal" = None
    screenSpaceNormalLengthInv: "RwReal" = None

    scale: "RwReal" = None

    RWFUNCTION(RWSTRING("ComputeFlatSilhouetteRibVertexPositions"))

    # generate screenspace & camera space positions for inner vertex from object space position
    RwV3dTransformPoint(camspaceInnerVertex, objectSpaceInnerVertexPosition, ssp.matrix)

    # generate screenspace & camera space positions for outer vertex from object space position
    Fast2DTransformVector(cameraSpaceNormal, objectSpaceInnerVertexNormal, ssp.matrix)

    # start with the object level user scale factor & accumulate more scale factors for per vertex effect
    # multiply in vertex level user scale factors to generate the desired 2d length
    scale = vertexThicknesses * ((camspaceInnerVertex.z) * OneInkCoef1 + OneInkCoef2)

    # Decrease with distance
    scale *= camspaceInnerVertex.z

    screenSpaceNormalLengthSquare = RwV2dDotProduct(cameraSpaceNormal, cameraSpaceNormal)

    if screenSpaceNormalLengthSquare > (RPTOON_REALLY_SMALL_EDGE_THRESHOLD * RPTOON_REALLY_SMALL_EDGE_THRESHOLD):
        # #if !defined( NOSSEASM )
        if UseSSE:
            _asm
                movss xmm0, screenSpaceNormalLengthSquare
                rsqrtss xmm0, xmm0
                movss xmm1, scale
                mulss xmm1, xmm0
                movss scale, xmm1
        else:
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            rwInvSqrtMacro(screenSpaceNormalLengthInv, screenSpaceNormalLengthSquare)

            scale *= screenSpaceNormalLengthInv

    # now desired 2d position of rib's outer vertex and back project
    camspaceOuterVertex.x = camspaceInnerVertex.x + (cameraSpaceNormal.x * scale)
    camspaceOuterVertex.y = camspaceInnerVertex.y + (cameraSpaceNormal.y * scale)

    RWRETURNVOID()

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
# D3D8MatrixTranspose
#
# On entry   : Dest matrix pointer, one source matrix pointers
# On exit    : Matrix pointer contains transposed result
void: "static" = None
def D3D8MatrixTranspose(dstMat, srcmat):
    RWFUNCTION(RWSTRING("D3D8MatrixTranspose"))
    RWASSERT(dstMat != None)
    RWASSERT(srcmat != None)

    # Multiply out right
    dstMat.m[0][0] = srcmat.m[0][0]
    dstMat.m[1][0] = srcmat.m[0][1]
    dstMat.m[2][0] = srcmat.m[0][2]
    dstMat.m[3][0] = srcmat.m[0][3]

    # Then up
    dstMat.m[0][1] = srcmat.m[1][0]
    dstMat.m[1][1] = srcmat.m[1][1]
    dstMat.m[2][1] = srcmat.m[1][2]
    dstMat.m[3][1] = srcmat.m[1][3]

    # Then at
    dstMat.m[0][2] = srcmat.m[2][0]
    dstMat.m[1][2] = srcmat.m[2][1]
    dstMat.m[2][2] = srcmat.m[2][2]
    dstMat.m[3][2] = srcmat.m[2][3]

    # Then pos
    dstMat.m[0][3] = srcmat.m[3][0]
    dstMat.m[1][3] = srcmat.m[3][1]
    dstMat.m[2][3] = srcmat.m[3][2]
    dstMat.m[3][3] = srcmat.m[3][3]

    # And that's all folks
    RWRETURNVOID()

#
# GetProjectionTransposedMatrix
#
void: "static" = None
def GetProjectionTransposedMatrix(projectionMatrix):
    projection: "D3DMATRIX" = None

    RWFUNCTION(RWSTRING("GetProjectionTransposedMatrix"))

    RwD3D8GetTransform(D3DTS_PROJECTION, projection)

    D3D8MatrixTranspose(projectionMatrix, projection)

    RWRETURNVOID()

#
# GetWorldViewTransposedMatrix
#
void: "static" = None
def GetWorldViewTransposedMatrix(worldViewMatrix, transform):
    view: "D3DMATRIX" = None

    RWFUNCTION(RWSTRING("GetWorldViewTransposedMatrix"))

    RwD3D8GetTransform(D3DTS_VIEW, view)

    if transform != None:
        worldView: "D3DMATRIX" = None

        RwMatrixMultiply((RwMatrix *)&worldView, transform, (const RwMatrix *)&view)

        worldView._14 = 0.0
        worldView._24 = 0.0
        worldView._34 = 0.0
        worldView._44 = 1.0

        D3D8MatrixTranspose(worldViewMatrix, worldView)
    else:
        D3D8MatrixTranspose(worldViewMatrix, view)

    RWRETURNVOID()

# brute force silhouette edge renderer functions - needs the line render code
void
_rpToonBruteSilhouetteRender(RpToonGeo *toonGeo, const RwV3d *verts, const RwV3d *normals, RwBool faceNormalsInvalid, const RwMatrix *transform, const ScreenSpaceProjection *ssp)
    oldCullMode: "RwCullMode" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpToonBruteSilhouetteRender"))

    RWASSERT(toonGeo != 0)

    # Early out
    if toonGeo.numEdges == 0:
        RWRETURNVOID()

    #
    # Turn off backface culling for silhouettes because it's a bit tricky to keep the order consistent
    RwRenderStateGet(rwRENDERSTATECULLMODE, (void*)&oldCullMode)
    RwRenderStateSet(rwRENDERSTATECULLMODE, rwCULLMODECULLNONE)

    if faceNormalsInvalid:
        ToonComputeFaceNormals( toonGeo.numTriangles, toonGeo.triangles, verts, toonGeo.faceNormals)

    # Update silhouette edges
    _rpToonUpdateSilhouetteEdges(toonGeo, verts, transform)

    # Check if we have just one ink for the whole silhouette
    if toonGeo.inkIDCount <= 2:
        /* That means one for silhouette and another for crease */
        ink = toonGeo.inks[toonGeo.edgeInkIDs[0].inkId[RPTOON_INKTYPE_SILHOUETTE]]

        if UseVertexShader:
            matrixConstants = [None] * 8  # was RwV4d[8]

            GetProjectionTransposedMatrix(matrixConstants + 0)
            GetWorldViewTransposedMatrix(matrixConstants + 4, transform)

            matrixConstants[7].x = (ink.farScale_factor) * (ink.perspectiveScale_b)
            matrixConstants[7].y = (ink.farScale_factor) * ((ink.perspectiveScale_a) - (ink.perspectiveScale_b) * (ink.perspectiveScale_zMin))
            matrixConstants[7].z = 0.0
            matrixConstants[7].w = 1.0

            RwD3D8SetVertexShaderConstant(0, matrixConstants, 8)

            _rpToonEdgeRenderPrepareVertexShaderFlatSubmit(toonGeo.numEdges, ink.color)

            # Determine edge visibility & do extrusion
            for i in range(0, toonGeo.numEdges):
                face0 = toonGeo.edges[i].face[0]
                face1 = toonGeo.edges[i].face[1]

                # compare visibility of edge's two polys (if it's got two that is!)
                if (face1 != RPTOONEDGE_NONEIGHBOURFACE) and (_rpToonD3D8IsFrontFace[face0] != _rpToonD3D8IsFrontFace[face1]):
                    innerVertexIndex0 = toonGeo.edges[i].v[0]
                    innerVertexIndex1 = toonGeo.edges[i].v[1]

                    _rpToonEdgeRenderAppendVertexShaderFlatQuad(verts[innerVertexIndex0], verts[innerVertexIndex1], normals[innerVertexIndex0], normals[innerVertexIndex1], toonGeo.vertexThicknesses[innerVertexIndex0], toonGeo.vertexThicknesses[innerVertexIndex1])

            _rpToonEdgeRenderVertexShaderFlatSubmit()
        else:
            OneInkCoef1 = (ink.farScale_factor) * (ink.perspectiveScale_b)
            OneInkCoef2 = (ink.farScale_factor) * ((ink.perspectiveScale_a) - (ink.perspectiveScale_b) * (ink.perspectiveScale_zMin))

            _rpToonEdgeRenderPrepareFlatSubmit(toonGeo.numEdges, ink.color)

            # Determine edge visibility & do extrusion
            for i in range(0, toonGeo.numEdges):
                face0 = toonGeo.edges[i].face[0]
                face1 = toonGeo.edges[i].face[1]

                # compare visibility of edge's two polys (if it's got two that is!)
                if (face1 != RPTOONEDGE_NONEIGHBOURFACE) and (_rpToonD3D8IsFrontFace[face0] != _rpToonD3D8IsFrontFace[face1]):
                    innerVertexIndex0 = toonGeo.edges[i].v[0]
                    innerVertexIndex1 = toonGeo.edges[i].v[1]
                    vertex0 = &(_rpToonD3D8VertexCache[innerVertexIndex0])
                    vertex1 = &(_rpToonD3D8VertexCache[innerVertexIndex1])

                    if vertex0.ink == None:
                        vertex0.ink = ink

                        ComputeFlatSilhouetteRibVertexPositions(&(vertex0.camspaceInnerVertex), &(vertex0.camspaceOuterVertex), toonGeo.vertexThicknesses[innerVertexIndex0], verts[innerVertexIndex0], normals[innerVertexIndex0], ssp)

                    if vertex1.ink == None:
                        vertex1.ink = ink

                        ComputeFlatSilhouetteRibVertexPositions(&(vertex1.camspaceInnerVertex), &(vertex1.camspaceOuterVertex), toonGeo.vertexThicknesses[innerVertexIndex1], verts[innerVertexIndex1], normals[innerVertexIndex1], ssp)

                    _rpToonEdgeRenderAppendFlatQuad(&(vertex0.camspaceInnerVertex), &(vertex1.camspaceInnerVertex), &(vertex0.camspaceOuterVertex), &(vertex1.camspaceOuterVertex))

            _rpToonEdgeRenderFlatSubmit()
    else:
        if UseVertexShader:
            matrixConstants = [None] * 8  # was RwV4d[8]

            GetProjectionTransposedMatrix(matrixConstants + 0)
            GetWorldViewTransposedMatrix(matrixConstants + 4, transform)

            RwD3D8SetVertexShaderConstant(0, matrixConstants, 7)

            _rpToonEdgeRenderPrepareVertexShaderSubmit(toonGeo.numEdges)

            # Determine edge visibility & do extrusion
            for i in range(0, toonGeo.numEdges):
                face0 = toonGeo.edges[i].face[0]
                face1 = toonGeo.edges[i].face[1]

                # compare visibility of edge's two polys (if it's got two that is!)
                if (face1 != RPTOONEDGE_NONEIGHBOURFACE) and (_rpToonD3D8IsFrontFace[face0] != _rpToonD3D8IsFrontFace[face1]):
                    innerVertexIndex0 = toonGeo.edges[i].v[0]
                    innerVertexIndex1 = toonGeo.edges[i].v[1]
                    ink = toonGeo.inks[toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_SILHOUETTE]]

                    _rpToonEdgeRenderAppendVertexShaderQuad(verts[innerVertexIndex0], verts[innerVertexIndex1], normals[innerVertexIndex0], normals[innerVertexIndex1], toonGeo.vertexThicknesses[innerVertexIndex0], toonGeo.vertexThicknesses[innerVertexIndex1], ink)

            _rpToonEdgeRenderVertexShaderSubmit()
        else:
            _rpToonEdgeRenderPrepareSubmit(toonGeo.numEdges)

            # Determine edge visibility & do extrusion
            for i in range(0, toonGeo.numEdges):
                face0 = toonGeo.edges[i].face[0]
                face1 = toonGeo.edges[i].face[1]

                # compare visibility of edge's two polys (if it's got two that is!)
                if (face1 != RPTOONEDGE_NONEIGHBOURFACE) and (_rpToonD3D8IsFrontFace[face0] != _rpToonD3D8IsFrontFace[face1]):
                    innerVertexIndex0 = toonGeo.edges[i].v[0]
                    innerVertexIndex1 = toonGeo.edges[i].v[1]
                    vertex0 = &(_rpToonD3D8VertexCache[innerVertexIndex0])
                    vertex1 = &(_rpToonD3D8VertexCache[innerVertexIndex1])
                    ink = toonGeo.inks[toonGeo.edgeInkIDs[i].inkId[RPTOON_INKTYPE_SILHOUETTE]]

                    if vertex0.ink != ink:
                        if vertex0.ink != None:
                            ReComputeSilhouetteRibVertexPositions(&(vertex0.camspaceOuterVertex), toonGeo.vertexThicknesses[innerVertexIndex0], &(vertex0.camspaceInnerVertex), normals[innerVertexIndex0], ssp, ink )
                        else:
                            ComputeSilhouetteRibVertexPositions(&(vertex0.camspaceInnerVertex), &(vertex0.camspaceOuterVertex), toonGeo.vertexThicknesses[innerVertexIndex0], verts[innerVertexIndex0], normals[innerVertexIndex0], ssp, ink )

                        vertex0.ink = ink

                    if vertex1.ink != ink:
                        if vertex1.ink != None:
                            ReComputeSilhouetteRibVertexPositions(&(vertex1.camspaceOuterVertex), toonGeo.vertexThicknesses[innerVertexIndex1], &(vertex1.camspaceInnerVertex), normals[innerVertexIndex1], ssp, ink )
                        else:
                            ComputeSilhouetteRibVertexPositions(&(vertex1.camspaceInnerVertex), &(vertex1.camspaceOuterVertex), toonGeo.vertexThicknesses[innerVertexIndex1], verts[innerVertexIndex1], normals[innerVertexIndex1], ssp, ink )

                        vertex1.ink = ink

                    _rpToonEdgeRenderAppendQuad(&(vertex0.camspaceInnerVertex), &(vertex1.camspaceInnerVertex), &(vertex0.camspaceOuterVertex), &(vertex1.camspaceOuterVertex), ink.color)

            _rpToonEdgeRenderSubmit()

    RwRenderStateSet(rwRENDERSTATECULLMODE, oldCullMode)

    RWRETURNVOID()
