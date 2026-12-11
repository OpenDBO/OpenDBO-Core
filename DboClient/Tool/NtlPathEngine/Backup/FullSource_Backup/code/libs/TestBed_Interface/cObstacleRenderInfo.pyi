# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/cObstacleRenderInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/cObstacleRenderInfo.h` (59 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2006
# NTL TestBed
# Haesung, Cho
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef OBSTACLE_RENDER_INFO_INCLUDED  (preprocessor? i barely know her)
OBSTACLE_RENDER_INFO_INCLUDED = True

from libs.Geometry.interface.Vector3F import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D_Iterators import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut_Header import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.TranslationToOverlapped import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.VertexTypes import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.VertexBufferManager import *  # noqa: F403 (it is fine)

iGraphicsInterface = object  # forward declaration (python: "what is a forward declaration")

class cObstacleRenderInfo:
    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    def PushVector3F(self, vector) -> None: ...

    def Build(self, circuits, gip, translation) -> None: ...
    def BuildMeshCurSequence(self, cut_sequence, gip, translation) -> None: ...
    def BuildMeshCut(self, cut, gip, translation) -> None: ...
    def BuildCircuitElement_SI(self, gip, translation, el, startFace, approximateStartPoint) -> None: ...
    def BuildLineInFace(self, gip, f, p1, p2) -> None: ...

    def BuildVertexBuffer(self) -> None: ...

    def Render(self) -> None: ...

    # protected:  (we are all consenting adults here)
    self._obstacleElements: "list" = None
    self._vertexBuffer: "IDirect3DVertexBuffer9" = None
    self._vertexCount: "int" = None

# #endif
