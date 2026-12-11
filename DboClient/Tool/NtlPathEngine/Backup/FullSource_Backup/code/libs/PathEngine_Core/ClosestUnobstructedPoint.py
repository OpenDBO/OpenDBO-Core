# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ClosestUnobstructedPoint.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ClosestUnobstructedPoint.cpp` (751 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.ClosestUnobstructedPoint import *  # noqa: F403 (it is fine)
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from BoundaryCrossings2D import *  # noqa: F403 (it is fine)
from ElementLookupCollisionTester import *  # noqa: F403 (it is fine)
from interface.EdgeExpansion import *  # noqa: F403 (it is fine)
from interface.PointCollision import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShapeSet import *  # noqa: F403 (it is fine)
from interface.CompoundContextCollisionPreprocess import *  # noqa: F403 (it is fine)
from interface.CollisionAgainstShapeSet import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.TranslateToPartitioned import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

using list
using list

class nClosestUnobstructedPoint:  # namespace (namespaces are just classes if you squint)

    tSigned32: "static" = None
    getApproximationsAndResolvedFaces(const tIntersection& p, tFace f, tPoint* points, tFace* facesForPoints)
        numberOfApproximations: "tSigned32" = None
        p.approximatePoints_IsOnAxis(numberOfApproximations, points)

        if numberOfApproximations == 1:
            facesForPoints[0] = f
            return 1

        if numberOfApproximations == 2:
            traverseLine: "tLine" = None
            endF: "tFace" = None
            edgeCrossed: "tEdge" = None
            traverseLine = tLine(points[0], points[1])
            endF = f
                cPoint_PointLike target(points[1])
                while TraverseTowardsTarget_SI<tMesh>(endF, traverseLine, target, edgeCrossed):
                    pass  # TODO(snake): port the rest of this
                if endF.isExternal():
                    return 0
            facesForPoints[1] = endF
            traverseLine = tLine(points[1], points[0])
            endF = f
                cPoint_PointLike target(points[0])
                while TraverseTowardsTarget_SI<tMesh>(endF, traverseLine, target, edgeCrossed):
                    pass  # TODO(snake): port the rest of this
                if endF.isExternal():
                    return 0
            facesForPoints[0] = endF
            return 2

        assertD(numberOfApproximations == 4)

        endF = f
        i: "tSigned32" = None
        for i in range(0, 4):
            nextI = (i == 3) ? 0 : i + 1
            tLine boundary(points[i], points[nextI])
            if p.refLine().side(boundary) != SIDE_RIGHT:
                continue
            if p.refLine().side(boundary.start()) == SIDE_RIGHT:
                continue
            if p.refLine().side(boundary.end()) != SIDE_RIGHT:
                continue
            tIntersection intersection(p.refLine(), boundary)
            cIntersection_PointLike target(intersection)
            edgeCrossed: "tEdge" = None
            while TraverseTowardsTarget_SI<tMesh>(endF, p.refLine(), target, edgeCrossed):
                pass  # TODO(snake): port the rest of this
            if endF.isExternal():
                return 0
            break
        assertD(i != 4)

        j: "tSigned32" = None
        for j in range(0, 4):
            nextI = (i == 3) ? 0 : i + 1
            tLine boundary(points[i], points[nextI])
            cPoint_PointLike target(boundary.end())
            edgeCrossed: "tEdge" = None
            while TraverseTowardsTarget_SI<tMesh>(endF, boundary, target, edgeCrossed):
                pass  # TODO(snake): port the rest of this
            if endF.isExternal():
                return 0
            facesForPoints[nextI] = endF
            i = nextI

        return 4

    void
    def GetElementsWithinBounds(facesWithinBounds, edgeExpansion, result):
        i: "tSigned32" = None
        for i in range(0, SizeL(facesWithinBounds)):
            j: "tSigned32" = None
            #        const vector<cElementInFaceEntry>& lookup = staticCircuitsLookup[facesWithinBounds[i]];
            #        for(j = 0; j < SizeL(lookup); j++)
            for j in range(0, edgeExpansion.elementsInFace(facesWithinBounds[i])):
                #            const cElementInFaceEntry& entry = lookup[j];
                #            const cCircuitElement* e = entry.element;
                e = edgeExpansion.elementInFaceInfo(facesWithinBounds[i], j).element
                if not e.hasBeenReferenced():
                    e.markReferenced()
                    result.push_back(e)
        for i in range(0, SizeL(result)):
            result[i].clearReferenced()

    class cCandidate:
        # public:  (we are all consenting adults here)

        def __init__(self):
            pass  # TODO(snake): port the rest of this

        def __init__(self, centre, p, f, checkAgainstBaseCircuits):
            _p(p),
        _f(f),
        def _checkAgainstBaseCircuits(self, checkAgainstBaseCircuits):
            _approximatePoint = _p.approximatePoint()
            _distance = (_approximatePoint - centre).lengthSquared()
        def __init__(self, centre, p, f, checkAgainstBaseCircuits):
            _p(p),
        _f(f),
        def _checkAgainstBaseCircuits(self, checkAgainstBaseCircuits):
            _approximatePoint = p
            _distance = (_approximatePoint - centre).lengthSquared()

        self._p: "tIntersection" = None
        self._f: "tFace" = None
        self._distance: "tPoint.tDistance" = None
        self._checkAgainstBaseCircuits: "tSigned32" = None

        #.... to help debugging
        self._approximatePoint: "tPoint" = None

    class cCandidateSet:
        self._qc: "cQueryContext" = None
        self._centre: "tPoint" = None
        self._candidates: "list<cCandidate>" = None

        #...... use vector here and stl::push_heap etc.
        list<cCandidate*> _candidateOrder

        def isCloserThan(self, cCandidate, cCandidate) -> "bool": ...
        def insertInOrder(self, cCandidate) -> None: ...


        # public:  (we are all consenting adults here)

        def __init__(self, qc, centre):
            _qc(qc),
        def _centre(self, centre):
            pass  # TODO(snake): port the rest of this

        def empty(self) -> "bool":
            return _candidateOrder.empty()
        def refNext(self) -> "cCandidate":
            return *_candidateOrder.front()
        def popNext(self) -> None:
            _candidateOrder.pop_front()

        def add(self, p, facesToResolveTo, checkAgainstBaseCircuits) -> None: ...
        def add(self, p, facesToResolveTo, checkAgainstBaseCircuits) -> None: ...
        def add(self, p, f, checkAgainstBaseCircuits) -> None: ...
        def add(self, p, f, checkAgainstBaseCircuits) -> None: ...
        def add(self, element1, element2, atCorner1, atCorner2, facesToResolveTo, checkAgainstBaseCircuits) -> None: ...

    # returns true if rhs is closer than lhs
    bool
    def isCloserThan(self, lhs, rhs):
        return tMultiplier.compare(lhs._distance, rhs._distance) == -1

    void
    def insertInOrder(self, toInsert):
        #..... use stl heap
        list<cCandidate*>.iterator i = _candidateOrder.begin()
        while i != _candidateOrder.end() and isCloserThan(*toInsert, **i):
            i += 1
        _candidateOrder.insert(i, toInsert)

    void
    def add(self, p, facesToResolveTo, checkAgainstBaseCircuits):
        i: "tSigned32" = None
        for i in range(0, SizeL(facesToResolveTo)):
            f = _qc.refMesh().faceAt(facesToResolveTo[i])
            if PointIsInFace<tMesh>(f, p):
                _candidates.push_back(cCandidate(_centre, p, f, checkAgainstBaseCircuits))
                insertInOrder(_candidates.back())
    void
    def add(self, p, facesToResolveTo, checkAgainstBaseCircuits):
        i: "tSigned32" = None
        for i in range(0, SizeL(facesToResolveTo)):
            f = _qc.refMesh().faceAt(facesToResolveTo[i])
            if PointIsInFace<tMesh>(f, p):
                _candidates.push_back(cCandidate(_centre, p, f, checkAgainstBaseCircuits))
                insertInOrder(_candidates.back())
    void
    def add(self, p, f, checkAgainstBaseCircuits):
        _candidates.push_back(cCandidate(_centre, p, f, checkAgainstBaseCircuits))
        insertInOrder(_candidates.back())
    void
    def add(self, p, f, checkAgainstBaseCircuits):
        _candidates.push_back(cCandidate(_centre, p, f, checkAgainstBaseCircuits))
        insertInOrder(_candidates.back())
    void
    def add(self, element1, element2, atCorner1, atCorner2, facesToResolveTo, checkAgainstBaseCircuits):
        if atCorner1:
            add(element1[1], facesToResolveTo, checkAgainstBaseCircuits)
        else:
            if atCorner2:
                add(element2[1], facesToResolveTo, checkAgainstBaseCircuits)
        else:
            add(tIntersection(tLine(element1[1], element1[2]), tLine(element2[1], element2[2])), facesToResolveTo, checkAgainstBaseCircuits)

    # convex corner and normal intersection candidates from base circuits
    void: "static" = None
    def BaseCircuitCandidates(elements, centre, candidates):
        i: "tSigned32" = None
        for i in range(0, SizeL(elements)):
            e = elements[i]
            assertD(not e.enters())
            if e.getPrev().refLine().side(e.refLine()) != SIDE_RIGHT:
                p: "tIntersection" = None
                e.getIntersectionForCornerAtStart(p)
                candidates.add(p, e.faceCrossed(0), False)
            if e.refLine().side(centre) == SIDE_RIGHT:
                normal = e.refLine().axis().right90()
                intersectingLine = tLine(centre - normal, centre)
                f = e.getFaceForIntersection(intersectingLine)
                if f.valid():
                    tIntersection p(e.refLine(), intersectingLine)
                    candidates.add(p, f, False)

    #static void
    #SmallConvexNormalIntersections(const cMeshCut& smallConvex,
    #                               const tPoint& centre,
    #                               cCandidateSet& candidates)
    #{
    #    const cCircuitElement* e = smallConvex.getStartElement();
    #    do
    #    {
    #        if(e->refLine().side(centre) == SIDE_RIGHT)
    #        {
    #            tPoint normal = e->refLine().axis().right90();
    #            tLine intersectingLine = tLine(centre - normal, centre);
    #            tFace f = e->getFaceForIntersection(intersectingLine);
    #            if(f.valid())
    #            {
    #                tIntersection p(e->refLine(), intersectingLine);
    #                candidates.add(p, f, false);
    #            }
    #        }
    #        e = e->getNext();
    #    }
    #    while(e != smallConvex.getStartElement());
    #}

    void: "static" = None
    def IntersectionsBetweenShapeAndBaseCircuits(baseCircuitElements, shape, isInverted, candidates):
        i: "tSigned32" = None
        for i in range(0, SizeL(baseCircuitElements)):
            element1 = [None] * 3  # was tPoint[3]
            element1HasConvexCorner: "bool" = None
            CircuitElement2DData(baseCircuitElements[i], element1, element1HasConvexCorner)
            j: "tSigned32" = None
            for j in range(0, shape.sides()):
                element2 = [None] * 3  # was tPoint[3]
                shape.getDataForSideElement(j, element2)
                bool atCorner1, atCorner2
                if ElementsPotentiallyCreateConcaveCorner( element1, element1HasConvexCorner, element2, not isInverted, atCorner1, atCorner2 ):
                    candidates.add(element1, element2, atCorner1, atCorner2, shape.refFacesOverlapped(), False)

    void: "static" = None
    def IntersectionsBetweenShapes(shape1, isInverted1, shape2, isInverted2, candidates):
        i: "tSigned32" = None
        for i in range(0, shape1.sides()):
            element1 = [None] * 3  # was tPoint[3]
            shape1.getDataForSideElement(i, element1)
            j: "tSigned32" = None
            for j in range(0, shape2.sides()):
                element2 = [None] * 3  # was tPoint[3]
                shape2.getDataForSideElement(j, element2)
                bool atCorner1, atCorner2
                if ElementsPotentiallyCreateConcaveCorner( element1, not isInverted1, element2, not isInverted2, atCorner1, atCorner2 ):
                    candidates.add(element1, element2, atCorner1, atCorner2, shape1.refFacesOverlapped(), True)

    void: "static" = None
    def ShapeNormalIntersections(shape, centre, candidates):
        i: "tSigned32" = None
        for i in range(0, shape.sides()):
            boundaryLine = shape.poly().getBoundaryLine(i)
            if boundaryLine.side(centre) != SIDE_RIGHT:
                continue
            normal = boundaryLine.axis().right90()
            intersectingLine = tLine(centre - normal, centre)
            if intersectingLine.side(boundaryLine.start()) != SIDE_LEFT and intersectingLine.side(boundaryLine.end()) == SIDE_LEFT:
                tIntersection p(boundaryLine, intersectingLine)
                candidates.add(p, shape.refFacesOverlapped(), True)

    cInternalPosition
    find(cQueryContext& qc, const cInternalPosition& centre, tSigned32 radius, const cEdgeExpansion& edgeExpansion, const cLocalisedConvexShapeSet& staticExpansions, const cCompoundContextCollisionPreprocess* dynamicExpansions )
        # initially empty set of geometry that has been added
        baseCircuitsAdded = False
        boundsAdded = False
        staticExpansionsAdded: "vector<tSigned32>" = None
        vector<const cLocalisedConvexShape*> dynamicExpansionsAdded

        cConvexPoly boundsPoly(centre.p, radius, WORLD_RANGE + 1)  # add 1 to ensure that the centre point is always inside the resulting poly
        cLocalisedConvexShape bounds(qc, boundsPoly, centre)

        vector<const cCircuitElement*> elementsInBounds
        #    GetElementsWithinBounds(bounds.refFacesOverlapped(), staticCircuitsLookup, elementsInBounds);
        GetElementsWithinBounds(bounds.refFacesOverlapped(), edgeExpansion, elementsInBounds)

        cCandidateSet candidates(qc, centre.p)

        candidates.add(centre.p, centre.f, True)

        while not candidates.empty():
            candidate = candidates.refNext()
            candidates.popNext()

            # collision with base circuits and small convex
            if candidate._checkAgainstBaseCircuits:
                #            if(TestPointCollision(qc, staticCircuitsLookup, true, candidate._f, candidate._p))
                if edgeExpansion.refPointTester().testPointCollision(qc, candidate._f, candidate._p):
                    if not baseCircuitsAdded:
                        # add intersections with the bounds, if included, and any included expansions
                        baseCircuitsAdded = True
                        BaseCircuitCandidates(elementsInBounds, centre.p, candidates)
                        if boundsAdded:
                            IntersectionsBetweenShapeAndBaseCircuits(elementsInBounds, bounds, True, candidates)
                        i: "tSigned32" = None
                        for i in range(0, SizeL(dynamicExpansionsAdded)):
                            IntersectionsBetweenShapeAndBaseCircuits(elementsInBounds, *(dynamicExpansionsAdded[i]), False, candidates)
                    continue

                expansionIndex: "tSigned32" = None
                if PointCollision_AgainstShapeSet(staticExpansions, candidate._f.index(), candidate._p, expansionIndex):
                    if std.find(staticExpansionsAdded.begin(), staticExpansionsAdded.end(), expansionIndex) == staticExpansionsAdded.end():
                        staticExpansionsAdded.push_back(expansionIndex)
                        ShapeNormalIntersections(staticExpansions[expansionIndex], centre.p, candidates)
                        if boundsAdded:
                            IntersectionsBetweenShapes(staticExpansions[expansionIndex], False, bounds, True, candidates)
                        i: "tSigned32" = None
                        for i in range(0, SizeL(dynamicExpansionsAdded)):
                            IntersectionsBetweenShapes(staticExpansions[expansionIndex], False, *(dynamicExpansionsAdded[i]), False, candidates)
                    continue

            # collision with bounds
            if bounds.testPointCollision_Inverted(candidate._f, candidate._p):
                if not boundsAdded:
                    # add intersections with base circuits, if included, and any included expansions
                    boundsAdded = True
                    if baseCircuitsAdded:
                        IntersectionsBetweenShapeAndBaseCircuits(elementsInBounds, bounds, True, candidates)
                    i: "tSigned32" = None
                    #                if(withSmallConvex)
                    #                {
                    #                    for(i = 0; i < SizeL(staticExpansionsAdded); ++i)
                    #                    {
                    #                        IntersectionsBetweenShapes(staticExpansions[staticExpansionsAdded[i]], false, bounds, true, candidates);
                    #                    }
                    #                }
                    for i in range(0, SizeL(staticExpansionsAdded)):
                        IntersectionsBetweenShapes(staticExpansions[staticExpansionsAdded[i]], False, bounds, True, candidates)
                    for i in range(0, SizeL(dynamicExpansionsAdded)):
                        IntersectionsBetweenShapes(*(dynamicExpansionsAdded[i]), False, bounds, True, candidates)
                continue

            # collision with dynamic obstacles
            if dynamicExpansions:
                cccp = *dynamicExpansions
                shapePtr: "cLocalisedConvexShape" = None
                if PointCollision_AgainstShapeSet(cccp, candidate._f.index(), candidate._p, shapePtr):
                    if std.find(dynamicExpansionsAdded.begin(), dynamicExpansionsAdded.end(), shapePtr) == dynamicExpansionsAdded.end():
                        ShapeNormalIntersections(*shapePtr, centre.p, candidates)
                        if baseCircuitsAdded:
                            IntersectionsBetweenShapeAndBaseCircuits(elementsInBounds, *shapePtr, False, candidates)
                        if boundsAdded:
                            IntersectionsBetweenShapes(*shapePtr, False, bounds, True, candidates)
                        i: "tSigned32" = None
                        #                    if(withSmallConvex)
                        #                    {
                        #                        for(i = 0; i < SizeL(staticExpansionsAdded); ++i)
                        #                        {
                        #                            IntersectionsBetweenShapes(staticExpansions[staticExpansionsAdded[i]], false, shapes[shapeIndex], false, candidates);
                        #                        }
                        #                    }
                        for i in range(0, SizeL(staticExpansionsAdded)):
                            IntersectionsBetweenShapes(staticExpansions[staticExpansionsAdded[i]], False, *shapePtr, False, candidates)
                        for i in range(0, SizeL(dynamicExpansionsAdded)):
                            IntersectionsBetweenShapes(*(dynamicExpansionsAdded[i]), False, *shapePtr, False, candidates)
                        dynamicExpansionsAdded.push_back(shapePtr)
                    continue

            approximations: "tSigned32" = None
            approximatePoints = [None] * 4  # was tPoint[4]
            facesForApproximatePoints = [None] * 4  # was tFace[4]
            approximations = getApproximationsAndResolvedFaces(candidate._p, candidate._f, approximatePoints, facesForApproximatePoints)

            i: "tSigned32" = None
            for i in range(0, approximations):
                #            if(TestPointCollision(qc, staticCircuitsLookup, true, facesForApproximatePoints[i], approximatePoints[i]))
                if edgeExpansion.refPointTester().testPointCollision(qc, facesForApproximatePoints[i], approximatePoints[i]):
                    continue
                #            if(withSmallConvex)
                #            {
                #                cPoint_PointLike pl(approximatePoints[i]);
                #                tFace fOnSmallConvex = TranslateFace(*smallConvexTranslator, facesForApproximatePoints[i], pl);
                #                cInternalPosition ip(fOnSmallConvex, approximatePoints[i]);
                #                if(smallConvexOnPartitioned->testPointCollision(ip))
                #                {
                #                    continue;
                #                }
                #            }
                if True:  # scoped block (python does not have those, so here is an if)
                    cInternalPosition ip(facesForApproximatePoints[i], approximatePoints[i])
                    if PointCollision_AgainstShapeSet<cLocalisedConvexShapeSet>(staticExpansions, ip):
                        continue

                cInternalPosition ip(facesForApproximatePoints[i], approximatePoints[i])
                if dynamicExpansions and PointCollision_AgainstShapeSet<cCompoundContextCollisionPreprocess>(*dynamicExpansions, ip):
                    continue
                # no check against bounds here, so the result may be slightly out of bounds
                return cInternalPosition(facesForApproximatePoints[i], approximatePoints[i])

            # an intersection was unobstructed but all surrounding approximations were obstructed
            # or the intersection was right next to the edge of the mesh

        result: "cInternalPosition" = None
        result.f.clear()
        return result

    cInternalPosition
    find_Reference(cQueryContext& qc, const cInternalPosition& centre, tSigned32 radius, const cEdgeExpansion& edgeExpansion, const cLocalisedConvexShapeSet& staticExpansions, const cCompoundContextCollisionPreprocess* dynamicExpansions )
        cConvexPoly boundsPoly(centre.p, radius, WORLD_RANGE + 1)  # add 1 to ensure that the centre point is always inside the resulting poly
        cLocalisedConvexShape bounds(qc, boundsPoly, centre)

        cCandidateSet candidates(qc, centre.p)

        x: "tSigned32" = None
        for x in range(-radius, radius + 1):
            y: "tSigned32" = None
            for y in range(-radius, radius + 1):
                candidates.add(centre.p + tPoint(x, y, SHAPE_RANGE), bounds.refFacesOverlapped(), True)

        while not candidates.empty():
            candidate = candidates.refNext()
            candidates.popNext()

            #... remove repetition with above

            approximations: "tSigned32" = None
            approximatePoints = [None] * 4  # was tPoint[4]
            facesForApproximatePoints = [None] * 4  # was tFace[4]
            approximations = getApproximationsAndResolvedFaces(candidate._p, candidate._f, approximatePoints, facesForApproximatePoints)

            i: "tSigned32" = None
            for i in range(0, approximations):
                #            if(TestPointCollision(qc, staticCircuitsLookup, true, facesForApproximatePoints[i], approximatePoints[i]))
                if edgeExpansion.refPointTester().testPointCollision(qc, facesForApproximatePoints[i], approximatePoints[i]):
                    continue
                #            if(withSmallConvex)
                #            {
                #                cPoint_PointLike pl(approximatePoints[i]);
                #                tFace fOnSmallConvex = TranslateFace(*smallConvexTranslator, facesForApproximatePoints[i], pl);
                #                cInternalPosition ip(fOnSmallConvex, approximatePoints[i]);
                #                if(smallConvexOnPartitioned->testPointCollision(ip))
                #                {
                #                    continue;
                #                }
                #            }
                if True:  # scoped block (python does not have those, so here is an if)
                    cInternalPosition ip(facesForApproximatePoints[i], approximatePoints[i])
                    if PointCollision_AgainstShapeSet<cLocalisedConvexShapeSet>(staticExpansions, ip):
                        continue
                cInternalPosition ip(facesForApproximatePoints[i], approximatePoints[i])
                if dynamicExpansions and PointCollision_AgainstShapeSet<cCompoundContextCollisionPreprocess>(*dynamicExpansions, ip):
                    continue
                # no check against bounds here, so the result may be slightly out of bounds
                return cInternalPosition(facesForApproximatePoints[i], approximatePoints[i])

        result: "cInternalPosition" = None
        result.f.clear()
        return result

    def checkResultAgainstReference(centre, reference, result) -> None:
        assertD(Length(result - centre) <= Length(reference - centre) + 2)
