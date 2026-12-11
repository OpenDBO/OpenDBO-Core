# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/CutExternalShape.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/CutExternalShape.cpp` (637 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# **********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
# **********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from CutExternalShape import *  # noqa: F403 (it is fine)
from ExternalShapeTraversal import *  # noqa: F403 (it is fine)
from iFaceIsOnTerrainCallBack import *  # noqa: F403 (it is fine)
from ExternalShapeInfo import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_Common import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.TriangulateFace import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.TemplateMesh.External import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ValidateMeshConnections import *  # noqa: F403 (it is fine)

using list

tMesh = tMesh_3D_FaceTracked
tFace = tFace_3D_FaceTracked
tEdge = tEdge_3D_FaceTracked
tVertex = tVertex_3D_FaceTracked

void: "static" = None
def SplitFace_ClearIndices(mesh, e1, e2):
    mesh.splitFace(e1, e2, tMesh.tEdgeData(e1.getZ()), tMesh.tEdgeData(e2.getZ()))

void: "static" = None
def InsertVertices(mesh, traversal, traversalEnd):
    nullEl: "cMeshElement<tMesh>" = None
    nullEl.clear()
    el: "cMeshElement<tMesh>" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        el = traversal.advance()
        p: "tPoint" = None
        if traversal.atShapeVertex(p):
            if el.isFace():
                tMesh.tVertexData vertexData(p.getX(), p.getY())
                toSplit = el.asFace()
                z = toSplit.heightForF(p)
                edgeData = [None] * 6  # was tMesh.tEdgeData[6]
                edges = [None] * 3  # was tEdge[3]
                e = tMesh.beginEdge(toSplit)
                i: "tSigned32" = None
                for i in range(0, 3):
                    edges[i] = e += 1
                    edgeData[i * 2]._z = z
                    edgeData[i * 2 + 1]._z = e.getZ()
                v = mesh.splitFaceWithVertex(toSplit, 3, vertexData, edgeData, edges)
                traversal.meshModified(nullEl, v)
            else:
                if el.isEdge():
                    e = el.asEdge()
                    # ** note the edge affected flags are not set here because behind portal edges should be able to survive being modified in this way
                    tMesh.tVertexData vertexData(p.getX(), p.getY())
                    edgeData: "tMesh.tEdgeData" = None
                    if e.face().isExternal():
                        edgeData._z = e.twin().face().heightForF(p)
                    else:
                        edgeData._z = e.face().heightForF(p)
                    mesh.splitEdge(e, vertexData, edgeData)
                    if not e.face().isExternal():
                        SplitFace_ClearIndices(mesh, e.next(), e.prev())
                    if not e.twin().face().isExternal():
                        SplitFace_ClearIndices(mesh, e.twin(), e.twin().next().next())
                    traversal.meshModified(nullEl, e.next().vertex())
    while el != traversalEnd:
        pass  # TODO(snake): port the rest of this


    void: "static" = None
def FindConnectedFaces_NotExternal(startFrom, isConnected):
    isConnected.setBit(startFrom.index(), True)
    e = tMesh.beginEdge(startFrom)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e.twin().valid():
            f = e.twin().face()
            if not f.isExternal() and not isConnected[f.index()]:
                FindConnectedFaces_NotExternal(f, isConnected)
    while e.toNextInFace():
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def DeleteConnectedFaces(mesh, startFrom, reportIfExitsTerrain, faceIsOnTerrainCallBack, errorReportFace, dontEatMe):
    cBitVector isConnected(mesh.faceSize())
    FindConnectedFaces_NotExternal(startFrom, isConnected)
    if isConnected[dontEatMe.index()]:
        attributes: "cAttributesBuilder" = None
        attributes.add("faceIndex", errorReportFace)
        Error("NonFatal", "Geometry inside a building external shape bridges outside the shape cut boundary. Only faces touching the inside cut boundary will be deleted.", attributes.get())
        return
    i: "tSigned32" = None
    for i in range(0, mesh.faceSize()):
        if not isConnected[i]:
            continue
        f = mesh.faceAt(i)
        if reportIfExitsTerrain and not faceIsOnTerrainCallBack.faceIsOnTerrain(f):
            reportIfExitsTerrain = False
            attributes: "cAttributesBuilder" = None
            attributes.add("faceIndex", errorReportFace)
            Error("NonFatal", "The building external shape being cut for a terrain portal exits the terrain. (Reported just once per cut.)", attributes.get())
        e = tMesh.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if e.twin().valid():
                fTwin = e.twin().face()
                if fTwin.isExternal():
                    mesh.eraseFace(fTwin)
        while e.toNextInFace():
            mesh.eraseFace(f)

tPoint: "static" = None
def IntersectionApproximatedToLeft(line1, line2):
    pointArray = [None] * 4  # was tPoint[4]
    points: "tSigned32" = None
    tIntersection intersection(line1, line2)
    intersection.approximatePoints_IsOnAxis(points, pointArray)
    if points == 1:
        return pointArray[0]
    if points == 2:
        side = line1.side(pointArray[0])
        if side == SIDE_LEFT:
            return pointArray[0]
        if side == SIDE_RIGHT:
            return pointArray[1]
        direction = line1.axis().direction_KnownToBeInline(pointArray[1] - pointArray[0])
        if direction == DIRECTION_FORWARD:
            return pointArray[0]
        assertD(direction == DIRECTION_FORWARD)
        return pointArray[1]
    # actually returns the first approximation on the left of the line
    # (note that the points are guaranteed to be ordered clockwise in the case of 4 points)
    i: "tSigned32" = None
    for i in range(0, points):
        if line1.side(pointArray[i]) == SIDE_RIGHT:
            break
    assertD(i != points)
    j: "tSigned32" = None
    for j in range(0, points):
        i += 1
        if i == points:
            i = 0
        if line1.side(pointArray[i]) != SIDE_RIGHT:
            return pointArray[i]
    invalid()
    return pointArray[0]

tVertex: "static" = None
def DoSplitEdge(mesh, e, splitLine, overlay):
    edgeLine = overlay.getEdgeLine(e)
    p = IntersectionApproximatedToLeft(splitLine, edgeLine)
    tMesh.tVertexData vertexData(p.getX(), p.getY())
    edgeData: "tMesh.tEdgeData" = None
    edgeData._z = e.face().heightForF(p)
    mesh.splitEdge(e, vertexData, edgeData)
    overlay.pushBack(e, edgeLine)
    overlay.pushBack(e.next(), edgeLine)
    edgeLine.reverse()
    overlay.pushBack(e.twin(), edgeLine)
    overlay.pushBack(e.next().twin(), edgeLine)
    return e.next().vertex()

bool: "static" = None
def FaceIsConvex_CanHaveMoreThanThreeEdges(f):
    e = tMesh.beginEdge(f)
    assertD(CountEdgesAround(e) >= 3)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        l = GetEdgeLine(e)
        e2 = e.next().next()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if l.side(GetVertexPoint(e2)) != SIDE_RIGHT:
                return False
        while (e2 += 1) != e:
            pass  # TODO(snake): port the rest of this
        while e.toNextInFace():
            return True

bool: "static" = None
def VertexApproximationMakesBadFace(v, overlay):
    p = GetVertexPoint(v)
    e = tMesh.firstEdge(v)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        #// note that approximated faces can be non-convex, but cannot be zero area or downward facing
        #        assertD(CountEdgesAround(e) >= 3);
        #        tEdge e2 = e.next();
        #        do
        #        {
        #            if(overlay.getEdgeLine(e2).side(p) != SIDE_RIGHT)
        #            {
        #                return true;
        #            }
        #        }
        #        while((++e2) != e.prev());

        if not FaceIsConvex_CanHaveMoreThanThreeEdges(e.face()):
            return True
    while e.toNextAroundVertex():
        return False

void: "static" = None
def RemoveSplitVertex(mesh, overlay, v):
    assertD(not v.isInternalVertex())
    firstE = tMesh.firstEdge(v)
    if not firstE.prev().twin().valid():
        side = overlay.getEdgeAxis(firstE.prev()).side(overlay.getEdgeAxis(firstE))
        if side == SIDE_CENTRE:
            # internal edges for this vertex were joined during processing of other bad vertices
            mesh.unsplitEdge(firstE.prev())
            return
        assertD(side == SIDE_RIGHT)
        # corner split, where the cut shape entered through an external edge
        mesh.eraseFace(firstE.face())
        return
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        mesh.joinFaces(firstE.prev())
    while firstE.prev().twin().valid():
        mesh.unsplitEdge(firstE.prev())

void: "static" = None
def CutExternalShape(mesh, ePortal, ePortalInside, eShape, isTerrainShape, faceIsOnTerrainCallBack, errorReportFace):
    assertF(ValidateMeshConnections(mesh))

    overlay: "cGeometryOverlay<tMesh>" = None

        cExternalShapeTraversal traversal(overlay, ePortal, ePortal.vertex(), eShape.next())
        InsertVertices(mesh, traversal, ePortal.vertex())

    edgesToBreak: "list" = None
    edgesToBreakTwins: "list" = None
    splitVertices: "list" = None
        cExternalShapeTraversal traversal(overlay, ePortal, ePortal.vertex(), eShape.next())
        cMeshElement<tMesh> el1(ePortal.vertex())
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            splitLine = traversal.getCurrentLine()
            el2 = traversal.advance()
            el3 = traversal.advance()
            if el2.isEdge():
                e = el2.asEdgeFromVertex(el1.asVertex())
                if not e.face().isExternal():
                    edgesToBreak.push_back(e)
                el1 = el3
                continue
            if el2.isExternalFace():
                assertD(el1.isVertex())
                el1 = el3
                continue

            eVertex: "tEdge" = None
            if not el1.isEdge():
                eVertex = EdgeInFaceForVertex<tMesh>(el2.asFace(), el1.asVertex())
            else:
                assertR(el1.asEdgeInFace(el2.asFace()).twin().face().isExternal())
                eVertex = el1.asEdgeInFace(el2.asFace())

            edgesToSplit: "vector<tEdge>" = None
            while el3.isEdge() and not el3.asEdgeInFace(el2.asFace()).twin().face().isExternal():
                edgesToSplit.push_back(el3.asEdgeInFace(el2.asFace()))
                el2 = traversal.advance()
                el3 = traversal.advance()

            if el1.isEdge():
                splitVertices.push_back(DoSplitEdge(mesh, eVertex, splitLine, overlay))
                eVertex += 1

            i: "tSigned32" = None
            for i in range(0, edgesToSplit.size()):
                splitVertices.push_back(DoSplitEdge(mesh, edgesToSplit[i], splitLine, overlay))
                SplitFace_ClearIndices(mesh, eVertex, edgesToSplit[i].next())
                edgesToBreak.push_back(eVertex.prev().twin())
                assertD(edgesToBreak.back().valid())
                overlay.pushBack(eVertex.prev(), splitLine.reversed())
                overlay.pushBack(eVertex.prev().twin(), splitLine)
                eVertex = edgesToSplit[i].twin()

            assertD(ValidateMeshConnections(mesh))

            eLastVertex: "tEdge" = None
            if el3.isEdge():
                eLastVertex = el3.asEdgeInFace(el2.asFace())
                splitVertices.push_back(DoSplitEdge(mesh, eLastVertex, splitLine, overlay))
                eLastVertex += 1
            else:
                eLastVertex = EdgeInFaceForVertex<tMesh>(el2.asFace(), el3.asVertex())

            SplitFace_ClearIndices(mesh, eVertex, eLastVertex)
            edgesToBreak.push_back(eVertex.prev().twin())
            assertD(edgesToBreak.back().valid())
            overlay.pushBack(eVertex.prev(), splitLine.reversed())
            overlay.pushBack(eLastVertex.prev(), splitLine)

            traversal.meshModified(eLastVertex.prev(), eLastVertex.vertex())
            el1 = eLastVertex.vertex()
        while el1 != ePortal.next().vertex():
            pass  # TODO(snake): port the rest of this

        RemoveExternalFaces(mesh)

    edgesToBreakTwins.resize(edgesToBreak.size())
    i: "tSigned32" = None
    for i in range(0, SizeL(edgesToBreak)):
        edgesToBreakTwins[i] = edgesToBreak[i].twin()
        mesh.breakEdge(edgesToBreak[i])

        reportIfExitsTerrain = isTerrainShape
        dontEatMe = ePortalInside.face()
        DeleteConnectedFaces(mesh, ePortal.face(), reportIfExitsTerrain, faceIsOnTerrainCallBack, errorReportFace, dontEatMe)

    # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
    for i in range(0, SizeL(edgesToBreak)):
        e = edgesToBreak[i]
        assertD(not e.entryIsDead())  # should not be possible for the fill in DeleteConnectedFaces to escape the cut boundary
    for i in range(0, SizeL(splitVertices)):
        v = splitVertices[i]
        assertD(not v.entryIsDead())
    # #endif

    for i in range(0, SizeL(edgesToBreakTwins)):
        e = edgesToBreakTwins[i]
        if not e.valid() or e.entryIsDead():
            continue
        mesh.eraseFace(e.face())  # should only get here in the case where DeleteConnectedFaces is aborted

        badVertices: "list" = None
        for i in range(0, SizeL(splitVertices)):
            v = splitVertices[i]
            assertD(not v.entryIsDead())
            if VertexApproximationMakesBadFace(v, overlay):
                badVertices.push_back(v)
        for i in range(0, SizeL(badVertices)):
            v = badVertices[i]
            if v.entryIsDead():
                # vertex was deleted together with a face previously erased for a bad vertex at a corner split
                continue
            RemoveSplitVertex(mesh, overlay, v)  # this results in non-convex faces

    for i in range(0, SizeL(edgesToBreak)):
        e = edgesToBreak[i]
        if e.entryIsDead():
            continue
        assertD(CountEdgesAround(e) >= 3)
        if CountEdgesAround(e) != 3:
            TriangulateFace_NonConvex(mesh, e.face())  # overlay is no longer valid after this point

    for i in range(0, SizeL(edgesToBreak)):
        e = edgesToBreak[i]
        if e.entryIsDead():
            continue
        assertD(CountEdgesAround(e) == 3)
        assertD(GetEdgeLine(e.prev()).side(GetVertexPoint(e.next())) == SIDE_RIGHT)
        #        if(GetEdgeLine(e.prev()).side(GetVertexPoint(e.next())) != SIDE_RIGHT)
        #        {
        #            tEdge eNext = e.next();
        #            *eNext.vertex() = *e.vertex();
        #
        #            assertF(ValidateMeshConnections(mesh));
        #
        #            mesh.collapseEdge(e);
        #
        #            assertF(ValidateMeshConnections(mesh));
        #
        #            if(CountEdgesAround(eNext) == 2)
        #            {
        #                if(eNext.twin().valid())
        #                {
        #                    mesh.joinFaces(eNext);
        #                }
        #                else
        #                {
        #                    mesh.eraseFace(eNext.face());
        #                }
        #            }
        #            edgesToBreak[i].clear();
        #        }

    AddExternalFaces(mesh)

bool: "static" = None
def PortalAffected(e, points):
    if e.entryIsDead():
        return True
    if GetVertexPoint(e) != points[0] or GetVertexPoint(e.next()) != points[1]:
        return True
    if not e.twin().face().isExternal():
        return True
    return False
bool: "static" = None
def PortalAffected_InsideEdge(e, points):
    if e.entryIsDead():
        return True
    if GetVertexPoint(e) != points[0] or GetVertexPoint(e.next()) != points[1]:
        return True
    return False

bool
def CutExternalShape(mesh, shape, faceIsOnTerrainCallBack):
    shapeExternalFace = shape._shapeExternalFace
    edgeBehindPortal = shape._behindPortalEdges
    edgeBehindPortalPoints = shape._behindPortalEdgePoints

    portalsAffected = False
    i: "tSigned32" = None
    for i in range(0, edgeBehindPortal.size()):
        e = edgeBehindPortal[i]
        if e.valid():
            if PortalAffected(e, edgeBehindPortalPoints[i * 2]):
                portalsAffected = True
                break
            insideE = shape._insideEdgeOnTransformed[i]
            assertD(insideE.valid())
            if PortalAffected_InsideEdge(insideE, edgeBehindPortalPoints[i * 2]):
                portalsAffected = True
                break
    eShape = tMesh.beginEdge(shapeExternalFace)
    while True:  # was: for(i = 0; i != edgeBehindPortal.size(); ++i, --eShape)  TODO(snake): figure out what this loop does
        e = edgeBehindPortal[i]
        if not e.valid():
            continue
        if PortalAffected(e, edgeBehindPortalPoints[i * 2]):
            continue
        insideE = shape._insideEdgeOnTransformed[i]
        if PortalAffected_InsideEdge(insideE, edgeBehindPortalPoints[i * 2]):
            continue
        CutExternalShape(mesh, e, insideE, eShape, shape._portalResolvesToTerrain[i], faceIsOnTerrainCallBack, shape._portalFaceIndices[i])
    return portalsAffected
