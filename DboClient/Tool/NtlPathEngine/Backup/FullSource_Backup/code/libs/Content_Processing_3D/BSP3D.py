# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSP3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/BSP3D.cpp` (566 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from BSP3D import *  # noqa: F403 (it is fine)
from BSPVertices import *  # noqa: F403 (it is fine)
from BSPTree import *  # noqa: F403 (it is fine)
from BSP3DOperand import *  # noqa: F403 (it is fine)
from BSP3DManager import *  # noqa: F403 (it is fine)
from GetOriginAndNormal import *  # noqa: F403 (it is fine)
from StripTerrainHeightDetail import *  # noqa: F403 (it is fine)
from TriangulateDynamic import *  # noqa: F403 (it is fine)
from SideOfProjectedTo2D import *  # noqa: F403 (it is fine)
from ConnectEdgePairs import *  # noqa: F403 (it is fine)
from ConnectBoundaries import *  # noqa: F403 (it is fine)
from SourceDataLookup import *  # noqa: F403 (it is fine)
from BSPStats import *  # noqa: F403 (it is fine)
from SideOfPlane import *  # noqa: F403 (it is fine)
from ProcessVerticalFaces import *  # noqa: F403 (it is fine)
from Approximate import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ValidateMeshConnections import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

bool: "static" = None
def FaceGeometryIdentical(vertices, f, f2):
    # assumes that vertices are never repeated in a face
    e = tMesh_Dynamic.beginEdge(f)
    e2 = tMesh_Dynamic.beginEdge(f2)
    while 1:
        if e2.vertex().dynamicPoint(vertices) == e.vertex().dynamicPoint(vertices):
            break
        iterate = e2.toNextInFace()
        if not iterate:
            return False
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e2.vertex().dynamicPoint(vertices) != e.vertex().dynamicPoint(vertices):
            return False
        e2 += 1
    while e.toNextInFace():
        return True

void
def CombineOperands_PostBSP(vertices, result, splitters, progressCallBack):
    # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
    # check there are no repeated fragments
    if FullAssertsOn():
        f = result.beginFace()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if f.wasDiscarded():
                continue
            if progressCallBack:
                progressCallBack.updateProgressL("Checking for repeated fragments", f.index(), result.faceSize())
            f2 = f
            while (f2 += 1).valid():
                if f2.wasDiscarded():
                    continue
                assertD(not FaceGeometryIdentical(vertices, f, f2))
        while (f += 1).valid():
            pass  # TODO(snake): port the rest of this
        # #endif

        ConnectEdgePairs(vertices, result, progressCallBack)
    matchError = ConnectBoundaries(vertices, result, splitters, progressCallBack)
    #    assertR(!matchError); // add this assert if we cannot handle unconnected edges in the result

void
def GetSplitterProjectionTypes(splitters, projectionTypes):
    assertD(projectionTypes.size() == splitters.size())
    i: "tSigned32" = None
    for i in range(0, SizeL(splitters)):
        projectionTypes[i] = GetProjectionType(splitters[i]._normal)

void
def Simplify_PostBSP(vertices, facesCanBeCombinedCallback, result, splitters, projectionTypes, progressCallBack):
    list splitterRemaps(SizeL(splitters))
        i: "tSigned32" = None
        for i in range(0, SizeL(splitters)):
            if progressCallBack:
                progressCallBack.updateProgressL("Generating splitter remaps", i, SizeL(splitters))
            j: "tSigned32" = None
            for j in range(0, i):
                if splitterRemaps[j] != j:
                    continue
                if projectionTypes[i] != projectionTypes[j]:
                    continue
                if PlanesAreEqual(splitters[i], splitters[j]):
                    break
            splitterRemaps[i] = j
        f = result.beginFace()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            f._splitterIndex = splitterRemaps[f._splitterIndex]
        while (f += 1).valid():
            pass  # TODO(snake): port the rest of this

        TriangulateMesh_Dynamic(result, vertices, projectionTypes, progressCallBack)

    # remove on-plane internal vertices and 'boundary vertices'

    if True:  # scoped block (python does not have those, so here is an if)
        v = result.beginVertex()
        toProcess = result.vertSize()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if progressCallBack:
                progressCallBack.updateProgressL("Removing on-plane and boundary vertices", v.index(), toProcess)
            candidateV = v
            v += 1
            if tMesh_Dynamic.lastEdge(candidateV).valid():
                continue  # only consider internal vertices
            e = tMesh_Dynamic.firstEdge(candidateV)
            if e.face().wasDiscarded():
                continue  # don't process verts on discarded geometry

            tEdge_Dynamic eBoundary1, eBoundary2
            eBoundary1.clear()
            eBoundary2.clear()
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if e.face()._splitterIndex == e.twin().face()._splitterIndex:
                    continue
                if not eBoundary1.valid():
                    eBoundary1 = e.twin()
                    continue
                if eBoundary2.valid():
                    break  # more than two splitters meet here
                eBoundary2 = e
            while e.toNextAroundVertex():
                if e.valid():
                    # broke out of loop above
                    continue

            if not eBoundary1.valid():
                # on-plane vertex
                if facesCanBeCombinedCallback:
                    e2 = tMesh_Dynamic.firstEdge(candidateV)
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        if not (*facesCanBeCombinedCallback)(e2.face(), e2.twin().face()):
                            break
                    while e2.toNextAroundVertex():
                        if e2.valid():
                            continue
                RemoveInternalVertex_Dynamic(result, candidateV, vertices, projectionTypes[tMesh_Dynamic.firstEdge(candidateV).face()._splitterIndex])
            else:
                # boundary vertex
                if facesCanBeCombinedCallback:
                    e2: "tEdge_Dynamic" = None
                    e2 = eBoundary1.next()
                    while e2 != eBoundary2:
                        if not (*facesCanBeCombinedCallback)(e2.face(), e2.twin().face()):
                            break
                        e2 = e2.twin().next()
                    if e2 != eBoundary2:
                        continue
                    e2 = eBoundary2.twin().next()
                    while e2 != eBoundary1.twin():
                        if not (*facesCanBeCombinedCallback)(e2.face(), e2.twin().face()):
                            break
                        e2 = e2.twin().next()
                    if e2 != eBoundary1.twin():
                        continue
                RemoveInlineBoundaryVertex_Dynamic(result, eBoundary1, eBoundary2, vertices, projectionTypes[eBoundary1.face()._splitterIndex], projectionTypes[eBoundary1.twin().face()._splitterIndex])
        while v.valid():
            pass  # TODO(snake): port the rest of this

    void
def RemoveDownwardFacingFaces(mesh, splitters):
    f = mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        toProcess = f
        f += 1
        if toProcess.wasDiscarded():
            continue
        if splitters[toProcess._splitterIndex]._normal.z().isNegative():
            mesh.eraseFace(toProcess)
    while f.valid():
        pass  # TODO(snake): port the rest of this

    bool: "static" = None
def IsAboveMaxSlope(v, maxSlopeFractionSquared):
    verticalComponentSquared = v.x() * v.x() + v.y() * v.y()
    cDynamicFraction horizontalComponentSquared(v.z())
    horizontalComponentSquared *= v.z()
    return verticalComponentSquared > horizontalComponentSquared * maxSlopeFractionSquared

void: "static" = None
def RemoveFacesAboveMaxSlope(mesh, splitters, maxSlopeFraction, progressCallBack):
    cDynamicFraction maxSlopeFractionSquared(maxSlopeFraction)
    maxSlopeFractionSquared *= maxSlopeFraction
    f = mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        toProcess = f
        f += 1
        if toProcess.wasDiscarded():
            continue
        if splitters[toProcess._splitterIndex]._normal.z().isZero():
            continue
        if progressCallBack and (f.index() & 7) == 0:
            progressCallBack.updateProgressL("Removing faces above max slope.", f.index(), mesh.faceSize())
        if IsAboveMaxSlope(splitters[toProcess._splitterIndex]._normal, maxSlopeFractionSquared):
            mesh.eraseFace(toProcess)
    while f.valid():
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def SetupBitVectors(result, splitters, isGroundSurface, isVertical, progressCallBack):
    result.consolidate()
    isGroundSurface.resize(result.faces())
    isVertical.resize(result.faces())
    f = result.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f.wasDiscarded():
            isGroundSurface.setBit(f.index(), False)
            isVertical.setBit(f.index(), False)
            continue
        if progressCallBack and (f.index() & 7) == 0:
            progressCallBack.updateProgressL("Getting ground surface faces", f.index(), result.faces())
        splitter = splitters[f._splitterIndex]
        isGroundSurface.setBit(f.index(), not splitter._normal.z().isNegative() and not splitter._normal.z().isZero())
        isVertical.setBit(f.index(), splitter._normal.z().isZero())
    while (f += 1).valid():
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def FillInEdgeZs(vertices, mesh):
    e = mesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e._approximateZ = e.vertex().dynamicPoint(vertices).z().asLong()
    while e.toNextInMesh():
        pass  # TODO(snake): port the rest of this

    void
def CombineOperands(primitives, keepDiscardedFaces, result, vertices, stats, isGroundSurface, isVertical, progressCallBack):
    assertD(not primitives.empty())
    assertD(result.empty())

    cBSP3DManager manager(progressCallBack, keepDiscardedFaces)
    i: "tSigned32" = None
    for i in range(0, SizeL(primitives)):
        manager.addOperand(*primitives[i])
    manager.buildTreeAndSplitFragments()

    result.swap(manager._result)

    assertF(ValidateMeshConnections(result))

    CombineOperands_PostBSP(manager._vertices, result, manager._splitters, progressCallBack)
    list projectionTypes(manager._splitters.size())
    GetSplitterProjectionTypes(manager._splitters, projectionTypes)
    Simplify_PostBSP(manager._vertices, 0, result, manager._splitters, projectionTypes, progressCallBack)

    SetupBitVectors(result, manager._splitters, isGroundSurface, isVertical, progressCallBack)
    FillInEdgeZs(manager._vertices, result)

    stats = manager._stats
    vertices.swap(manager._vertices)

void
def CombineOperandsAndExtractGround(primitives, result, vertices, stats, maxStepHeight, maxSlopeFraction, approximate, isGroundSurface, isVertical, progressCallBack):
    assertD(not primitives.empty())
    assertD(result.empty())

    cBSP3DManager manager(progressCallBack, False)
    i: "tSigned32" = None
    for i in range(0, SizeL(primitives)):
        manager.addOperand(*primitives[i])
    manager.buildTreeAndSplitFragments()

    result.swap(manager._result)

    assertF(ValidateMeshConnections(result))

    CombineOperands_PostBSP(manager._vertices, result, manager._splitters, progressCallBack)
    list projectionTypes(manager._splitters.size())
    GetSplitterProjectionTypes(manager._splitters, projectionTypes)
    Simplify_PostBSP(manager._vertices, 0, result, manager._splitters, projectionTypes, progressCallBack)
    RemoveDownwardFacingFaces(result, manager._splitters)
    RemoveFacesAboveMaxSlope(result, manager._splitters, maxSlopeFraction, progressCallBack)
    ProcessVerticalFaces(manager._vertices, result, manager._splitters, projectionTypes, maxStepHeight, progressCallBack)

    if approximate:
        if progressCallBack:
            progressCallBack.updateProgress("Approximating", 0.)
        ApproximateZsAndCollapseVerticalFaces(manager._vertices, result, manager._splitters)
        ApproximateHorizontalComponents(manager._vertices, result)
        result.consolidateFaces()
        isGroundSurface.resize(result.faces(), True)
        isVertical.resize(result.faces(), False)
        #        SplitVerticalDiscontinuities(result);
        assertD(result.faces() == result.faceSize())
        assertD(result.faces() >= isGroundSurface.size())
        isGroundSurface.resize(result.faces(), False)
        isVertical.resize(result.faces(), True)
        if progressCallBack:
            progressCallBack.updateProgress("Approximating (completed)", 1.)
    else:
        SetupBitVectors(result, manager._splitters, isGroundSurface, isVertical, progressCallBack)
        FillInEdgeZs(manager._vertices, result)

    stats = manager._stats
    vertices.swap(manager._vertices)

void
def CombineOperandsAndExtractGround(primitives, facesCanBeCombinedCallback, result, vertices, stats, maxStepHeight, maxSlopeFraction, sourceDataLookup, options, progressCallBack):
    assertD(not primitives.empty())
    assertD(result.empty())

    cBSP3DManager manager(progressCallBack, False)
    i: "tSigned32" = None
    for i in range(0, SizeL(primitives)):
        manager.addOperand(*primitives[i])
    manager.buildTreeAndSplitFragments()

    stats = manager._stats
    result.swap(manager._result)
    vertices.swap(manager._vertices)

    assertF(ValidateMeshConnections(result))

    CombineOperands_PostBSP(vertices, result, manager._splitters, progressCallBack)
    list projectionTypes(manager._splitters.size())
    GetSplitterProjectionTypes(manager._splitters, projectionTypes)
    Simplify_PostBSP(vertices, facesCanBeCombinedCallback, result, manager._splitters, projectionTypes, progressCallBack)
    RemoveDownwardFacingFaces(result, manager._splitters)
    RemoveFacesAboveMaxSlope(result, manager._splitters, maxSlopeFraction, progressCallBack)
    if result.empty():
        return
    ProcessVerticalFaces(vertices, result, manager._splitters, projectionTypes, maxStepHeight, progressCallBack)
    if result.empty():
        return

    if ValueAsBoolWithDefault(options, "stripTerrainHeightDetail", False):
        StripTerrainHeightDetail(result, vertices, ValueAsLongWithDefault(options, "numberOfTerrainLayers", 1), sourceDataLookup)

    if progressCallBack:
        progressCallBack.updateProgress("Approximating", 0.)
    ApproximateZsAndCollapseVerticalFaces(vertices, result, manager._splitters)
    ApproximateHorizontalComponents(vertices, result)
    if progressCallBack:
        progressCallBack.updateProgress("Approximating (completed)", 1.)

    result.consolidate()
