# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/LoadMesh3D.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/LoadMesh3D.cpp` (164 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Segfaults have been replaced with AttributeError, which is friendlier.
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
from interface.LoadMesh3D import *  # noqa: F403 (it is fine)
from platform_common.CoordinateRanges import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ValidateMeshConnections import *  # noqa: F403 (it is fine)

def __init__(self, mesh):
    _mesh(mesh)

iXMLHandler*
def element(self, el, attr):
    if strcmp(el, "vert") == 0:
        x = ValueAsLong(attr, "x")
        y = ValueAsLong(attr, "y")
        _vertices.push_back(_mesh.addUnconnectedVertex(tMesh_3D.tVertexData(x, y)))
        _heights.push_back(ValueAsPersistentFloatWithDefault(attr, "z", 0.))
    return 0

def __init__(self):
    _vertexLoader(_meshResult)
    _reportedBadConnection = False
void
def swapOutResultAndClear(self, swapOutTo):
    e = _meshResult.beginEdge()
    while e.valid():
        _meshResult.initialiseEdgeVertexIfUninitialised(e)
        e.toNextInMesh()
    _meshResult.eraseUninitialisedVertices()
    _meshResult.fixEdgesForAnyMultiplyAssignedVerts()
    assertD(ValidateMeshConnections(_meshResult))
    assertD(swapOutTo.empty())
    _meshResult.swap(swapOutTo)
    _reportedBadConnection = False

tEdge_3D: "static" = None
def GetConnectingEdge(target, f):
    e = tMesh_3D.beginEdge(f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e.vertex() == target.next().vertex() and e.next().vertex() == target.vertex():
            return e
    while e.toNextInFace():
        return e

iXMLHandler*
def element(self, el, attr):
    if getDepth() == 0:
        if strcmp(el, "verts") == 0:
            return &_vertexLoader
        if strcmp(el, "tris") == 0:
            return self
        return 0
    if strcmp(el, "tri") != 0:
        return 0

    edgeData = [None] * 3  # was tMesh_3D.tEdgeData[3]
    vertices = [None] * 3  # was tVertex_3D[3]
    connections = [None] * 3  # was tSigned32[3]
    v: "tSigned32" = None

    v = ValueAsLong(attr, "edge0StartVert")
    vertices[0] = _vertexLoader._vertices[v]
    edgeData[0]._z = ValueAsPersistentFloatWithDefault(attr, "edge0StartZ", _vertexLoader._heights[v])
    connections[0] = ValueAsLongWithDefault(attr, "edge0Connection", -1)

    v = ValueAsLong(attr, "edge1StartVert")
    vertices[1] = _vertexLoader._vertices[v]
    edgeData[1]._z = ValueAsPersistentFloatWithDefault(attr, "edge1StartZ", _vertexLoader._heights[v])
    connections[1] = ValueAsLongWithDefault(attr, "edge1Connection", -1)

    v = ValueAsLong(attr, "edge2StartVert")
    vertices[2] = _vertexLoader._vertices[v]
    edgeData[2]._z = ValueAsPersistentFloatWithDefault(attr, "edge2StartZ", _vertexLoader._heights[v])
    connections[2] = ValueAsLongWithDefault(attr, "edge2Connection", -1)

    f = _meshResult.addFaceAtEnd_LeaveVertsUninitialised(tMesh_3D.tFaceData(), 3, edgeData, vertices)
    i: "tSigned32" = None
    e = tMesh_3D.beginEdge(f)
    while True:  # was: for(i = 0; i != 3; ++i, ++e)  TODO(snake): figure out what this loop does
        connection = connections[i]
        if connection < -1 or connection >= _meshResult.faces() - 1:
            if not _reportedBadConnection:
                attributes: "cAttributesBuilder" = None
                attributes.add("errorcode", "10")
                attributes.add("polygonindex", _meshResult.faces() - 1)
                attributes.add("edgeindexinpolygon", i)
                attributes.add("connection", connection)
                Error("NonFatal","Loading mesh from xml: bad value for polygon connection, ignored." " Only one connection error reported per mesh.", attributes.get())
                _reportedBadConnection = True
        elif connection != -1:
            connectTo = GetConnectingEdge(e, _meshResult.faceAt(connection))
            if not connectTo.valid():
                if not _reportedBadConnection:
                    attributes: "cAttributesBuilder" = None
                    attributes.add("polygonindex", _meshResult.faces() - 1)
                    attributes.add("edgeindexinpolygon", i)
                    attributes.add("connection", connection)
                    Error("NonFatal", "Could not make connection," " connection is not reciprocated or vertices do not match across the connection." " This connection will be skipped." " Only one connection error reported per mesh.", attributes.get())
                    _reportedBadConnection = True
            else:
                _meshResult.connectEdges_LeaveVertsUninitialised(e, connectTo)
    return 0
