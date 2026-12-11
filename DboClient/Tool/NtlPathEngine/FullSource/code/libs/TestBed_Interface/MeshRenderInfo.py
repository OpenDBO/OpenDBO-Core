# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/MeshRenderInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/MeshRenderInfo.cpp` (109 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from interface.MeshRenderInfo import *  # noqa: F403 (it is fine)
from cTestBed import *  # noqa: F403 (it is fine)
from interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.interface.iGraphicsInterface import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)

def __del__(self):
    clear()

void
def build(self, mesh3D):
    testBed = nSingletons.testBed()
    gip = testBed.getGIP()
    build(mesh3D, gip)

void
def build(self, meshFaceVertex):
    testBed = nSingletons.testBed()
    _gip = testBed.getGIP()

    clear()

    _geometrySet = _gip.newGeometrySet()

    f: "tSigned32" = None
    for f in range(0, meshFaceVertex.faces()):
        pointArray = [None] * 12  # was float[12]
        i: "tSigned32" = None
        for i in range(0, 3):
            v = meshFaceVertex.vertexIndex(f, i)
            pointArray[i * 3 + 0] = float(meshFaceVertex.vertexX(v))
            pointArray[i * 3 + 1] = float(meshFaceVertex.vertexY(v))
            pointArray[i * 3 + 2] = meshFaceVertex.vertexZ(v)
        _faceElements.push_back(_gip.newPolygon(3, pointArray, _geometrySet))
        pointArray[i * 3 + 0] = pointArray[0]
        pointArray[i * 3 + 1] = pointArray[1]
        pointArray[i * 3 + 2] = pointArray[2]
        for i in range(0, 3):
            _edgeElements.push_back(_gip.newLine(pointArray + i * 3, _geometrySet))

def clear(self) -> None:
    _faceElements.clear()
    _edgeElements.clear()
    if _gip:
        _gip.deleteGeometrySet(_geometrySet)
    _geometrySet = 0

void
def drawFaces(self):
    i: "tSigned32" = None
    for i in range(0, SizeL(_faceElements)):
        if _faceElements[i]:
            _gip.render(_faceElements[i])
def drawEdges(self) -> None:
    i: "tSigned32" = None
    for i in range(0, SizeL(_edgeElements)):
        _gip.render(_edgeElements[i])
def drawFace(self, index) -> None:
    if _faceElements[index]:
        _gip.render(_faceElements[index])
def drawEdge(self, index) -> None:
    _gip.render(_edgeElements[index])
