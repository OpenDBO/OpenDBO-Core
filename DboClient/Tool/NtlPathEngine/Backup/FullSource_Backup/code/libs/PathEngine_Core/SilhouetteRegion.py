# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/SilhouetteRegion.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/SilhouetteRegion.cpp` (1576 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from SilhouetteRegion import *  # noqa: F403 (it is fine)
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from SilhouetteZone import *  # noqa: F403 (it is fine)
from ElementCollisionInfo import *  # noqa: F403 (it is fine)
from interface.LineCollision import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Side_Directions import *  # noqa: F403 (it is fine)
from common.Containers.ListSort import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

class nSilhouetteRegion:  # namespace (namespaces are just classes if you squint)

    bool: "static" = None
    def BiasTakesBuildOutVectorInsideObstructedSpace(lookup, ip, vector, bias):
        fLookup = lookup[ip.f.index()]
        i: "tSigned32" = None
        for i in range(0, SizeL(fLookup)):
            el = *(fLookup[i].element)
            # must start inline with element
            if el.refLine().side(ip.p) != SIDE_CENTRE:
                continue
            if bias == SIDE_RIGHT:
                # must go along the element line
                if el.refLine().axis().direction(vector) != DIRECTION_FORWARD:
                    continue
                # must start on or after element start
                if el.getStartIntersect_DoesntEnter().side(ip.p) == SIDE_RIGHT:
                    continue
                # must start before element end
                if el.getEndIntersect_DoesntExit().side(ip.p) != SIDE_RIGHT:
                    continue
            else:
                # must go back along the element line
                if el.refLine().axis().direction(vector) != DIRECTION_BACK:
                    continue
                # must start after element start
                if el.getStartIntersect_DoesntEnter().side(ip.p) != SIDE_LEFT:
                    continue
                # must start on or before element end
                if el.getEndIntersect_DoesntExit().side(ip.p) == SIDE_LEFT:
                    continue
            return True
        return False

    # =================== cMarker

    class cMarker:
        self._element: "cCircuitElement" = None
        self._faceIndex: "tSigned32" = None

        # public:  (we are all consenting adults here)

        def __init__(self):  # construct uninitialised
            pass

        def __init__(self, element, faceIndex):
            _element(element),
        def _faceIndex(self, faceIndex):
            pass  # TODO(snake): port the rest of this
        def __init__(self, info):
            _element(info.element),
        def _faceIndex(self, faceIndex):
            pass  # TODO(snake): port the rest of this

        def __operator__2b_2b__(self) -> "cMarker":
            _faceIndex += 1
            if _faceIndex == _element.facesCrossed():
                _element = _element.getNext()
                _faceIndex = 0
            return *self
        def __operator__2d_2d__(self) -> "cMarker":
            if _faceIndex == 0:
                _element = _element.getPrev()
                _faceIndex = _element.facesCrossed()
            _faceIndex -= 1
            return *self

        self.operator = =(const cMarker& rhs) const
            return _element == rhs._element and _faceIndex == rhs._faceIndex
        bool operator!=(const cMarker& rhs) const
            return not (*self == rhs)

        def setInvalid(self) -> None:
            _element = 0
        def valid(self) -> "bool":
            return _element != 0

        def face(self) -> "tFace":
            return _element.faceCrossed(_faceIndex)
        def line(self) -> "tLine":
            return _element.refLine()

        def element(self) -> "cCircuitElement":
            return _element
        def index(self) -> "tSigned32":
            return _faceIndex

        def atConvexCorner(self) -> "bool":
            return _faceIndex == 0 and _element.cornerIsConvex()
        def cornerPoint(self) -> "tPoint":
            assertD(_faceIndex == 0)
            return _element.cornerPoint()

        def start(self, inclusive) -> "tIntersection": ...
        def end(self, inclusive) -> "tIntersection": ...

    tIntersection: "const" = None
    def start(self, inclusive):
        start: "tIntersection" = None
        if _faceIndex == 0:
            inclusive = True
            _element.getIntersectionForCornerAtStart(start)
        else:
            e = _element.edgeCrossed(_faceIndex - 1)
            start = tIntersection(_element.refLine(), GetEdgeLine(e))
            inclusive = EdgeHasPriority_SI(e.twin())
        return start

    tIntersection: "const" = None
    def end(self, inclusive):
        assertD(not _element.exits())
        if _faceIndex + 1 == _element.facesCrossed():
            inclusive = True
            result: "tIntersection" = None
            _element.getNext().getIntersectionForCornerAtStart(result)
            return result
        e = _element.edgeCrossed(_faceIndex)
        tIntersection result(_element.refLine(), GetEdgeLine(e))
        inclusive = EdgeHasPriority_SI(e)
        return result

    # =================== ray cast

    void: "static" = None
    getTraversalIn( const list >& lookup, cFlagVector& elementReferencedFlags, tFace startFace, const tLine& line, cEdgesTraversal& traversal, cElementCollisionInfo& info, eSide bias = SIDE_CENTRE )
        #... TODO optimise - avoid building then reversing the traversal
        GetTraversalOut(lookup, elementReferencedFlags, startFace, line, traversal, info, bias)
        traversal.reverse()

    # =================== cCircuitBuilder

    class cCircuitBuilder:
        self._first: "cCircuitElement" = None
        self._last: "cCircuitElement" = None

        def addElement(self) -> None: ...

        # public:  (we are all consenting adults here)

        def __init__(self): ...
        def __del__(self): ...

        def addNewElement(self, newElement) -> None: ...
        def copyAndAddPartOfExistingElement(self, existingElement, firstFace, lastFace) -> None: ...
        def copyAndAddEndOfExistingElement(self, existingElement, firstFace) -> None: ...

        # from and to are inclusive
        def buildAround(self, from, to) -> None: ...

        def closeAndTakeResult(self, result) -> None: ...

        def refLastAdded(self) -> "cCircuitElement":
            assertD(_first)
            return *_last

    def __init__(self):
        _first = 0
    def __del__(self):
        assertD(_first == 0)

    void
    def addNewElement(self, newElement):
        if _first:
            if _last.refLine().direction(newElement.refLine()) == DIRECTION_FORWARD:
                _last.addTraversal(*newElement)
                del newElement
            else:
                _last.connectTo(*newElement)
                _last = newElement
        else:
            _first = newElement
            _last = _first

    void
    def copyAndAddPartOfExistingElement(self, existingElement, firstFace, lastFace):
        copy = cCircuitElement
        copy.init_AsCloneOfPart(existingElement, firstFace, lastFace)
        addNewElement(copy)

    void
    def copyAndAddEndOfExistingElement(self, existingElement, firstFace):
        lastFace = existingElement.facesCrossed() - 1
        copyAndAddPartOfExistingElement(existingElement, firstFace, lastFace)

    void
    def buildAround(self, from, to):
        currentElement = from.element()
        currentFaceIndex = from.index()
        targetElement = to.element()
        targetFaceIndex = to.index()
        loopCheck = currentElement
        while currentElement != targetElement:
            copyAndAddEndOfExistingElement(*currentElement, currentFaceIndex)
            currentElement = currentElement.getNext()
            assertD(currentElement != loopCheck)
            currentFaceIndex = 0
        assertD(currentFaceIndex <= targetFaceIndex)
        copyAndAddPartOfExistingElement( *currentElement, currentFaceIndex, targetFaceIndex)

    void
    def closeAndTakeResult(self, result):
        assertD(_first)

        if _last.refLine().direction(_first.refLine()) == DIRECTION_FORWARD:
            assertD(_first != _last)
            toRemove = _first
            _last.addTraversal(*toRemove)
            _first = _first.getNext()
            toRemove.removeAndDelete()

        _last.connectTo(*_first)
        result = cMeshCut(_first)
        _first = 0

    # =================== cBuilder

    class cBuilder:
        const list >& _lookup
        self._elementReferencedFlags: "cFlagVector" = None
        self._centreP: "tPoint" = None
        self._circuitBuilder: "cCircuitBuilder" = None
        self._closingElement: "cCircuitElement" = None
        self._closingFaceIndex: "tSigned32" = None
        self._currentElement: "cCircuitElement" = None
        self._currentFaceIndex: "tSigned32" = None

        def buildAroundTo(self, element, faceIndex) -> None: ...
        def buildAroundToEndOf(self, element) -> None: ...

        # public:  (we are all consenting adults here)

        def __init__(self, lookup, elementReferencedFlags, cornerElement, zone): ...

        def __init__(self, lookup, elementReferencedFlags, corner, vectorLeft, vectorRight): ...

        def buildOutEvent(self, targetElement, addedZeroLength) -> None: ...
        def buildInEvent(self, targetElement) -> None: ...
        def buildToCloseAndTakeResult(self, result) -> None: ...

        def getCurrentPosition(self) -> "cMarker":
            return cMarker(_currentElement, _currentFaceIndex)
        def getClosingPosition(self) -> "cMarker":
            return cMarker(_closingElement, _closingFaceIndex)
        def refLastAdded(self) -> "cCircuitElement":
            return _circuitBuilder.refLastAdded()

    void
    def buildAroundTo(self, element, faceIndex):
        loopCheck = _currentElement
        while _currentElement != element:
            _circuitBuilder.copyAndAddEndOfExistingElement(*_currentElement, _currentFaceIndex)
            _currentElement = _currentElement.getNext()
            assertD(_currentElement != loopCheck)
            _currentFaceIndex = 0
        assertD(_currentFaceIndex <= faceIndex)
        _circuitBuilder.copyAndAddPartOfExistingElement( *_currentElement, _currentFaceIndex, faceIndex)
        _currentElement = 0

    void
    def buildAroundToEndOf(self, element):
        buildAroundTo(element, element.facesCrossed() - 1)

    def __init__(self, lookup, elementReferencedFlags, cornerElement, zone):
        _lookup(lookup),
    _elementReferencedFlags(elementReferencedFlags)
        _centreP = cornerElement.cornerPoint()
        cornerFace = cornerElement.faceCrossed(0)
        info: "cElementCollisionInfo" = None
        traversal: "cEdgesTraversal" = None
        if zone == SZ_RIGHTSILHOUETTE:
            tLine lineOut(_centreP, _centreP + cornerElement.getPrev().refLine().axis())
            getTraversalIn(_lookup, _elementReferencedFlags, cornerFace, lineOut, traversal, info, SIDE_RIGHT)
            elementIn = cCircuitElement
            elementIn.init(lineOut.reversed(), traversal)
            _circuitBuilder.addNewElement(elementIn)
            if info.atCorner:
                _closingElement = info.element.getPrev()
                _closingFaceIndex = _closingElement.facesCrossed() - 1
            else:
                _closingElement = info.element
                _closingFaceIndex = info.faceIndex
            _currentElement = cornerElement
            _currentFaceIndex = 0
        else:
            tLine lineOut(_centreP, _centreP - cornerElement.refLine().axis())
            GetTraversalOut(_lookup, _elementReferencedFlags, cornerFace, lineOut, traversal, info, SIDE_LEFT)
            elementOut = cCircuitElement
            elementOut.init(lineOut, traversal)
            _circuitBuilder.addNewElement(elementOut)
            _closingElement = cornerElement.getPrev()
            _closingFaceIndex = _closingElement.facesCrossed() - 1
            _currentElement = info.element
            _currentFaceIndex = info.faceIndex

    def __init__(self, lookup, elementReferencedFlags, corner, vectorLeft, vectorRight):
        _lookup(lookup),
    _elementReferencedFlags(elementReferencedFlags)
        _centreP = corner.p
            info: "cElementCollisionInfo" = None
            traversal: "cEdgesTraversal" = None
            tLine lineOut(corner.p, corner.p + vectorLeft)
            getTraversalIn(_lookup, _elementReferencedFlags, corner.f, lineOut, traversal, info, SIDE_RIGHT)
            elementIn = cCircuitElement
            elementIn.init(lineOut.reversed(), traversal)
            _circuitBuilder.addNewElement(elementIn)
            if info.atCorner:
                _closingElement = info.element.getPrev()
                _closingFaceIndex = _closingElement.facesCrossed() - 1
            else:
                _closingElement = info.element
                _closingFaceIndex = info.faceIndex
        info: "cElementCollisionInfo" = None
        traversal: "cEdgesTraversal" = None
        tLine lineOut(corner.p, corner.p + vectorRight)
        GetTraversalOut(_lookup, _elementReferencedFlags, corner.f, lineOut, traversal, info, SIDE_LEFT)
        elementOut = cCircuitElement
        elementOut.init(lineOut, traversal)
        _circuitBuilder.addNewElement(elementOut)
        _currentElement = info.element
        _currentFaceIndex = info.faceIndex

    void
    def buildOutEvent(self, targetElement, addedZeroLength):
        addedZeroLength = False

        targetP = targetElement.cornerPoint()
        targetFace = targetElement.faceCrossed(0)
        tLine lineOut(_centreP, targetP)
        traversal: "cEdgesTraversal" = None
        info: "cElementCollisionInfo" = None
        GetTraversalOut(_lookup, _elementReferencedFlags, targetFace, lineOut, traversal, info)

        buildAroundToEndOf(*targetElement.getPrev())

        elementOut = cCircuitElement
        elementOut.init(lineOut, traversal)
        _circuitBuilder.addNewElement(elementOut)

        if info.atCorner:
            if lineOut.side(info.element.refLine()) != SIDE_LEFT:
                if lineOut.side(info.element.getPrev().refLine()) != SIDE_LEFT:
                    # goes directly into a DIRECTION_BACK corner
                    intersectingLine: "tLine" = None
                    info.getIntersectingLine(lineOut, intersectingLine)
                    cEdgesTraversal traversal(info.element.faceCrossed(0))
                    zeroLength = cCircuitElement
                    zeroLength.init(intersectingLine, traversal)
                    _circuitBuilder.addNewElement(zeroLength)
                    addedZeroLength = True
                else:
                    _currentElement = info.element.getPrev()
                    _currentFaceIndex = _currentElement.facesCrossed() - 1
                    return
        _currentElement = info.element
        _currentFaceIndex = info.faceIndex

    void
    def buildInEvent(self, targetElement):
        targetP = targetElement.cornerPoint()
        targetFace = targetElement.faceCrossed(0)
        tLine lineOut(_centreP, targetP)
        traversal: "cEdgesTraversal" = None
        info: "cElementCollisionInfo" = None
        getTraversalIn(_lookup, _elementReferencedFlags, targetFace, lineOut, traversal, info)

        if info.atCorner:
            beforeCorner = info.element.getPrev()
            if lineOut.side(beforeCorner.refLine()) == SIDE_LEFT:
                buildAroundTo(*beforeCorner, beforeCorner.facesCrossed() - 1)
            else:
                # special case required for concave corners
                buildAroundTo(*info.element, info.faceIndex)
        else:
            buildAroundTo(*info.element, info.faceIndex)

        elementIn = cCircuitElement
        elementIn.init(lineOut.reversed(), traversal)
        _circuitBuilder.addNewElement(elementIn)

        _currentElement = targetElement
        _currentFaceIndex = 0
    void
    def buildToCloseAndTakeResult(self, result):
        buildAroundTo(*_closingElement, _closingFaceIndex)
        _circuitBuilder.closeAndTakeResult(result)

    # =================== stuff to strip targets at an event

    void: "static" = None
    stripAllAtEvent(const tPoint& cornerP, tTargetList& targets)
        eventZone = targets.back().first
        eventOffset = targets.back().second.cornerPoint()
        eventOffset -= cornerP
        while 1:
            targets.pop_back()
            if targets.empty():
                break
            if targets.back().first != eventZone:
                break
            targetOffset = targets.back().second.cornerPoint()
            targetOffset -= cornerP
            if eventOffset.side(targetOffset) != SIDE_CENTRE:
                break
    void: "static" = None
    stripAllButOneAtEvent(const tPoint& cornerP, tTargetList& targets)
        eventZone = targets.back().first
        eventOffset = targets.back().second.cornerPoint()
        eventOffset -= cornerP
        last_popped: "tTarget" = None
        while 1:
            last_popped = targets.back()
            targets.pop_back()
            if targets.empty():
                break
            if targets.back().first != eventZone:
                break
            targetOffset = targets.back().second.cornerPoint()
            targetOffset -= cornerP
            if eventOffset.side(targetOffset) != SIDE_CENTRE:
                break
        targets.push_back(last_popped)

    # =================== cRightSilhouetteQueue

    class cRightSilhouetteQueue:
        self._centreP: "tPoint" = None
        list _queue
        self._lineToNext: "tLine" = None
        self._lineToNextValid: "bool" = None

        # public:  (we are all consenting adults here)

        def __init__(self, centreP): ...

        def add(self, cCircuitElement) -> None: ...
        def add_360(self, cCircuitElement) -> None: ...
        def empty(self) -> "bool":
            return _queue.empty()
        def next(self) -> "cCircuitElement":
            assertD(not _queue.empty())
            return _queue.back()
        def refLineToNext(self) -> "tLine":
            if not _lineToNextValid:
                _lineToNext = tLine(_centreP, _queue.back().cornerPoint())
                _lineToNextValid = True
            return _lineToNext
        def popNext(self) -> None:
            assertD(not _queue.empty())
            _queue.pop_back()
            _lineToNextValid = False


    def __init__(self, centreP):
        _centreP(centreP)

    void
    def add(self, toAdd):
        toAddAngle = toAdd.cornerPoint() - _centreP
        list.iterator i = _queue.begin()
        while i != _queue.end():
            existingAngle = (*i).cornerPoint() - _centreP
            side = existingAngle.side(toAddAngle)
            if side == SIDE_LEFT:
                _queue.insert(i, toAdd)
                return
            if side == SIDE_CENTRE:
                tSigned32 existingLength, toAddLength
                if existingAngle.getX():
                    existingLength = existingAngle.getX()
                    toAddLength = toAddAngle.getX()
                else:
                    existingLength = existingAngle.getY()
                    toAddLength = toAddAngle.getY()
                if existingLength < 0:
                    existingLength = -existingLength
                    toAddLength = -toAddLength
                assertD(existingLength > 0)
                assertD(toAddLength > 0)
                if existingLength < toAddLength:
                    # this silhouette is exactly behind one already in the queue
                    return
                if existingLength > toAddLength:
                    # this silhouette is exactly in front of one already in the queue
                    # replace the existing entry
                    *i = toAdd
                    return
                # two silhouettes at exactly the same point
                # compare angles of circuit after
                lSide = (*i).refLine().side(toAdd.refLine())
                assertD(lSide != SIDE_CENTRE)
                if lSide == SIDE_RIGHT:
                    *i = toAdd
                return
            i += 1
        _queue.push_back(toAdd)
        _lineToNextValid = False

    void
    def add_360(self, toAdd):
        toAddAngle = toAdd.cornerPoint() - _centreP
        list.iterator i = _queue.begin()
        while i != _queue.end():
            existingAngle = (*i).cornerPoint() - _centreP

            base = tPoint(0,1,1)
            side = Side_Directions_BaseAtEnd(base, existingAngle, toAddAngle)

            if side == SIDE_LEFT:
                _queue.insert(i, toAdd)
                return
            if side == SIDE_CENTRE:
                tSigned32 existingLength, toAddLength
                if existingAngle.getX():
                    existingLength = existingAngle.getX()
                    toAddLength = toAddAngle.getX()
                else:
                    existingLength = existingAngle.getY()
                    toAddLength = toAddAngle.getY()
                if existingLength < 0:
                    existingLength = -existingLength
                    toAddLength = -toAddLength
                assertD(existingLength > 0)
                assertD(toAddLength > 0)
                if existingLength < toAddLength:
                    # this silhouette is exactly behind one already in the queue
                    return
                if existingLength > toAddLength:
                    # this silhouette is exactly in front of one already in the queue
                    # replace the existing entry
                    *i = toAdd
                    return
                # two silhouettes at exactly the same point
                # compare angles of circuit after
                lSide = (*i).refLine().side(toAdd.refLine())
                assertD(lSide != SIDE_CENTRE)
                if lSide == SIDE_RIGHT:
                    *i = toAdd
                return
            i += 1
        _queue.push_back(toAdd)
        _lineToNextValid = False

    void
    def AddTargetsInFace(corner, axisBefore, axisAfter, zone, cornerLookup, f, queue):
        i: "size_t" = None
        for i in range(0, cornerLookup.size()):
            targetEl = cornerLookup[i].element
            targetP = targetEl.cornerPoint()
            targetZone = ZoneFor(axisBefore, axisAfter, targetP - corner.p)
            if targetZone != zone:
                continue
            zoneFromTarget = ZoneFor(targetEl.getPrev().refLine(), targetEl.refLine(), corner.p)
            if zoneFromTarget != SZ_RIGHTSILHOUETTE:
                continue
            exits: "bool" = None
            endF: "tFace" = None
            tLine testLine(corner.p, targetP)
            exits = TestTraversalToXY(corner.f, testLine, endF)
            if exits:
                continue
            if endF != targetEl.faceCrossed(0):
                continue
            queue.add(targetEl)

    bool: "static" = None
    def SilhouetteIsBeforeMarkerEnd(marker, lineToSilhouette):
        element = marker.element()

        faceIndex = marker.index()
        if faceIndex + 1 == element.facesCrossed():
            if lineToSilhouette.side(element.getNext().refLine().start()) == SIDE_CENTRE and lineToSilhouette.direction(element.getNext().refLine()) == DIRECTION_BACK:
                # special case for when the next element turns directly towards the centre,
                # and the line to silhouette goes exactly through the corner
                return True
            end: "tIntersection" = None
            element.getNext().getIntersectionForCornerAtStart(end)
            return lineToSilhouette.side(end) == SIDE_LEFT

        e = element.edgeCrossed(faceIndex)
        tIntersection end(element.refLine(), GetEdgeLine(e))
        side = lineToSilhouette.side(end)
        if EdgeHasPriority_SI(e) and side == SIDE_CENTRE:
            return True
        return side == SIDE_LEFT

    bool: "static" = None
    def SilhouetteIsAtOrAfterMarkerStart(marker, lineToSilhouette):
        element = marker.element()
        faceIndex = marker.index()
        start: "tIntersection" = None
        inclusive: "bool" = None
        if faceIndex == 0:
            element.getIntersectionForCornerAtStart(start)
            inclusive = True
        else:
            e = element.edgeCrossed(faceIndex - 1)
            start = tIntersection(element.refLine(), GetEdgeLine(e))
            inclusive = EdgeHasPriority_SI(e.twin())
        side = lineToSilhouette.side(start)
        if inclusive and side == SIDE_CENTRE:
            return True
        return side == SIDE_RIGHT

    void
    build_Common( const list >& cornerLookup, const cInternalPosition& cornerIP, const tPoint& axisBefore, const tPoint& axisAfter, eSilhouetteZone zone, cFlagVector& facesReferenced, cBuilder& builder, cRightSilhouetteQueue& queue, cMeshCut& result )
        centreP = cornerIP.p

        closing = builder.getClosingPosition()
        current = builder.getCurrentPosition()
        # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
        loopCheck = current
        # #endif

        if True:  # scoped block (python does not have those, so here is an if)
            f = current.face()
            if not facesReferenced[f.index()]:
                facesReferenced.set(f.index())
                AddTargetsInFace(cornerIP, axisBefore, axisAfter, zone, cornerLookup[f.index()], f.index(), queue )

        justBuiltOut = False
        justBuiltOutLine: "tLine" = None

        while 1:
            if current == closing:
                if queue.empty():
                    break
                if closing.line().side(centreP) == SIDE_CENTRE:
                    # special case where there may be queue entries left past the end
                    break

            if not queue.empty() and current.line().side(centreP) == SIDE_LEFT and SilhouetteIsBeforeMarkerEnd(current, queue.refLineToNext()):
                skip = False

                #...... TODO optimise so that no intersections are involved here
                if current.line().side(queue.next().cornerPoint()) == SIDE_RIGHT:
                    # silhouette is behind the marker circuit, skip
                    skip = True
                else:
                    if justBuiltOut:
                        if justBuiltOutLine.side(queue.refLineToNext()) == SIDE_RIGHT:
                            skip = True
                else:
                    if not SilhouetteIsAtOrAfterMarkerStart(current, queue.refLineToNext()):
                        # silhouette is behind circuit traced out already, skip
                        skip = True

                if skip:
                    queue.popNext()
                else:
                    # a build in event occurs
                    builder.buildInEvent(*queue.next())
                    queue.popNext()

                    added = builder.refLastAdded()
                    i: "tSigned32" = None
                    for i in range(0, added.facesCrossed()):
                        f = added.faceCrossed(i)
                        if not facesReferenced[f.index()]:
                            facesReferenced.set(f.index())
                            AddTargetsInFace(cornerIP, axisBefore, axisAfter, zone, cornerLookup[f.index()], f.index(), queue )

                    current = builder.getCurrentPosition()
                    # #ifdef ASSERTIONS_ON
                    loopCheck = current
                    # #endif
                    justBuiltOut = False
            else:
                # advance marker along current circuit

                assertD(current != closing)

                current += 1
                assertD(current != loopCheck)
                justBuiltOut = False

                if current.atConvexCorner():
                    markerP = current.cornerPoint()
                    markerElement = current.element()
                    zoneFromMarker = ZoneFor(markerElement.getPrev().refLine(), markerElement.refLine(), centreP)
                    assertD(zoneFromMarker != SZ_RIGHTSILHOUETTE)
                    if zoneFromMarker == SZ_LEFTSILHOUETTE:
                        # a build out event occurs
                        justBuiltOut = True
                        justBuiltOutLine = tLine(centreP, markerP)

                        addedZeroLength: "bool" = None
                        builder.buildOutEvent(*markerElement, addedZeroLength)
                        added = addedZeroLength ? *builder.refLastAdded().getPrev() : builder.refLastAdded()

                        i: "tSigned32" = None
                        for i in range(0, added.facesCrossed()):
                            f = added.faceCrossed(i)
                            if not facesReferenced[f.index()]:
                                facesReferenced.set(f.index())
                                AddTargetsInFace(cornerIP, axisBefore, axisAfter, zone, cornerLookup[f.index()], f.index(), queue )

                        current = builder.getCurrentPosition()
                        # #ifdef ASSERTIONS_ON
                        loopCheck = current
                        # #endif
                        continue

                f = current.face()
                if not facesReferenced[f.index()]:
                    facesReferenced.set(f.index())
                    AddTargetsInFace(cornerIP, axisBefore, axisAfter, zone, cornerLookup[f.index()], f.index(), queue )

        builder.buildToCloseAndTakeResult(result)
        result.markZeroLengthSections()



    void
    build(const list >& lookup, cFlagVector& elementReferencedFlags, const list >& cornerLookup, const cCircuitElement& corner, eSilhouetteZone zone, cFlagVector& facesReferenced, cMeshCut& result )
        cInternalPosition cornerIP(corner.faceCrossed(0), corner.cornerPoint())
        axisBefore = corner.getPrev().refLine().axis()
        axisAfter = corner.refLine().axis()
        cBuilder builder(lookup, elementReferencedFlags, corner, zone)
        cRightSilhouetteQueue queue(cornerIP.p)
        facesReferenced.clear()
        if zone == SZ_LEFTSILHOUETTE:
            added = builder.refLastAdded()
            i: "tSigned32" = None
            for i in range(0, added.facesCrossed()):
                f = added.faceCrossed(i)
                if not facesReferenced[f.index()]:
                    facesReferenced.set(f.index())
                    AddTargetsInFace(cornerIP, axisBefore, axisAfter, zone, cornerLookup[f.index()], f.index(), queue )
        build_Common(cornerLookup, cornerIP, axisBefore, axisAfter, zone, facesReferenced, builder, queue, result)


    void
    build_Unanchored(const list >& lookup, cFlagVector& elementReferencedFlags, const list >& cornerLookup, const cInternalPosition& centre, const tPoint& axisBefore, const tPoint& axisAfter, eSilhouetteZone zone, cFlagVector& facesReferenced, cMeshCut& result )
        tPoint vectorLeft, vectorRight
        if zone == SZ_RIGHTSILHOUETTE:
            vectorLeft = axisBefore
            vectorRight = axisAfter
        else:
            assertD(zone == SZ_LEFTSILHOUETTE)
            vectorLeft = -axisBefore
            vectorRight = -axisAfter
        if BiasTakesBuildOutVectorInsideObstructedSpace(lookup, centre, vectorLeft, SIDE_RIGHT) or BiasTakesBuildOutVectorInsideObstructedSpace(lookup, centre, vectorRight, SIDE_LEFT):
            assertD(result.getStartElement() == 0)
            return
        cBuilder builder(lookup, elementReferencedFlags, centre, vectorLeft, vectorRight)
        cRightSilhouetteQueue queue(centre.p)
        facesReferenced.clear()
        added = builder.refLastAdded()
        i: "tSigned32" = None
        for i in range(0, added.facesCrossed()):
            f = added.faceCrossed(i)
            if not facesReferenced[f.index()]:
                facesReferenced.set(f.index())
                AddTargetsInFace(centre, axisBefore, axisAfter, zone, cornerLookup[f.index()], f.index(), queue )
        build_Common(cornerLookup, centre, vectorLeft, vectorRight, zone, facesReferenced, builder, queue, result)

    void
    def AddTargetsInFace_360(cornerF, cornerP, cornerLookup, f, queue):
        i: "size_t" = None
        for i in range(0, cornerLookup.size()):
            targetEl = cornerLookup[i].element

            #... could store point and face with the lookup
            #... or get by index from another lookup

            targetP = targetEl.cornerPoint()

            zoneFromTarget = ZoneFor(targetEl.getPrev().refLine(), targetEl.refLine(), cornerP)
            if zoneFromTarget != SZ_RIGHTSILHOUETTE:
                continue

            exits: "bool" = None
            endF: "tFace" = None
            tLine testLine(cornerP, targetP)
            exits = TestTraversalToXY(cornerF, testLine, endF)
            if exits:
                continue
            if endF != targetEl.faceCrossed(0):
                continue

            queue.add_360(targetEl)

    bool
    def MarkerCrossesZero(baseLine, marker, justBuiltOut, justBuiltOutLine):
        end: "tIntersection" = None
            inclusive: "bool" = None
            end = marker.end(inclusive)
        endDirection = baseLine.direction(end)

        # check if the marker crosses out of the range
        if endDirection == DIRECTION_FORWARD or endDirection == DIRECTION_LEFT:
            start: "tIntersection" = None
            if justBuiltOut:
                start = tIntersection(marker.line(), justBuiltOutLine)
            else:
                inclusive: "bool" = None
                start = marker.start(inclusive)
            startDirection = baseLine.direction(start)
            if startDirection == DIRECTION_BACK or startDirection == DIRECTION_RIGHT:
                return True

        return False

    bool: "static" = None
    def SilhouetteIsBeforeMarkerEnd_360(baseLine, marker, lineToSilhouette):
        element = marker.element()
        faceIndex = marker.index()
        if faceIndex + 1 == element.facesCrossed():
            if lineToSilhouette.side(element.getNext().refLine().start()) == SIDE_CENTRE and lineToSilhouette.direction(element.getNext().refLine()) == DIRECTION_BACK:
                # special case for when the next element turns directly towards the centre,
                # and the line to silhouette goes exactly through the corner
                return True

        end: "tIntersection" = None
        inclusive: "bool" = None
        end = marker.end(inclusive)

        if faceIndex + 1 == element.facesCrossed():
            # bugfix - if the end is a left silhouette corner then it needs to be non-inclusive
            # might as well always assign corners to the next element then
            inclusive = False

        endDirection = baseLine.direction(end)

        silhouetteDirection = baseLine.direction(lineToSilhouette.end())
        if endDirection == silhouetteDirection:
            side = lineToSilhouette.side(end)
            return side == SIDE_LEFT or (inclusive and side == SIDE_CENTRE)
        else:
            return Side_Directions_BaseAtEnd(endDirection, silhouetteDirection) == SIDE_RIGHT

    bool: "static" = None
    def SilhouetteIsAtOrAfterMarkerStart_360(baseLine, marker, lineToSilhouette):
        inclusive: "bool" = None
        start = marker.start(inclusive)

        startDirection = baseLine.direction(start)
        silhouetteDirection = baseLine.direction(lineToSilhouette.end())
        if startDirection == silhouetteDirection:
            side = lineToSilhouette.side(start)
            return side == SIDE_RIGHT or (inclusive and side == SIDE_CENTRE)
        else:
            return Side_Directions_BaseAtEnd(startDirection, silhouetteDirection) == SIDE_LEFT

    void
    build_360(const list >& lookup, cFlagVector& elementReferencedFlags, const list >& cornerLookup, const cInternalPosition& centre, cFlagVector& facesReferenced, cMeshCut& result )
        centreFace = centre.f
        centreP = centre.p
        facesReferenced.clear()
        cRightSilhouetteQueue queue(centreP)

        # traverse out

        startFace = centreFace
        info: "cElementCollisionInfo" = None

            tLine lineOut(centreP, centreP + tPoint(0, 1, 1))
            traversal: "cEdgesTraversal" = None
            GetTraversalOut(lookup, elementReferencedFlags, centreFace, lineOut, traversal, info)

            i: "tSigned32" = None
            for i in range(0, traversal.facesCrossed()):
                f = traversal.faceCrossed(i)
                if not facesReferenced[f.index()]:
                    facesReferenced.set(f.index())
                    AddTargetsInFace_360(centreFace, centreP, cornerLookup[f.index()], f.index(), queue )

        # build around

        builder: "cCircuitBuilder" = None

        cMarker start(info)
        cMarker closing(start)
        loopCheck: "cMarker" = None
        loopCheck.setInvalid()

        leftClosingMarker = False
        justBuiltOut = True
        tLine justBuiltOutLine(centreP, centreP + tPoint(0, 1, 1))

        tLine baseLine(centreP, centreP + tPoint(0, 1, 1))

        cMarker i(start)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not queue.empty() and i.line().side(centreP) == SIDE_LEFT and ( MarkerCrossesZero(baseLine, i, justBuiltOut, justBuiltOutLine) or SilhouetteIsBeforeMarkerEnd_360(baseLine, i, queue.refLineToNext()) ):
                skip = False

                #...... TODO optimise so that no intersections are involved here
                if i.line().side(queue.next().cornerPoint()) == SIDE_RIGHT:
                    # silhouette is behind the marker circuit, skip
                    skip = True
                else:
                    if justBuiltOut:
                        side = Side_Directions_BaseAtEnd(baseLine.axis(), justBuiltOutLine.axis(), queue.refLineToNext().axis())

                        if side == SIDE_RIGHT:
                            skip = True
                else:
                    if not SilhouetteIsAtOrAfterMarkerStart_360(baseLine, i, queue.refLineToNext()):
                        # silhouette is behind circuit traced out already, skip
                        skip = True

                if skip:
                    queue.popNext()
                else:
                    # a build in event occurs

                    #                builder.buildInEvent(*queue.next());

                    targetElement = *queue.next()
                    queue.popNext()

                    targetP = targetElement.cornerPoint()
                    targetFace = targetElement.faceCrossed(0)
                    tLine lineOut(centreP, targetP)
                    traversal: "cEdgesTraversal" = None
                    info: "cElementCollisionInfo" = None
                    getTraversalIn(lookup, elementReferencedFlags, targetFace, lineOut, traversal, info)

                    cMarker intersected(info)
                    if info.atCorner:
                        beforeCorner = info.element.getPrev()
                        if lineOut.side(beforeCorner.refLine()) == SIDE_LEFT:
                            intersected -= 1

                    builder.buildAround(start, i)

                        added = cCircuitElement
                        added.init(lineOut.reversed(), traversal)

                        j: "tSigned32" = None
                        for j in range(1, added.facesCrossed()):
                            f = added.faceCrossed(j)
                            if not facesReferenced[f.index()]:
                                facesReferenced.set(f.index())
                                AddTargetsInFace_360( centreFace, centreP, cornerLookup[f.index()], f.index(), queue )

                        builder.addNewElement(added)

                    start = cMarker(targetElement, 0)
                    loopCheck = start
                    i = start
                    justBuiltOut = False
                    leftClosingMarker = True
            else:
                # advance marker along current circuit

                if True:  # scoped block (python does not have those, so here is an if)
                    faceBefore = i.face()
                    i += 1
                    f = i.face()
                    if f != faceBefore and not facesReferenced[f.index()]:
                        facesReferenced.set(f.index())
                        AddTargetsInFace_360( centreFace, centreP, cornerLookup[f.index()], f.index(), queue )

                assertD(i != loopCheck)
                justBuiltOut = False
                leftClosingMarker = True

                if i.atConvexCorner():
                    markerElement = i.element()
                    markerP = markerElement.cornerPoint()
                    zoneFromMarker = ZoneFor(markerElement.getPrev().refLine(), markerElement.refLine(), centreP)
                    assertD(zoneFromMarker != SZ_RIGHTSILHOUETTE)
                    if zoneFromMarker == SZ_LEFTSILHOUETTE:
                        # a build out event occurs
                        justBuiltOut = True
                        justBuiltOutLine = tLine(centreP, markerP)

                            markerFace = markerElement.faceCrossed(0)
                            tLine lineOut(centreP, markerP)
                            traversal: "cEdgesTraversal" = None
                            info: "cElementCollisionInfo" = None
                            GetTraversalOut(lookup, elementReferencedFlags, markerFace, lineOut, traversal, info)

                            i -= 1
                            builder.buildAround(start, i)

                                added = cCircuitElement
                                added.init(lineOut, traversal)

                                j: "tSigned32" = None
                                for j in range(1, added.facesCrossed()):
                                    f = added.faceCrossed(j)
                                    if not facesReferenced[f.index()]:
                                        facesReferenced.set(f.index())
                                        AddTargetsInFace_360( centreFace, centreP, cornerLookup[f.index()], f.index(), queue )

                                builder.addNewElement(added)

                            start = cMarker(info)
                            if info.atCorner:
                                if lineOut.side(info.element.refLine()) != SIDE_LEFT:
                                    assertD(lineOut.side(info.element.getPrev().refLine()) == SIDE_LEFT)
                                    start -= 1
                            loopCheck = start
                            i = start
        while not leftClosingMarker or i != closing or not queue.empty():

            if loopCheck.valid():
                builder.buildAround(start, i)
                builder.closeAndTakeResult(result)
                result.markZeroLengthSections()
        else:
            # no silhouettes
            # copy single containing cut
            result = cMeshCut(cCircuitElement.copyCircuit(start.element()))
