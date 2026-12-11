# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ElementInFaceLookup.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/ElementInFaceLookup.h` (167 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef ELEMENT_IN_FACE_LOOKUP_DEFINED  (preprocessor? i barely know her)
ELEMENT_IN_FACE_LOOKUP_DEFINED = True

from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from common.Containers.ReplacementList import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from ElementInFaceLookup_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)

class cElementInFaceEntry:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, element, faceIndex):
        element(element),
    def faceIndex(self, faceIndex):
        pass  # TODO(snake): port the rest of this
    self.element: "cCircuitElement" = None
    self.faceIndex: "tSigned32" = None

tCutRegistryOwnerIterator = cList_NoSize<cHandle<cMeshCut> >.iterator
tCutRegistryOwnerConstIterator = cList_NoSize<cHandle<cMeshCut> >.const_iterator

class cCutRegistryEntry:
    # public:  (we are all consenting adults here)
    def __init__(self):
        pass  # TODO(snake): port the rest of this
    def __init__(self, element, faceIndex, ownerNode):
        element(element),
    faceIndex(faceIndex),
    def ownerNode(self, ownerNode):
        pass  # TODO(snake): port the rest of this
    self.element: "cCircuitElement" = None
    self.faceIndex: "tSigned32" = None
    self.ownerNode: "tCutRegistryOwnerIterator" = None

class cCutRegistry:
    # public:  (we are all consenting adults here)

    tFaceIterator = list.iterator

    def __init__(self, facesInMesh, edgesInMesh): ...
    def __del__(self): ...

    def getFacesInMesh(self) -> "tSigned32": ...
    def getEdgesInMesh(self) -> "tSigned32": ...

    # no smart pointers to these cuts should be held externally
    # the sequences passed in will be cleared
    # entries get added at the front of the face lists
    def addCuts(self, toAdd) -> None: ...
    def addCircuits(self, toAdd) -> None: ...

    #    // as above, the sequence passed in will be cleared and the registry takes over ownership for the elements
    #    void addCuts(std::vector<cCircuitElement*>& toAdd);

    def splitElement(self, toSplit, splitLine) -> None: ...

    def explodeOwnerIfOwned(self, entry) -> None: ...

    def rebuildFromFragmentIfNotAccountedFor(self, entry, discard) -> None: ...
    def commitRebuilds(self) -> None: ...

    def containsOrphanedEntries(self) -> "bool": ...

    def refLookup(self) -> "list >":
        return _lookup
    def refLookup(self) -> "list >":
        return _lookup

    def containsInlineCorner(self) -> "bool": ...

    # this call invalidates pointers to entries, including the pointers passed in
    # this is dealt with internally
    def joinInlineCorners(self, after) -> None: ...

    def stripAsCuts(self, appendTo) -> None: ...
    def stripAsCircuits(self, appendTo) -> None: ...

    def removeCutsConnectingToEdge(self, e) -> None: ...
    def removeCutsThatArentInternal(self) -> None: ...

    # should only call certain methods while affected set is non-empty
    # splitElement() can be called
    def markOwnerAsAffected(self, entry) -> None: ...

    def unaffectedOwnersBegin(self) -> "tCutRegistryOwnerIterator": ...
    def unaffectedOwnersEnd(self) -> "tCutRegistryOwnerIterator": ...

    def clearAffected(self) -> None: ...
    def affectedEmpty(self) -> "bool": ...

    def removeFromUnaffected(self, ownerNode) -> None: ...

    def validate(self) -> None: ...
    def validateElements(self) -> None: ...
    def allCutsAreInternal(self) -> "bool": ...

    # private:  (we are all consenting adults here)

    def validateEntry(self, cCutRegistryEntry) -> None: ...

    def lookupElement(self, faceInMesh, element) -> "tFaceIterator": ...

    def addElement(self, element, ownerNode) -> None: ...
    def orphanElement(self, element) -> None: ...
    def unOrphanElement(self, element, ownerNode) -> None: ...

    def joinElement(self, element, ownerNode) -> None: ...
    def removeElement(self, element) -> None: ...
    def removeEntriesForElementsInCut(self, cut) -> None: ...

    def removeOwningCut(self, cCutRegistryEntry) -> None: ...

    list > _lookup
    cList_NoSize<cHandle<cMeshCut> > _owners
    cList_NoSize<cHandle<cMeshCut> > _ownersAffected
    self._orphanedCount: "tSigned32" = None
    self._edgesInMesh: "tSigned32" = None

    # rebuilds waiting to be committed
    cList_NoSize<cHandle<cMeshCut> > _toBeOwned
    cList_NoSize<cHandle<cMeshCut> > _toBeDiscarded

# template <class T> size_t  (duck typing has entered the chat)
def CountEntriesInLookup(lookup):
    result = 0
    i: "size_t" = None
    for i in range(0, lookup.size()):
        result += lookup[i].size()
    return result

# #endif
