# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/GenerateMapping.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/MeshPair/GenerateMapping.cpp` (50 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.GenerateMapping import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Delaunay import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Triangulate import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParsedXMLElement import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ElementIndexing import *  # noqa: F403 (it is fine)

tMesh*
def GenerateIdentityMapping(mesh3D):
    result = tMesh
    result.copyStructure(mesh3D)
    i: "tSigned32" = None
    for i in range(0, mesh3D.faces()):
        if mesh3D.faceDataAt(i).isExternal():
            result.faceDataAt(i) = tMesh.tFaceData.externalFace()
    for i in range(0, mesh3D.vertices()):
        result.vertDataAt(i)._p = GetVertexPoint(mesh3D.vertAt(i))
        result.vertDataAt(i).setElementOn3DIndex(ElementIndexForTypeAndSubIndex(bMeshElement.VERTEX, i))
    return result

void
def OptimiseMapping(mapping):
    RemoveInternalVertices(mapping)
    RemoveInlineEdgeVertices(mapping, cNullVertexFilter<tVertex>())
    filter: "cDelaunayFilter_NoEdgesOnExternalFaces<tMesh>" = None
    Delaunay(mapping, filter)
    SimplifyMesh(mapping, filter)
