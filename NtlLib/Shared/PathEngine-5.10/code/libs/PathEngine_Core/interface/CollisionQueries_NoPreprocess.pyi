# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/CollisionQueries_NoPreprocess.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/PathEngine_Core/interface/CollisionQueries_NoPreprocess.h` (53 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Ported in a single weekend fuelled entirely by senzu beans.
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
