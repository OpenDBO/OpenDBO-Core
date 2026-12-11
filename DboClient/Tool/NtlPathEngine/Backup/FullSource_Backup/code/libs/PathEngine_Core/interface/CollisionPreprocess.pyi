# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/CollisionPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/CollisionPreprocess.h` (140 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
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

# #ifndef PATHENGINE_CORE_COLLISION_PREPROCESS_DEFINED  (preprocessor? i barely know her)
PATHENGINE_CORE_COLLISION_PREPROCESS_DEFINED = True

from libs.PathEngine_Core.interface.iFirstCollisionTester import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.ManagedShapeSet import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.EdgeExpansion import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cConvexPoly = object  # forward declaration (python: "what is a forward declaration")
cAxisFraction = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShape = object  # forward declaration (python: "what is a forward declaration")
cAttributesBuilder = object  # forward declaration (python: "what is a forward declaration")
cElementInFaceEntry = object  # forward declaration (python: "what is a forward declaration")
cElementLookupCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cObstacleInfo = object  # forward declaration (python: "what is a forward declaration")
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
iXMLInputStream = object  # forward declaration (python: "what is a forward declaration")
iXMLOutputStream = object  # forward declaration (python: "what is a forward declaration")
cCombinedLineCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cCombinedPointCollisionTester = object  # forward declaration (python: "what is a forward declaration")
cEdgeExpansion = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cMeshWithTrackedTransform  (duck typing has entered the chat)

class cCollisionPreprocess(bThreadSafeHandleTarget):
    self._attributesBuilder: "cAttributesBuilder" = None

    self._edgeExpansion: "cHandle<cEdgeExpansion>" = None
    self._baseObstacleExpansions: "cHandle<cManagedShapeSet>" = None

    self._baseLineTester_All: "cCombinedLineCollisionTester" = None
    self._basePointTester_All: "cCombinedPointCollisionTester" = None

    def processAttributes(self, attributes) -> None: ...

    void
    def buildBaseObstacleShapes(self, qc, baseObstacles, baseObstacleShapes, expandShape): ...

    def constructorCommon(self, qc, baseObstacles, baseObstacleShapes, expandShape, attributes) -> None: ...

    # public:  (we are all consenting adults here)

    # perform expansion
    def __init__(self, qc, mesh2D_NoInternalVertices, baseObstacles, baseObstacleShapes, expandShape, attributes): ...

    # load from persistence
    def __init__(self, qc, is, baseObstacles, baseObstacleShapes, expandShape, attributes): ...

    def __del__(self): ...

    def save(self, os) -> None: ...

    def getAttributes(self) -> "char *const": ...

    def getElementCountRequirement(self) -> "tSigned32": ...

    def refEdgeExpansion(self) -> "tMeshCutSequence": ...
    #    const std::vector<std::vector<cElementInFaceEntry> >& refEdgeExpansionLookup() const;
    def getEdgeExpansion(self) -> "cHandle<cEdgeExpansion>":
        return _edgeExpansion

    const cLocalisedConvexShapeSet&
    def refBaseObstacleExpansions(self):
        return _baseObstacleExpansions.refShapeSet()
    def getBaseObstacleExpansions(self) -> "cHandle<cManagedShapeSet>":
        return _baseObstacleExpansions

    def firstCollision(self, qc, startF, line, collided, distanceAlong, collidingLine) -> None: ...
    def firstCollision(self, qc, startF, line, startFraction, endFraction, collided, distanceAlong, collidingLine) -> None: ...

    def refLineTester_All(self) -> "cCombinedLineCollisionTester":
        return *_baseLineTester_All
    def refPointTester_All(self) -> "cCombinedPointCollisionTester":
        return *_basePointTester_All
    def refLineTester_Edges(self) -> "cElementLookupCollisionTester": ...
    def refPointTester_Edges(self) -> "cElementLookupCollisionTester": ...

    def majorVersion(self) -> "tSigned32": ...
    def minorVersion(self) -> "tSigned32": ...

# #endif
