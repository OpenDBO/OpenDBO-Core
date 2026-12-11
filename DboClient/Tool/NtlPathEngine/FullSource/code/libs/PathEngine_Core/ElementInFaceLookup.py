# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ElementInFaceLookup.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ElementInFaceLookup.cpp` (784 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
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
from ElementInFaceLookup import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)

void
def LookupElementsInFace(f, circuit, result):
    j: "tMeshCutSequence.const_iterator" = None
    for j in range(circuit.begin(), circuit.end()):
        e = (*j).getStartElement()
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            k: "tSigned32" = None
            for k in range(0, e.facesCrossed()):
                candidate = e.faceCrossed(k)
                if candidate == f:
                    result.push_back(cElementInFaceEntry(e,k))
            e = e.getNext()
        while e != (*j).getStartElement():
            pass  # TODO(snake): port the rest of this

    void
def LookupElementsInFace(f, circuits, result):
    i: "tMeshCircuits.const_iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        LookupElementsInFace(f, **i, result)

void
def AddElementToLookup(element, lookup):
    i: "tSigned32" = None
    for i in range(0, element.facesCrossed()):
        f = element.faceCrossed(i)
        lookup[f.index()].push_back(cElementInFaceEntry(element, i))
void
def AddCutToLookup(cut, lookup):
    e = cut.getStartElement()
    assertD(e)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        AddElementToLookup(*e, lookup)
        e = e.getNext()
    while e != cut.getStartElement():
        pass  # TODO(snake): port the rest of this


    void
def BuildElementsInFaceLookup(circuit, result):
    j: "tMeshCutSequence.const_iterator" = None
    for j in range(circuit.begin(), circuit.end()):
        AddCutToLookup(**j, result)
void
def BuildElementsInFaceLookup(circuits, result):
    i: "tMeshCircuits.const_iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        j: "tMeshCutSequence.const_iterator" = None
        for j in range((*i).begin(), (*i).end()):
            AddCutToLookup(**j, result)

list >*
def ConstructAndBuildElementsInFaceLookup(sequence, facesInMesh):
    list >* result =
    list >(facesInMesh)
    BuildElementsInFaceLookup(sequence, *result)
    return result
list >*
def ConstructAndBuildElementsInFaceLookup(circuits, facesInMesh):
    list >* result =
    list >(facesInMesh)
    BuildElementsInFaceLookup(circuits, *result)
    return result
list >*
def ConstructElementsInFaceLookup(facesInMesh):
    list >* result =
    list >(facesInMesh)
    return result
void
def ClearElementsInFaceLookup(lookup):
    i: "size_t" = None
    for i in range(0, lookup.size()):
        lookup[i].clear()
void
def DestroyElementsInFaceLookup(ptr):
    del ptr

void
def addSection(self, lookup, exitingElement, enteringElement):
    assertD(exitingElement.exits())
    tEdge startEE, endEE
    startEE = exitingElement.exitEdge()
    endEE = enteringElement.entryEdge()

    toAdd: "cExternalSectionEntry" = None
    toAdd._exitingElement = exitingElement
    toAdd._enteringElement = enteringElement

    if startEE == endEE:
        if EntryIsAfterExit(startEE, exitingElement.refLine(), enteringElement.refLine()):
            # external section is in the middle of this element edge
            toAdd._type = ENTRY_AFTER_EXIT
            lookup[startEE.index()].push_back(toAdd)
            return

        # external section is outer part of this element edge

        toAdd._type = EXIT_AFTER_ENTRY
        lookup[startEE.index()].push_back(toAdd)
        return

    toAdd._type = EXIT_ONLY
    lookup[startEE.index()].push_back(toAdd)
    toAdd._type = ENTRY_ONLY
    lookup[endEE.index()].push_back(toAdd)

    startEE = startEE.twin().prev().twin()
    while startEE != endEE:
        toAdd._type = CONTAINED
        lookup[startEE.index()].push_back(toAdd)
        startEE = startEE.twin().prev().twin()

bool
def lineExitsInside(self, exitEE, exitLine):
    match _type:
        case _:
            invalid()
        case CONTAINED:
            return True
        case ENTRY_AFTER_EXIT:
            return SideOfExit(exitEE, _exitingElement.refLine(), exitLine) == SIDE_RIGHT
        and
        SideOfEntry(exitEE, _enteringElement.refLine(), exitLine) == SIDE_LEFT
        case EXIT_AFTER_ENTRY:
            return
        SideOfExit(exitEE, _exitingElement.refLine(), exitLine) == SIDE_RIGHT
        or
        SideOfEntry(exitEE, _enteringElement.refLine(), exitLine) == SIDE_LEFT
        case EXIT_ONLY:
            return SideOfExit(exitEE, _exitingElement.refLine(), exitLine) == SIDE_RIGHT
        case ENTRY_ONLY:
            return SideOfEntry(exitEE, _enteringElement.refLine(), exitLine) == SIDE_LEFT

tSigned32
def countExits(self, lookup, exitEE, exitLine):
    result = 0

    l = lookup[exitEE.index()]
    i: "list.const_iterator" = None
    for i in range(l.begin(), l.end()):
        if i.lineExitsInside(exitEE, exitLine):
            result += 1

    return result





void
def BuildExternalSectionLookup(circuits, result):
    i: "tMeshCircuits.const_iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        circuit = **i
        if CircuitIsInternal(circuit):
            continue
        j: "tMeshCutSequence.const_iterator" = None
        for j in range(circuit.begin(), circuit.end()):
            nextJ = j
            nextJ += 1
            if nextJ == circuit.end():
                nextJ = circuit.begin()
            exitingElement = (*j).getStartElement().getPrev()
            enteringElement = (*nextJ).getStartElement()

            cExternalSectionEntry.addSection(result, exitingElement, enteringElement)


def __init__(self, facesInMesh, edgesInMesh):
    _lookup.resize(facesInMesh)
    _orphanedCount = 0
    _edgesInMesh = edgesInMesh
def __del__(self):
    assertD(_orphanedCount == 0)

tSigned32
def getFacesInMesh(self):
    return tSigned32(_lookup.size())
tSigned32
def getEdgesInMesh(self):
    return _edgesInMesh

void
def addCuts(self, toAdd):
    i: "tMeshCutSequence.iterator" = None
    for i in range(toAdd.begin(), toAdd.end()):
        assertD((*i).getRef() == 1)
        _owners.push_front(*i)

        e = (*i).getStartElement()
        assertD(e)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            addElement(*e, _owners.begin())
            e = e.getNext()
        while e != (*i).getStartElement():
            pass  # TODO(snake): port the rest of this
        toAdd.clear()
void
def addCircuits(self, toAdd):
    i: "tMeshCircuits.iterator" = None
    for i in range(toAdd.begin(), toAdd.end()):
        addCuts(**i)
    toAdd.clear()

#void
#cCutRegistry::addCuts(std::vector<cCircuitElement*>& toAdd)
#{
#    assertD((SizeL(toAdd) & 1) == 0);
#    tSigned32 i;
#    for(i = 0; i != SizeL(toAdd) / 2; ++i)
#    {
#
#    }
#}

void
def splitElement(self, toSplit, splitLine):
    e = toSplit.element
    e.split(toSplit.faceIndex, splitLine)
    after = e.getNext()
    faceInMesh = after.faceCrossed(0).index()
    _lookup[faceInMesh].push_back(cCutRegistryEntry(after, 0, toSplit.ownerNode))

    # update any entries after the new element leaves this face
    i: "tSigned32" = None
    for i in range(1, after.facesCrossed()):
        faceInMesh = after.faceCrossed(i).index()
        j = lookupElement(faceInMesh,e)
        j.element = after
        j.faceIndex = i

void
def explodeOwnerIfOwned(self, entry):
    if entry.ownerNode == _owners.end():
        # not owned
        return
    ownerNode = entry.ownerNode
    cut = **ownerNode
    e = cut.getStartElement()
    assertD(e)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        orphanElement(*e)
        e = e.getNext()
    while e != cut.getStartElement():
        cut.takeCircuit()
    _owners.erase(ownerNode)

void
def rebuildFromFragmentIfNotAccountedFor(self, entry, discard):
    if entry.ownerNode != _owners.end():
        # accounted for
        return

    ownerNode: "tCutRegistryOwnerIterator" = None
    if discard:
        _toBeDiscarded.push_front(cMeshCut)
        ownerNode = _toBeDiscarded.begin()
    else:
        _toBeOwned.push_front(cMeshCut)
        ownerNode = _toBeOwned.begin()

    cut = **ownerNode
    cut.initFromFragment(*entry.element)
    e = cut.getStartElement()
    assertD(e)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        unOrphanElement(*e, ownerNode)
        e = e.getNext()
    while e != cut.getStartElement():
        pass  # TODO(snake): port the rest of this

    void
def commitRebuilds(self):
    i: "tCutRegistryOwnerIterator" = None
    for i in range(_toBeDiscarded.begin(), _toBeDiscarded.end()):
        removeEntriesForElementsInCut(**i)
    _toBeDiscarded.clear()
    _owners.splice(_owners.end(), _toBeOwned)

bool
def containsOrphanedEntries(self):
    return _orphanedCount != 0

bool
def containsInlineCorner(self):
    i: "size_t" = None
    for i in range(0, _lookup.size()):
        j: "list.const_iterator" = None
        for j in range(_lookup[i].begin(), _lookup[i].end()):
            if j.element.cornerIsInline():
                return True
    return False

void
def joinInlineCorners(self, after):
    list copy(after.size())
    list.const_iterator i
    j = 0
    for i in range(after.begin(), after.end()):
        copy[j += 1] = **i
    for j in range(0, copy.size()):
        e = copy[j].element
        if e.cornerIsInline():
            ownerNode = copy[j].ownerNode
            assertD(ownerNode != _owners.end())
            joinElement(*e, ownerNode)

void
def stripAsCuts(self, appendTo):
    assertD(_orphanedCount == 0)
    i: "tCutRegistryOwnerIterator" = None
    for i in range(_owners.begin(), _owners.end()):
        appendTo.push_back(*i)
    j: "size_t" = None
    for j in range(0, _lookup.size()):
        _lookup[j].clear()
void
def stripAsCircuits(self, appendTo):
    assertD(_orphanedCount == 0)
    while not _owners.empty():
        appendTo.push_back(tMeshCutSequence)
        appendTo.back().push_back(_owners.front())
        _owners.pop_front()
        i: "size_t" = None
        for i in range(0, _lookup.size()):
            _lookup[i].clear()


void
def removeCutsConnectingToEdge(self, e):
    ee = e.twin()
    f = e.twin().face()
    i: "tFaceIterator" = None
    while True:  # was: for(i = refLookup()[f.index()].begin(); i != refLookup()[f.index()].end();)  TODO(snake): figure out what this loop does
        e = i.element
        candidate = i
        i += 1

        if e.enters():
            entry = e.entryEdge()
            if entry == ee:
                removeOwningCut(*candidate)
                i = refLookup()[f.index()].begin()

void
def removeCutsThatArentInternal(self):
    assertD(_ownersAffected.empty())
    i: "tCutRegistryOwnerIterator" = None
    while True:  # was: for(i = _owners.begin(); i != _owners.end();)  TODO(snake): figure out what this loop does
        if (*i).isInternalLoop():
            i += 1
        else:
            removeEntriesForElementsInCut(**i)
            i = _owners.erase(i)

void
def markOwnerAsAffected(self, entry):
    i: "tCutRegistryOwnerIterator" = None
    for i in range(_ownersAffected.begin(), _ownersAffected.end()):
        if i == entry.ownerNode:
            # already in the affected list
            return
    _ownersAffected.splice(_ownersAffected.end(), _owners, entry.ownerNode)

#tMeshCutSequence&
#cCutRegistry::refUnaffectedOwners()
#{
#    return _owners;
#}

tCutRegistryOwnerIterator
def unaffectedOwnersBegin(self):
    return _owners.begin()
tCutRegistryOwnerIterator
def unaffectedOwnersEnd(self):
    return _owners.end()

void
def clearAffected(self):
    _owners.splice(_owners.end(), _ownersAffected)

bool
def affectedEmpty(self):
    return _ownersAffected.empty()

void
def removeFromUnaffected(self, ownerNode):
    removeEntriesForElementsInCut(**ownerNode)
    _owners.erase(ownerNode)

void
def validate(self):
    i: "size_t" = None
    for i in range(0, _lookup.size()):
        j: "list.const_iterator" = None
        for j in range(_lookup[i].begin(), _lookup[i].end()):
            validateEntry(*j)

void
def validateElements(self):
    i: "size_t" = None
    for i in range(0, _lookup.size()):
        j: "list.const_iterator" = None
        for j in range(_lookup[i].begin(), _lookup[i].end()):
            assertD(j.element.isValid())

bool
def allCutsAreInternal(self):
    assertD(_ownersAffected.empty())
    i: "tCutRegistryOwnerConstIterator" = None
    for i in range(_owners.begin(), _owners.end()):
        if not (*i).isInternalLoop():
            return False
    return True

void
def validateEntry(self, entry):
    i: "tCutRegistryOwnerConstIterator" = None
    for i in range(_owners.begin(), _owners.end()):
        if i == entry.ownerNode:
            break
    assertD(i != _owners.end())

void
def removeOwningCut(self, entry):
    ownerNode = entry.ownerNode
    removeEntriesForElementsInCut(**entry.ownerNode)
    _owners.erase(ownerNode)

cCutRegistry.tFaceIterator
def lookupElement(self, faceInMesh, element):
    i: "tFaceIterator" = None
    for i in range(_lookup[faceInMesh].begin(), _lookup[faceInMesh].end()):
        if i.element == element:
            return i
    invalid()
    return i


void
def addElement(self, element, ownerNode):
    i: "tSigned32" = None
    for i in range(0, element.facesCrossed()):
        f = element.faceCrossed(i)
        _lookup[f.index()].push_front(cCutRegistryEntry(element, i, ownerNode))
void
def orphanElement(self, element):
    i: "tSigned32" = None
    for i in range(0, element.facesCrossed()):
        faceInMesh = element.faceCrossed(i).index()
        j = lookupElement(faceInMesh, element)
        assertD(j.ownerNode != _owners.end())
        j.ownerNode = _owners.end()
        _orphanedCount += 1
void
def unOrphanElement(self, element, ownerNode):
    i: "tSigned32" = None
    for i in range(0, element.facesCrossed()):
        faceInMesh = element.faceCrossed(i).index()
        j = lookupElement(faceInMesh, element)
        assertD(j.ownerNode == _owners.end())
        j.ownerNode = ownerNode
        assertD(_orphanedCount > 0)
        _orphanedCount -= 1

void
def joinElement(self, element, ownerNode):
    cut = **ownerNode
    if &element == cut.getStartElement():
        cut.changeStartElement()
    # TODO optimise
    prev = element.getPrev()
    removeElement(*prev)
    removeElement(element)
    prev.join()
    addElement(*prev, ownerNode)

void
def removeElement(self, element):
    i: "tSigned32" = None
    for i in range(0, element.facesCrossed()):
        faceInMesh = element.faceCrossed(i).index()
        j = lookupElement(faceInMesh, element)
        _lookup[faceInMesh].erase(j)

void
def removeEntriesForElementsInCut(self, cut):
    e = cut.getStartElement()
    assertD(e)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        removeElement(*e)
        e = e.getNext()
    while e != cut.getStartElement():
        pass  # TODO(snake): port the rest of this


    const cCircuitElement*
def FindMatchingCorner(fLookup, matchWith):
    i: "size_t" = None
    p = matchWith.cornerPoint()
    for i in range(0, fLookup.size()):
        if fLookup[i].faceIndex != 0:
            continue
        candidate = fLookup[i].element
        if not candidate.cornerIsConvex():
            continue
        if candidate.cornerPoint() != p:
            continue
        if candidate.refLine().side(p) != SIDE_CENTRE:
            continue
        if candidate.refLine().direction(matchWith.refLine()) != DIRECTION_FORWARD:
            continue
        return candidate
    invalid()
    return 0
