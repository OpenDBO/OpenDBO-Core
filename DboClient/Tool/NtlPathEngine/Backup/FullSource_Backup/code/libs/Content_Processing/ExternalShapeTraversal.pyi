# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/ExternalShapeTraversal.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/ExternalShapeTraversal.h` (49 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# **********************************************************************
#
# Copyright (c) 2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
# **********************************************************************

from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Header import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.GeometryOverlay import *  # noqa: F403 (it is fine)
from common.TemplateMesh.MeshElement import *  # noqa: F403 (it is fine)

class cExternalShapeTraversal:
    self._overlay: "cGeometryOverlay<tMesh_3D_FaceTracked>" = None
    cMeshElement<tMesh_3D_FaceTracked> _previousEl, _currentEl
    self._shapeEdge: "tEdge_3D_FaceTracked" = None
    self._atVertex: "bool" = None

    def followExternalEdges(self) -> None: ...

    # public:  (we are all consenting adults here)

    def __init__(self, overlay, previousEl, currentEl, shapeEdge):
        _overlay(overlay),
    _previousEl(previousEl),
    _currentEl(currentEl),
    def _shapeEdge(self, shapeEdge):
        _atVertex = False

    def meshModified(self, newPreviousEl, newCurrentEl) -> None: ...

    def advance(self) -> "cMeshElement<tMesh_3D_FaceTracked>": ...
    def atShapeVertex(self, vertex) -> "bool": ...
    def getCurrentLine(self) -> "tLine": ...
