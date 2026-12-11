# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cObstacleSet.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cObstacleSet.h` (118 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
This file is now 100% Pythonic, according to a guy we asked.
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

# #ifndef C_OBSTACLE_SET_INCLUDED  (preprocessor? i barely know her)
C_OBSTACLE_SET_INCLUDED = True

from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from common.ModifiedStateTracker import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from platform_common.Mutex import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cMesh = object  # forward declaration (python: "what is a forward declaration")
cAgent = object  # forward declaration (python: "what is a forward declaration")
cCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cPathfindPreprocess = object  # forward declaration (python: "what is a forward declaration")
cContextCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cContextPathfindPreprocess = object  # forward declaration (python: "what is a forward declaration")
cCompoundContextCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")

class cObstacleSet(iObstacleSet, bThreadSafeHandleTarget):
    # immutable
    self._mesh: "cMesh" = None
    self._indexInMesh: "tSigned32" = None  # for removal from meshes held vector, and for agents to track containing sets
    self._markedForPreprocessing: "bool" = None

    # protected by _mesh->_agentsAndObstacleSetsMutex
    list _agentVector

    self._preprocessMutex: "cMutex" = None
    self._unexpandedPreprocess: "cHandle<cContextCollisionPreprocess>" = None
    mutable list > _collisionPreprocess
    self._pathfindingStateTracker: "cModifiedStateTracker" = None
    mutable list > _pathfindPreprocess

    self._hasBeenDestroyed: "bool" = None

    def collisionAndPathfindingStateModified(self) -> None: ...
    def pathfindingStateOnlyModified(self) -> None: ...

    # public:  (we are all consenting adults here)

    self._wrapper: "iAPIObjectWrapper" = None

    def __init__(self, mesh, attributes): ...
    def setIndexInMesh(self, value) -> None: ...  # must be called post construction

    def __del__(self): ...

    # iObstacleSet

    def destroy(self) -> None: ...
    def addAgent(self, agent) -> None: ...
    def removeAgent(self, agent) -> None: ...
    def getNumberOfAgents(self) -> "tSigned32": ...
    def getAgent(self, index) -> "iAgent": ...
    def includes(self, agent) -> "bool": ...
    def size(self) -> "tSigned32": ...
    def empty(self) -> "bool": ...
    def updateCollisionPreprocessFor(self, shape) -> None: ...
    def updatePathfindingPreprocessFor(self, shape) -> None: ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #=================

    def getUnexpandedPreprocess(self, qc) -> "cHandle<cContextCollisionPreprocess>": ...
    def getCollisionPreprocessFor(self, qc, i) -> "cHandle<cContextCollisionPreprocess>": ...
    def getPathfindPreprocessFor(self, qc, i) -> "cHandle<cPathfindPreprocess>": ...

    def addAgentsToPathfindPreprocess(self, qc, expansionShapeIndex, cp, pp, boundsValid, boundsMin, boundsMax, addTo) -> None: ...

    def notifyAgentChangeAffectingCollisionAndPathfindingState(self) -> None: ...
    def notifyAgentChangeAffectingPathfindingStateOnly(self) -> None: ...

    def addUnexpandedPreprocess(self, qc, addTo) -> None: ...
    def addCollisionPreprocessFor(self, qc, index, addTo) -> None: ...

    def getPathfindingStateHandle(self) -> "tUnsigned32": ...
    def pathfindingStateHasBeenModifiedSince(self, stateHandle) -> "bool": ...

    def hasBeenDestroyed(self) -> "bool":
        return _hasBeenDestroyed

    def isMarkedForPreprocessing(self) -> "bool":
        return _markedForPreprocessing

def FromI(ptr) -> "cObstacleSet":
    return cObstacleSet(ptr)

# #endif
