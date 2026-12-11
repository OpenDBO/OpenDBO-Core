# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/FaceVertexToMesh3D.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/FaceVertexToMesh3D.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
The GIL will protect us.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

cCollapsedVertexFilter = object  # forward declaration (python: "what is a forward declaration")
cFaceVertexEdge = object  # forward declaration (python: "what is a forward declaration")
cExternalShapeInfo = object  # forward declaration (python: "what is a forward declaration")
cConnectingEdgeInfo = object  # forward declaration (python: "what is a forward declaration")
iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")

float
def ResolveRangeForConnectingEdge(mesh, edgeFV): ...

void
def FaceVertexToMesh3D(faceVertex, filterBySlope, maximumSlope, result, part, faceMapping, buildingConnections, connectingEdges, errorAttributes): ...
