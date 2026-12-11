# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/ConnectPortals.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/ConnectPortals.cpp` (381 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from ConnectPortals import *  # noqa: F403 (it is fine)
from CutPortal import *  # noqa: F403 (it is fine)
from iFaceIsOnTerrainCallBack import *  # noqa: F403 (it is fine)
from ExternalShapeInfo import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.Mesh3DPartitioning import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshWithTrackedTransform import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from common.TemplateMesh.External import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)

tMesh = tMesh_3D_FaceTracked
tFace = tFace_3D_FaceTracked
tEdge = tEdge_3D_FaceTracked
tVertex = tVertex_3D_FaceTracked

static cMeshElement<tMesh>
def ResolveCutStart(partitioning, resultsBuffer, originalMesh, v, faceIsOnTerrainCallBack, minZ, maxZ, failedBecauseOfMultipleLayers, lastIntersectCheckedHeightValid, lastIntersectCheckedHeight):
    p = GetVertexPoint(v)
    segments = partitioning.queryFacesPotentiallyStabbed(p, resultsBuffer)

    result: "cMeshElement<tMesh>" = None
    result.clear()
    cMeshElement<tMesh> vertexElement(v)

    i: "tSigned32" = None
    for i in range(0, segments):
        fIndex = resultsBuffer[i]
        f = originalMesh.faceAt(fIndex)
        candidate = ElementForPointInOverlappingFace<tMesh>(f, p)
        if not candidate.valid():
            continue
        if candidate == vertexElement:
            continue
        if faceIsOnTerrainCallBack.faceIsOnTerrain(f):
            continue
        height = f.heightForF(p)
        if height < minZ or height > maxZ:
            lastIntersectCheckedHeightValid = True
            lastIntersectCheckedHeight = height
            continue
        if result.valid():
            if candidate.isPositionallyEquivalent(result):
                continue
            failedBecauseOfMultipleLayers = True
            result.clear()
            return result

        #        result = candidate;

        temp = candidate  #... attempted workaround for GCC bug - http://gcc.gnu.org/bugzilla/show_bug.cgi?id=30590
        result = temp
    failedBecauseOfMultipleLayers = False
    return result

static cMeshElement<tMesh>
def ResolveCutStartToTerrain(partitioning, resultsBuffer, originalMesh, v, faceIsOnTerrainCallBack, failedBecauseOfMultipleLayers):
    p = GetVertexPoint(v)
    segments = partitioning.queryFacesPotentiallyStabbed(p, resultsBuffer)

    result: "cMeshElement<tMesh>" = None
    result.clear()
    cMeshElement<tMesh> vertexElement(v)

    i: "tSigned32" = None
    for i in range(0, segments):
        fIndex = resultsBuffer[i]
        f = originalMesh.faceAt(fIndex)
        candidate = ElementForPointInOverlappingFace<tMesh>(f, p)
        if not candidate.valid():
            continue
        if candidate == vertexElement:
            continue
        if not faceIsOnTerrainCallBack.faceIsOnTerrain(f):
            continue
        if result.valid():
            if candidate.isPositionallyEquivalent(result):
                continue
            failedBecauseOfMultipleLayers = True
            result.clear()
            return result
        result = candidate
    failedBecauseOfMultipleLayers = False
    return result

class cMesh3DInterpolator:
    # public:  (we are all consenting adults here)

    def interpolate(self, el, p, vertexData, edgeData) -> None:
        f: "tFace" = None
        if el.type() == bMeshElement.FACE:
            f = el.asFace()
        else:
            f = el.asEdge().face()
        assertD(not f.isExternal())
        z = f.heightForF(p)
        vertexData = tMesh.tVertexData(p.getX(), p.getY())
        edgeData = tMesh.tEdgeData(z)

    def interpolateEdge(self, e) -> None:
        e._z = e.twin().next()._z

void
def ConnectPortals(baseMesh, faceIsOnTerrain0CallBack, faceIsOnTerrainCallBack, externalShapes):
    assertF(ValidateMeshConnections(baseMesh))
    cMeshWithTrackedTransform<tMesh> transformed(baseMesh)
    assertF(ValidateMeshConnections(transformed.mesh()))
    cMesh3DPartitioning partitioning(baseMesh)
    list resultsBuffer(partitioning.maximumResultsSize())

    interpolator: "cMesh3DInterpolator" = None

    edgeMustNotBeCut: "cBitVector" = None

    i: "tSigned32" = None

    # first pass: resolve start points and make portal cuts

    for i in range(0, SizeL(externalShapes)):
        shape = *externalShapes[i]
        j: "tSigned32" = None
        for j in range(0, SizeL(shape._insidePortalEdges)):
            insideEdge = shape._insidePortalEdges[j]
            if not insideEdge.valid():
                continue
            minZ = shape._portalResolveRanges[j * 2]
            maxZ = shape._portalResolveRanges[j * 2 + 1]

            lastIntersectCheckedHeightValid = False
            lastIntersectCheckedHeight: "float" = None

            failedBecauseOfMultipleLayers: "bool" = None
            startElement: "cMeshElement<tMesh>" = None
            if shape._portalResolvesToTerrain[j]:
                startElement = ResolveCutStartToTerrain( partitioning, resultsBuffer.front(), baseMesh, insideEdge.vertex(), faceIsOnTerrain0CallBack, failedBecauseOfMultipleLayers )
            else:
                startElement = ResolveCutStart( partitioning, resultsBuffer.front(), baseMesh, insideEdge.vertex(), faceIsOnTerrainCallBack, minZ, maxZ, failedBecauseOfMultipleLayers, lastIntersectCheckedHeightValid, lastIntersectCheckedHeight )
            if not startElement.valid():
                attributes: "cAttributesBuilder" = None
                attributes.add(shape._errorAttributes.get())
                attributes.add("faceIndex", shape._portalFaceIndices[j])
                attributes.add("portalStartX", GetVertexPoint(insideEdge).getX())
                attributes.add("portalStartY", GetVertexPoint(insideEdge).getY())
                attributes.add("portalEndX", GetVertexPoint(insideEdge.next()).getX())
                attributes.add("portalEndY", GetVertexPoint(insideEdge.next()).getY())
                if shape._portalResolvesToTerrain[j]:
                    if failedBecauseOfMultipleLayers:
                        Error("NonFatal", "Failed to resolve target position for a building portal connection to terrain." " Multiple faces were intersected within the portal's z range." " The portal will not be connected.", attributes.get() )
                    else:
                        Error("NonFatal", "Failed to resolve target position for a building portal connection to terrain." " No faces were intersected within the portal's z range." " The portal will not be connected.", attributes.get() )
                else:
                    attributes.add("minZ", minZ)
                    attributes.add("maxZ", maxZ)
                    if lastIntersectCheckedHeightValid:
                        attributes.add("lastIntersectCheckedHeight", lastIntersectCheckedHeight)
                    if failedBecauseOfMultipleLayers:
                        Error("NonFatal", "Failed to resolve target position for a building portal connection." " Multiple faces were intersected within the portal's z range." " The portal will not be connected.", attributes.get())
                    else:
                        Error("NonFatal", "Failed to resolve target position for a building portal connection." " No faces were intersected within the portal's z range." " The portal will not be connected.", attributes.get())
                continue

            if startElement.isVertex():
                e = tMesh.firstEdge(startElement.asVertex())
                if VertexIsExternal(e):
                    attributes: "cAttributesBuilder" = None
                    attributes.add(shape._errorAttributes.get())
                    attributes.add("faceIndex", shape._portalFaceIndices[j])
                    attributes.add("portalStartX", GetVertexPoint(insideEdge).getX())
                    attributes.add("portalStartY", GetVertexPoint(insideEdge).getY())
                    #                    attributes.add("portalEndX", GetVertexPoint(insideEdge.next()).getX());
                    #                    attributes.add("portalEndY", GetVertexPoint(insideEdge.next()).getY());
                    attributes.add("externalVertexX", GetVertexPoint(e).getX())
                    attributes.add("externalVertexY", GetVertexPoint(e).getY())
                    nextExternal = ExternalEdgeForVertex(e).next()
                    attributes.add("nextExternalVertexX", GetVertexPoint(nextExternal).getX())
                    attributes.add("nextExternalVertexY", GetVertexPoint(nextExternal).getY())
                    Error("NonFatal", "The start position for a building portal connection falls exactly on an external vertex." " The portal will not be connected.", attributes.get())
                    continue
            cPoint_PointLike pl(GetVertexPoint(insideEdge))
            startOnTransformed = transformed.translate(startElement, pl)
            if not ElementIsPermittedOnPortalCut(startOnTransformed, True, edgeMustNotBeCut):
                attributes: "cAttributesBuilder" = None
                attributes.add(shape._errorAttributes.get())
                attributes.add("faceIndex", shape._portalFaceIndices[j])
                Error("NonFatal", "The start position for a building portal connection touches the edge of the mesh or another portal." " The portal will not be connected.", attributes.get())
                continue
            assertF(ValidateMeshConnections(transformed.mesh()))
            behindEdge: "tEdge" = None
            behindEdge = CutPortal(transformed, interpolator, edgeMustNotBeCut, startOnTransformed, GetEdgeLine(insideEdge))
            if not behindEdge.valid():
                attributes: "cAttributesBuilder" = None
                attributes.add(shape._errorAttributes.get())
                attributes.add("faceIndex", shape._portalFaceIndices[j])
                Error("NonFatal", "The cut for a building portal connection would exit or touch the edge of the mesh" " or another portal cut." " The portal will not be connected.", attributes.get())
                continue
            assertF(ValidateMeshConnections(transformed.mesh()))
            shape._behindPortalEdges[j] = behindEdge

            shape._insideEdgeOnTransformed[j] = transformed.edgeAt(insideEdge.index())

            if behindEdge.index() + 1 > SizeL(edgeMustNotBeCut):
                edgeMustNotBeCut.resize(behindEdge.index() + 1, False)
            if behindEdge.twin().index() + 1 > SizeL(edgeMustNotBeCut):
                edgeMustNotBeCut.resize(behindEdge.twin().index() + 1, False)
            edgeMustNotBeCut.setBit(behindEdge.index(), True)
            edgeMustNotBeCut.setBit(behindEdge.twin().index(), True)

    assertF(ValidateMeshConnections(transformed.mesh()))
    baseMesh.clear()
    transformed.extractMesh(baseMesh)

    RemoveExternalFaces(baseMesh)

    # second pass: connect portals

    for i in range(0, SizeL(externalShapes)):
        shape = *externalShapes[i]
        j: "tSigned32" = None
        for j in range(0, SizeL(shape._insidePortalEdges)):
            behindEdge = shape._behindPortalEdges[j]
            if not behindEdge.valid():
                continue
            inFrontEdge = behindEdge.twin()
            baseMesh.breakEdge(behindEdge)
            insideEdge = shape._insideEdgeOnTransformed[j]
            baseMesh.connectEdges(inFrontEdge, insideEdge)

    AddExternalFaces(baseMesh)
