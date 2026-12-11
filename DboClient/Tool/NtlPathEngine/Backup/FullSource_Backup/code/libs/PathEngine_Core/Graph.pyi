# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/Graph.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/Graph.h` (537 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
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

# #ifndef PATHENGINE_CORE__GRAPH_INCLUDED  (preprocessor? i barely know her)
PATHENGINE_CORE__GRAPH_INCLUDED = True

cQueryContext = object  # forward declaration (python: "what is a forward declaration")

# template <class tDynamicComponent, class tTargets>  (duck typing has entered the chat)
class cGraph:
    tThis = cGraph<tDynamicComponent, tTargets>

    self._qc: "cQueryContext" = None
    self._staticComponent: "cGraph_StaticComponent" = None
    self._dynamicComponent: "tDynamicComponent" = None
    self._start: "cInternalPosition" = None
    self._targets: "tTargets" = None

    tPoint
    def point(self, pointIndex):
        if pointIndex < _staticComponent.points():
            return _staticComponent.point(pointIndex)
        pointIndex -= _staticComponent.points()
        if pointIndex < _dynamicComponent.points():
            return _dynamicComponent.point(pointIndex)
        assertD(pointIndex == _dynamicComponent.points())
        return _start.p
    tPoint
    def point(self, pointIndex, previousP):
        if pointIndex < _staticComponent.points():
            return _staticComponent.point(pointIndex)
        pointIndex -= _staticComponent.points()
        if pointIndex < _dynamicComponent.points():
            return _dynamicComponent.point(pointIndex)
        pointIndex -= _dynamicComponent.points()
        if pointIndex == 0:
            return _start.p
        pointIndex -= 1
        assertD(pointIndex < _targets.getNumberOfTargets())
        return _targets.getTargetPoint(pointIndex, previousP)

    bool
    def pointIsStatic(self, pointIndex):
        return pointIndex < _staticComponent.points()

    tPoint
    def axisBefore(self, pointIndex):
        if pointIndex < _staticComponent.points():
            return _staticComponent.axisBefore(pointIndex)
        pointIndex -= _staticComponent.points()
        assertD(pointIndex < _dynamicComponent.points())
        return _dynamicComponent.axisBefore(pointIndex)

    tPoint
    def axisAfter(self, pointIndex):
        if pointIndex < _staticComponent.points():
            return _staticComponent.axisAfter(pointIndex)
        pointIndex -= _staticComponent.points()
        assertD(pointIndex < _dynamicComponent.points())
        return _dynamicComponent.axisAfter(pointIndex)

    # template <class tCallBack> void  (duck typing has entered the chat)
    def potentialConnectionsTo(self, toPoint, minimumCostToGoal, callBack):
        toIP = position(toPoint)
        assertD(pointIsCorner(toPoint))
        axisBefore = tThis.axisBefore(toPoint)
        axisAfter = tThis.axisAfter(toPoint)

        # connection from start
        if True:  # scoped block (python does not have those, so here is an if)
            pointIndex = _staticComponent.points() + _dynamicComponent.points()
            assertD(callBack.connectionsHaveBeenGeneratedFromPoint(pointIndex))

            fromP = _start.p
            targetApproachZone = ZoneFor(axisBefore, axisAfter, fromP - toIP.p)
            if targetApproachZone != SZ_NOTSILHOUETTE:
                cPointsOfVisibilityState fromState(pointIndex, EPZ_DEPARTING)
                cPointsOfVisibilityState targetState(toPoint, targetApproachZone)
                callBack.additionalPotentialConnection(*self, fromState, targetState, minimumCostToGoal)

        _staticComponent.potentialConnectionsToDynamicCorner( *self, toPoint, toIP, axisBefore, axisAfter, minimumCostToGoal, callBack )

        i: "tSigned32" = None
        for i in range(0, _dynamicComponent.points()):
            if not _dynamicComponent.pointIsAttached(i):
                continue
            pointIndex = _staticComponent.points() + i
            if not callBack.connectionsHaveBeenGeneratedFromPoint(pointIndex):
                continue

            fromP = _dynamicComponent.point(i)
            assertD(pointIsCorner(pointIndex))
            zoneAtFromPoint = ZoneFor( _dynamicComponent.axisBefore(i), _dynamicComponent.axisAfter(i), toIP.p - fromP )
            if zoneAtFromPoint == SZ_NOTSILHOUETTE:
                continue
            approachZone = OppositeZone(zoneAtFromPoint)
            cPointsOfVisibilityState fromState(pointIndex, approachZone)

            targetApproachZone = ZoneFor(axisBefore, axisAfter, fromP - toIP.p)
            if targetApproachZone == SZ_NOTSILHOUETTE:
                continue
            cPointsOfVisibilityState targetState(toPoint, targetApproachZone)
            callBack.additionalPotentialConnection(*self, fromState, targetState, minimumCostToGoal)

    # template <class tGoalConditions, class tCallBack> void  (duck typing has entered the chat)
    def attachDynamicObstacle(self, goalConditions, obstacleIndex, callBack):
        firstPoint = _staticComponent.points() + _dynamicComponent.obstacleFirstCorner(obstacleIndex)
        pointAfter = _staticComponent.points() + _dynamicComponent.obstacleCornerAfter(obstacleIndex)
        i: "tSigned32" = None
        for i in range(firstPoint, pointAfter):
            minimumCostToGoalFromNewPoint = goalConditions.minimumCostToGoal(i)
            potentialConnectionsTo(i, minimumCostToGoalFromNewPoint, callBack)
        _dynamicComponent.attachObstacle(obstacleIndex)  # attaching afterwards prevents dynamic component connecting point to itself

    # template <class tGoalConditions, class tCallBack> bool  (duck typing has entered the chat)
    def testDynamicCollisionAndAttachObstructing(self, goalConditions, fromIP, toP, callBack):
        tLine line(fromIP.p, toP)
        blockingUnattachedIndex: "tSigned32" = None
        result = _dynamicComponent.checkCollision(fromIP.f, line, blockingUnattachedIndex)
        if result and blockingUnattachedIndex != -1:
            attachDynamicObstacle(goalConditions, blockingUnattachedIndex, callBack)
        return result

    # public:  (we are all consenting adults here)

    def __init__(self, qc, staticComponent, dynamicComponentToCopy, start, targetsParams):
        _qc(qc),
    _staticComponent(staticComponent),
    _dynamicComponent(dynamicComponentToCopy),
    _start(start),
    def _targets(self, targetsParams):
        pass  # TODO(snake): port the rest of this

    cPointsOfVisibilityState
    def startState(self):
        startPoint = _staticComponent.points() + _dynamicComponent.points()
        return cPointsOfVisibilityState(startPoint, EPZ_DEPARTING)

    cInternalPosition
    def position(self, pointIndex):
        if pointIndex < _staticComponent.points():
            return _staticComponent.position(pointIndex)
        pointIndex -= _staticComponent.points()
        if pointIndex < _dynamicComponent.points():
            return _dynamicComponent.position(pointIndex)
        assertD(pointIndex == _dynamicComponent.points())
        return _start
    cInternalPosition
    def position(self, pointIndex, parentPosition):
        if pointIndex < _staticComponent.points():
            return _staticComponent.position(pointIndex)
        pointIndex -= _staticComponent.points()
        if pointIndex < _dynamicComponent.points():
            return _dynamicComponent.position(pointIndex)
        pointIndex -= _dynamicComponent.points()
        if pointIndex == 0:
            return _start
        pointIndex -= 1
        assertD(pointIndex < _targets.getNumberOfTargets())
        return _targets.getTargetPosition(pointIndex, parentPosition)

    tSigned32
    def getConnectionIndex(self, fromState, toState):
        if fromState.approachEndPointZone() != EPZ_ARRIVING:
            return -1
        if toState.approachEndPointZone() != EPZ_DEPARTING:
            return -1
        if pointIsCorner(fromState.pointIndex()) or pointIsCorner(toState.pointIndex()):
            return -1
        return _staticComponent.getConnectionIndex(fromState.pointIndex(), toState.pointIndex())

    bool
    def pointIsCorner(self, pointIndex):
        if pointIndex < _staticComponent.points():
            return _staticComponent.pointIsCorner(pointIndex)
        pointIndex -= _staticComponent.points()
        if pointIndex < _dynamicComponent.points():
            return _dynamicComponent.pointIsCorner(pointIndex)
        return False

    # graph interface

    tSigned32
    def points(self):
        return _staticComponent.points() + _dynamicComponent.points() + 1 + _targets.getNumberOfTargets()

    # template <class tGoalConditions, class tCallBack> void  (duck typing has entered the chat)
    def potentialConnectionsFrom(self, goalConditions, fromState, callBack):
        fromPoint = fromState.pointIndex()
        fromIP = position(fromPoint)

        # connections to permanent corners

        if pointIsStatic(fromPoint):
            _staticComponent.potentialConnectionsFrom( *self, goalConditions, fromState, callBack )
        elif pointIsCorner(fromPoint):
            _staticComponent.potentialConnectionsFromDynamicCorner( *self, goalConditions, fromIP, fromState.approachSilhouetteZone(), axisBefore(fromPoint), axisAfter(fromPoint), callBack )
        else:
            _staticComponent.potentialConnectionsFromDynamicPoint( *self, goalConditions, fromIP, callBack )

        # connections to dynamic corners

        if fromState.approachEndPointZone() == EPZ_ARRIVING and not pointIsCorner(fromPoint):
            # start of off-mesh connection
            return

        departZone: "eSilhouetteZone" = None
        axisBefore: "tPoint" = None
        axisAfter: "tPoint" = None
        if pointIsCorner(fromPoint):
            departZone = OppositeZone(fromState.approachSilhouetteZone())
            axisBefore = tThis.axisBefore(fromPoint)
            axisAfter = tThis.axisAfter(fromPoint)
        i: "tSigned32" = None
        for i in range(0, _dynamicComponent.points()):
            if not _dynamicComponent.pointIsAttached(i):
                continue
            pointIndex = _staticComponent.points() + i
            if i == fromPoint or callBack.pointIsClosed(i):
                continue
            targetP = _dynamicComponent.point(i)
            if pointIsCorner(fromPoint) and ZoneFor(axisBefore, axisAfter, targetP - fromIP.p) != departZone:
                continue
            targetState: "cPointsOfVisibilityState" = None
            assertD(pointIsCorner(pointIndex))
            #if(pointIsCorner(pointIndex))
            if True:  # scoped block (python does not have those, so here is an if)
                targetApproachZone = ZoneFor( _dynamicComponent.axisBefore(i), _dynamicComponent.axisAfter(i), fromIP.p - targetP )
                if targetApproachZone == SZ_NOTSILHOUETTE:
                    continue
                targetState = cPointsOfVisibilityState(pointIndex, targetApproachZone)
            #else
            #{
            #    targetState = cPointsOfVisibilityState(pointIndex, EPZ_ARRIVING);
            #}
            callBack.directlyGeneratedPotentialConnection(*self, goalConditions, targetState)
        if not _targets.stateCanPotentiallyConnectToTarget(fromState):
            return
        for i in range(0, _targets.getNumberOfTargets()):
            targetP = _targets.getTargetPoint(i, fromIP.p)
            if pointIsCorner(fromPoint) and ZoneFor(axisBefore, axisAfter, targetP - fromIP.p) != departZone:
                continue
            pointIndex = _staticComponent.points() + _dynamicComponent.points() + 1 + i
            cPointsOfVisibilityState targetState(pointIndex, EPZ_ARRIVING)
            callBack.directlyGeneratedPotentialConnection(*self, goalConditions, targetState)

    tUnsigned32
    def connectionCost(self, fromPoint, toPoint):
        fromP = point(fromPoint)
        toP = point(toPoint, fromP)
        return Length(toP - fromP)

    # template <class tGoalConditions, class tCallBack> bool  (duck typing has entered the chat)
    def validateConnection(self, goalConditions, fromState, toState, additionalCost, callBack):
        fromPoint = fromState.pointIndex()
        toPoint = toState.pointIndex()
        fromIP = position(fromPoint)
        toP = point(toPoint, fromIP.p)
        if fromIP.p == toP:
            if not pointIsCorner(fromPoint) or not pointIsCorner(toPoint):
                # land and then take off again from same point
                additionalCost = 0
                return True
            return False

        if pointIsStatic(fromPoint) and pointIsStatic(toPoint):
            # visibility graph connection
            if fromState.approachEndPointZone() == EPZ_ARRIVING and not pointIsCorner(fromPoint) and not pointIsCorner(toPoint):
                # off mesh connection
                toIP = position(toPoint)
                additionalCost = 0
                return not _dynamicComponent.testPointCollision(_qc, toIP)
        else:
            toIP = position(toPoint, fromIP)
            if _staticComponent.testLineCollision(_qc, fromIP, toIP):
                return False

        if testDynamicCollisionAndAttachObstructing( goalConditions, fromIP, toP, callBack ):
            return False

        # basic connection is validated (and not off mesh connection or zero length)
        # (although it is still possible to be blocked by -1 traverse costs)
        # go ahead and work out additional costs

        # dynamic costs are always added

        blocked: "bool" = None
        additionalCost = _dynamicComponent.getAdditionalCost(_qc, fromIP, toP, blocked)
        if blocked:
            return False

        # fixed costs are added for connections not in the visibility graph
        # (costs in the visibility graph already include fixed costs)
        if not pointIsStatic(fromPoint) or not pointIsStatic(toPoint):
            _staticComponent.addAdditionalCost(_qc, fromIP, toP, additionalCost, blocked)
            if blocked:
                return False

        return True

    bool
    def pathCornerCanBeCollapsed(self, state1, state2, state3):
        if not pointIsCorner(state2.pointIndex()):
            return False
        p1 = point(state1.pointIndex())
        p2 = point(state2.pointIndex())
        p3 = point(state3.pointIndex(), p2)
        p3 -= p2
        p1 -= p2
        if state2.approachSilhouetteZone() == SZ_LEFTSILHOUETTE:
            return p1.side(p3) != SIDE_LEFT
        return p1.side(p3) != SIDE_RIGHT

    # goal conditions interface

    def isGoal(self, state) -> "bool":
        return state.pointIndex() >= _staticComponent.points() + _dynamicComponent.points() + 1
        #... check this second bit gets optimised out for single target
        or _targets.nonTargetStateIsGoal(point(state.pointIndex()))
    def minimumCostToGoal(self, pointIndex) -> "tUnsigned32":
        if pointIndex < _staticComponent.points() + _dynamicComponent.points():
            return _targets.minimumCostToGoal(point(pointIndex))
        return 0

# #endif
