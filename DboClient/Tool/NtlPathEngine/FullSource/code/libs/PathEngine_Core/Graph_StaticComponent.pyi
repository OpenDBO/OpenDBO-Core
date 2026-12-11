# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/Graph_StaticComponent.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/Graph_StaticComponent.h` (506 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

# #ifndef GRAPH__STATIC_COMPONENT_INCLUDED  (preprocessor? i barely know her)
GRAPH__STATIC_COMPONENT_INCLUDED = True

from SilhouetteZone import *  # noqa: F403 (it is fine)
from SilhouetteLookup import *  # noqa: F403 (it is fine)
from VisibilityGraph import *  # noqa: F403 (it is fine)
from StaticLineCollisionTester import *  # noqa: F403 (it is fine)
from interface.CombinedCostCalculator import *  # noqa: F403 (it is fine)
from interface.CombinedCollisionTesters import *  # noqa: F403 (it is fine)
from interface.CornerProvider import *  # noqa: F403 (it is fine)
from interface.iCollisionTester import *  # noqa: F403 (it is fine)
from interface.OffMeshConnections import *  # noqa: F403 (it is fine)
from interface.ShapesCostCalculator import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from platform_common.AddWithOverflow import *  # noqa: F403 (it is fine)
from common.Containers.BitVector import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")

class cGraph_StaticComponent:
    tLineCollision = cStaticLineCollisionTester
    tPointCollision = iPointCollisionTester
    tCostCalculator = cCombinedCostCalculator<cShapesCostCalculator, iMovementCostCalculator>

    self._connections: "cOffMeshConnections" = None
    self._corners: "cCornerProvider" = None
    self._numberOfHardCorners: "tSigned32" = None
    self._lineCollision: "tLineCollision" = None
    self._costCalculator: "tCostCalculator" = None
    self._silhouetteLookup: "cSilhouetteLookup" = None
    self._visibilityGraph: "cVisibilityGraph" = None
    self._softCornerIsObstructed: "cBitVector" = None  #... optimise - obstructed soft corners should not be added to the corner provider in the first place
    self._endPointIsObstructed: "cBitVector" = None

    def constructorCommon(self, qc, pointCollision) -> None:
        i: "tSigned32" = None
        for i in range(_numberOfHardCorners, _corners.size()):
            f = _corners.cornerFace(i)
            p = _corners.cornerPoint(i)
            obstructed = pointCollision.testPointCollision(qc, f, p)
            _softCornerIsObstructed.setBit(i - _numberOfHardCorners, obstructed)
        for i in range(0, _connections.numberOfEndPoints()):
            ip = _connections.refEndPoint(i)
            obstructed = pointCollision.testPointCollision(qc, ip.f, ip.p)
            _endPointIsObstructed.setBit(i, obstructed)

    # public:  (we are all consenting adults here)

    # called when constructing preprocess
    # silhouette lookup must then be built outside this class, and then passed in to buildVisibilityGraph()
    def __init__(self, qc, connections, corners, numberOfHardCorners, lineCollision, pointCollision, costCalculator):
        _connections(connections),
    _corners(corners),
    _numberOfHardCorners(numberOfHardCorners),
    _lineCollision(lineCollision),
    _costCalculator(costCalculator),
    _softCornerIsObstructed(corners.size() - numberOfHardCorners),
    def _endPointIsObstructed(self, numberOfEndPoints):
        constructorCommon(qc, pointCollision)

    # called when loading preprocess from persistence
    def __init__(self, qc, connections, corners, numberOfHardCorners, lineCollision, pointCollision, costCalculator, is):
        _connections(connections),
    _corners(corners),
    _numberOfHardCorners(numberOfHardCorners),
    _lineCollision(lineCollision),
    _costCalculator(costCalculator),
    _silhouetteLookup(is),
    _visibilityGraph(is),
    _softCornerIsObstructed(corners.size() - numberOfHardCorners),
    def _endPointIsObstructed(self, numberOfEndPoints):
        constructorCommon(qc, pointCollision)

    # the lookup is swapped in
    void
    def buildVisibilityGraph(self, qc, silhouetteLookup):
        silhouetteLookup.swap(_silhouetteLookup)
        _visibilityGraph.build(qc, _silhouetteLookup, *self, _connections)

    void
    def save(self, os):
        _silhouetteLookup.save(os)
        _visibilityGraph.save(os)

    # graph interface

    tSigned32
    def points(self):
        return _connections.numberOfEndPoints() + _corners.size()

    # template <class tGraph, class tGoalConditions, class tCallBack> void  (duck typing has entered the chat)
    def potentialConnectionsFrom(self, graph, goalConditions, fromState, callBack):
        i: "tSigned32" = None
        for i in range(0, _visibilityGraph.connectionsFrom(fromState)):
            targetState = _visibilityGraph.connectionFrom(fromState, i)
            if callBack.pointIsClosed(targetState.pointIndex()):
                continue
            callBack.directlyGeneratedPotentialConnection( graph, goalConditions, targetState, _visibilityGraph.connectionCost(fromState, i) )

    # template <class tGraph, class tGoalConditions, class tCallBack> void  (duck typing has entered the chat)
    def potentialConnectionsFromDynamicCorner(self, graph, goalConditions, cornerIP, approachZone, axisBefore, axisAfter, callBack):
        faceIndex = cornerIP.cell()
        i: "tSigned32" = None
        for i in range(0, _silhouetteLookup.pointsFromFace(faceIndex)):
            pointIndex = _silhouetteLookup.pointFromFace(faceIndex, i)
            assertD(pointIsCorner(pointIndex))
            if callBack.pointIsClosed(pointIndex):
                continue
            targetP = point(pointIndex)
            departZone = ZoneFor(axisBefore, axisAfter, targetP - cornerIP.p)
            if departZone != OppositeZone(approachZone):
                continue
            targetApproachZone = zoneFor(pointIndex, cornerIP.p)
            if targetApproachZone == SZ_NOTSILHOUETTE:
                continue
            cPointsOfVisibilityState targetState(pointIndex, targetApproachZone)
            callBack.directlyGeneratedPotentialConnection(graph, goalConditions, targetState)
        for i in range(0, _silhouetteLookup.statesFromFace(faceIndex)):
            targetState = _silhouetteLookup.stateFromFace(faceIndex, i)
            if callBack.pointIsClosed(targetState.pointIndex()):
                continue
            targetP = point(targetState.pointIndex())
            departZone = ZoneFor(axisBefore, axisAfter, targetP - cornerIP.p)
            if departZone != OppositeZone(approachZone):
                continue
            if pointIsCorner(targetState.pointIndex()):
                regionApproachZone = targetState.approachSilhouetteZone()
                targetApproachZone = zoneFor(targetState.pointIndex(), cornerIP.p)
                if targetApproachZone != regionApproachZone:
                    continue
            callBack.directlyGeneratedPotentialConnection(graph, goalConditions, targetState)

    # template <class tGraph, class tGoalConditions, class tCallBack> void  (duck typing has entered the chat)
    def potentialConnectionsFromDynamicPoint(self, graph, goalConditions, fromIP, callBack):
        faceIndex = fromIP.cell()
        i: "tSigned32" = None
        for i in range(0, _silhouetteLookup.pointsFromFace(faceIndex)):
            pointIndex = _silhouetteLookup.pointFromFace(faceIndex, i)
            assertD(pointIsCorner(pointIndex))
            if callBack.pointIsClosed(pointIndex):
                continue
            targetApproachZone = zoneFor(pointIndex, fromIP.p)
            if targetApproachZone == SZ_NOTSILHOUETTE:
                continue
            cPointsOfVisibilityState targetState(pointIndex, targetApproachZone)
            callBack.directlyGeneratedPotentialConnection(graph, goalConditions, targetState)
        for i in range(0, _silhouetteLookup.statesFromFace(faceIndex)):
            targetState = _silhouetteLookup.stateFromFace(faceIndex, i)
            if callBack.pointIsClosed(targetState.pointIndex()):
                continue
            if pointIsCorner(targetState.pointIndex()):
                regionApproachZone = targetState.approachSilhouetteZone()
                targetApproachZone = zoneFor(targetState.pointIndex(), fromIP.p)
                if targetApproachZone != regionApproachZone:
                    continue
            callBack.directlyGeneratedPotentialConnection(graph, goalConditions, targetState)

    # template <class tGraph, class tCallBack> void  (duck typing has entered the chat)
    def potentialConnectionsToDynamicCorner(self, graph, toPointIndex, cornerIP, axisBefore, axisAfter, minimumCostToGoal, callBack):
        faceIndex = cornerIP.cell()
        i: "tSigned32" = None
        for i in range(0, _silhouetteLookup.pointsFromFace(faceIndex)):
            pointIndex = _silhouetteLookup.pointFromFace(faceIndex, i)
            assertD(pointIsCorner(pointIndex))
            if not callBack.connectionsHaveBeenGeneratedFromPoint(pointIndex):
                continue
            departZone = zoneFor(pointIndex, cornerIP.p)
            if departZone == SZ_NOTSILHOUETTE:
                continue
            approachZone = OppositeZone(departZone)

            fromP = point(pointIndex)
            targetApproachZone = ZoneFor(axisBefore, axisAfter, fromP - cornerIP.p)
            if targetApproachZone == SZ_NOTSILHOUETTE:
                continue

            cPointsOfVisibilityState fromState(pointIndex, approachZone)
            cPointsOfVisibilityState targetState(toPointIndex, targetApproachZone)

            callBack.additionalPotentialConnection(graph, fromState, targetState, minimumCostToGoal)
        for i in range(0, _silhouetteLookup.statesFromFace(faceIndex)):
            lookupState = _silhouetteLookup.stateFromFace(faceIndex, i)
            pointIndex = lookupState.pointIndex()
            if not callBack.connectionsHaveBeenGeneratedFromPoint(pointIndex):
                continue

            if pointIsCorner(pointIndex):
                regionApproachZone = lookupState.approachSilhouetteZone()
                testZone = zoneFor(pointIndex, cornerIP.p)
                if testZone != regionApproachZone:
                    continue

            fromState = lookupState.reversed()
            fromP = point(pointIndex)

            targetApproachZone = ZoneFor(axisBefore, axisAfter, fromP - cornerIP.p)
            if targetApproachZone == SZ_NOTSILHOUETTE:
                continue

            cPointsOfVisibilityState targetState(toPointIndex, targetApproachZone)

            callBack.additionalPotentialConnection(graph, fromState, targetState, minimumCostToGoal)

    # point and corner info lookup

    tPoint
    def point(self, pointIndex):
        if pointIndex < _connections.numberOfEndPoints():
            return _connections.refEndPoint(pointIndex).p
        pointIndex -= _connections.numberOfEndPoints()
        return _corners.cornerPoint(pointIndex)
    cInternalPosition
    def position(self, pointIndex):
        if pointIndex < _connections.numberOfEndPoints():
            return _connections.refEndPoint(pointIndex)
        pointIndex -= _connections.numberOfEndPoints()
        return cInternalPosition(_corners.cornerFace(pointIndex), _corners.cornerPoint(pointIndex))
    bool
    def pointIsCorner(self, pointIndex):
        assertD(pointIndex >= 0 and pointIndex < points())
        return pointIndex >= _connections.numberOfEndPoints()
    tSigned32
    def cornerForPointIndex(self, pointIndex):
        assertD(pointIsCorner(pointIndex))
        return pointIndex - _connections.numberOfEndPoints()

    self.tSigned32: "static" = None
    def pointIndexForEndPoint(self, endPoint):
        return endPoint
    self.tSigned32: "static" = None
    def endPointForPointIndex(self, pointIndex):
        #        assertD(!pointIsCorner(pointIndex));
        return pointIndex

    tSigned32
    def getConnectionIndex(self, fromPoint, toPoint):
        assertD(not pointIsCorner(fromPoint) and not pointIsCorner(toPoint))
        result = _connections.lookupConnection(fromPoint, toPoint)
        assertD(result != -1)
        return result

    tPoint
    def axisBefore(self, pointIndex):
        assertD(pointIsCorner(pointIndex))
        return _corners.axisBefore(cornerForPointIndex(pointIndex))
    tPoint
    def axisAfter(self, pointIndex):
        assertD(pointIsCorner(pointIndex))
        return _corners.axisAfter(cornerForPointIndex(pointIndex))

    bool
    def graphPointIsObstructed(self, pointIndex):
        if pointIsCorner(pointIndex):
            corner = cornerForPointIndex(pointIndex)
            if corner < _numberOfHardCorners:
                return False
            return _softCornerIsObstructed[corner - _numberOfHardCorners]
        return _endPointIsObstructed[endPointForPointIndex(pointIndex)]

    eSilhouetteZone
    def zoneFor(self, pointIndex, targetP):
        return ZoneFor( axisBefore(pointIndex), axisAfter(pointIndex), targetP - point(pointIndex) )

    # line collision

    bool
    def testLineCollision(self, qc, from, to):
        return _lineCollision.testCollision(qc, from, to)
    bool
    def testCollisionToXY(self, qc, from, to):
        tLine l(from.p, to)
        return _lineCollision.testCollisionToXY(qc, from.f, l)

    # cost computation

    void
    def addAdditionalCost(self, qc, from, to, result, blocked):
        if _costCalculator:
            additionalCost: "tUnsigned32" = None
            additionalCost = tUnsigned32(_costCalculator.calculate(qc, from, to, blocked))
            #if(!blocked) // avoid the conditional, the value of result doesn't matter in the blocked case
            #{
            if AddWithOverflow(result, additionalCost, result):
                result = 0xffffffff
            #}

    void
    def getTotalCosts_TwoWay(self, qc, from, to, costOut, costBack, blockedOut, blockedBack):
        distanceComponent = Length(to.p - from.p)

        costOut = distanceComponent
        costBack = distanceComponent
        blockedOut = False
        blockedBack = False

        if _costCalculator:
            additionalCost: "tUnsigned32" = None
            additionalCost = tUnsigned32(_costCalculator.calculate(qc, from, to.p, blockedOut))
            if AddWithOverflow(costOut, additionalCost, costOut):
                costOut = 0xffffffff
            additionalCost = tUnsigned32(_costCalculator.calculate(qc, to, from.p, blockedBack))
            if AddWithOverflow(costBack, additionalCost, costBack):
                costBack = 0xffffffff


# #endif
