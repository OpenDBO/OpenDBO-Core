# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/SourceDataLookup.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Content_Processing_3D/SourceDataLookup.cpp` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2007
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from SourceDataLookup import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)


def __init__(self, meshObjectPointers, solidObjects, meshAndFaceLookup):
    _meshObjectPointers(meshObjectPointers),
_solidObjects(solidObjects)
    _meshAndFaceLookup.swap(meshAndFaceLookup)

tSigned32
def faceAttribute(self, operandIndex, attribute):
    assertD(operandIndex != -1)  # should only ever be called for actual ground geometry
    if operandIndex < SizeL(_meshAndFaceLookup) / 2:
        # this face comes from face vertex source geometry
        tSigned32 meshIndex, faceInMesh
        meshIndex = _meshAndFaceLookup[operandIndex * 2]
        faceInMesh = _meshAndFaceLookup[operandIndex * 2 + 1]
        return _meshObjectPointers[meshIndex].faceAttribute(faceInMesh, attribute)
    # this face comes from solid object source data
    assertD(_solidObjects)
    operandIndex -= _solidObjects.numberOfConvexSolids()
    return _solidObjects.convexSolid_Attribute(operandIndex, attribute)
bool
def faceAttributesMatch(self, operandIndex1, operandIndex2):
    j: "tSigned32" = None
    for j in range(0, PE_FaceAttribute_Top + 1):
        if faceAttribute(operandIndex1, j) != faceAttribute(operandIndex2, j):
            return False
    return True

bool
def __operator___(self, f1, f2):
    return faceAttributesMatch(f1._operandIndex, f2._operandIndex)
