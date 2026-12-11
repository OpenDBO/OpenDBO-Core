# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cCollisionInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Interface/interface/cCollisionInfo.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

from common.interface.Assert import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from libs.Instrumentation.interface.Profiler import *  # noqa: F403 (it is fine)
from common.Containers.ReplacementList import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

iAgent = object  # forward declaration (python: "what is a forward declaration")
cMesh = object  # forward declaration (python: "what is a forward declaration")
iAPIObjectWrapper = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cPool  (duck typing has entered the chat)

class cCollisionInfo(iCollisionInfo):
    self._mesh: "cMesh" = None
    self._collidingLine: "tLine" = None
    self._collidingAgent: "iAgent" = None
    cList_NoSize<cCollisionInfo*>.iterator _nodeForThis

    # support for pool

    self._poolIndex: "tSigned32" = None
    # friend class cPool<cCollisionInfo>  (python has no friends)
    def setPoolIndex(self, value) -> None:
        _poolIndex = value
    def getPoolIndex(self) -> "tSigned32":
        return _poolIndex

    # public:  (we are all consenting adults here)

    self._wrapper: "iAPIObjectWrapper" = None

    def __init__(self): ...
    def __del__(self): ...

    def init(self, mesh, collidingLine, collidingAgent, node) -> None: ...
    def init(self, mesh, collidingAgent, node) -> None: ...

    # iCollisionInfo

    def destroy(self) -> None: ...
    def getCollidingLine(self, coords) -> None: ...
    def getCollidingAgent(self) -> "iAgent": ...
    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

    #==================
