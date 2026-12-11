# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/PushPathAroundObstacles.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/PushPathAroundObstacles.cpp` (447 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2003-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from PushPathAroundObstacles import *  # noqa: F403 (it is fine)
from interface.EdgeExpansion import *  # noqa: F403 (it is fine)
from interface.iFirstCollisionTester import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.TranslateToPartitioned import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.iMeshTranslator import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.AxisFraction import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

using list

class nPushPathAroundObstacles:  # namespace (namespaces are just classes if you squint)

    class cState:
        #    const vector<vector<cElementInFaceEntry> >& _baseElementsLookup;
        self._edgeExpansion: "cEdgeExpansion" = None
        self._nonSmallConvexExpansions: "cLocalisedConvexShapeSet" = None
        self._translatorToSmallConvex: "iMeshTranslator<tMesh>" = None
        self._smallConvexExpansions: "cLocalisedConvexShapeSet" = None
        self._dynamicExpansions: "cLocalisedConvexShapeSet" = None
        self._pathResult: "vector<cInternalPosition>" = None
        self._connectionIndicesResult: "vector<tSigned32>" = None

        def getPotentialHullPointsInFace(self, directionToPush, f, line, line2, line3, potentialHullPoints) -> None: ...

        def getPotentialHullPointsAndEndF(self, directionToPush, startF, line, line2, potentialHullPoints, endF) -> None: ...

        # public:  (we are all consenting adults here)

        def __init__(self, edgeExpansion, nonSmallConvexExpansions, translatorToSmallConvex, smallConvexExpansions, dynamicExpansions, pathResult, connectionIndicesResult):
            _edgeExpansion(edgeExpansion),
        _nonSmallConvexExpansions(nonSmallConvexExpansions),
        _translatorToSmallConvex(translatorToSmallConvex),
        _smallConvexExpansions(smallConvexExpansions),
        _dynamicExpansions(dynamicExpansions),
        _pathResult(pathResult),
        def _connectionIndicesResult(self, connectionIndicesResult):
            assertD(_pathResult.empty())
            assertD(_connectionIndicesResult == 0 or _connectionIndicesResult.empty())

        void
        def pushSectionAroundBaseObstacles(self, directionToPush, target, potentialHullPoints): ...

        def pushSectionAroundSmallConvex(self, target) -> None: ...

        void
        def doWholePath(self, path, connectionIndices): ...

    void
    def getPotentialHullPointsInFace(self, directionToPush, f, line, line2, line3, potentialHullPoints):
        i: "tSigned32" = None
        #    for(i = 0; i < SizeL(_baseElementsLookup[f.index()]); ++i)
        #    {
        #        const cElementInFaceEntry& e = _baseElementsLookup[f.index()][i];
        #        if(e.faceIndex != 0)
        #        {
        #            continue;
        #        }
        #        if(!e.element->cornerIsConvex())
        #        {
        #            continue;
        #        }
        #        tPoint candidate = e.element->cornerPoint();
        #        if(line.side(candidate) == OtherSide(directionToPush)
        #         || line2.side(candidate) == OtherSide(directionToPush)
        #         || line3.side(candidate) != OtherSide(directionToPush)
        #         )
        #        {
        #            continue;
        #        }
        #        potentialHullPoints.push_back(candidate);
        #    }
        it: "cEdgeExpansion.tCornerInFaceIterator" = None
        while _edgeExpansion.iterateCornersInFace(f.index(), it):
            if line.side(it._p) == OtherSide(directionToPush) or line2.side(it._p) == OtherSide(directionToPush) or line3.side(it._p) != OtherSide(directionToPush):
                continue
            potentialHullPoints.push_back(it._p)
        for i in range(0, _nonSmallConvexExpansions.shapesInFace(f.index())):
            shape = _nonSmallConvexExpansions.shapeInFace(f.index(), i)
            j: "tSigned32" = None
            for j in range(0, shape.sides()):
                candidate = shape.poly().vertex(j)
                if line.side(candidate) == OtherSide(directionToPush) or line2.side(candidate) == OtherSide(directionToPush) or line3.side(candidate) != OtherSide(directionToPush):
                    continue
                potentialHullPoints.push_back(candidate)
        if not _dynamicExpansions:
            return
        for i in range(0, _dynamicExpansions.shapesInFace(f.index())):
            shape = _dynamicExpansions.shapeInFace(f.index(), i)
            j: "tSigned32" = None
            for j in range(0, shape.sides()):
                candidate = shape.poly().vertex(j)
                if line.side(candidate) == OtherSide(directionToPush) or line2.side(candidate) == OtherSide(directionToPush) or line3.side(candidate) != OtherSide(directionToPush):
                    continue
                potentialHullPoints.push_back(candidate)


    # directionToPush is the direction the path is being pushed around a small convex
    # the hull points here will actually have the effect of pushing in the opposite direction
    void
    def getPotentialHullPointsAndEndF(self, directionToPush, startF, line, line2, potentialHullPoints, endF):
        PROFILER_SCOPE("cState::getPotentialHullPointsAndEndF")
        tLine line3(line.start(), line2.end())

        endF = startF
        crossed: "tEdge" = None

            tIntersection intersection(line, line2)
            cIntersection_PointLike target(intersection)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                getPotentialHullPointsInFace(directionToPush, endF, line, line2, line3, potentialHullPoints)
            while TraverseToTarget_SI<tMesh>(endF, line, target, crossed):
                pass  # TODO(snake): port the rest of this
            cPoint_PointLike target(line2.end())
            while TraverseToTarget_SI<tMesh>(endF, line2, target, crossed):
                getPotentialHullPointsInFace(directionToPush, endF, line, line2, line3, potentialHullPoints)

    void
    def pushSectionAroundBaseObstacles(self, directionToPush, target, potentialHullPoints):
        fromP = _pathResult.back().p
        targetP = target.p

        otherSide = OtherSide(directionToPush)

        while 1:
            bestIndex = -1
            tPoint bestOffset(targetP - fromP)

            i: "tSigned32" = None
            for i in range(0, SizeL(potentialHullPoints)):
                offset = potentialHullPoints[i] - fromP
                side = bestOffset.side(offset)
                if side == otherSide or (side == SIDE_CENTRE and offset.lengthSquared() > bestOffset.lengthSquared()):
                    bestIndex = i
                    bestOffset = offset

            if bestIndex == -1:
                break

            tLine line(fromP, potentialHullPoints[bestIndex])
            f = FaceAtEndOfLine<tMesh>(_pathResult.back().f, line)

            cInternalPosition insertedP(f, line.end())
            pushSectionAroundSmallConvex(insertedP)
            _pathResult.push_back(insertedP)
            if _connectionIndicesResult:
                _connectionIndicesResult.push_back(-1)

            fromP = line.end()

        pushSectionAroundSmallConvex(target)


    void: "static" = None
    def ToNextAroundShape(shape, directionToPush, i):
        if directionToPush == SIDE_LEFT:
            i += 1
            if i == shape.sides():
                i = 0
        else:
            if i == 0:
                i = shape.sides()
            i -= 1

    void
    def pushSectionAroundSmallConvex(self, target):
        fromP = _pathResult.back().p
        targetP = target.p
        tLine line(fromP, targetP)

        collidingAgent: "tSigned32" = None
            collides = False
            distanceAlong: "cAxisFraction" = None
            collidingLine: "tLine" = None
            startFOnSmallConvex: "tFace" = None
            if _translatorToSmallConvex:
                startFOnSmallConvex = TranslateToPartitioned(*_translatorToSmallConvex, _pathResult.back().f, fromP)
            else:
                startFOnSmallConvex = _pathResult.back().f
            FirstCollision_AgainstShapeSet( _smallConvexExpansions, startFOnSmallConvex, line, collides, distanceAlong, collidingLine, collidingAgent )
            if not collides:
                return

        shape = _smallConvexExpansions[collidingAgent]
        poly = shape.poly()

        joinIndex: "tSigned32" = None
        p: "tPoint" = None
        oppositeP: "tPoint" = None
        directionToPush: "eSide" = None

            leftIndex = poly.getIndexForSilhouettePoint(SIDE_LEFT, fromP)
            rightIndex = poly.getIndexForSilhouettePoint(SIDE_RIGHT, fromP)

            pLeft = poly.vertex(leftIndex)
            distLeft = Length(pLeft - fromP) + Length(targetP - pLeft)
            pRight = poly.vertex(rightIndex)
            distRight = Length(pRight - fromP) + Length(targetP - pRight)
            if distRight < distLeft:
                joinIndex = rightIndex
                directionToPush = SIDE_RIGHT
                p = pRight
                oppositeP = pLeft
            else:
                joinIndex = leftIndex
                directionToPush = SIDE_LEFT
                p = pLeft
                oppositeP = pRight

        potentialHullPoints: "vector<tPoint>" = None
        f: "tFace" = None
        tLine line2(oppositeP, p)
        getPotentialHullPointsAndEndF(directionToPush, _pathResult.back().f, line, line2, potentialHullPoints, f)

        cInternalPosition joinP(f, p)
        pushSectionAroundBaseObstacles(directionToPush, joinP, potentialHullPoints)
        _pathResult.push_back(joinP)
        if _connectionIndicesResult:
            _connectionIndicesResult.push_back(-1)

        # follow corners around the obstacle until the target is visible

        leaveIndex = poly.getIndexForSilhouettePoint(OtherSide(directionToPush), targetP)
        while joinIndex != leaveIndex:
            ToNextAroundShape(poly, directionToPush, joinIndex)
            tLine lineToNext(p, poly.vertex(joinIndex))
            f = FaceAtEndOfLine<tMesh>(_pathResult.back().f, lineToNext)
            p = poly.vertex(joinIndex)
            _pathResult.push_back(cInternalPosition(f, p))
            if _connectionIndicesResult:
                _connectionIndicesResult.push_back(-1)

        potentialHullPoints.clear()
        line2 = line
        oppositeIndex = poly.getIndexForSilhouettePoint(directionToPush, targetP)
        oppositeP = poly.vertex(oppositeIndex)
        line = tLine(p, oppositeP)

            endF_Ignored: "tFace" = None
            getPotentialHullPointsAndEndF(directionToPush, _pathResult.back().f, line, line2, potentialHullPoints, endF_Ignored)

        pushSectionAroundBaseObstacles(directionToPush, target, potentialHullPoints)

    void
    def doWholePath(self, path, connectionIndices):
        i: "tSigned32" = None
        _pathResult.push_back(path[0])
        while True:  # was: for(i = 0; i + 1 < SizeL(path); ++i)  TODO(snake): figure out what this loop does
            if connectionIndices and (*connectionIndices)[i] != -1:
                _pathResult.push_back(path[i + 1])
                assertD(_connectionIndicesResult)
                _connectionIndicesResult.push_back((*connectionIndices)[i])
            else:
                pushSectionAroundSmallConvex(path[i + 1])
                _pathResult.push_back(path[i + 1])
                if _connectionIndicesResult:
                    _connectionIndicesResult.push_back(-1)

    void
    pushPathAroundSmallConvex( const cEdgeExpansion& edgeExpansion, const cLocalisedConvexShapeSet& nonSmallConvexExpansions, const iMeshTranslator<tMesh>* translatorToSmallConvex, const cLocalisedConvexShapeSet& smallConvexExpansions, const cLocalisedConvexShapeSet* dynamicExpansions, const list& path, const list* connectionIndices, list& pathResult, list* connectionIndicesResult )
        PROFILER_SCOPE("nPushPathAroundObstacles::pushPathAroundSmallConvex")
        if path.size() < 2:
            assertD(pathResult.empty())
            if path.size() == 1:
                pathResult.push_back(path[0])
            return
        cState state( edgeExpansion, nonSmallConvexExpansions, translatorToSmallConvex, smallConvexExpansions, dynamicExpansions, pathResult, connectionIndicesResult )
        state.doWholePath(path, connectionIndices)
