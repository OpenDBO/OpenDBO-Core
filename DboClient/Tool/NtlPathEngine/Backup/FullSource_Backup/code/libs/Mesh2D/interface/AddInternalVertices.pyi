# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/AddInternalVertices.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/interface/AddInternalVertices.h` (43 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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

from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

# template <class T> class cMeshWithTrackedTransform  (duck typing has entered the chat)
#class cObstacleInfo;
cInternalPosition = object  # forward declaration (python: "what is a forward declaration")

void
def AddInternalVertex(mesh, f, p): ...

void
def AddInternalVertices(mesh, circuits, frequency): ...

#void
#AddInternalVertices(cMeshWithTrackedTransform<tMesh>& mesh,
#                  const std::vector<cObstacleInfo>& obstacles,
#                  const int frequency);

void
def AddInternalVerticesInsideObstructions(mesh, circuits, frequency): ...

void
def AddInternalVertices(mesh, positions, vertexData): ...
