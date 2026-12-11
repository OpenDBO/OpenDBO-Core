# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/MeshCut.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/MeshCut.cpp` (1837 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from RemapEntry import *  # noqa: F403 (it is fine)
from FacesContainedByBoundary import *  # noqa: F403 (it is fine)
from interface.TranslateToPartitioned import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.ArrangeIntoCircuits import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.iMeshTranslator import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.PositionForPointInFace import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.InfinitessimallyOffset_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.CompareFractions import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.InsideCorner import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.HandleList import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.Containers.ListSort import *  # noqa: F403 (it is fine)
from common.interface.iOutputStream_Operators import *  # noqa: F403 (it is fine)

def __del__(self):
    _affected = False
    cCircuitElement.deleteCircuit(_startElement)

def __init__(self, rhs):
    _affected = False
    _startElement = cCircuitElement.copyCircuit(rhs._startElement)

#void
#cMeshCut::setAgent(tSigned32 agent)
#{
#    assertD(_startElement);
#    cCircuitElement* e = _startElement;
#    do
#    {
#        e->setAgentIndex(agent);
#        e = e->getNext();
#    }
#    while(e != _startElement);
#}

#void
#cMeshCut::operator>>(iSerialiser& serialiser)
#{
#    assertD(_startElement);
#    tSigned32 numberOfElements;
#    if(serialiser.isConstructing())
#    {
#        serialiser.child(numberOfElements);
#        if(numberOfElements == 0)
#        {
#            _startElement = 0;
#        }
#        else
#        {
#            _startElement = new cCircuitElement;
#            serialiser.child(*_startElement);
#            cCircuitElement* e = _startElement;
#            tSigned32 i;
#            for(i = 0; i < numberOfElements; i++)
#            {
#                cCircuitElement* newE = new cCircuitElement;
#                serialiser.child(*newE);
#                cCircuitElement::remapConnection(*e, *newE);
#                e = newW;
#            }
#            cCircuitElement::remapConnection(*e, *_startElement);
#        }
#    }
#    else
#    {
#        tSigned32 numberOfElements = getNumberOfElements();
#        cCircuitElement* e = _startElement;
#        do
#        {
#            serialiser.child(*e);
#            e = e->getNext();
#        }
#        while(e != _startElement);
#    }
#    serialiser.child(_affected);
#}

void
def addToStats(self, stats):
    assertD(_startElement)
    stats._cuts += 1
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        stats._elements += 1
        if e.cornerIsInline():
            stats._inlineCorners += 1
        e = e.getNext()
    while e != _startElement:
        pass  # TODO(snake): port the rest of this
    tSigned32
def countElements(self):
    assertD(_startElement)
    result = 0
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        result += 1
        e = e.getNext()
    while e != _startElement:
        return result
tSigned32
def indexElements(self, startIndex):
    assertD(_startElement)
    currentIndex = startIndex
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e.setIndex(currentIndex += 1)
        e = e.getNext()
    while e != _startElement:
        return currentIndex

void
def changeStartElement(self):
    assertD(isInternalLoop())
    _startElement = _startElement.getNext()

void
def initFromFragment(self, midElement):
    assertD(_startElement == 0)
    assertD(not midElement.enters())
    assertD(midElement.getPrev())
    assertD(midElement.getPrev() != midElement)
    e: "cCircuitElement" = None

    e = midElement.getPrev()
    while e != midElement and not e.enters():
        e = e.getPrev()
    if e == midElement:
        pass  # TODO(snake): port the rest of this
        # circular fragment
    if True:  # scoped block (python does not have those, so here is an if)
        _startElement = midElement
        #        result.checkValid();
        return

    start = e
    e = midElement
    while not e.exits():
        e = e.getNext()
        assertD(e)

    if e.getNext():
        e.unlinkExit()
    if start.getPrev():
        start.unlinkEntry()
    e.connectTo(*start)

    _startElement = start
    #    result.checkValid();

void
def initFromUnlinked(self, start_element):
    assertD(_startElement == 0)
    e = &start_element
    while e.getNext():
        e = e.getNext()
    e.connectTo(start_element)
    _startElement = start_element

void
def initFromFragment(self, first, last):
    if not last:
        initFromFragment(*first)
        return
    _startElement = first

bool
def isInternalLoop(self):
    assertD(_startElement)
    return _startElement.getPrev() and not _startElement.enters()

const cCircuitElement*
def getLeftMostVertex(self):
    assertD(isInternalLoop())
    best = _startElement
    candidate = _startElement.getNext()

    tPoint.tMultipliedDistance bestN, candidateN
    tPoint.tDistance bestD, candidateD

    intersection: "tIntersection" = None
    best.getIntersectionForCornerAtStart(intersection)
    intersection.getXAsFraction(bestN, bestD)

    while candidate != _startElement:
        candidate.getIntersectionForCornerAtStart(intersection)
        intersection.getXAsFraction(candidateN, candidateD)

        if CompareFractions(bestN, bestD, candidateN, candidateD) == -1:
            best = candidate
            bestN = candidateN
            bestD = candidateD
        candidate = candidate.getNext()

    return best

# the element with lowest index starting face is chosen
# then least x in that face
# then least y
# then rightmost vector to next
bool
def lessThanForNormalise(self, e1, e2):
    if e1.faceCrossed(0).index() < e2.faceCrossed(0).index():
        return True
    if e1.faceCrossed(0).index() > e2.faceCrossed(0).index():
        return False

    comparison: "tSigned32" = None

    tPoint.tMultipliedDistance n1, n2
    tPoint.tDistance d1, d2

    intersection1: "tIntersection" = None
    e1.getIntersectionForCornerAtStart(intersection1)
    intersection1.getXAsFraction(n1, d1)

    intersection2: "tIntersection" = None
    e2.getIntersectionForCornerAtStart(intersection2)
    intersection2.getXAsFraction(n2, d2)

    comparison = CompareFractions(n1, d1, n2, d2)
    if comparison == -1:
        return True
    if comparison == 1:
        return False

    intersection1.getYAsFraction(n1, d1)
    intersection2.getYAsFraction(n2, d2)
    comparison = CompareFractions(n1, d1, n2, d2)
    if comparison == -1:
        return True
    if comparison == 1:
        return False

    side = e1.refLine().side(e2.refLine())
    assertD(side != SIDE_CENTRE)
    return side == SIDE_RIGHT

tSigned32
def compareEntryOrExitEdges(self, lhs, rhs):
    if rhs.index() < lhs.index():
        return -1
    if rhs.index() > lhs.index():
        return 1
    return 0

tSigned32
def compareIntersections(self, lhs, rhs):
    tPoint.tMultipliedDistance n1, n2
    tPoint.tDistance d1, d2

    lhs.getXAsFraction(n1, d1)
    rhs.getXAsFraction(n2, d2)

    comparison = CompareFractions(n1, d1, n2, d2)
    if comparison != 0:
        return comparison

    lhs.getYAsFraction(n1, d1)
    rhs.getYAsFraction(n2, d2)
    comparison = CompareFractions(n1, d1, n2, d2)
    return comparison

tSigned32
def compareEntries(self, lhs, rhs):
    tEdge lhs_ee, rhs_ee
    lhs_ee = lhs.entryEdge()
    rhs_ee = rhs.entryEdge()
    comparison = compareEntryOrExitEdges(lhs_ee, rhs_ee)
    if comparison != 0:
        return comparison
    inclusive: "bool" = None
    tIntersection lhs_intersection(lhs.refLine(), lhs.getEntryIntersect(inclusive))
    tIntersection rhs_intersection(rhs.refLine(), lhs.getEntryIntersect(inclusive))
    return compareIntersections(lhs_intersection, rhs_intersection)
tSigned32
def compareCorners(self, lhs, rhs):
    tFace lhs_face, rhs_face
    lhs_face = lhs.faceCrossed(0)
    rhs_face = rhs.faceCrossed(0)
    if lhs_face.index() != rhs_face.index():
        if rhs_face.index() < lhs_face.index():
            return -1
        return 1
    tIntersection lhs_intersection, rhs_intersection
    lhs.getIntersectionForCornerAtStart(lhs_intersection)
    rhs.getIntersectionForCornerAtStart(rhs_intersection)
    return compareIntersections(lhs_intersection, rhs_intersection)
tSigned32
def compareExits(self, lhs, rhs):
    tEdge lhs_ee, rhs_ee
    lhs_ee = lhs.exitEdge()
    rhs_ee = rhs.exitEdge()
    comparison = compareEntryOrExitEdges(lhs_ee, rhs_ee)
    if comparison != 0:
        return comparison
    inclusive: "bool" = None
    tIntersection lhs_intersection(lhs.refLine(), lhs.getExitIntersect(inclusive))
    tIntersection rhs_intersection(rhs.refLine(), lhs.getExitIntersect(inclusive))
    return compareIntersections(lhs_intersection, rhs_intersection)

tSigned32
def getNumberOfElements(self):
    if not _startElement:
        return 0
    result = 0
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        result += 1
        e = e.getNext()
    while e != _startElement:
        return result

bool
def isHole(self):
    leftMost = getLeftMostVertex()

    before = leftMost.getPrev().refLine()
    after = leftMost.refLine()
    return InsideCorner_Vector(before, after, tPoint(-1, 0, 1))

const cMeshCut&
cMeshCut.operator=(const cMeshCut& rhs)
    _startElement = cCircuitElement.copyCircuit(rhs._startElement)
    return *self

bool cMeshCut.operator==(const cMeshCut& rhs) const
    if _startElement==0:
        return rhs._startElement==0
    if rhs._startElement==0:
        return False
    const cCircuitElement *e1,*e2
    e1=_startElement
    e2=rhs._startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if *e1!=*e2:
            return False
        e1=e1.getNext()
        e2=e2.getNext()
    while e1 and e2 and e1!=_startElement and e2!=rhs._startElement:
        if not e1 or not e2:
            return e1 == e2
    return e1==_startElement and e2==rhs._startElement

# internal cuts come after non internal cuts
# then compare corners lexographically
tSigned32
def compare(self, lhs, rhs):
    if lhs.isInternalLoop() != rhs.isInternalLoop():
        if rhs.isInternalLoop():
            return 1
        return -1
    if not lhs.getStartElement().getPrev() or not rhs.getStartElement().getPrev():
        if lhs.getStartElement().getPrev():
            return 1
        if rhs.getStartElement().getPrev():
            return -1
    comparison: "tSigned32" = None
    if not lhs.isInternalLoop() and lhs.getStartElement().getPrev():
        comparison = compareEntries(lhs._startElement, rhs._startElement)
        if comparison != 0:
            return comparison
        lhs_e = lhs._startElement
        rhs_e = rhs._startElement
        while lhs_e.getNext() != lhs._startElement and rhs_e.getNext() != rhs._startElement:
            lhs_e = lhs_e.getNext()
            rhs_e = rhs_e.getNext()
            comparison = compareCorners(lhs_e, rhs_e)
            if comparison != 0:
                return comparison
        if lhs_e.getNext() != lhs._startElement:
            # lhs is longer
            return -1
        if rhs_e.getNext() != rhs._startElement:
            # rhs is longer
            return 1
        return compareExits(lhs_e, rhs_e)

    lhs_e = lhs._startElement
    rhs_e = rhs._startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        comparison = compareCorners(lhs_e, rhs_e)
        if comparison != 0:
            return comparison
        lhs_e = lhs_e.getNext()
        rhs_e = rhs_e.getNext()
    while lhs_e and rhs_e and lhs_e.getNext() != lhs._startElement and rhs_e.getNext() != rhs._startElement:

        if lhs_e == 0 or rhs_e == 0:
            if lhs_e:
                # lhs is longer
                return -1
            if rhs_e:
                # rhs is longer
                return 1
            return 0

    if lhs_e.getNext() != lhs._startElement:
        # lhs is longer
        return -1
    if rhs_e.getNext() != rhs._startElement:
        # rhs is longer
        return 1
    return 0

tEdge
def entryEdge(self):
    assertD(_startElement)
    return _startElement.entryEdge()
tEdge
def exitEdge(self):
    assertD(_startElement)
    return _startElement.getPrev().exitEdge()

tFace
def entersFrom(self):
    assertD(_startElement)
    return _startElement.externalFaceForEntry()

tFace
def exitsTo(self):
    assertD(_startElement)
    return _startElement.getPrev().externalFaceForExit()

tFace
def startFace(self):
    assertD(_startElement)
    return _startElement.faceCrossed(0)

const tLine&
def refEntryLine(self):
    assertD(not isInternalLoop())
    return _startElement.refLine()
const tLine&
def refExitLine(self):
    assertD(not isInternalLoop())
    return _startElement.getPrev().refLine()

void
def invert(self):
    list elements
    assertD(_startElement)
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        elements.push_back(e)
        e = e.getNext()
    while e != _startElement:
        i: "size_t" = None
    for i in range(0, elements.size()):
        elements[i].reverse()
    # this ensures that start element remains at the entry for non internal cuts
    _startElement = _startElement.getNext()

void
def remap(self, translator):
    e = _startElement
    if not e.enters():
        intersection: "tIntersection" = None
        _startElement.getIntersectionForCornerAtStart(intersection)
        cIntersection_PointLike p(intersection)
        el = ElementForPointInOverlappingFace<tMesh, tIntersection>(_startElement.faceCrossed(0), intersection)
        remappedEl = translator.translate(el, p)
        startFace = TranslateToOwned_SI(remappedEl, p)
        checkStartFace = startFace
        assertD(not startFace.isExternal())
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            e.remakeTraversal(startFace)
            startFace = e.lastFaceCrossed()
            e = e.getNext()
        while e and e != _startElement:
            pass  # TODO(snake): port the rest of this
        else:
            entry = e.entryEdge()
            remappedEntry: "tEdge" = None
            RemapEntry(translator, entry, e.refLine(), remappedEntry)
            e.remakeTraversal(remappedEntry)
            while not e.exits() and e.getNext():
                startFace = e.lastFaceCrossed()
                e = e.getNext()
                e.remakeTraversal(startFace)

void
def normalise(self):
    if not isInternalLoop():
        return
    best = _startElement
    candidate = _startElement.getNext()
    while candidate and candidate != _startElement:
        if lessThanForNormalise(best, candidate):
            best = candidate
        candidate = candidate.getNext()
    _startElement = best

void
def normaliseLines(self):
    assertD(isInternalLoop())
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e.normaliseLine()
        e = e.getNext()
    while e != _startElement:
        pass  # TODO(snake): port the rest of this

    bool
def isSmallConvex(self, fcbb, maximumCircumference):
    if not isInternalLoop():
        return False
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e.getPrev().refLine().side(e.refLine()) != SIDE_RIGHT:
            return False
        e = e.getNext()
    while e != _startElement:
        spinCount = 0
        baseAxis = e.refLine().axis()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            UpdateSpinCount(baseAxis, spinCount, e.getNext().refLine().axis())
            e = e.getNext()
        while e != _startElement:
            if spinCount != 2:
                assertD((spinCount & 1) == 0)
                assertD(spinCount > 2)
                return False

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        i: "tSigned32" = None
        for i in range(0, e.edgesCrossed()):
            fcbb.edgeCrossed(e.edgeCrossed(i))
        e = e.getNext()
    while e != _startElement:

        containedFaces: "list" = None
        fcbb.closeAndTakeResult(containedFaces)
        i: "tSigned32" = None
        for i in range(0, SizeL(containedFaces)):
            if containedFaces[i].isExternal():
                return False

    circumference = 0

    intersection: "tIntersection" = None
    e.getIntersectionForCornerAtStart(intersection)
    prevP = intersection.approximatePoint()

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        e = e.getNext()

        intersection: "tIntersection" = None
        e.getIntersectionForCornerAtStart(intersection)
        p = intersection.approximatePoint()
        v = p - prevP
        if v.getRangeUsed() > maximumCircumference:
            return False

        circumference += Length(v)
        if circumference > maximumCircumference:
            return False

        prevP = p
    while e != _startElement:

        return True

bool
def testPointIsOnBoundary(self, f, p):
    assertD(_startElement)
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e.testPointIsOnBoundary(f, p):
            return True
        e = e.getNext()
    while e != _startElement:
        return False

void
def getStartIntersection(self, result):
    assertD(_startElement)
    assertD(isInternalLoop())
    _startElement.getIntersectionForCornerAtStart(result)

tFace
def getStartFace(self):
    assertD(_startElement)
    assertD(isInternalLoop())
    return _startElement.faceCrossed(0)

void
def joinInlineCorners(self):
    assertD(_startElement)

    e = _startElement.getNext()
    lastProcessed = _startElement
    processed: "cCircuitElement" = None
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        processed = e
        e = e.getNext()
        if processed.cornerIsInline():
            if _startElement == processed:
                _startElement = e
            processed.getPrev().join()
    while processed != lastProcessed:

        assertD(not containsInlineCorner())

#void
#cMeshCut::removeZeroLengthSections()
#{
#    assertD(_startElement);
#    cCircuitElement::removeZeroLengthSections(_startElement);
#}

void
def checkNoZeroLengthSections(self):
    assertR(_startElement)
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertR(not e.sectionIsZeroLength())
        e = e.getNext()
    while e != _startElement:
        pass  # TODO(snake): port the rest of this

    void
def markZeroLengthSections(self):
    assertR(_startElement)
    e = _startElement.getNext()
    while 1:
        processed = e
        e = e.getNext()
        if processed.sectionIsZeroLength():
            if processed.prevIsZeroLength() or e.prevIsZeroLength():
                if processed.getNext().getNext() == processed:
                    # collapse singularity
                    cCircuitElement.deleteCircuit(_startElement)
                    _startElement = 0
                    return
                processed.removeAndDelete()
            else:
                processed.markAsZeroLength()
            if processed == _startElement:
                _startElement = e
                break
        if processed == _startElement:
            break

#void
#cMeshCut::convertZeroLengthSectionsToEndIntersects()
#{
#    assertD(isInternalLoop()); // non internal cuts are not currently supported by this method
#    cCircuitElement* e = _startElement->getNext();
#    cCircuitElement* last_processed = _startElement;
#    cCircuitElement* processed;
#    do
#    {
#        processed = e;
#        e = e->getNext();
#
#        if(processed->sectionIsZeroLength())
#        {
#            cCircuitElement* prev = processed->getPrev();
#            assertD(prev->refLine().side(processed->refLine()) != SIDE_CENTRE);
#            if(prev->refLine().side(processed->refLine()) == SIDE_RIGHT)
#            {
#                prev->setEndIntersect(processed->refLine());
#            }
#            else
#            {
#                prev->setEndIntersect(processed->refLine().reversed());
#            }
#
#            cCircuitElement* next = processed->getNext();
#            assertD(prev->refLine().direction(next->refLine()) != DIRECTION_FORWARD);
#
#            processed->remove();
#            if(_startElement == processed)
#            {
#                _startElement = e;
#            }
#            delete processed;
#        }
#    }
#    while(processed != last_processed);
#
#}

void
def InvertCircuits(circuits, result):
    exploded: "tMeshCutSequence" = None
    i: "tMeshCircuits.iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        if CircuitIsInternal(**i):
            (*i).front().invert()
            result.push_back(*i)
        else:
            j: "tMeshCutSequence.iterator" = None
            for j in range((*i).begin(), (*i).end()):
                (*j).invert()
                exploded.push_back(*j)
    ArrangeIntoCircuits(exploded, result)
    circuits.clear()

def RemapCutSequence(sequence, translator) -> None:
    j: "tMeshCutSequence.iterator" = None
    for j in range(sequence.begin(), sequence.end()):
        (*j).remap(translator)
def RemapCircuits(circuits, translator) -> None:
    i: "tMeshCircuits.iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        j: "tMeshCutSequence.iterator" = None
        for j in range((*i).begin(), (*i).end()):
            (*j).remap(translator)

class NormaliseCutSequencePredicate:
    # public:  (we are all consenting adults here)

    def __operator___(self, lhs, rhs) -> "bool":
        return cMeshCut.compare(*lhs, *rhs) == 1

void
def NormaliseCutSequence(sequence):
    i: "tMeshCutSequence.iterator" = None
    for i in range(sequence.begin(), sequence.end()):
        (*i).normalise()
    ListSort(sequence._list, NormaliseCutSequencePredicate())

tSigned32
def CompareCutSequences(lhs, rhs):
    tMeshCutSequence.const_iterator i, j
    i = lhs.begin()
    j = rhs.begin()
    while i != lhs.end() and j != rhs.end():
        comparison = cMeshCut.compare(**i, **j)
        if comparison != 0:
            return comparison
        i += 1
        j += 1
    if i != lhs.end():
        # lhs is longer
        return -1
    if j != lhs.end():
        # rhs is longer
        return 1
    return 0

class NormaliseCircuitsPredicate:
    # public:  (we are all consenting adults here)

    def __operator___(self, lhs, rhs) -> "bool":
        return CompareCutSequences(*lhs, *rhs) == 1

void
def NormaliseCircuits(circuits):
    i: "tMeshCircuits.iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        NormaliseCutSequence(**i)
    ListSort(circuits._list, NormaliseCircuitsPredicate())

void
def NormaliseLinesCutSequence(sequence):
    i: "tMeshCutSequence.iterator" = None
    for i in range(sequence.begin(), sequence.end()):
        (*i).normaliseLines()

void
def NormaliseLinesCircuits(circuits):
    i: "tMeshCircuits.iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        NormaliseLinesCutSequence(**i)

void
def GetIntersectedExternalFaces(facesInMesh, circuits, result):
    list faceAdded(facesInMesh, False)
    i: "tMeshCircuits.iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        j: "tMeshCutSequence.iterator" = None
        for j in range((*i).begin(), (*i).end()):
            if not (*j).isInternalLoop():
                f = (*j).entersFrom()
                if not faceAdded[f.index()]:
                    faceAdded[f.index()] = True
                    result.push_back(f)

cHandle<tMeshCutSequence>
def CopyCutSequence(to_copy):
    result = tMeshCutSequence
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(to_copy.begin(), to_copy.end()):
        result.push_back(cMeshCut(**i))
    return result

cHandle<tMeshCircuits>
def CopyCircuits(to_copy):
    result = tMeshCircuits
    i: "tMeshCircuits.const_iterator" = None
    for i in range(to_copy.begin(), to_copy.end()):
        result.push_back(CopyCutSequence(**i))
    return result

void
def CopyCutSequence(to_copy, appendTo):
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(to_copy.begin(), to_copy.end()):
        appendTo.push_back(cMeshCut(**i))
void
def CopyCircuits(to_copy, appendTo):
    i: "tMeshCircuits.const_iterator" = None
    for i in range(to_copy.begin(), to_copy.end()):
        appendTo.push_back(CopyCutSequence(**i))

bool
def CircuitIsInternal(circuit):
    return circuit._list.size() == 1 and circuit.front().isInternalLoop()

bool
def TestPointIsOnBoundary(circuit, f, p):
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(circuit.begin(), circuit.end()):
        if (*i).testPointIsOnBoundary(f, p):
            return True
    return False

def ConvertLegacyCircuitToCutSequence(circuit_start, sequence) -> None:
    if not cCircuitElement.circuitExits(*circuit_start):
        sequence._list.push_back(cMeshCut(circuit_start))
        return
    e = circuit_start
    while not e.enters():
        e=e.getPrev()
        assertD(e!=circuit_start)  # must enter and exit somewhere to be converted to cuts

    nexte: "cCircuitElement" = None
    e.unlinkEntry()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        start_of_section = e
        while not e.exits():
            e=e.getNext()
            assertD(e)
        nexte=e.getNext()
        if nexte:
            e.unlinkExit()
        e.connectTo(*start_of_section)
        sequence._list.push_back(cMeshCut(start_of_section))
        e=nexte
    while e:
        pass  # TODO(snake): port the rest of this


    def ConvertCutSequenceToLegacyCircuit(sequence) -> "cCircuitElement":
        if sequence._list.empty():
            return 0
        start_element = sequence._list.front().takeCircuit()
        sequence._list.pop_front()

        if sequence._list.empty():
            return start_element

        assertD(start_element.enters())
        end_element = start_element.getPrev()
        end_element.unlinkExit()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            next_start = sequence._list.front().takeCircuit()
            sequence._list.pop_front()
            assertD(next_start.enters())

            next_end = next_start.getPrev()
            next_end.unlinkExit()
            end_element.connectTo(*next_start)
            end_element = next_end
        while not sequence._list.empty():
            end_element.connectTo(*start_element)
        return start_element

#cHandle<tMeshCutSequence>
#ConvertLegacyCircuitToCutSequence(std::list<cCircuit>& legacy)
#{
#    cHandle<tMeshCutSequence> result = new tMeshCutSequence;
#
#    while(!legacy.empty())
#    {
#        result->push_back(new cMeshCut(legacy.front().getCircuit()));
#        legacy.pop_front();
#    }
#
#    return result;
#}

#void
#ConvertCutSequenceToLegacyCircuit(tMeshCutSequence& sequence,
#                                       std::list<cCircuit>& result)
#{
#    tMeshCutSequence::const_iterator i;
#    for(i = sequence.begin(); i != sequence.end(); ++i)
#    {
#        result.push_back(cCircuit());
#        (*i)->takeCircuit(result.back());
#    }
#    sequence.clear();
#}

bool
def containsInlineCorner(self):
    assertD(_startElement)
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e.cornerIsInline():
            return True
        e = e.getNext()
    while e and e != _startElement:
        return False

bool
def CircuitIsSmallConvex(fcbb, circuit, maximumCircumference):
    return circuit._list.size() == 1 and circuit.front().isSmallConvex(fcbb, maximumCircumference)

void
def SplitSmallConvex(edgesInMesh, circuits, maximumCircumference, appendTo):
    cFacesContainedByBoundary fcbb(edgesInMesh)
    i: "tMeshCircuits.iterator" = None
    while True:  # was: for(i = circuits.begin(); i != circuits.end();)  TODO(snake): figure out what this loop does
        if CircuitIsSmallConvex(fcbb, **i, maximumCircumference):
            appendTo.push_back(*i)
            i = circuits._list.erase(i)
        else:
            i += 1

bool
def validateLinks(self):
    assertD(_startElement)
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not e.getNext():
            Error("NonFatal","cMeshCut::validateLinks(): Link is not set. Validation fails.")
            return False
        if e.getNext().getPrev() != e:
            Error("NonFatal","cMeshCut::validateLinks(): Links are inconsistent. Validation fails.")
            return False
        e = e.getNext()
    while e != _startElement:

        return True

bool
def validate(self):
    assertD(_startElement)
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not e.isValid_SI():
            return False
        e = e.getNext()
    while e and e != _startElement:

        e = _startElement
    while e.getNext() and e.getNext() != _startElement:
        if e.exits() or e.getNext().enters():
            Error("NonFatal","cMeshCut::validate(): Exit found mid cut. Validation fails.")
            return False
        e = e.getNext()

    #    if(_startElement->enters())
    #    {
    #        if(!_startElement->getPrev()->exits())
    #        {
    #            Error("NonFatal","cMeshCut::validate(): Enters at start but doesn't exit at end. Validation fails.");
    #            return false;
    #        }
    #    }
    #    else
    #    {
    #        if(_startElement->getPrev()->exits())
    #        {
    #            Error("NonFatal","cMeshCut::validate(): Exits at end but doesn't enter at start. Validation fails.");
    #            return false;
    #        }
    #    }

    # inline corners are not normally permitted
    e = _startElement
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not e.exits() and e.getNext():
            eDirection direction =
            e.refLine().direction(e.getNext().refLine())
            if direction == DIRECTION_FORWARD:
                Error("NonFatal","cMeshCut::validate(): Corner is inline. Validation fails.")
                return False
        e = e.getNext()
    while e and e != _startElement:

        return True

bool
def toNextElement(self, e):
    e = e.getNext()
    if e == _startElement:
        e = 0
        return False
    return True

tFace
def remappedEntryFace(self, translator):
    entry = entryEdge()
    entryOnPartitioned: "tEdge" = None
    e = getStartElement()
    RemapEntry(translator, entry, e.refLine(), entryOnPartitioned)
    return entryOnPartitioned.face()

tFace
def remappedStartFace(self, translator):
    f = getStartFace()
    intersection: "tIntersection" = None
    getStartIntersection(intersection)
    cIntersection_PointLike ipl(intersection)
    return TranslateToPartitioned(translator, f, ipl)

tFace
def iterateOverFacesCrossed(self, e, faceIndex):
    result = e.faceCrossed(faceIndex)
    faceIndex += 1
    if faceIndex == e.facesCrossed():
        faceIndex = 0
        e = e.getNext()
        if e == _startElement:
            e = 0
    return result

void
def JoinInlineCorners(cuts):
    i: "tMeshCutSequence.iterator" = None
    for i in range(cuts._list.begin(), cuts._list.end()):
        (*i).joinInlineCorners()

bool
def CutSequenceContainsInlineCorner(cuts):
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(cuts._list.begin(), cuts._list.end()):
        if (*i).containsInlineCorner():
            return True
    return False
bool
def CircuitsContainInlineCorner(circuits):
    i: "tMeshCircuits.const_iterator" = None
    for i in range(circuits._list.begin(), circuits._list.end()):
        if CutSequenceContainsInlineCorner(**i):
            return True
    return False


bool
def ValidateCuts(cuts):
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(cuts._list.begin(), cuts._list.end()):
        if not (*i).getStartElement():
            Error("NonFatal","ValidateCuts(): Cut has no elements. Validation fails.")
            return False

        if not (*i).validateLinks():
            return False
        if not (*i).validate():
            return False
    return True

bool
def ValidateCircuitPart(circuit):
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(circuit._list.begin(), circuit._list.end()):
        if not (*i).getStartElement():
            Error("NonFatal","ValidateCircuitPart(): Cut has no elements. Validation fails.")
            return False

        if not (*i).validateLinks():
            return False
        if not (*i).validate():
            return False

        if circuit._list.size() > 1 and (*i).isInternalLoop():
            Error("NonFatal","ValidateCircuitPart(): Circuit with more than one cut contains an internal cut. Validation fails.")
            return False
    return True

bool
def ValidateCircuit(circuit):
    if circuit._list.empty():
        Error("NonFatal","ValidateCircuit(): Circuit contains no cuts. Validation fails.")
        return False
    if not ValidateCircuitPart(circuit):
        return False
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(circuit._list.begin(), circuit._list.end()):
        if not (*i).isInternalLoop():
            next_i = i
            next_i += 1
            if next_i == circuit._list.end():
                next_i = circuit._list.begin()
            if (*i).exitsTo() != (*next_i).entersFrom():
                Error("NonFatal","ValidateCircuit(): Faces do not agree for exit and entry. Validation fails.")
                return False
    return True

def ValidateCircuits(circuits) -> "bool":
    i: "tMeshCircuits.const_iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        if not ValidateCircuit(**i):
            return False
    return True

bool
def CutSequenceContainsAnExternalFace(sequence):
    threaded: "list" = None

    # run around the edge of region represented by this cut sequence
    # i.e. along the cuts themselves and along external edges between cut exit and entry
    if True:  # scoped block (python does not have those, so here is an if)
        j: "tMeshCutSequence.const_iterator" = None
        for j in range(sequence.begin(), sequence.end()):
            e = (*j).getStartElement()
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                k: "tSigned32" = None
                for k in range(0, e.facesCrossed()):
                    if k:
                        crossed = e.edgeCrossed(k - 1)
                        if not threaded.empty() and threaded.back() == crossed.twin():
                            threaded.pop_back()
                        else:
                            threaded.push_back(crossed)
                e = e.getNext()
            while e != (*j).getStartElement():

                if e.enters():
                    # sequence is not internal
                    # process external edges between this cut's exit and the next cut's entry
                    nextJ = j
                    nextJ += 1
                    if nextJ == sequence.end():
                        nextJ = sequence.begin()
                    before = e.getPrev()
                    after = (*nextJ).getStartElement()
                    tEdge start, end
                    start = before.exitEdge()
                    end = after.entryEdge()
                    while start != end:
                        start += 1
                        while not start.twin().face().isExternal():
                            crossed = start
                            if not threaded.empty() and threaded.back() == crossed.twin():
                                threaded.pop_back()
                            else:
                                threaded.push_back(crossed)
                            start = start.twin().next()
    return not threaded.empty()

void
def AddSequenceToStats(sequence, stats):
    stats._sequences += 1
    j: "tMeshCutSequence.const_iterator" = None
    for j in range(sequence.begin(), sequence.end()):
        (*j).addToStats(stats)
void
def AddCircuitsToStats(circuits, stats):
    stats._circuits += 1
    j: "tMeshCircuits.const_iterator" = None
    for j in range(circuits.begin(), circuits.end()):
        AddSequenceToStats(**j, stats)
tSigned32
def CountElements(sequence):
    result = 0
    j: "tMeshCutSequence.const_iterator" = None
    for j in range(sequence.begin(), sequence.end()):
        result += (*j).countElements()
    return result
tSigned32
def CountElements(circuits):
    result = 0
    j: "tMeshCircuits.const_iterator" = None
    for j in range(circuits.begin(), circuits.end()):
        result += CountElements(**j)
    return result

tSigned32
def IndexElements(sequence, startIndex):
    currentIndex = startIndex
    j: "tMeshCutSequence.const_iterator" = None
    for j in range(sequence.begin(), sequence.end()):
        currentIndex = (*j).indexElements(currentIndex)
    return currentIndex
tSigned32
def IndexElements(circuits, startIndex):
    currentIndex = startIndex
    j: "tMeshCircuits.const_iterator" = None
    for j in range(circuits.begin(), circuits.end()):
        currentIndex = IndexElements(**j, currentIndex)
    return currentIndex

def ReTraverseElement(element, startF) -> "tFace":
    targetI: "tIntersection" = None
    element.getNext().getIntersectionForCornerAtStart(targetI)
    cIntersection_PointLike target(targetI)
    endF = startF
    edgeCrossed: "tEdge" = None
    while TraverseToTarget_SI<tMesh>(endF, element.refLine(), target, edgeCrossed):
        return endF

void
def GenerateCircuitsCheckSum(circuits, os):
    os << tSigned32(circuits.size())
    i: "tMeshCircuits.const_iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        os << tSigned32((*i).size())
        j: "tMeshCutSequence.const_iterator" = None
        for j in range((*i).begin(), (*i).end()):
            cut = **j

                e = cut.getStartElement()
                faceIndex = 0
                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                    f = cut.iterateOverFacesCrossed(e, faceIndex)
                    os << f.index()
                while e:
                    pass  # TODO(snake): port the rest of this
                e = cut.getStartElement()
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if not e.enters() and e.cornerIsConvex():
                    os << e.cornerPoint().getX()
                    os << e.cornerPoint().getY()
                e = e.getNext()
            while e != cut.getStartElement():
                pass  # TODO(snake): port the rest of this

    def __init__(self, circuits):
        if circuits.empty():
            _el = 0
            return
        _circuits = circuits
        _circuit = circuits.begin()
        assertD(not (*_circuit).empty())
        _cutSequence = &**_circuit
        assertD(not _cutSequence.empty())
        _cut = _cutSequence.begin()
        _startEl = (*_cut).getStartElement()
        assertD(_startEl)
        _el = _startEl

cCircuitsConstIterator&
cCircuitsConstIterator.operator += 1()
    assertD(_el)
    _el = _el.getNext()
    if _el != _startEl:
        return *self
    #    if(!_cutSequence)
    #    {
    #        _el = 0;
    #        return *this;
    #    }
    _cut += 1
    if _cut != _cutSequence.end():
        _startEl = (*_cut).getStartElement()
        assertD(_startEl)
        _el = _startEl
        return *self
    #    if(!_circuits)
    #    {
    #        _el = 0;
    #        return *this;
    #    }
    _circuit += 1
    if _circuit != _circuits.end():
        _cutSequence = &**_circuit
        assertD(not (*_circuit).empty())
        _cut = (*_circuit).begin()
        _startEl = (*_cut).getStartElement()
        assertD(_startEl)
        _el = _startEl
        return *self
    _el = 0
    return *self
