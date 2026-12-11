# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/InstancedFaceVertexMesh.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing/InstancedFaceVertexMesh.cpp` (75 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Tested on Python 3.13. Untested on Python 3.13.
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
from InstancedFaceVertexMesh import *  # noqa: F403 (it is fine)
from QuantisedRotation import *  # noqa: F403 (it is fine)

def __init__(self, base, rotation, scale, translationX, translationY, translationZ, sectionID):
    _base = base
    QuantisedRotationCoefficients(rotation, _sinOf, _cosOf)
    _scale = scale
    _scaleF = float(scale)
    _translationX = translationX
    _translationY = translationY
    _translationZ = translationZ
    _sectionIDOverride = sectionID

# iFaceVertexMesh interface

tSigned32
def faces(self):
    return _base.faces()
tSigned32
def vertices(self):
    return _base.vertices()
tSigned32
def vertexIndex(self, face, vertexInFace):
    return _base.vertexIndex(face, vertexInFace)
tSigned32
def vertexX(self, vertex):
    return (_base.vertexX(vertex) * _cosOf + _base.vertexY(vertex) * _sinOf) / QuantisedRotationDivisor() * _scale + _translationX
tSigned32
def vertexY(self, vertex):
    return (_base.vertexY(vertex) * _cosOf - _base.vertexX(vertex) * _sinOf) / QuantisedRotationDivisor() * _scale + _translationY
float
def vertexZ(self, vertex):
    return _base.vertexZ(vertex) * _scaleF + _translationZ
tSigned32
def faceAttribute(self, face, attributeIndex):
    if attributeIndex == PE_FaceAttribute_SectionID and _sectionIDOverride != -1:
        return _sectionIDOverride
    return _base.faceAttribute(face, attributeIndex)
