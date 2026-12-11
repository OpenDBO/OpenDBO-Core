# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ElementInFaceLookup_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/ElementInFaceLookup_Header.h` (98 lines of C++)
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
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef ELEMENT_IN_FACE_LOOKUP_HEADER_DEFINED  (preprocessor? i barely know her)
ELEMENT_IN_FACE_LOOKUP_HEADER_DEFINED = True

from common.Containers.ReplacementList import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cCircuitElement = object  # forward declaration (python: "what is a forward declaration")

cElementInFaceEntry = object  # forward declaration (python: "what is a forward declaration")

list >*
def ConstructAndBuildElementsInFaceLookup(sequence, facesInMesh): ...
list >*
def ConstructAndBuildElementsInFaceLookup(circuits, facesInMesh): ...
list >*
def ConstructElementsInFaceLookup(facesInMesh): ...
def ClearElementsInFaceLookup(lookup) -> None: ...
def DestroyElementsInFaceLookup(ptr) -> None: ...

def LookupElementsInFace(f, circuit, result) -> None: ...
def LookupElementsInFace(f, circuits, result) -> None: ...

def AddCutToLookup(cut, lookup) -> None: ...
def BuildElementsInFaceLookup(circuit, result) -> None: ...
def BuildElementsInFaceLookup(circuits, result) -> None: ...

class cCornerInFaceEntry:
    # public:  (we are all consenting adults here)
    def __init__(self, element, cornerIndex):
        element(element),
    def cornerIndex(self, cornerIndex):
        pass  # TODO(snake): port the rest of this

    self.element: "cCircuitElement" = None
    self.cornerIndex: "tSigned32" = None

class cExternalSectionEntry:
    # public:  (we are all consenting adults here)

    self._exitingElement: "cCircuitElement" = None
    self._enteringElement: "cCircuitElement" = None
    class eType(IntEnum):
        ENTRY_AFTER_EXIT = auto()
        EXIT_AFTER_ENTRY = auto()
        ENTRY_ONLY = auto()
        EXIT_ONLY = auto()
        CONTAINED = auto()

    def __init__(self):
        pass

    def __init__(self, exitingElement, enteringElement, type):
        _exitingElement(exitingElement),
    _enteringElement(enteringElement),
    def _type(self, type):
        pass  # TODO(snake): port the rest of this

    def addSection(self, lookup, exitingElement, enteringElement) -> None: ...

    def lineExitsInside(self, exitEE, exitLine) -> "bool": ...
    def countExits(self, lookup, exitEE, exitLine) -> "tSigned32": ...

def BuildExternalSectionLookup(circuits, result) -> None: ...


const cCircuitElement*
def FindMatchingCorner(fLookup, matchWith): ...

# #endif
