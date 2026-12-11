# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/LoadedFaceVertexMesh.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing/LoadedFaceVertexMesh.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from interface.LoadedFaceVertexMesh import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)

tSigned32
def addVertex(self, x, y, z):
    result = vertices()
    _vertexXYs.push_back(x)
    _vertexXYs.push_back(y)
    _vertexZs.push_back(z)
    return result
tSigned32
def addFace(self, v0, v1, v2):
    assertD(v0 >= 0 and v0 < vertices())
    assertD(v1 >= 0 and v1 < vertices())
    assertD(v2 >= 0 and v2 < vertices())
    assertD(v0 != v1 and v0 != v2 and v1 != v2)
    result = faces()
    _faceVerts.push_back(v0)
    _faceVerts.push_back(v1)
    _faceVerts.push_back(v2)
    assertC(PE_FaceAttribute_Top == 6)
    _faceAttributes.push_back(0)
    _faceAttributes.push_back(-1)
    _faceAttributes.push_back(0)
    _faceAttributes.push_back(0)
    _faceAttributes.push_back(0)
    _faceAttributes.push_back(0)
    _faceAttributes.push_back(0)
    return result
void
def setAttribute(self, face, attribute, value):
    assertD(face >= 0 and face < faces())
    assertD(attribute >= 0 and attribute < PE_FaceAttribute_Top)
    _faceAttributes[face * (PE_FaceAttribute_Top + 1) + attribute] = value

iXMLHandler*
def element(self, el, attr):
    if strcmp(el, "vertex") == 0:
        _vertexXYs.push_back(ValueAsLong(attr, "x"))
        _vertexXYs.push_back(ValueAsLong(attr, "y"))
        _vertexZs.push_back(ValueAsPersistentFloat(attr, "z"))
        return 0
    if strcmp(el, "face") == 0:
        _faceVerts.push_back(ValueAsLong(attr, "v1"))
        _faceVerts.push_back(ValueAsLong(attr, "v2"))
        _faceVerts.push_back(ValueAsLong(attr, "v3"))

        assertC(PE_FaceAttribute_Top == 6)
        _faceAttributes.push_back(ValueAsLongWithDefault(attr, "a_surfaceType", 0))
        _faceAttributes.push_back(ValueAsLongWithDefault(attr, "a_sectionID", -1))
        _faceAttributes.push_back(ValueAsLongWithDefault(attr, "a_marksPortal", 0))
        _faceAttributes.push_back(ValueAsLongWithDefault(attr, "a_marksExternalShape", 0))
        _faceAttributes.push_back(ValueAsLongWithDefault(attr, "a_marksConnectingEdge", 0))
        _faceAttributes.push_back(ValueAsLongWithDefault(attr, "a_userData", 0))
        _faceAttributes.push_back(ValueAsLongWithDefault(attr, "a_marksTerrainPortal", 0))
        return 0
    return 0

tSigned32
def faceAttribute(self, face, attributeIndex):
    if attributeIndex <= PE_FaceAttribute_Top:
        return _faceAttributes[face * (PE_FaceAttribute_Top + 1) + attributeIndex]
    return -1
