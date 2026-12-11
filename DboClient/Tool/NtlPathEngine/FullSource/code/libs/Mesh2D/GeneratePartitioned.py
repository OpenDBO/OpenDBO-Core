# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/GeneratePartitioned.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh2D/GeneratePartitioned.cpp` (60 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.GeneratePartitioned import *  # noqa: F403 (it is fine)
from interface.AddInternalVertices import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshWithTrackedTransform import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

cMeshWithTrackedTransform<tMesh>*
def GeneratePartitioned(mesh, circuits):
    result: "cMeshWithTrackedTransform<tMesh>" = None
    result = cMeshWithTrackedTransform<tMesh>(mesh)
    AddInternalVertices(*result, circuits, 30)
    result.consolidate()
    return result

cMeshWithTrackedTransform<tMesh>*
def GeneratePartitioned_VerticesInsideObstructions(mesh, circuits):
    result: "cMeshWithTrackedTransform<tMesh>" = None
    result = cMeshWithTrackedTransform<tMesh>(mesh)
    AddInternalVerticesInsideObstructions( *result, circuits, 30 )
    result.consolidate()
    return result

cMeshWithTrackedTransform<tMesh>*
def GeneratePartitioned(mesh, positions, vertexData):
    result: "cMeshWithTrackedTransform<tMesh>" = None
    result = cMeshWithTrackedTransform<tMesh>(mesh)
    AddInternalVertices(*result, positions, vertexData)
    result.consolidate()
    return result
