# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/ContextCollisionPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/interface/ContextCollisionPreprocess.h` (104 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef CONTEXT_COLLISION_PREPROCESS_INCLUDED  (preprocessor? i barely know her)
CONTEXT_COLLISION_PREPROCESS_INCLUDED = True

from libs.PathEngine_Core.interface.ManagedShapeSet import *  # noqa: F403 (it is fine)
from platform_common.ThreadSafeHandleTarget import *  # noqa: F403 (it is fine)
from common.Handle import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cAgent = object  # forward declaration (python: "what is a forward declaration")

class cContextCollisionPreprocess(bThreadSafeHandleTarget):
    self._shapeSet: "cHandle<cManagedShapeSet>" = None

    # these agents could potentially have been deleted by another thread
    # so useage must be restricted to comparison with other agent pointers, returning pointers for colliding shapes etc.
    list _ownerAgents

    self._isValid: "bool" = None

    # public:  (we are all consenting adults here)

    def __init__(self, facesInMesh):
        def _isValid(self, false):
            _shapeSet = cManagedShapeSet(facesInMesh)

    def isValid(self) -> "bool":
        return _isValid
    def setInvalid(self) -> None:
        _isValid = False
    def setValid(self) -> None:
        _isValid = True

    def clear(self) -> None:
        _shapeSet.clear()
        _ownerAgents.resize(0)
    def push_back(self, agent, scp) -> None:
        _shapeSet.push_back(scp)
        _ownerAgents.push_back(agent)
    def setCompleted(self) -> None:
        _shapeSet.setCompleted()

    def refShapeSet(self) -> "cLocalisedConvexShapeSet":
        return _shapeSet.refShapeSet()
    cHandle<cManagedShapeSet>
    def getShapeSet(self):
        return _shapeSet

    def getIndexForAgent(self, agent) -> "tSigned32":
        i: "tSigned32" = None
        for i in range(0, _ownerAgents.size()):
            if _ownerAgents[i] == agent:
                return i
        return -1
    cAgent*
    def getOwnerAgent(self, index):
        return _ownerAgents[index]

    def testPointCollision_IgnoringOneAgent(self, p, agentToIgnore) -> "bool": ...
    def getAllAgentsOverlapped(self, p, resultsBuffer) -> "tSigned32": ...
    def firstCollision(self, startF, line, collides, distanceAlong, collidingLine, collidingShape) -> None: ...

# #endif
