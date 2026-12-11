# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/CollisionQueries_NoPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/interface/CollisionQueries_NoPreprocess.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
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

from libs.Mesh2D.interface.tMesh_Iterators import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)

cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cConvexPoly = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")
cCompoundContextCollisionPreprocess = object  # forward declaration (python: "what is a forward declaration")
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cAgent = object  # forward declaration (python: "what is a forward declaration")

bool
def TestPointCollision_NoPreprocess(qc, shape, baseObstacles, contextObstacles, p, contextAgentToIgnore): ...

bool
def TestLineCollision_NoPreprocess(qc, shape, baseObstacles, contextObstacles, start, end, contextAgentToIgnore): ...

bool
def TestLineCollision_XY_NoPreprocess(qc, shape, baseObstacles, contextObstacles, start, targetP, endF, contextAgentToIgnore): ...
