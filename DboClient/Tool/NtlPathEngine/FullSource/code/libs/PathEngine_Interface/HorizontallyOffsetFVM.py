# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/HorizontallyOffsetFVM.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Interface/HorizontallyOffsetFVM.cpp` (56 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2004
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from HorizontallyOffsetFVM import *  # noqa: F403 (it is fine)

def __init__(self, base, offsetX, offsetY):
    _base(base),
_offsetX(offsetX),
_offsetY(offsetY)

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
    return _base.vertexX(vertex) + _offsetX
tSigned32
def vertexY(self, vertex):
    return _base.vertexY(vertex) + _offsetY
float
def vertexZ(self, vertex):
    return _base.vertexZ(vertex)
tSigned32
def faceAttribute(self, face, attributeIndex):
    return _base.faceAttribute(face, attributeIndex)
