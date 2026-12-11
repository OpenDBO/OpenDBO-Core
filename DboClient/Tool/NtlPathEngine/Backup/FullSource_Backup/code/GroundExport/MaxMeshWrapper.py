# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/MaxMeshWrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/GroundExport/MaxMeshWrapper.cpp` (241 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004-2005
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from MaxMeshWrapper import *  # noqa: F403 (it is fine)
from Max import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

tSigned32: "static" = None
def ApproximateTowardsMinusInfinity(value):
    result = tSigned32(value)
    if float(result) != value and value < 0.:
        result -= 1
    return result

void: "static" = None
def TransformVertices(mesh, matrix, scale, negateY, resultXY, resultZ):
    verts = mesh.getNumVerts()
    resultXY.resize(verts * 2)
    resultZ.resize(verts)
    i: "tSigned32" = None
    for i in range(0, verts):
        multiplied = mesh.verts[i] * matrix
        if negateY:
            multiplied.y = -multiplied.y
        resultXY[i * 2 + 0] = ApproximateTowardsMinusInfinity(multiplied.x * scale)
        resultXY[i * 2 + 1] = ApproximateTowardsMinusInfinity(multiplied.y * scale)
        resultZ[i] = multiplied.z * scale

bool: "static" = None
def FaceColoursMatch(mesh, colourIndex0, colourIndex1, colourIndex2, r, g, b):
    return mesh.vertCol[colourIndex0].x == r
    and mesh.vertCol[colourIndex0].y == g
    and mesh.vertCol[colourIndex0].z == b
    and mesh.vertCol[colourIndex1].x == r
    and mesh.vertCol[colourIndex1].y == g
    and mesh.vertCol[colourIndex1].z == b
    and mesh.vertCol[colourIndex2].x == r
    and mesh.vertCol[colourIndex2].y == g
    and mesh.vertCol[colourIndex2].z == b

bool: "static" = None
def FaceColoursMatchAShadeOfGreen(mesh, colourIndex0, colourIndex1, colourIndex2, r, shade, b):
    g = mesh.vertCol[colourIndex0].y
    if g == 0.:
        return False
    if mesh.vertCol[colourIndex0].x == r and mesh.vertCol[colourIndex0].z == b and mesh.vertCol[colourIndex1].x == r and mesh.vertCol[colourIndex1].y == g and mesh.vertCol[colourIndex1].z == b and mesh.vertCol[colourIndex2].x == r and mesh.vertCol[colourIndex2].y == g and mesh.vertCol[colourIndex2].z == b:
        g *= 255.
        g += 0.5
        shade = int(g)
        assertD(shade > 0 and shade <= 255)
        return True
    else:
        return False

def __init__(self, mesh, matrix, useMaterialIDs, setTerrainLayer, externalShapeAndPortalMarkers, scale, negateY):
    _mesh(mesh),
_negateY(negateY)
    TransformVertices(mesh, matrix, scale, negateY, _transformedVertexXY, _transformedVertexZ)

    i: "tSigned32" = None
    for i in range(0, faces()):
        if useMaterialIDs and _mesh.faces[i].getMatID() != 0:
            _surfaceTypes.resize(_mesh.getNumFaces(), 0)
            _surfaceTypes[i] = _mesh.faces[i].getMatID()
        if _mesh.vertCol:
            colourFace = _mesh.vcFace[i]
            colourIndex0 = colourFace.t[2]
            colourIndex1 = colourFace.t[1]
            colourIndex2 = colourFace.t[0]
            shadeOfGreen: "int" = None
            if setTerrainLayer and FaceColoursMatchAShadeOfGreen(mesh, colourIndex0, colourIndex1, colourIndex2, 0., shadeOfGreen, 0.):
                _sectionIDs.resize(_mesh.getNumFaces(), -1)
                _sectionIDs[i] = 255 - shadeOfGreen
            if externalShapeAndPortalMarkers:
                if FaceColoursMatch(mesh, colourIndex0, colourIndex1, colourIndex2, 0., 0., 1.):
                    _markerTypes.resize(_mesh.getNumFaces(), -1)
                    _markerTypes[i] = PE_FaceAttribute_MarksPortal
                elif FaceColoursMatch(mesh, colourIndex0, colourIndex1, colourIndex2, 1., 0., 1.):
                    _markerTypes.resize(_mesh.getNumFaces(), -1)
                    _markerTypes[i] = PE_FaceAttribute_MarksTerrainPortal
                elif FaceColoursMatch(mesh, colourIndex0, colourIndex1, colourIndex2, 0., 0., 0.):
                    _markerTypes.resize(_mesh.getNumFaces(), -1)
                    _markerTypes[i] = PE_FaceAttribute_MarksExternalShape
                elif FaceColoursMatch(mesh, colourIndex0, colourIndex1, colourIndex2, 0., 1., 1.):
                    _markerTypes.resize(_mesh.getNumFaces(), -1)
                    _markerTypes[i] = PE_FaceAttribute_MarksConnectingEdge

tSigned32
def faces(self):
    return _mesh.getNumFaces()
tSigned32
def vertices(self):
    return _mesh.getNumVerts()

tSigned32
def vertexIndex(self, face, vertexInFace):
    if _negateY:
        return _mesh.faces[face].v[vertexInFace]
    return _mesh.faces[face].v[2 - vertexInFace]
tSigned32
def vertexX(self, vertex):
    return _transformedVertexXY[vertex * 2 + 0]
tSigned32
def vertexY(self, vertex):
    return _transformedVertexXY[vertex * 2 + 1]
float
def vertexZ(self, vertex):
    return _transformedVertexZ[vertex]

tSigned32
def faceAttribute(self, face, attributeIndex):
    if attributeIndex == PE_FaceAttribute_SurfaceType:
        if _surfaceTypes.empty():
            return 0
        return _surfaceTypes[face]
    if attributeIndex == PE_FaceAttribute_SectionID:
        if _sectionIDs.empty():
            return -1
        return _sectionIDs[face]
    if attributeIndex == PE_FaceAttribute_MarksPortal or attributeIndex == PE_FaceAttribute_MarksTerrainPortal or attributeIndex == PE_FaceAttribute_MarksExternalShape or attributeIndex == PE_FaceAttribute_MarksConnectingEdge:
        if _markerTypes.empty():
            return 0
        if _markerTypes[face] == attributeIndex:
            return 1
        return 0
    if attributeIndex == PE_FaceAttribute_UserData:
        return 0
    return -1
