# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/CombineCircuits.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/PathEngine_Core/CombineCircuits.h` (62 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef COMBINE_CIRCUITS_INCLUDED  (preprocessor? i barely know her)
COMBINE_CIRCUITS_INCLUDED = True

from libs.Mesh2D.interface.tMesh_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T> class cMeshWithTrackedTransform  (duck typing has entered the chat)
cQueryContext = object  # forward declaration (python: "what is a forward declaration")
cObstacleInfo = object  # forward declaration (python: "what is a forward declaration")
cConvexPoly = object  # forward declaration (python: "what is a forward declaration")
cLocalisedConvexShapeSet = object  # forward declaration (python: "what is a forward declaration")

#.... to go
void
def CombineCircuits_WithInternalVertices_KeepPartitioned(qc, mesh, edgeExpansionPieces, baseObstacles, baseObstacleShapes, expansionShape, result, partitioned): ...

#.... to go
void
def CombineCircuits_WithInternalVertices(qc, mesh, edgeExpansionPieces, baseObstacles, baseObstacleShapes, expansionShape, result): ...

# edgeExpansion is destroyed during this call
void
def ConnectBaseObstacleCircuits(qc, edgeExpansion, baseObstacleExpansions, result, keepPartitioned, justGeneratePartitioned, partitioned): ...

# #endif
