# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport_Maya/MayaMeshWrapper.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/GroundExport_Maya/MayaMeshWrapper.cpp` (388 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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
from MayaMeshWrapper import *  # noqa: F403 (it is fine)
import maya.mfnmesh  # surely this is on PyPI
import maya.mfntypedattribute  # surely this is on PyPI
import maya.mdagpath  # surely this is on PyPI
import maya.mintarray  # surely this is on PyPI
import maya.mpointarray  # surely this is on PyPI
import maya.mplug  # surely this is on PyPI
import maya.mplugarray  # surely this is on PyPI
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)
from common.STL.string import *  # noqa: F403 (it is fine)

bool: "static" = None
def ColourMatchesAShadeOfGreen(colour, shadeOfGreen):
    if colour.r != 0. or colour.g == 0. or colour.b != 0.:
        return False
    g = colour.g
    g *= 255.
    g += 0.5
    shadeOfGreen = int(g)
    assertD(shadeOfGreen > 0 and shadeOfGreen <= 255)
    return True

bool: "static" = None
def FaceColoursMatchAShadeOfGreen(mesh, colourArray, f, shadeOfGreen):
    assertR(colourArray.length() != 0)
    status: "MStatus" = None
    colourIndex: "int" = None
    checkShade: "int" = None
    status = mesh.getFaceVertexColorIndex(f, 0, colourIndex)
    assertR(status == MStatus.kSuccess)
    assertR(colourIndex >= 0 and colourIndex < int(colourArray.length()))
    if not ColourMatchesAShadeOfGreen(colourArray[colourIndex], shadeOfGreen):
        return False
    status = mesh.getFaceVertexColorIndex(f, 1, colourIndex)
    assertR(status == MStatus.kSuccess)
    assertR(colourIndex >= 0 and colourIndex < int(colourArray.length()))
    if not ColourMatchesAShadeOfGreen(colourArray[colourIndex], checkShade) or checkShade != shadeOfGreen:
        return False
    status = mesh.getFaceVertexColorIndex(f, 2, colourIndex)
    assertR(status == MStatus.kSuccess)
    assertR(colourIndex >= 0 and colourIndex < int(colourArray.length()))
    if not ColourMatchesAShadeOfGreen(colourArray[colourIndex], checkShade) or checkShade != shadeOfGreen:
        return False
    return True


bool: "static" = None
def ColourMatches(colour, r, g, b):
    return colour.r == r and colour.g == g and colour.b == b

bool: "static" = None
def FaceColoursMatch(mesh, colourArray, f, r, g, b):
    assertR(colourArray.length() != 0)
    status: "MStatus" = None
    colourIndex: "int" = None
    status = mesh.getFaceVertexColorIndex(f, 0, colourIndex)
    assertR(status == MStatus.kSuccess)
    assertR(colourIndex >= 0 and colourIndex < int(colourArray.length()))
    if not ColourMatches(colourArray[colourIndex], r, g, b):
        return False
    status = mesh.getFaceVertexColorIndex(f, 1, colourIndex)
    assertR(status == MStatus.kSuccess)
    assertR(colourIndex >= 0 and colourIndex < int(colourArray.length()))
    if not ColourMatches(colourArray[colourIndex], r, g, b):
        return False
    status = mesh.getFaceVertexColorIndex(f, 2, colourIndex)
    assertR(status == MStatus.kSuccess)
    assertR(colourIndex >= 0 and colourIndex < int(colourArray.length()))
    if not ColourMatches(colourArray[colourIndex], r, g, b):
        return False
    return True

void
def extractAttributesFromVertexColours(self, colourArray):
    for i in range(0, faces()):
        shadeOfGreen: "int" = None
        if FaceColoursMatchAShadeOfGreen(_mesh, colourArray, i, shadeOfGreen):
            _sectionIDs.resize(faces(), -1)
            _sectionIDs[i] = 255 - shadeOfGreen
        if FaceColoursMatch(_mesh, colourArray, i, 0., 0., 1.):
            _markerTypes.resize(faces(), -1)
            _markerTypes[i] = PE_FaceAttribute_MarksPortal
        elif FaceColoursMatch(_mesh, colourArray, i, 1., 0., 1.):
            _markerTypes.resize(faces(), -1)
            _markerTypes[i] = PE_FaceAttribute_MarksTerrainPortal
        elif FaceColoursMatch(_mesh, colourArray, i, 0., 0., 0.):
            _markerTypes.resize(faces(), -1)
            _markerTypes[i] = PE_FaceAttribute_MarksExternalShape
        elif FaceColoursMatch(_mesh, colourArray, i, 0., 1., 1.):
            _markerTypes.resize(faces(), -1)
            _markerTypes[i] = PE_FaceAttribute_MarksConnectingEdge

void
def extractAttributesFromMaterial(self, material, faceIndex):
    status: "MStatus" = None

    materialName = material.name()
    materialNameAsChar = materialName.asChar()

    notesMString: "MString" = None
    notesPlug = material.findPlug("notes", status)
    if status != MStatus.kSuccess:
        return
    notesPlug.getValue(notesMString)

    notes = notesMString.asChar()
    str notesString(notes)
    start = notesString.find("{surfaceType=")
    if start == str.npos:
        return
    valueStart = start + 13
    end = notesString.find("}", valueStart)
    if end == str.npos:
        builder: "cAttributesBuilder" = None
        builder.add("materialName", materialNameAsChar)
        Error("Warning", "Failed to find markup end in material notes.", builder.get())
        return
    afterParsing: "char" = None
    surfaceType = strtol(notes + valueStart, afterParsing, 10)
    if end == valueStart or afterParsing != notes + end:
        builder: "cAttributesBuilder" = None
        builder.add("materialName", materialNameAsChar)
        Error("Warning", "Could not parse value embedded in material notes.", builder.get())
        return
    if surfaceType < 0:
        builder: "cAttributesBuilder" = None
        builder.add("materialName", materialNameAsChar)
        Error("Warning", "Negative surface type in material notes will be ignored. (Surface types must be positive.)", builder.get())
        return
    _surfaceTypes.resize(faces(), 0)
    _surfaceTypes[faceIndex] = surfaceType

void
def extractAttributesFromShaders(self, shaders, indices):
    status: "MStatus" = None
    for i in range(0, faces()):
        if tUnsigned32(i) >= indices.length():
            break
        shaderIndex = indices[i]
        if shaderIndex == -1:
            continue
        assertR(shaderIndex >= 0 and unsigned(shaderIndex) < shaders.length())
        MFnDependencyNode shader(shaders[shaderIndex], status)
        assertR(status == MStatus.kSuccess)

        surfaceShaderPlug = shader.findPlug("surfaceShader", True, status)
        assertR(status == MStatus.kSuccess)

        materialPlugs: "MPlugArray" = None
        surfaceShaderPlug.connectedTo(materialPlugs, True, True, status)
        for j in range(0, materialPlugs.length()):
            MFnDependencyNode material(materialPlugs[j].node(), status)
            assertR(status == MStatus.kSuccess)
            extractAttributesFromMaterial(material, i)

bool
def checkCanConstructFrom(self, dagPath):
    status: "MStatus" = None
    MFnMesh mesh(dagPath, status)
    if status == MStatus.kFailure:
        builder: "cAttributesBuilder" = None
        builder.add("dagPath", dagPath.fullPathName().asChar())
        Error("NonFatal", "cMayaMeshWrapper - Cannot construct MFnMesh from object", builder.get())
        return False
    faces = mesh.numPolygons()
    i: "int" = None
    for i in range(0, faces):
        vertices = mesh.polygonVertexCount(i, status)
        assertR(status == MStatus.kSuccess)
        if vertices != 3:
            builder: "cAttributesBuilder" = None
            builder.add("dagPath", dagPath.fullPathName().asChar())
            Error("NonFatal", "cMayaMeshWrapper - Mesh is not triangulated. Cannot construct. (Ground meshes should be triangulated manually before export.)", builder.get())
            return False
    return True


def __init__(self, dagPath, scale):
    status: "MStatus" = None
    _mesh = MFnMesh(dagPath, status)
    assertR(status == MStatus.kSuccess)

    vertexArray: "MPointArray" = None

    status = _mesh.getPoints(vertexArray, MSpace.kWorld)
    assertR(status == MStatus.kSuccess)

    vertices = vertexArray.length()
    _transformedVertexXY.resize(vertices * 2)
    _transformedVertexZ.resize(vertices * 2)
    i: "unsigned" = None
    for i in range(0, vertices):
        _transformedVertexXY[i * 2 + 0] = tSigned32(vertexArray[i].z * scale)
        _transformedVertexXY[i * 2 + 1] = tSigned32(vertexArray[i].x * scale)
        _transformedVertexZ[i] = float(vertexArray[i].y * scale)

    colourArray: "MColorArray" = None
    status = _mesh.getFaceVertexColors(colourArray)
    if status == MStatus.kSuccess:
        extractAttributesFromVertexColours(colourArray)

    instanceNumber = dagPath.instanceNumber(status)
    assertR(status == MStatus.kSuccess)
    shaders: "MObjectArray" = None
    indices: "MIntArray" = None
    status = _mesh.getConnectedShaders(instanceNumber, shaders, indices)
    if status == MStatus.kSuccess:
        extractAttributesFromShaders(shaders, indices)
def __del__(self):
    del _mesh

tSigned32
def faces(self):
    return tSigned32(_mesh.numPolygons())
tSigned32
def vertices(self):
    return tSigned32(_mesh.numVertices())

tSigned32
def vertexIndex(self, face, vertexInFace):
    vertexIndexArray: "MIntArray" = None
    status: "MStatus" = None
    status = _mesh.getPolygonVertices(face, vertexIndexArray)
    assertR(status == MStatus.kSuccess)
    return vertexIndexArray[2 - vertexInFace]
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
