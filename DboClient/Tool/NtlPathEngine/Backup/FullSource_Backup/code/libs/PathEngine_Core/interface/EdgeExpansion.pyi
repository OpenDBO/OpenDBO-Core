# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/EdgeExpansion.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/EdgeExpansion.h` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PATHENGINE_CORE_EDGE_EXPANSION_DEFINED  (preprocessor? i barely know her)
PATHENGINE_CORE_EDGE_EXPANSION_DEFINED = True

from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cConvexPoly = object  # forward declaration (python: "what is a forward declaration")
cElementInFaceEntry = object  # forward declaration (python: "what is a forward declaration")
cElementLookupCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cCombinedLineCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cCombinedPointCollisionTester = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
cAxisFraction = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cMeshWithTrackedTransform  (duck typing has entered the chat)

class cEdgeExpansion_CornerInFaceIterator:
    # public:  (we are all consenting adults here)
    self._nextI: "tSigned32" = None
    self._p: "tPoint" = None
    def __init__(self):
        _nextI = 0

class cEdgeExpansion(bThreadSafeHandleTarget):
    self._edgeExpansion: "cHandle<tMeshCutSequence>" = None
    self._edgeExpansionElementCount: "tSigned32" = None
    list >* _lookup
    self._edgeExpansionCollisionTester: "cElementLookupCollisionTester" = None

    # public:  (we are all consenting adults here)

    tCornerInFaceIterator = cEdgeExpansion_CornerInFaceIterator

    # perform expansion
    def __init__(self, qc, mesh2D_NoInternalVertices, expandShape): ...

    # load from persistence
    def __init__(self, qc, is): ...

    def __del__(self): ...

    def save(self, os) -> None: ...

    def getElementCountRequirement(self) -> "tSigned32": ...

    #....... get rid of these
    def refEdgeExpansion(self) -> "tMeshCutSequence":
        return *_edgeExpansion
    #    const std::vector<std::vector<cElementInFaceEntry> >& refEdgeExpansionLookup() const
    #    {
    #        return *_lookup;
    #    }

    def firstCollision(self, qc, startF, line, collided, distanceAlong, collidingLine) -> None: ...
    def firstCollision(self, qc, startF, line, startFraction, endFraction, collided, distanceAlong, collidingLine) -> None: ...

    def refLineTester(self) -> "cElementLookupCollisionTester":
        return *_edgeExpansionCollisionTester
    def refPointTester(self) -> "cElementLookupCollisionTester":
        return *_edgeExpansionCollisionTester

    def iterateCornersInFace(self, fIndex, it) -> "bool": ...

    def elementsInFace(self, fIndex) -> "tSigned32": ...
    def elementInFaceInfo(self, fIndex, indexInFace) -> "cElementInFaceEntry": ...


# #endif
