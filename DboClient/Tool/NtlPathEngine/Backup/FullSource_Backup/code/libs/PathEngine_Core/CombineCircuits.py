# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/CombineCircuits.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/CombineCircuits.cpp` (258 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from CombineCircuits import *  # noqa: F403 (it is fine)
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from ConnectNewCuts import *  # noqa: F403 (it is fine)
from interface.ObstacleInfo import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.OverlappingPolygon import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.AddInternalVertices import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.TranslateToPartitioned import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshWithTrackedTransform import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.ConvexPoly import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ValidateMeshConnections import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

void: "static" = None
def AddInternalVertices(mesh, obstacles, frequency):
    assertD(frequency > 0)
    frequencyCount = 0
    i: "tSigned32" = None
    for i in range(0, SizeL(obstacles)):
        if obstacles[i]._costToTraverse != -1.:
            continue
        if frequencyCount == 0:
            f = obstacles[i]._position.f
            p = obstacles[i]._position.p
            AddInternalVertex(mesh, f, p)
            frequencyCount = frequency
        frequencyCount -= 1

void
def CombineCircuits_WithInternalVertices_KeepPartitioned(qc, mesh, edgeExpansionPieces, baseObstacles, baseObstacleShapes, expansionShape, result, partitioned):
    assertD(result.empty())
    processedEdges: "list" = None
    processedVertices: "list" = None
    edgeExpansions: "tMeshCutSequence" = None

        cCutRegistry cutRegistry(mesh.faces(), mesh.edges())

        count = 0
        i: "tMeshCircuits.iterator" = None
        for i in range(edgeExpansionPieces.begin(), edgeExpansionPieces.end()):
            SortOutSelfCrossings(**i)
            #            cutRegistry.validateElements();
            ConnectExternalEdgeExpansion(cutRegistry, **i)
            count += 1
        cutRegistry.removeCutsThatArentInternal()

        cutRegistry.stripAsCuts(edgeExpansions)
        #        JoinInlineCorners(result);


    partitioned = cMeshWithTrackedTransform<tMesh>(mesh)
    AddInternalVertices(*partitioned, baseObstacles, 4)
    partitioned.consolidate()

    RemapCutSequence(edgeExpansions, *partitioned)

    edgesInPartitioned = 0
        e = partitioned.mesh().beginEdge()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            edgesInPartitioned += 1
        while e.toNextInMesh():
            pass  # TODO(snake): port the rest of this

        cCutRegistry cutRegistry(partitioned.faces(), edgesInPartitioned)

    cutRegistry.addCuts(edgeExpansions)

    cFlagVector faceFlagsBuffer(partitioned.faces())
    list faceBuffer(partitioned.faces())

    i: "tSigned32" = None
    for i in range(0, SizeL(baseObstacles)):
        info = baseObstacles[i]
        if info._costToTraverse != -1.:
            continue

        faceOnPartitioned: "tFace" = None
            cPoint_PointLike pl(info._position.p)
            el = ElementForPointInOverlappingFace<tMesh>(info._position.f, info._position.p)
            remappedEl = partitioned.translate(el, pl)
            faceOnPartitioned = TranslateToOwned_SI(remappedEl, info._position.p)

        cInternalPosition positionOnPartitioned(faceOnPartitioned, info._position.p)
        placedShape: "cConvexPoly" = None
        baseObstacleShapes[i].offset(info._position.p, placedShape)
        combinedShape: "cConvexPoly" = None
        placedShape.minkowskiExpand(expansionShape, combinedShape)
        cLocalisedConvexShape lcs(combinedShape, positionOnPartitioned, faceBuffer.front(), faceFlagsBuffer)

        circuitsToAdd: "tMeshCircuits" = None
            containedExternalFaces: "list" = None
            CircuitsForOverlappingPolygon( faceOnPartitioned, combinedShape, containedExternalFaces, circuitsToAdd)

        ConnectBaseObstacleExpansion(cutRegistry, circuitsToAdd, lcs, faceFlagsBuffer)

        cutRegistry.removeCutsThatArentInternal()
    cutRegistry.stripAsCircuits(result)
    #    JoinInlineCorners(result);

    cReversedMeshTranslator<tMesh> reversed(partitioned)
    RemapCircuits(result, reversed)

void
def CombineCircuits_WithInternalVertices(qc, mesh, edgeExpansionPieces, baseObstacles, baseObstacleShapes, expansionShape, result):
    partitioned: "cMeshWithTrackedTransform<tMesh>" = None
    CombineCircuits_WithInternalVertices_KeepPartitioned( qc, mesh, edgeExpansionPieces, baseObstacles, baseObstacleShapes, expansionShape, result, partitioned)
    del partitioned

void
def ConnectBaseObstacleCircuits(qc, edgeExpansion, baseObstacleExpansions, result, keepPartitioned, justGeneratePartitioned, partitioned):
    assertF(ValidateMeshConnections(qc.refMesh()))
    partitioned = cMeshWithTrackedTransform<tMesh>(qc.refMesh())
        i: "tSigned32" = None
        while True:  # was: for(i = 0; i < baseObstacleExpansions.size(); i += 4)  TODO(snake): figure out what this loop does
            p = baseObstacleExpansions[i].centre()
            AddInternalVertex(*partitioned, p.f, p.p)
    assertF(ValidateMeshConnections(partitioned.mesh()))
    partitioned.consolidate()  # note that this interferes with external face order

    if justGeneratePartitioned:
        return

    RemapCutSequence(edgeExpansion, *partitioned)

    cCutRegistry cutRegistry(partitioned.faces(), partitioned.edges())
    cutRegistry.addCuts(edgeExpansion)

    cFlagVector faceFlagsBuffer(partitioned.faces())
    list faceBuffer(partitioned.faces())

    i: "tSigned32" = None
    for i in range(0, baseObstacleExpansions.size()):
        s = baseObstacleExpansions[i]
        pPartitioned = TranslateToPartitioned(*partitioned, s.centre())

        lcs = cLocalisedConvexShape(s.poly(), pPartitioned, faceBuffer.front(), faceFlagsBuffer)

        #..... optimise - build circuits at same time as building lcs?
        #..... optimise - if the shape exits the mesh then use a faster circuit building method

        circuitsToAdd: "tMeshCircuits" = None
            containedExternalFaces: "list" = None
            CircuitsForOverlappingPolygon( pPartitioned.f, s.poly(), containedExternalFaces, circuitsToAdd)

        ConnectBaseObstacleExpansion(cutRegistry, circuitsToAdd, *lcs, faceFlagsBuffer)

        del lcs

        cutRegistry.removeCutsThatArentInternal()
    cutRegistry.stripAsCircuits(result)
    #    JoinInlineCorners(result);

    cReversedMeshTranslator<tMesh> reversed(partitioned)
    RemapCircuits(result, reversed)

    if not keepPartitioned:
        del partitioned
        partitioned = 0
