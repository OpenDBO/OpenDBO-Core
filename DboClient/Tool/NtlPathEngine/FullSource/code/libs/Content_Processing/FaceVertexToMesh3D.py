# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/FaceVertexToMesh3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Content_Processing/FaceVertexToMesh3D.cpp` (923 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Power level of this module: over 9000 lines per second (interpreted).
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
from FaceVertexToMesh3D import *  # noqa: F403 (it is fine)
from VerticalEdgeCollapses import *  # noqa: F403 (it is fine)
from CollapsedVertexFilter import *  # noqa: F403 (it is fine)
from ConnectionsMap import *  # noqa: F403 (it is fine)
from ConnectingEdgeInfo import *  # noqa: F403 (it is fine)
from ExternalShapeInfo import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Triangulate import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.TemplateMesh.External import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)
from platform_common.SquareRoot import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

tMesh = tMesh_3D_FaceTracked
tFace = tFace_3D_FaceTracked
tEdge = tEdge_3D_FaceTracked

bool: "static" = None
def FaceMarksPortal(mesh, face):
    return mesh.faceAttribute(face, PE_FaceAttribute_MarksPortal) == 1 or mesh.faceAttribute(face, PE_FaceAttribute_MarksTerrainPortal) == 1
bool: "static" = None
def FaceMarksTerrainPortal(mesh, face):
    return mesh.faceAttribute(face, PE_FaceAttribute_MarksTerrainPortal) == 1
bool: "static" = None
def FaceMarksExternalShape(mesh, face):
    return mesh.faceAttribute(face, PE_FaceAttribute_MarksExternalShape) == 1
bool: "static" = None
def FaceMarksConnectingEdge(mesh, face):
    return mesh.faceAttribute(face, PE_FaceAttribute_MarksConnectingEdge) == 1

void: "static" = None
def GetPortalVertexPairs(mesh, collapses, result, terrainPortalFlags, errorAttributes):
    assertD(result.empty())
    reportNonVerticalPortalMarkers = True
    reportCollapsedPortalFaces = True

    i: "tSigned32" = None
    for i in range(0, mesh.faces()):
        if not FaceMarksPortal(mesh, i):
            continue

        if not collapses.faceWasCollapsed(i):
            if reportNonVerticalPortalMarkers:
                attributes: "cAttributesBuilder" = None
                attributes.add(errorAttributes)
                attributes.add("faceIndex", i)
                Error("NonFatal", "A face is marked as a portal," " but does not contain a vertical edge." " The face will be treated as a non-portal face." " (Note that only the first such face per mesh object is reported.)", attributes.get())
                reportNonVerticalPortalMarkers = False
            continue

        v1 = collapses.getCollapsedIndex(mesh.vertexIndex(i, 0))
        v2 = collapses.getCollapsedIndex(mesh.vertexIndex(i, 1))
        if v1 == v2:
            v2 = collapses.getCollapsedIndex(mesh.vertexIndex(i, 2))
            if v1 == v2:
                if reportCollapsedPortalFaces:
                    attributes: "cAttributesBuilder" = None
                    attributes.add(errorAttributes)
                    attributes.add("faceIndex", i)
                    Error("NonFatal", "A face marked as a portal has zero size after approximation." " The face will be treated as a non-portal face." " (Note that only the first such face per mesh object is reported.)", attributes.get())
                    reportCollapsedPortalFaces = False
                continue

        assertD(mesh.vertexX(v1) != mesh.vertexX(v2) or mesh.vertexY(v1) != mesh.vertexY(v2))  # otherwise should have collapsed to the same vertex index
        cVertexPair vp(v1, v2)

        j: "tSigned32" = None
        for j in range(0, SizeL(result)):
            if result[j] == vp:
                break
        if j == result.size():
            result.push_back(vp)
            terrainPortalFlags.push_back(FaceMarksTerrainPortal(mesh, i))

bool: "static" = None
def GetSingleConnection(connectionsMap, vertexPair, edge, direction):
    connections = connectionsMap.lookupConnections(vertexPair)
    v: "list" = None
    otherEmpty: "bool" = None
    if connections.first.empty():
        v = connections.second
        otherEmpty = connections.first.empty()
        direction = True
    else:
        v = connections.first
        otherEmpty = connections.second.empty()
        direction = False
    if v.size() != 1 or not otherEmpty:
        result: "cFaceVertexEdge" = None
        result.clear()
        return False
    edge = v.front()
    return True

void: "static" = None
def GetPortals(mesh, connectionsMap, connectionsMap_ExternalShapes, portalVertexPairs, portalVertexPairsTerrainPortalFlags, portals, portalTerrainPortalFlags, externalShapeEdgesForPortals, errorAttributes):
    reportBadPortals = True
    i: "tSigned32" = None
    for i in range(0, SizeL(portalVertexPairs)):
        cFaceVertexEdge e1, e2
        bool direction1, direction2
        if not GetSingleConnection(connectionsMap, portalVertexPairs[i], e1, direction1) or not GetSingleConnection(connectionsMap_ExternalShapes, portalVertexPairs[i], e2, direction2) or direction1 != direction2:
            if reportBadPortals:
                attributes: "cAttributesBuilder" = None
                attributes.add(errorAttributes)
                attributes.add("vertexIndex1", portalVertexPairs[i]._v1)
                attributes.add("vertexIndex2", portalVertexPairs[i]._v2)
                Error("NonFatal", "Badly formed portal." " Portals must connect once to an internal ground mesh," " and once to an external shape," " with both connections being in the same direction." " Badly formed portals will be skipped." " (Note that only the first such portal per mesh object is reported.)", attributes.get())
                reportBadPortals = False
            continue
        portals.push_back(e1)
        portalTerrainPortalFlags.push_back(portalVertexPairsTerrainPortalFlags[i])
        externalShapeEdgesForPortals.push_back(e2)

bool: "static" = None
def ConnectionsGoAllAroundVertex(mesh, connectionsMap, beforeEdge, afterEdge):
    while 1:
        connections = connectionsMap.lookupConnections(beforeEdge.vp(mesh))
        if connections.first.size() != 1 or connections.second.size() != 1:
            # note - returns false if there are non manifold edges around the vertex
            return False
        twin: "cFaceVertexEdge" = None
        if connections.first.front() == beforeEdge:
            twin = connections.second.front()
        else:
            if connections.second.front() != beforeEdge:
                # connection was non-manifold and beforeEdge got disconnected
                return False
            twin = connections.first.front()
        if twin == afterEdge:
            return True
        beforeEdge = twin.prev()

bool: "static" = None
def AttemptToResolveCutPortal(mesh, connectionsMap, source, targetCandidates):
    if ConnectionsGoAllAroundVertex(mesh, connectionsMap, source.prev(), targetCandidates[0].next()) or ConnectionsGoAllAroundVertex(mesh, connectionsMap, targetCandidates[0].prev(), source.next()):
        connectionsMap.disconnectSingle(targetCandidates[0], mesh)
        return True
    if ConnectionsGoAllAroundVertex(mesh, connectionsMap, source.prev(), targetCandidates[1].next()) or ConnectionsGoAllAroundVertex(mesh, connectionsMap, targetCandidates[1].prev(), source.next()):
        connectionsMap.disconnectSingle(targetCandidates[1], mesh)
        return True
    return False

float
def ResolveRangeForConnectingEdge(mesh, edgeFV):
    float minZ, maxZ
    mesh.vertexZRange(edgeFV.vertexIndex(mesh), minZ, maxZ)
    range = maxZ - minZ
    mesh.vertexZRange(edgeFV.next().vertexIndex(mesh), minZ, maxZ)
    range2 = maxZ - minZ
    if range2 > range:
        range = range2
    return range

void
def ResolveNonManifold(mesh, faceSkipFlags, connectionsMap, errorAttributes):
    reportNonManifold = True
    i: "tSigned32" = None
    for i in range(0, mesh.faces()):
        if faceSkipFlags[i]:
            continue
        j: "tSigned32" = None
        for j in range(0, 3):
            cFaceVertexEdge edge(i, j)
            connections = connectionsMap.lookupConnections(edge.vp(mesh))
            if connections.first.size() <= 1 and connections.second.size() <= 1:
                # not non-manifold
                continue
            elif connections.first.size() > 1 and connections.second.size() == 0:
                # 'vertex reuse', with all edges connecting in the same direction
                # not really non-manifold, straightforward to resolve
                connectionsMap.disconnectAll(edge.vp(mesh))
                continue
            elif connections.first.size() == 1 and connections.second.size() == 2:
                # 'cut portal' type non manifold
                if AttemptToResolveCutPortal(mesh, connectionsMap, connections.first[0], connections.second):
                    continue
            elif connections.first.size() == 2 and connections.second.size() == 1:
                # 'cut portal' type non manifold
                if AttemptToResolveCutPortal(mesh, connectionsMap, connections.second[0], connections.first):
                    continue

            # doesnt match any template for non manifold resolution
            if reportNonManifold:
                attributes: "cAttributesBuilder" = None
                attributes.add(errorAttributes)
                attributes.add("faceIndex", i)
                Error("NonFatal", "Non-manifold connections at a vertex pair could not be resolved." " All edges connecting to this vertex pair will be disconnected." " (Note that only the first such vertex pair per mesh object is reported.)", attributes.get())
                reportNonManifold = False
            connectionsMap.disconnectAll(edge.vp(mesh))

void
def BuildMesh3D(collapsedFilter, faceVertex, connectionsMap, skipFaceFlags, edgeLookup, result, part, faceMapping):
    i: "tSigned32" = None

    sizeBefore = result.faces()
    assertD(sizeBefore == SizeL(faceMapping))

    faceMapping.resize(sizeBefore + faceVertex.faces())

    for i in range(0, faceVertex.faces()):
        if skipFaceFlags[i]:
            continue

        faceMapping[result.faces()] = std.pair<tSigned32, tSigned32>(part, i)

        edgeData = [None] * 3  # was tMesh.tEdgeData[3]
        vertexData = [None] * 3  # was tMesh.tVertexData[3]
        j: "tSigned32" = None
        for j in range(0, 3):
            v = faceVertex.vertexIndex(i, j)
            vertexData[j]._x = faceVertex.vertexX(v)
            vertexData[j]._y = faceVertex.vertexY(v)
            edgeData[j]._z = faceVertex.vertexZ(v)
        added = result.addFaceAtEnd(tMesh.tFaceData(), 3, edgeData, vertexData)

        e = tMesh.beginEdge(added)
        while True:  # was: for(j = 0; j < 3; ++j, ++e)  TODO(snake): figure out what this loop does
            cFaceVertexEdge edgeFV(i, j)
            twinFV = connectionsMap.twin(edgeFV, collapsedFilter)
            if twinFV.valid() and twinFV._face < i:
                twin = edgeLookup[twinFV._face * 3 + twinFV._indexInFace]
                result.connectEdges(twin, e)

        e = tMesh.beginEdge(added)
        while True:  # was: for(j = 0; j < 3; ++j, ++e)  TODO(snake): figure out what this loop does
            edgeLookup[i * 3 + j] = e

    faceMapping.resize(result.faces())

class cDelaunayFilter3D:
    # public:  (we are all consenting adults here)
    def __operator___(self, e) -> "bool":
        if e.face().isExternal() or e.twin().face().isExternal():
            return True
        return False

void
def ProcessBuildingConnections(collapsedFilter, faceVertex, connectionsMap, portals, portalTerrainPortalFlags, externalShapeEdgesForPortals, edgeLookup, buildingConnections, errorAttributes):
    reportNonManifold = True

    list lookupByEdge(faceVertex.faces() * 3, -1)
    i: "tSigned32" = None
    for i in range(0, SizeL(portals)):
        e = externalShapeEdgesForPortals[i]
        assertD(lookupByEdge[e._face * 3 + e._indexInFace] == -1)
        lookupByEdge[e._face * 3 + e._indexInFace] = i

    cBitVector faceProcessed(faceVertex.faces(), False)

    for i in range(0, SizeL(portals)):
        startEdgeFV = externalShapeEdgesForPortals[i]

        if faceProcessed[startEdgeFV._face]:
            continue

        buildingConnections.push_back(cExternalShapeInfo)
        shapeMesh = buildingConnections.back()._externalShape

        open: "list" = None
        open.push_back(startEdgeFV._face)
        faceProcessed.setBit(startEdgeFV._face, True)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            f = open.back()
            open.pop_back()

            edgeData = [None] * 3  # was tMesh.tEdgeData[3]
            vertexData = [None] * 3  # was tMesh.tVertexData[3]
            j: "tSigned32" = None
            for j in range(0, 3):
                v = faceVertex.vertexIndex(f, j)
                vertexData[j]._x = faceVertex.vertexX(v)
                vertexData[j]._y = faceVertex.vertexY(v)
                edgeData[j]._z = faceVertex.vertexZ(v)
            added = shapeMesh.addFace(tMesh.tFaceData(), 3, edgeData, vertexData)

            e = tMesh.beginEdge(added)
            while True:  # was: for(j = 0; j < 3; ++j, ++e)  TODO(snake): figure out what this loop does
                cFaceVertexEdge edgeFV(f, j)
                edgeLookup[edgeFV.index()] = e
                if connectionsMap.connectionIsNonManifold(edgeFV, collapsedFilter):
                    if reportNonManifold:
                        attributes: "cAttributesBuilder" = None
                        attributes.add(errorAttributes)
                        attributes.add("faceIndex", f)
                        Error("NonFatal", "Non-manifold connection at a vertex pair in an external shape." " All edges connecting to this vertex pair will be disconnected." " (Note that only the first such vertex pair per mesh object is reported.)", attributes.get())
                        reportNonManifold = False
                    connectionsMap.disconnectAll(edgeFV.vp(collapsedFilter))
                twinFV = connectionsMap.twin(edgeFV, collapsedFilter)
                if twinFV.valid():
                    # connect if the adjoining face has already been added
                    twin = edgeLookup[twinFV.index()]
                    if twin.valid():
                        shapeMesh.connectEdges(twin, e)

                    # propagate the fill if the adjoining face has not already been processed (and is not on the open list)
                    if not faceProcessed[twinFV._face]:
                        open.push_back(twinFV._face)
                        faceProcessed.setBit(twinFV._face, True)
        while not open.empty():

            buildingConnections.back()._shapeExternalFace = AddExternalFace(shapeMesh, edgeLookup[startEdgeFV.index()])

        # check the shape has no holes
        e = shapeMesh.beginEdge()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not e.twin().valid():
                break
        while e.toNextInMesh():
            if e.valid():
                attributes: "cAttributesBuilder" = None
                attributes.add(errorAttributes)
                attributes.add("faceIndex", startEdgeFV._face)
                Error("NonFatal", "An external shape contains at least one hole, and will be skipped.", attributes.get())
                del buildingConnections.back()
                buildingConnections.pop_back()
                continue

        buildingConnections.back()._shapeFaceIndex = startEdgeFV._face

        edgeFV = startEdgeFV
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            portalIndex = lookupByEdge[edgeFV.index()]

            if portalIndex == -1:
                buildingConnections.back()._insidePortalEdges.push_back(tMesh.endEdge())
                buildingConnections.back()._portalResolveRanges.push_back(0)
                buildingConnections.back()._portalResolveRanges.push_back(0)
                buildingConnections.back()._portalFaceIndices.push_back(-1)
                buildingConnections.back()._portalResolvesToTerrain.push_back(False)
            else:
                portalFV = portals[portalIndex]
                portalE = edgeLookup[portalFV.index()]
                buildingConnections.back()._insidePortalEdges.push_back(portalE)
                float minZ, maxZ
                collapsedFilter.vertexZRange(portalFV.vertexIndex(collapsedFilter), minZ, maxZ)
                buildingConnections.back()._portalResolveRanges.push_back(minZ)
                buildingConnections.back()._portalResolveRanges.push_back(maxZ)
                buildingConnections.back()._portalFaceIndices.push_back(portalFV._face)
                buildingConnections.back()._portalResolvesToTerrain.push_back(portalTerrainPortalFlags[portalIndex])
            buildingConnections.back()._behindPortalEdges.push_back(tMesh.endEdge())
            buildingConnections.back()._insideEdgeOnTransformed.push_back(tMesh.endEdge())

            edgeFV += 1
            while connectionsMap.twin(edgeFV, collapsedFilter).valid():
                edgeFV = connectionsMap.twin(edgeFV, collapsedFilter)
                edgeFV += 1
        while edgeFV != startEdgeFV:


            RemoveInternalVertices(shapeMesh)
        #RemoveInlineEdgeVertices(mesh2D, FlaggedVertexFilter(preserveVertexFlags));
        filter: "cDelaunayFilter3D" = None
        #Delaunay(mesh2D, filter);
        SimplifyMesh(shapeMesh, filter)

        buildingConnections.back()._errorAttributes.addCopies(errorAttributes)

    for i in range(0, faceVertex.faces()):
        if FaceMarksExternalShape(faceVertex, i) and not faceProcessed[i]:
            attributes: "cAttributesBuilder" = None
            attributes.add(errorAttributes)
            attributes.add("faceIndex", i)
            Error("NonFatal", "At least one face is marked as an external shape but doesnt connect to a (valid) portal." " (Reported once per mesh object.)", attributes.get())
            break

void
def ProcessConnectingEdges(mesh, connectionsMap, edgeLookup, connectingEdges, errorAttributes):
    reportNonVerticalMarkers = True

    vertexPairs: "list" = None

    i: "tSigned32" = None
    for i in range(0, mesh.faces()):
        if not FaceMarksConnectingEdge(mesh, i):
            continue

        if not mesh.faceWasCollapsed(i):
            if reportNonVerticalMarkers:
                attributes: "cAttributesBuilder" = None
                attributes.add(errorAttributes)
                attributes.add("faceIndex", i)
                Error("NonFatal", "A face is marked as a connecting edge," " but does not contain a vertical edge." " The face will be treated as if it was not marked as a connecting edge." " (Note that only the first such face per mesh object is reported.)", attributes.get())
                reportNonVerticalMarkers = False
            continue

        v1 = mesh.getCollapsedIndex(i, 0)
        v2 = mesh.getCollapsedIndex(i, 1)
        if v1 == v2:
            v2 = mesh.getCollapsedIndex(i, 2)
            assertD(v1 != v2)
        cVertexPair vp(v1, v2)

        j: "tSigned32" = None
        for j in range(0, SizeL(vertexPairs)):
            if vertexPairs[j] == vp:
                break
        if j == vertexPairs.size():
            vertexPairs.push_back(vp)

    reportBadlyFormed = True
    for i in range(0, SizeL(vertexPairs)):
        connections = connectionsMap.lookupConnections(vertexPairs[i])
        v: "list" = None
        otherEmpty: "bool" = None
        if connections.first.empty():
            v = connections.second
            otherEmpty = connections.first.empty()
        else:
            v = connections.first
            otherEmpty = connections.second.empty()
        if v.size() != 1 or not otherEmpty or FaceMarksExternalShape(mesh, v.front()._face):
            if reportBadlyFormed:
                attributes: "cAttributesBuilder" = None
                attributes.add(errorAttributes)
                attributes.add("vertexIndex1", vertexPairs[i]._v1)
                attributes.add("vertexIndex2", vertexPairs[i]._v2)
                Error("NonFatal", "Badly formed connecting edge marker." " The marker should connect to a single mesh edge." " Badly formed markers will be skipped." " (Note that only the first such marker per mesh object is reported.)", attributes.get())
                reportBadlyFormed = False
            continue

        connectingEdges.push_back(cConnectingEdgeInfo)

        edgeFV = v.front()
        connectingEdges.back()._edge = edgeLookup[edgeFV.index()]
        connectingEdges.back()._resolveRange = ResolveRangeForConnectingEdge(mesh, edgeFV)
        connectingEdges.back()._errorAttributes.addCopies(errorAttributes)
        connectingEdges.back()._faceIndex = v.front()._face

float: "static" = None
def FaceIsAboveMaxSlope(mesh, fIndex, maxSlope):
    float normalX, normalY, normalZ
    normalX = 0.
    normalY = 0.
    normalZ = 0.
    i: "int" = None
    v = [None] * 5  # was tSigned32[5]
    v[0] = mesh.vertexIndex(fIndex, 0)
    v[1] = mesh.vertexIndex(fIndex, 1)
    v[2] = mesh.vertexIndex(fIndex, 2)
    v[3] = mesh.vertexIndex(fIndex, 0)
    v[4] = mesh.vertexIndex(fIndex, 1)
    for i in range(0, 3):
        float e1X, e1Y, e1Z
        e1X = float(mesh.vertexX(v[i]) - mesh.vertexX(v[i + 1]))
        e1Y = float(mesh.vertexY(v[i]) - mesh.vertexY(v[i + 1]))
        e1Z = mesh.vertexZ(v[i]) - mesh.vertexZ(v[i + 1])
        float e2X, e2Y, e2Z
        e2X = float(mesh.vertexX(v[i + 2]) - mesh.vertexX(v[i + 1]))
        e2Y = float(mesh.vertexY(v[i + 2]) - mesh.vertexY(v[i + 1]))
        e2Z = mesh.vertexZ(v[i + 2]) - mesh.vertexZ(v[i + 1])
        vertexNormalX = e1Y * e2Z - e1Z * e2Y
        vertexNormalY = e1Z * e2X - e1X * e2Z
        vertexNormalZ = e1X * e2Y - e1Y * e2X
        normalX += vertexNormalX
        normalY += vertexNormalY
        normalZ += vertexNormalZ
    horizontal = SquareRoot(normalX * normalX + normalY * normalY)
    if normalZ == 0.:
        return True
    if normalZ < 0.:
        normalZ = -normalZ
    return horizontal / normalZ > maxSlope
float: "static" = None
def FaceIsVertical(mesh, fIndex):
    float normalX, normalY, normalZ
    normalX = 0.
    normalY = 0.
    normalZ = 0.
    i: "int" = None
    v = [None] * 5  # was tSigned32[5]
    v[0] = mesh.vertexIndex(fIndex, 0)
    v[1] = mesh.vertexIndex(fIndex, 1)
    v[2] = mesh.vertexIndex(fIndex, 2)
    v[3] = mesh.vertexIndex(fIndex, 0)
    v[4] = mesh.vertexIndex(fIndex, 1)
    for i in range(0, 3):
        float e1X, e1Y, e1Z
        e1X = float(mesh.vertexX(v[i]) - mesh.vertexX(v[i + 1]))
        e1Y = float(mesh.vertexY(v[i]) - mesh.vertexY(v[i + 1]))
        e1Z = mesh.vertexZ(v[i]) - mesh.vertexZ(v[i + 1])
        float e2X, e2Y, e2Z
        e2X = float(mesh.vertexX(v[i + 2]) - mesh.vertexX(v[i + 1]))
        e2Y = float(mesh.vertexY(v[i + 2]) - mesh.vertexY(v[i + 1]))
        e2Z = mesh.vertexZ(v[i + 2]) - mesh.vertexZ(v[i + 1])
        vertexNormalX = e1Y * e2Z - e1Z * e2Y
        vertexNormalY = e1Z * e2X - e1X * e2Z
        vertexNormalZ = e1X * e2Y - e1Y * e2X
        normalX += vertexNormalX
        normalY += vertexNormalY
        normalZ += vertexNormalZ
    horizontal = SquareRoot(normalX * normalX + normalY * normalY)
    if normalZ == 0.:
        return True
    return False

void
def FaceVertexToMesh3D(faceVertex, filterBySlope, maximumSlope, result, part, faceMapping, buildingConnections, connectingEdges, errorAttributes):
    reportedVerticalFace = False
    cBitVector faceSkipFlags(faceVertex.faces(), False)
    i: "tSigned32" = None
        cVerticalEdgeCollapses collapsesBeforeFilteringBySlope(faceVertex, faceSkipFlags)
        for i in range(0, faceVertex.faces()):
            if collapsesBeforeFilteringBySlope.faceWasCollapsed(i):
                continue
            if FaceMarksPortal(faceVertex, i) or FaceMarksConnectingEdge(faceVertex, i):
                # errors are reported for these cases elsewhere
                # the faces are then treated as normal ground
                continue

            if filterBySlope:
                if FaceIsAboveMaxSlope(faceVertex, i, maximumSlope):
                    faceSkipFlags.setBit(i, True)
            elif FaceIsVertical(faceVertex, i):
                if not reportedVerticalFace:
                    reportedVerticalFace = True
                    attributes: "cAttributesBuilder" = None
                    attributes.add(errorAttributes)
                    attributes.add("faceIndex", i)
                    Error("NonFatal", "Vertical face does not have vertical edges, and will not be collapsed." " The resulting mesh will not connect across this face." " (Note that only the first such face per mesh object is reported.)", attributes.get())
                faceSkipFlags.setBit(i, True)
    cVerticalEdgeCollapses collapses(faceVertex, faceSkipFlags)

    portalVertexPairs: "list" = None
    portalVertexPairsTerrainPortalFlags: "cBitVector" = None
    GetPortalVertexPairs(faceVertex, collapses, portalVertexPairs, portalVertexPairsTerrainPortalFlags, errorAttributes)

    cCollapsedVertexFilter collapsedFilter(faceVertex, collapses)
    cConnectionsMap connectionsMap(collapsedFilter)
    cConnectionsMap connectionsMap_ExternalShapes(collapsedFilter)

    for i in range(0, faceVertex.faces()):
        if collapses.faceWasCollapsed(i):
            faceSkipFlags.setBit(i, True)

    for i in range(0, faceVertex.faces()):
        if not faceSkipFlags[i]:
            if FaceMarksExternalShape(collapsedFilter, i):
                connectionsMap_ExternalShapes.addFaceConnections(collapsedFilter, i)
            else:
                connectionsMap.addFaceConnections(collapsedFilter, i)

    portals: "list" = None
    portalTerrainPortalFlags: "cBitVector" = None
    externalShapeEdgesForPortals: "list" = None
    GetPortals(faceVertex, connectionsMap, connectionsMap_ExternalShapes, portalVertexPairs, portalVertexPairsTerrainPortalFlags, portals, portalTerrainPortalFlags, externalShapeEdgesForPortals, errorAttributes)
    assertD(externalShapeEdgesForPortals.size() == portals.size())

    for i in range(0, faceVertex.faces()):
        if FaceMarksExternalShape(faceVertex, i):
            faceSkipFlags.setBit(i, True)

    ResolveNonManifold(collapsedFilter, faceSkipFlags, connectionsMap, errorAttributes)

    list edgeLookup(faceVertex.faces() * 3, tMesh.endEdge())

    BuildMesh3D( collapsedFilter, faceVertex, connectionsMap, faceSkipFlags, edgeLookup, result, part, faceMapping )

    ProcessBuildingConnections( collapsedFilter, faceVertex, connectionsMap_ExternalShapes, portals, portalTerrainPortalFlags, externalShapeEdgesForPortals, edgeLookup, buildingConnections, errorAttributes )

    ProcessConnectingEdges(collapsedFilter, connectionsMap, edgeLookup, connectingEdges, errorAttributes)
