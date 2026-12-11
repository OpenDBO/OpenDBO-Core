# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/ObstacleInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/ObstacleInfo.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef OBSTACLE_INFO_INCLUDED  (preprocessor? i barely know her)
OBSTACLE_INFO_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.InternalPosition import *  # noqa: F403 (it is fine)

cConvexPoly = object  # forward declaration (python: "what is a forward declaration")
iOutputStream = object  # forward declaration (python: "what is a forward declaration")

class cObstacleInfo:
    # public:  (we are all consenting adults here)

    self._position: "cInternalPosition" = None
    self._costToTraverse: "float" = None
    self._directionForCostToTraverse: "tPoint" = None

    def __init__(self):
        pass  # TODO(snake): port the rest of this

    def __init__(self, position, costToTraverse, directionForCostToTraverse):
        _position(position),
    _costToTraverse(costToTraverse),
    def _directionForCostToTraverse(self, directionForCostToTraverse):
        pass  # TODO(snake): port the rest of this

    # shape is passed in here to avoid changing the checksum
    # (since this shape is now stored elsewhere)
    def checksum(self, os, shape) -> None: ...

# #endif
