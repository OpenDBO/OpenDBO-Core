# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cCollisionContext.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cCollisionContext.h` (121 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Braces were removed for your safety. Indentation is now load-bearing.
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

# #ifndef C_COLLISION_CONTEXT_INCLUDED  (preprocessor? i barely know her)
C_COLLISION_CONTEXT_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from platform_common.Mutex import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cMesh = object  # forward declaration (python: "what is a forward declaration")
cObstacleSet = object  # forward declaration (python: "what is a forward declaration")
cAgent = object  # forward declaration (python: "what is a forward declaration")
cCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cPathfindPreprocess = object  # forward declaration (python: "what is a forward declaration")
cContextCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cContextPathfindPreprocess = object  # forward declaration (python: "what is a forward declaration")
cSurfaceTypeCosts = object  # forward declaration (python: "what is a forward declaration")
cCompoundContextCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")

class cCollisionContext(iCollisionContext):
    # immutable
    self._mesh: "cMesh" = None
    self._indexInMesh: "tSigned32" = None

    # protected by _mesh->_agentsAndContextsMutex
    mutable list > _obstacleSets
    self._preprocessedSet: "tSigned32" = None

    self._internalMutex: "cMutex" = None
    self._surfaceTypeCosts: "cSurfaceTypeCosts" = None
    tPoint _boundsMin, _boundsMax
    self._boundsValid: "bool" = None

    self._preprocessMutex: "cMutex" = None
    self._preprocessValid: "bool" = None  # when this is false, _pathfindPreprocess should all be zero
    mutable list > _pathfindPreprocess  # per preprocess shape
    self._obstacleSetStateHandles: "list" = None  # per obstacle set

    def invalidatePathfindingPreprocess(self) -> None: ...

    # must be called under _mesh->_agentsAndObstacleSetsMutex
    def doSwapOutObstacleSet(self, i) -> None: ...
    def reapObstacleSets(self) -> None: ...

    # must be called under _mesh->_agentsAndObstacleSetsMutex and _preprocessMutex
    def getObstacleSetStateHandles(self) -> None: ...
    def obstacleSetStateChanged(self) -> "bool": ...

    # public:  (we are all consenting adults here)

    self._wrapper: "iAPIObjectWrapper" = None

    def __init__(self, mesh): ...
    def setIndexInMesh(self, value) -> None: ...  # must be called post construction

    def __del__(self): ...

    # iCollisionContext

    def destroy(self) -> None: ...
    def addAgent(self, agent) -> None: ...
    def removeAgent(self, agent) -> None: ...
    def getNumberOfAgents(self) -> "tSigned32": ...
    def getAgent(self, index) -> "iAgent": ...
    def includes(self, agent) -> "bool": ...
    def addObstacleSet(self, context) -> None: ...
    def removeObstacleSet(self, context) -> None: ...
    def getNumberOfObstacleSets(self) -> "tSigned32": ...
    def getObstacleSet(self, index) -> "iObstacleSet": ...
    def updateCollisionPreprocessFor(self, shape) -> None: ...
    def updatePathfindingPreprocessFor(self, shape) -> None: ...
    def setSurfaceTypeTraverseCost(self, surfaceType, cost) -> None: ...
    def setSurfaceTypeTraverseCostDirection(self, surfaceType, directionVectorX, directionVectorY) -> None: ...
    def setQueryBounds(self, bounds) -> None: ...
    def clearQueryBounds(self) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #=================

    def addUnexpandedPreprocess(self, qc, addTo) -> None: ...
    def addCollisionPreprocessFor(self, qc, i, addTo) -> None: ...

    void
    def getPathfindingPreprocessesFor(self, qc, i, addCollisionPreprocessTo, basePathfindPreprocess, dynamicPathfindPreprocess): ...

    def refMesh(self) -> "cMesh":
        return * _mesh

    def surfaceTypeCostsEmpty(self) -> "bool": ...
    def cloneSurfaceTypeCosts(self) -> "cSurfaceTypeCosts": ...

def FromI(ptr) -> "cCollisionContext":
    return cCollisionContext(ptr)

# #endif
