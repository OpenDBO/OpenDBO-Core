# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ExpandSweep.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ExpandSweep.h` (101 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef EXPAND_SWEEP_INCLUDED  (preprocessor? i barely know her)
EXPAND_SWEEP_INCLUDED = True

from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine_Header import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

void
def DoTraverseOutJustToTheRight(f, traverseLine, boundary, appendTo): ...
void
def DoTraverseOutJustToTheLeft(f, traverseLine, boundary, appendTo): ...

cExpansionFrame_SI = object  # forward declaration (python: "what is a forward declaration")

class cExpandSweep:
    # public:  (we are all consenting adults here)
    class eEvent(IntEnum):
        UNSET = auto()

        # edge crossing events
        INTERNAL_EDGE_CROSSED = auto()
        MESH_ENTRY = auto()
        MESH_EXIT = auto()
        # vertex swept events
        INTERNAL_VERTEX = auto()
        EXTERNAL_VERTEX = auto()

        # section end
        EXPAND_SECTION_ENDS = auto()
    # private:  (we are all consenting adults here)

    self._frame: "cExpansionFrame_SI" = None
    self._section: "tSigned32" = None

    # state within current expansion section
    self._baseSequencePosition: "tSigned32" = None
    self._addedToBaseSequence: "list" = None
    self._startFace: "tFace" = None
    self._crossedOut: "list" = None

    # next event
    self._nextEvent: "eEvent" = None
    self._nextEventEdge: "tEdge" = None

    def getNextInTraversal(self) -> "tEdge": ...
    def nextInBaseSequence(self) -> "tEdge": ...
    def advancePastNextInBaseSequence(self) -> None: ...
    def advanceBaseSequencePosition(self) -> None: ...
    def getFirstVertex(self) -> "tEdge": ...
    def setNextEvent(self) -> None: ...

    # public:  (we are all consenting adults here)

    # crossedOut is swapped in
    def __init__(self, frame, startFace, crossedOut): ...

    def expandSection(self) -> "tSigned32":
        return _section
    def exitsMesh(self) -> "bool": ...
    def exitEdge(self) -> "tEdge": ...
    def startFace(self) -> "tFace": ...
    def firstFaceTouchingVertex(self, v) -> "tFace": ...
    def faceAtBoundary(self) -> "tFace": ...
    def crossedOutEquals(self, rhs) -> "bool":
        return _crossedOut == rhs

    def nextEvent(self) -> "eEvent":
        return _nextEvent
    def nextEventEdge(self) -> "tEdge":
        return _nextEventEdge

    def advancePastEvent(self) -> None: ...

# #endif
