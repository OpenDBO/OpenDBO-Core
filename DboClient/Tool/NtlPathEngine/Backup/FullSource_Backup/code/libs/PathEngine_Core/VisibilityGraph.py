# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/VisibilityGraph.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/VisibilityGraph.cpp` (255 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from VisibilityGraph import *  # noqa: F403 (it is fine)
from SilhouetteLookup import *  # noqa: F403 (it is fine)
from Graph_StaticComponent import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.iXMLInputStream import *  # noqa: F403 (it is fine)
from common.interface.iXMLOutputStream import *  # noqa: F403 (it is fine)
from common.STL_Helpers import *  # noqa: F403 (it is fine)
from platform_common.AddWithOverflow import *  # noqa: F403 (it is fine)

def __init__(self, is):
    const char *const* rootAttributes = is.openElement("visibilityGraph")
    size = ValueAsLong(rootAttributes, "size")
    list > connections(size)
    list > costs(size)
    i: "tSigned32" = None
    for i in range(0, SizeL(connections)):
        const char *const* attributes = is.openElement("source")
        targets = ValueAsLong(attributes, "size")
        connections[i].resize(targets)
        costs[i].resize(targets)
        j: "tSigned32" = None
        for j in range(0, SizeL(connections[i])):
            const char *const* attributes = is.openElement("target")
            connections[i][j] = cPointsOfVisibilityState.fromValue(ValueAsUnsignedLong(attributes, "state"))
            costs[i][j] = ValueAsUnsignedLong(attributes, "cost")
            is.closeElement()
        is.closeElement()
        cCollapsedVectorVector<cPointsOfVisibilityState> toSwap(connections)
        _connections.swap(toSwap)
        cCollapsedVectorVector<tUnsigned32> toSwap(costs)
        _costs.swap(toSwap)
    is.closeElement()

void
def save(self, os):
    os.openElement("visibilityGraph")
    os.addAttribute("size", _connections.size())
    i: "tSigned32" = None
    for i in range(0, _connections.size()):
        os.openElement("source")
        os.addAttribute("size", _connections.subVectorSize(i))
        j: "tSigned32" = None
        for j in range(0, _connections.subVectorSize(i)):
            os.openElement("target")
            os.addAttribute("state", _connections[i][j].value())
            os.addAttribute("cost", _costs[i][j])
            os.closeElement("target")
        os.closeElement("source")
    os.closeElement("visibilityGraph")

void: "static" = None
def CheckAndAddConnection_TwoWay(qc, staticGraph, sourcePoint, sourceState, sourceIP, targetState, connections, costs):
    targetPoint = targetState.pointIndex()
    targetIP = staticGraph.position(targetPoint)
    if staticGraph.pointIsCorner(sourcePoint):
        sourceZone = staticGraph.zoneFor(sourcePoint, targetIP.p)
        if sourceZone == SZ_NOTSILHOUETTE:
            return
        sourceZone = OppositeZone(sourceZone)  # encodes by approach zone
        sourceState = cPointsOfVisibilityState(sourcePoint, sourceZone)

    if staticGraph.testLineCollision(qc, sourceIP, targetIP):
        return

    tUnsigned32 costOut, costBack
    bool blockedOut, blockedBack
    staticGraph.getTotalCosts_TwoWay(qc, sourceIP, targetIP, costOut, costBack, blockedOut, blockedBack)

    if not blockedOut:
        connections[sourceState.value()].push_back(targetState)
        costs[sourceState.value()].push_back(costOut)
    if not blockedBack:
        rSourceState = sourceState.reversed()
        rTargetState = targetState.reversed()
        connections[rTargetState.value()].push_back(rSourceState)
        costs[rTargetState.value()].push_back(costBack)

void
def build(self, qc, silhouetteLookup, staticGraph, offMeshConnections):
    list > connections(staticGraph.points() * 2)
    list > costs(staticGraph.points() * 2)

    # connections in mesh

    sourcePoint: "tSigned32" = None
    for sourcePoint in range(0, staticGraph.points()):
        if staticGraph.graphPointIsObstructed(sourcePoint):
            continue

        sourceIP = staticGraph.position(sourcePoint)

        sourceState: "cPointsOfVisibilityState" = None
        if not staticGraph.pointIsCorner(sourcePoint):
            # source state corresponds to an off-mesh connection 'landing' at this endpoint and departing on-mesh
            sourceState = cPointsOfVisibilityState(sourcePoint, EPZ_DEPARTING)
        # otherwise source state depends on zone of target with respect to source corner

        j: "tSigned32" = None
        for j in range(0, silhouetteLookup.pointsFromFace(sourceIP.cell())):
            targetPoint = silhouetteLookup.pointFromFace(sourceIP.cell(), j)
            if targetPoint <= sourcePoint:
                continue
            assertD(staticGraph.pointIsCorner(targetPoint))

            targetZone = staticGraph.zoneFor(targetPoint, sourceIP.p)
            if targetZone == SZ_NOTSILHOUETTE:
                continue
            cPointsOfVisibilityState targetState(targetPoint, targetZone)

            CheckAndAddConnection_TwoWay( qc, staticGraph, sourcePoint, sourceState, sourceIP, targetState, connections, costs )
        for j in range(0, silhouetteLookup.statesFromFace(sourceIP.cell())):
            targetState = silhouetteLookup.stateFromFace(sourceIP.cell(), j)

            targetPoint = targetState.pointIndex()
            if targetPoint <= sourcePoint:
                continue

            if staticGraph.pointIsCorner(targetPoint):
                targetZone = targetState.approachSilhouetteZone()
                if staticGraph.zoneFor(targetPoint, sourceIP.p) != targetZone:
                    continue

            CheckAndAddConnection_TwoWay( qc, staticGraph, sourcePoint, sourceState, sourceIP, targetState, connections, costs )

    # connections off mesh

    i: "tSigned32" = None
    for i in range(0, offMeshConnections.numberOfEndPoints()):
        sourcePoint = staticGraph.pointIndexForEndPoint(i)
        if staticGraph.graphPointIsObstructed(sourcePoint):
            continue
        cPointsOfVisibilityState sourceState(sourcePoint, EPZ_ARRIVING)
        sourceIP = staticGraph.position(sourcePoint)
        j: "tSigned32" = None
        for j in range(0, offMeshConnections.connectionsFromEndPoint(i)):
            targetEndPoint: "tSigned32" = None
            penalty: "tSigned32" = None
            offMeshConnections.connectionFromEndPoint(i, j, targetEndPoint, penalty)
            targetPoint = staticGraph.pointIndexForEndPoint(targetEndPoint)
            if staticGraph.graphPointIsObstructed(targetPoint):
                continue
            cPointsOfVisibilityState targetState(targetPoint, EPZ_DEPARTING)

            targetIP = staticGraph.position(targetPoint)

            cost = Length(targetIP.p - sourceIP.p)
            if AddWithOverflow(cost, penalty, cost):
                cost = 0xffffffff

            connections[sourceState.value()].push_back(targetState)
            costs[sourceState.value()].push_back(cost)

        cCollapsedVectorVector<cPointsOfVisibilityState> toSwap(connections)
        _connections.swap(toSwap)
        cCollapsedVectorVector<tUnsigned32> toSwap(costs)
        _costs.swap(toSwap)
