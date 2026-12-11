# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ConnectNewCuts.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ConnectNewCuts.cpp` (1192 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Segfaults have been replaced with AttributeError, which is friendlier.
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
from ConnectNewCuts import *  # noqa: F403 (it is fine)
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from BoundaryCrossings2D import *  # noqa: F403 (it is fine)
from interface.PointIsInsideCircuits import *  # noqa: F403 (it is fine)
from interface.PointCollision import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.InsideCorner import *  # noqa: F403 (it is fine)
from common.Containers.FlagVector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

class eIntersectionType(IntEnum):
    IT_NO_INTERSECTION = auto()
    IT_EXITS = auto()
    IT_ENTERS = auto()
    IT_IMMEDIATE_REENTRY = auto()

eIntersectionType: "static" = None
def GetIntersectionType(beforeBase, afterBase, beforeTest, afterTest):
    sideBefore: "eSide" = None
    if InsideCorner_Vector(beforeBase, afterBase, -beforeTest.axis()):
        sideBefore = SIDE_RIGHT
    elif beforeBase.direction(beforeTest) == DIRECTION_FORWARD:
        sideBefore = SIDE_CENTRE
    else:
        sideBefore = SIDE_LEFT

    sideAfter: "eSide" = None
    if InsideCorner(beforeBase, afterBase, afterTest):
        sideAfter = SIDE_RIGHT
    elif afterBase.direction(afterTest) == DIRECTION_FORWARD:
        sideAfter = SIDE_CENTRE
    else:
        sideAfter = SIDE_LEFT

    if sideBefore == sideAfter:
        if sideBefore == SIDE_RIGHT:
            return IT_IMMEDIATE_REENTRY
        return IT_NO_INTERSECTION
    if sideAfter == SIDE_RIGHT:
        return IT_ENTERS
    if sideBefore == SIDE_RIGHT:
        return IT_EXITS
    return IT_NO_INTERSECTION

# check whether element corner crosses any of the corners on the base circuits
# (to be used after splits have been added for any non corner crossings)
# usually there will be only one entry or exit
# but exit followed by reentry at a single point is possible
void: "static" = None
def GetCornerCrossings(baseCuts, testElement, exitedElement, enteredElement):
    exitedElement = 0
    enteredElement = 0

    if testElement.enters():
        return

    testIntersection: "tIntersection" = None
    testElement.getIntersectionForCornerAtStart(testIntersection)

    f = testElement.faceCrossed(0)


    i: "tMeshCutSequence.iterator" = None
    for i in range(baseCuts.begin(), baseCuts.end()):
        e = (*i).getStartElement()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            baseElement = e
            e = e.getNext()

            if baseElement == testElement:
                continue
            if baseElement.faceCrossed(0) != f:
                continue
            if baseElement.enters():
                continue

            baseIntersection: "tIntersection" = None
            baseElement.getIntersectionForCornerAtStart(baseIntersection)

            if baseIntersection != testIntersection:
                continue

            # this is a crossing if either approach line or depart line go inside the base circuit

            before = baseElement.getPrev().refLine()
            after = baseElement.refLine()

            intersectionType = GetIntersectionType( before, after, testElement.getPrev().refLine(), testElement.refLine() )

            match intersectionType:
                case IT_ENTERS:
                    assertD(not enteredElement)
                enteredElement = baseElement
                break
                case IT_EXITS:
                    assertD(not exitedElement)
                exitedElement = baseElement
                break
                case IT_IMMEDIATE_REENTRY:
                    assertD(not enteredElement)
                enteredElement = baseElement
                assertD(not exitedElement)
                exitedElement = baseElement
                break
        while e != (*i).getStartElement():
            pass  # TODO(snake): port the rest of this

    # this version is only called when checking for self crossing
    void: "static" = None
def GetRedirectsAtCrossings_ExitsOnly(baseCuts, test, crossingElements, exitedElements, enteredElements):
    e = test.getStartElement()

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        exitedElement: "cCircuitElement" = None
        enteredElement: "cCircuitElement" = None

        GetCornerCrossings(baseCuts, *e, exitedElement, enteredElement)

        assertD(not (exitedElement and enteredElement))
        enteredElement = 0
        if exitedElement or enteredElement:
            crossingElements.push_back(e)
            exitedElements.push_back(exitedElement)
            enteredElements.push_back(enteredElement)

        e = e.getNext()
    while e != test.getStartElement():
        pass  # TODO(snake): port the rest of this

    bool: "static" = None
def ElementCrossesCut_NotBothCorners(cut, element, elementAtStart, elementAtEnd, elementFaceIndex, crossedElement, crossedElementAtStart, crossedElementFaceIndex, crossingFound):
    crossedElementAtEnd: "bool" = None
    faces = element.facesCrossed()
    for elementFaceIndex in range(0, faces):
        face = element.faceCrossed(elementFaceIndex)
        crossedElement = cut.getStartElement()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            crossedElementFaceIndex = crossedElement.indexForFace(face)
            if crossedElementFaceIndex != -1:
                if crossedElement.elementEntersThroughThis( crossedElementFaceIndex, element, elementFaceIndex, crossedElementAtStart, crossedElementAtEnd, elementAtStart ):
                    crossingFound = True
                    if (not crossedElementAtStart and not crossedElementAtEnd) or not elementAtStart:
                        if crossedElementAtEnd:
                            crossedElement = crossedElement.getNext()
                            crossedElementAtStart = True
                        elementAtEnd = False
                        return True
                # NOTE - no else because it is possible to exit and enter the same element
                # but optimise - this can only happen in the case of atStartOfTest being set
                if crossedElement.elementExitsThroughThis( crossedElementFaceIndex, element, elementFaceIndex, crossedElementAtStart, crossedElementAtEnd, elementAtEnd ):
                    crossingFound = True
                    if (not crossedElementAtStart and not crossedElementAtEnd) or not elementAtEnd:
                        if crossedElementAtEnd:
                            crossedElement = crossedElement.getNext()
                            crossedElementAtStart = True
                        elementAtStart = False
                        return True
            crossedElement = crossedElement.getNext()
        while crossedElement != cut.getStartElement():
            pass  # TODO(snake): port the rest of this
        return False

# used by SortOutSelfCrossings()
bool: "static" = None
def SplitAtCrossings(base, testCut):
    crossingFound = False
    test = testCut.getStartElement()

    while 1:
        bool testAtStart, testAtEnd
        testFaceIndex: "tSigned32" = None
        crossed: "cCircuitElement" = None
        crossedAtStart: "bool" = None
        crossedFaceIndex: "tSigned32" = None

        if ElementCrossesCut_NotBothCorners( base, *test, testAtStart, testAtEnd, testFaceIndex, crossed, crossedAtStart, crossedFaceIndex, crossingFound ):
            crossedSplit = 0
            # if either element needs to be split, obtain a line for the split
            if not crossedAtStart:
                if testAtStart:
                    crossedSplit = test.getIntersectAtCorner(crossed.refLine())
                else:
                    if testAtEnd:
                        crossedSplit = test.getNext().getIntersectAtCorner(crossed.refLine())
                else:
                    crossedSplit = test.refLine()
            testSplit = 0
            if not testAtStart and not testAtEnd:
                if crossedAtStart:
                    testSplit = crossed.getIntersectAtCorner(test.refLine())
                else:
                    testSplit = crossed.refLine()
            if crossedSplit:
                crossed.split(crossedFaceIndex, *crossedSplit)
            if testSplit:
                test.split(testFaceIndex, *testSplit)
        else:
            test = test.getNext()
            if test == testCut.getStartElement():
                break

    return crossingFound

void: "static" = None
def RemoveElementsFromList(start_element, element_list):
    e = start_element
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        list.iterator i
        i = std.find(element_list.begin(), element_list.end(), e)
        if i != element_list.end():
            element_list.erase(i)
        e = e.getNext()
    while e != start_element:
        pass  # TODO(snake): port the rest of this

    void: "static" = None
def Redirect(crossingElements, exitedElements, enteredElements, after_in, after_out):
    # implement redirects, keeping track of inside and outside circuit parts
    list.iterator i,j,k
    while True:  # was: for(i = crossingElements.begin(), j = exitedElements.begin(), k = enteredElements.begin(); i != crossingElements.end(); ++i, ++j, ++k)  TODO(snake): figure out what this loop does
        if *j and *k:
            # immediate reentry
            if *j == *k:
                # test circuit comes from inside and touches a single boundary corner
                after_out.push_back(*j)
                after_in.push_back(*i)
            else:
                # test circuit bridges two pieces of boundary at this corner
                (*j).getPrev().redirect(*(*k).getPrev())
                after_out.push_back(*j)
                after_in.push_back(*i)
                after_in.push_back(*k)
        else:
            if *j:
                # exit
                after_out.push_back(*i)
                after_in.push_back(*j)
            else:
                # entry
                assertD(*k)
                after_in.push_back(*i)
                after_out.push_back(*k)
            after_out.back().getPrev().redirect(*after_in.back().getPrev())

void: "static" = None
def DeleteFragments(after_in, after_out):
    while not after_in.empty():
        cut: "cMeshCut" = None
        cut.initFromFragment(*after_in.front())

        RemoveElementsFromList(cut.getStartElement(), after_in)

        # this must be done because the original circuits may contain borders inside borders,
        # so a circuit element tagged as in may connect to another tagged as out
        RemoveElementsFromList(cut.getStartElement(), after_out)

void: "static" = None
def RebuildFromFragments(after_out, result):
    while not after_out.empty():
        result.push_back(cMeshCut())
        result.back().initFromFragment(*after_out.front())
        RemoveElementsFromList(result.back().getStartElement(), after_out)
        result.back().joinInlineCorners()
        #        result.back()->removeZeroLengthSections();
        result.back().checkNoZeroLengthSections()


void: "static" = None
def RedirectAndRebuildFromFragments(crossingElements, exitedElements, enteredElements, result):
    list afterIn
    list afterOut
    Redirect(crossingElements, exitedElements, enteredElements, afterIn, afterOut)
    DeleteFragments(afterIn, afterOut)
    RebuildFromFragments(afterOut, result)

void
def SortOutSelfCrossings(cuts):
    unaffected: "tMeshCutSequence" = None
    cBitVector crossing_found_vector(SizeL(cuts), False)

    i: "tMeshCutSequence.iterator" = None
    l = 0
    while True:  # was: for(i = cuts.begin(); i != cuts.end(); ++i, l++)  TODO(snake): figure out what this loop does
        j: "tMeshCutSequence.iterator" = None
        k = l
        while True:  # was: for(j = cuts.begin(); j != cuts.end(); ++j, k++)  TODO(snake): figure out what this loop does
            # note that SplitAtCrossings must handle the case where base and test are the same circuit
            crossing_found: "bool" = None
            crossing_found = SplitAtCrossings(**i, **j)
            if crossing_found:
                crossing_found_vector.setBit(l, True)
                crossing_found_vector.setBit(k, True)

    l = 0
    while True:  # was: for(i = cuts.begin(); i != cuts.end(); l++)  TODO(snake): figure out what this loop does
        if not crossing_found_vector[l]:
            unaffected.push_back(*i)
            i = cuts._list.erase(i)
        else:
            i += 1

    list crossingElements
    list exitedElements
    list enteredElements

        j: "tMeshCutSequence.iterator" = None
        for j in range(cuts.begin(), cuts.end()):
            GetRedirectsAtCrossings_ExitsOnly( cuts, **j, crossingElements, exitedElements, enteredElements )

    # all elements will be accounted for as fragments

    if True:  # scoped block (python does not have those, so here is an if)
        j: "tMeshCutSequence.iterator" = None
        for j in range(cuts.begin(), cuts.end()):
            (*j).takeCircuit()
        cuts.clear()

    RedirectAndRebuildFromFragments(crossingElements, exitedElements, enteredElements, cuts)

    assertF(not CutSequenceContainsInlineCorner(cuts))
    cuts._list.splice(cuts._list.end(), unaffected._list)


void: "static" = None
def Redirect(crossingElements, exitedElements, enteredElements, afterIn, afterOut):
    # implement redirects, keeping track of inside and outside circuit parts
    list.iterator i, j, k
    while True:  # was: for(i = crossingElements.begin(), j = exitedElements.begin(), k = enteredElements.begin(); i != crossingElements.end(); ++i, ++j, ++k)  TODO(snake): figure out what this loop does
        if *j and *k:
            # immediate reentry
            if *j == *k:
                # test circuit comes from inside and touches a single boundary corner
                afterOut.push_back(*j)
                afterIn.push_back(*i)
            else:
                # test circuit bridges two pieces of boundary at this corner
                (*j).element.getPrev().redirect(*(*k).element.getPrev())
                afterOut.push_back(*k)
                afterIn.push_back(*i)
                afterIn.push_back(*j)
        else:
            if *j:
                # exit
                afterOut.push_back(*i)
                afterIn.push_back(*j)
            else:
                # entry
                assertD(*k)
                afterIn.push_back(*i)
                afterOut.push_back(*k)
            afterOut.back().element.getPrev().redirect(*afterIn.back().element.getPrev())

# check whether element corner crosses any of the corners on the base circuits
# (to be used after splits have been added for any non corner crossings)
# usually there will be only one entry or exit
# but exit followed by reentry at a single point is possible
void: "static" = None
def GetCornerCrossings(entriesInFace, firstBeforeAdding, testI, exitedElement, enteredElement):
    exitedElement = 0
    enteredElement = 0

    if testI.element.enters():
        return
    if testI.faceIndex != 0:
        return

    testElement = testI.element

    testIntersection: "tIntersection" = None
    testElement.getIntersectionForCornerAtStart(testIntersection)

    baseI: "list.iterator" = None
    for baseI in range(firstBeforeAdding, entriesInFace.end()):
        baseElement = baseI.element

        if baseElement == testElement:
            continue
        if baseElement.enters():
            continue
        if baseI.faceIndex != 0:
            continue

        baseIntersection: "tIntersection" = None
        baseElement.getIntersectionForCornerAtStart(baseIntersection)

        if baseIntersection != testIntersection:
            continue

        # this is a crossing if either approach line or depart line go inside the base circuit

        before = baseElement.getPrev().refLine()
        after = baseElement.refLine()

        intersectionType = GetIntersectionType( before, after, testElement.getPrev().refLine(), testElement.refLine() )

        match intersectionType:
            case IT_ENTERS:
                assertD(not enteredElement)
            enteredElement = &*baseI
            break
            case IT_EXITS:
                assertD(not exitedElement)
            exitedElement = &*baseI
            break
            case IT_IMMEDIATE_REENTRY:
                assertD(not enteredElement)
            enteredElement = &*baseI
            assertD(not exitedElement)
            exitedElement = &*baseI
            break

void: "static" = None
def GetRedirectsInFace(entriesInFace, firstBeforeAdding, crossingElements, exitedElements, enteredElements):
    i: "list.iterator" = None
    for i in range(entriesInFace.begin(), firstBeforeAdding):
        exitedElement: "cCutRegistryEntry" = None
        enteredElement: "cCutRegistryEntry" = None
        GetCornerCrossings(entriesInFace, firstBeforeAdding, i, exitedElement, enteredElement)
        if exitedElement or enteredElement:
            crossingElements.push_back(&*i)
            exitedElements.push_back(exitedElement)
            enteredElements.push_back(enteredElement)


bool: "static" = None
def ElementCrossesCuts_NotBothCorners(registry, element, elementAtStart, elementAtEnd, elementFaceIndex, crossedEntry, crossedElementAtStart, crossedElementAtEnd, crossingFound, faceContainsCrossings, affectedCuts):
    faces = element.facesCrossed()
    for elementFaceIndex in range(0, faces):
        f = element.faceCrossed(elementFaceIndex)
        k: "cCutRegistry.tFaceIterator" = None
        for k in range(registry.refLookup()[f.index()].begin(), registry.refLookup()[f.index()].end()):
            crossedEntry = &*k

            if crossedEntry.element.elementEntersThroughThis( crossedEntry.faceIndex, element, elementFaceIndex, crossedElementAtStart, crossedElementAtEnd, elementAtStart):
                crossingFound = True
                faceContainsCrossings[f.index()] = True
                cut = **crossedEntry.ownerNode
                if not cut.wasAffected():
                    cut.setAffected()
                    affectedCuts.push_back(cut)
                if (not crossedElementAtStart and not crossedElementAtEnd) or not elementAtStart:
                    elementAtEnd = False
                    return True
            # NOTE - no else because it is possible to exit and enter the same element
            # but optimise - this can only happen in the case of atStartOfTest being set
            if crossedEntry.element.elementExitsThroughThis( crossedEntry.faceIndex, element, elementFaceIndex, crossedElementAtStart, crossedElementAtEnd, elementAtEnd):
                crossingFound = True
                faceContainsCrossings[f.index()] = True
                cut = **crossedEntry.ownerNode
                if not cut.wasAffected():
                    cut.setAffected()
                    affectedCuts.push_back(cut)
                if (not crossedElementAtStart and not crossedElementAtEnd) or not elementAtEnd:
                    elementAtStart = False
                    return True
    return False

bool: "static" = None
def SplitAtCrossings(registry, testCut, faceContainsCrossings, affectedCuts):
    crossingFound = False
    test = testCut.getStartElement()

    while 1:
        bool testAtStart, testAtEnd
        testFaceIndex: "tSigned32" = None
        crossedEntry: "cCutRegistryEntry" = None
        bool crossedAtStart, crossedAtEnd

        if ElementCrossesCuts_NotBothCorners( registry, *test, testAtStart, testAtEnd, testFaceIndex, crossedEntry, crossedAtStart, crossedAtEnd, crossingFound, faceContainsCrossings, affectedCuts ):
            crossedElement = crossedEntry.element
            crossedSplit = 0
            # if either element needs to be split, obtain a line for the split
            if not crossedAtStart and not crossedAtEnd:
                if testAtStart:
                    crossedSplit = test.getIntersectAtCorner(crossedElement.refLine())
                else:
                    if testAtEnd:
                        crossedSplit = test.getNext().getIntersectAtCorner(crossedElement.refLine())
                else:
                    crossedSplit = test.refLine()
            testSplit = 0
            if not testAtStart and not testAtEnd:
                if crossedAtStart:
                    testSplit = crossedElement.getIntersectAtCorner(test.refLine())
                else:
                    if crossedAtEnd:
                        testSplit = crossedElement.getNext().getIntersectAtCorner(test.refLine())
                else:
                    testSplit = crossedElement.refLine()
            if crossedSplit:
                registry.splitElement(*crossedEntry, *crossedSplit)
            if testSplit:
                test.split(testFaceIndex, *testSplit)
        else:
            test = test.getNext()
            if test == testCut.getStartElement():
                break

    return crossingFound

void: "static" = None
def RebuildFromFragments(registry, fragmentHandles, discard):
    list.const_iterator i
    for i in range(fragmentHandles.begin(), fragmentHandles.end()):
        registry.rebuildFromFragmentIfNotAccountedFor(**i, discard)

void: "static" = None
def ExplodeAnyOwningCuts(registry, entries):
    list.const_iterator i
    for i in range(entries.begin(), entries.end()):
        if *i:
            registry.explodeOwnerIfOwned(**i)

void: "static" = None
def DoRedirects(registry, toAdd, faceContainsCrossings):
    list
    firstBeforeAdding(registry.getFacesInMesh())

    # TODO optimise - should have a list of faces containing crossings

    if True:  # scoped block (python does not have those, so here is an if)
        i: "size_t" = None
        for i in range(0, faceContainsCrossings.size()):
            if faceContainsCrossings[i]:
                firstBeforeAdding[i] = registry.refLookup()[i].begin()

    registry.addCuts(toAdd)

    list crossingElements
    list exitedElements
    list enteredElements

    # doesn't affect the lookup
    if True:  # scoped block (python does not have those, so here is an if)
        i: "size_t" = None
        for i in range(0, faceContainsCrossings.size()):
            if faceContainsCrossings[i]:
                GetRedirectsInFace( registry.refLookup()[i], firstBeforeAdding[i], crossingElements, exitedElements, enteredElements )

    ExplodeAnyOwningCuts(registry, crossingElements)
    ExplodeAnyOwningCuts(registry, exitedElements)
    ExplodeAnyOwningCuts(registry, enteredElements)

        list afterIn
        list afterOut

        Redirect(crossingElements, exitedElements, enteredElements, afterIn, afterOut)

        RebuildFromFragments(registry, afterIn, True)
        RebuildFromFragments(registry, afterOut, False)
        registry.joinInlineCorners(afterOut)
        registry.commitRebuilds()

    assertR(not registry.containsOrphanedEntries())


void
def CheckNoSelfIntersections(registry):
    i: "tSigned32" = None
    for i in range(0, registry.getFacesInMesh()):
        entriesInFace = registry.refLookup()[i]
        i: "list.iterator" = None
        for i in range(entriesInFace.begin(), entriesInFace.end()):
            exitedElement: "cCutRegistryEntry" = None
            enteredElement: "cCutRegistryEntry" = None
            j = i
            j += 1
            GetCornerCrossings(entriesInFace, j, i, exitedElement, enteredElement)
            assertD(exitedElement == 0)
            assertD(enteredElement == 0)
void
def CheckNoSelfIntersections(facesInMesh, edgesInMesh, cuts):
    cCutRegistry registry(facesInMesh, edgesInMesh)
    copyOfCuts = CopyCutSequence(cuts)
    registry.addCuts(*copyOfCuts)
    CheckNoSelfIntersections(registry)

def ConnectExternalEdgeExpansion(registry, toAdd) -> None:
    # #ifdef ASSERTIONS_ON  (preprocessor? i barely know her)
    #    CheckNoSelfIntersections(registry);
    #    CheckNoSelfIntersections(registry.getFacesInMesh(), registry.getEdgesInMesh(), toAdd);
    # #endif

    unaffectedNew: "tMeshCutSequence" = None
    list faceContainsCrossings(registry.getFacesInMesh(), False)

    # TODO get rid of this in the case of external edge expansion
    list affectedCuts

    i: "tMeshCutSequence.iterator" = None
    while True:  # was: for(i = toAdd.begin(); i != toAdd.end();)  TODO(snake): figure out what this loop does
        # SplitAtCrossings() will update the registry for any splits
        crossingFound = SplitAtCrossings(registry, **i, faceContainsCrossings, affectedCuts)
        if crossingFound:
            i += 1
        else:
            unaffectedNew.push_back(*i)
            i = toAdd._list.erase(i)

    while not affectedCuts.empty():
        assertD(affectedCuts.front().wasAffected())
        affectedCuts.front().clearAffected()
        affectedCuts.pop_front()

    DoRedirects(registry, toAdd, faceContainsCrossings)

    registry.addCuts(unaffectedNew)

    # #ifdef ASSERTIONS_ON
    #    CheckNoSelfIntersections(registry);
    # #endif


bool: "static" = None
def ExistingCutIsContainedOrIdentical(lcs, existingCut):
    p: "tIntersection" = None
    existingCut.getStartIntersection(p)
    f = existingCut.getStartFace()
    if lcs.testPointCollision(f, p):
        return True
    if lcs.testPointIsOnBoundary(f, p):
        if existingCut.isHole():
            return False

        e = existingCut.getStartElement().getNext()
        assertD(e != existingCut.getStartElement())
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            p: "tIntersection" = None
            e.getIntersectionForCornerAtStart(p)
            f = e.faceCrossed(0)
            if lcs.testPointCollision(f, p):
                return True
            if not lcs.testPointIsOnBoundary(f, p):
                return False
            e = e.getNext()
        while e != existingCut.getStartElement():

            # all points on boundary -> cut exactly overlays the existing cut
            return True
    return False

bool: "static" = None
def NewCutIsContained(registry, cut):
    if not cut.isInternalLoop():
        # base obstacles expansions are only aded after
        # all external expansions have been combined
        return True
    testVertex: "tIntersection" = None
    cut.getStartIntersection(testVertex)
    testVertexFace = cut.getStartFace()

    if TestPointCollision( registry.refLookup(), testVertexFace, testVertex ):
        return True
    return False

void
def ConnectBaseObstacleExpansion(registry, toAdd, lcs, faceFlagsBuffer):
    # #ifdef ASSERTIONS_ON
    #    CheckNoSelfIntersections(registry);
    #    CheckNoSelfIntersections(registry.getFacesInMesh(), registry.getEdgesInMesh(), toAdd);
    # #endif

    list faceContainsCrossings(registry.getFacesInMesh(), False)
    list affectedExisting
    affectedNew: "tMeshCutSequence" = None
    unaffectedNew: "tMeshCutSequence" = None
    while not toAdd.empty():
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            cut = toAdd.front().front()
            toAdd.front().pop_front()

            # SplitAtCrossings() will update the registry for any splits
            crossingFound = SplitAtCrossings(registry, *cut, faceContainsCrossings, affectedExisting)
            if crossingFound:
                affectedNew.push_back(cut)
            else:
                if not NewCutIsContained(registry, *cut):
                    unaffectedNew.push_back(cut)
        while not toAdd.front().empty():
            toAdd.pop_front()

    # check for any contained existing circuits

    if True:  # scoped block (python does not have those, so here is an if)
        facesOverlapped = lcs.refFacesOverlapped()
        toRemove: "list" = None

        j: "tSigned32" = None
        for j in range(0, SizeL(facesOverlapped)):
            faceIndex = facesOverlapped[j]
            lookup = registry.refLookup()[faceIndex]
            i: "list.iterator" = None
            for i in range(lookup.begin(), lookup.end()):
                cut = **i.ownerNode

                # we only want cuts that are rooted in this face
                if i.element != cut.getStartElement() or i.faceIndex != 0:
                    continue

                # and didnt intersect the circuit being added
                if cut.wasAffected():
                    continue

                if ExistingCutIsContainedOrIdentical(lcs, cut):
                    toRemove.push_back(i.ownerNode)

        while not toRemove.empty():
            registry.removeFromUnaffected(toRemove.front())
            toRemove.pop_front()

    while not affectedExisting.empty():
        assertD(affectedExisting.front().wasAffected())
        affectedExisting.front().clearAffected()
        affectedExisting.pop_front()

    if not affectedNew.empty():
        DoRedirects(registry, affectedNew, faceContainsCrossings)

    registry.addCuts(unaffectedNew)

    assertF(not registry.containsInlineCorner())
    # #ifdef ASSERTIONS_ON
    #    CheckNoSelfIntersections(registry);
    # #endif
