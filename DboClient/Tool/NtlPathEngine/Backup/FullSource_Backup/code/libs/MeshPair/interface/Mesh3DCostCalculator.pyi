# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/interface/Mesh3DCostCalculator.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/interface/Mesh3DCostCalculator.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef MESH_3D_COST_CALCULATOR_INCLUDED  (preprocessor? i barely know her)
MESH_3D_COST_CALCULATOR_INCLUDED = True

from libs.Geometry.interface.tPoint import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D_Iterators import *  # noqa: F403 (it is fine)
from libs.PathEngine_Core.interface.iMovementCostCalculator import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cInternalPosition = object  # forward declaration (python: "what is a forward declaration")
cTranslationToOverlapped = object  # forward declaration (python: "what is a forward declaration")
# template <class T> class cMeshElement  (duck typing has entered the chat)

class cMesh3DCostCalculator(iMovementCostCalculator):
    self._tto: "cTranslationToOverlapped" = None
    self._surfaceTypes: "list" = None
    self._costs: "list" = None
    self._costDirections: "list" = None
    self._directionLengths: "list" = None

    def getFaceWithLowestCost(self, el) -> "tFace_3D": ...

    # public:  (we are all consenting adults here)

    # meshPair and surfaceTypes must be immutable over lifetime
    # cost and cost direction vectors are copied
    def __init__(self, tto, surfaceTypes, costs, costDirections): ...

    # iMovementCostCalculator

    def calculate(self, qc, from, to, blocked) -> "float": ...

# #endif
