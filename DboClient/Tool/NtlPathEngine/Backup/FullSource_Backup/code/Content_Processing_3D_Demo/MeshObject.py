# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/Content_Processing_3D_Demo/MeshObject.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/Content_Processing_3D_Demo/MeshObject.cpp` (105 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from MeshObject import *  # noqa: F403 (it is fine)
from LoadBaseMesh import *  # noqa: F403 (it is fine)
from libs.TestBed_Interface.interface.MeshRenderInfo import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.InstancedFaceVertexMesh_Float import *  # noqa: F403 (it is fine)
from libs.Content_Processing.interface.InstancedFaceVertexMesh_Float import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)

void
def invalidateCachedData(self):
    del _cachedInstance
    _cachedInstance = 0
    del _cachedRenderInfo
    _cachedRenderInfo = 0
void
def generateCachedDataIfNotValid(self):
    if _cachedInstance:
        return

    _cachedInstance = cInstancedFaceVertexMesh_Float( _base, _rotation, _scale, _translationX, _translationY, float(_translationZ) )

    _cachedRenderInfo = cMeshRenderInfo
    _cachedRenderInfo.build(*_cachedInstance)

def __init__(self, attributes):
    bSceneObject(attributes)
    _base = LoadBaseMesh(_type.c_str())
    _cachedInstance = 0
    _cachedRenderInfo = 0

def __del__(self):
    del _cachedInstance
    del _cachedRenderInfo
    del _base

void
def renderEdges(self):
    generateCachedDataIfNotValid()
    _cachedRenderInfo.drawEdges()
void
def renderFaces(self):
    generateCachedDataIfNotValid()
    _cachedRenderInfo.drawFaces()
iFaceVertexMesh*
def getCachedInstance(self):
    generateCachedDataIfNotValid()
    return _cachedInstance
void
def addAllPoints(self, addTo):
    mesh = *getCachedInstance()
    i: "tSigned32" = None
    for i in range(0, mesh.vertices()):
        x = mesh.vertexX(i)
        if x < -WORLD_RANGE or x > WORLD_RANGE:
            continue
        y = mesh.vertexY(i)
        if y < -WORLD_RANGE or y > WORLD_RANGE:
            continue
        z = tSigned32(mesh.vertexZ(i))
        if z < -WORLD_RANGE or z > WORLD_RANGE:
            continue
        addTo.push_back(tPoint3(x, y, z, WORLD_RANGE))
