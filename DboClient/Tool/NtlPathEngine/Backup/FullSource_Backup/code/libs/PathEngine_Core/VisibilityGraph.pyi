# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/VisibilityGraph.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/VisibilityGraph.h` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Kamehameha.exe has been renamed kamehameha.py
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

# #ifndef VISIBILITY_GRAPH_INCLUDED  (preprocessor? i barely know her)
VISIBILITY_GRAPH_INCLUDED = True

from PointsOfVisibilityState import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")
cSilhouetteLookup = object  # forward declaration (python: "what is a forward declaration")
cOffMeshConnections = object  # forward declaration (python: "what is a forward declaration")
cGraph_StaticComponent = object  # forward declaration (python: "what is a forward declaration")

class cVisibilityGraph:
    self._connections: "cCollapsedVectorVector<cPointsOfVisibilityState>" = None
    self._costs: "cCollapsedVectorVector<tUnsigned32>" = None

    # prevent copying and assignment
    def __init__(self, cVisibilityGraph): ...
    self.operator = (const cVisibilityGraph&)

    # public:  (we are all consenting adults here)

    # called when generating preprocess, followed by build(), below
    def __init__(self):
        pass  # TODO(snake): port the rest of this

    # called when loading preprocess from persistence
    def __init__(self, is): ...

    def save(self, os) -> None: ...

    void
    def build(self, qc, silhouetteLookup, staticGraph, offMeshConnections): ...

    tSigned32
    def size(self):
        return SizeL(_connections)
    tSigned32
    def connectionsFrom(self, sourceState):
        return _connections.subVectorSize(sourceState.value())
    cPointsOfVisibilityState
    def connectionFrom(self, sourceState, connectionIndex):
        return _connections[sourceState.value()][connectionIndex]
    def connectionCost(self, sourceState, connectionIndex) -> "tUnsigned32":
        return _costs[sourceState.value()][connectionIndex]

# #endif
