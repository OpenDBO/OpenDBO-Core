# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/tMesh.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh2D/tMesh.cpp` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

from platform_common.Header import *  # noqa: F403 (it is fine)
from interface.tMesh import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ElementIndexing import *  # noqa: F403 (it is fine)

def __init__(self, p):
    _elementOn3D(-1),
_p(p)

tSigned32
def getTargetVertexIndex(self):
    type: "bMeshElement.eType" = None
    subIndex: "tSigned32" = None
    TypeAndSubIndexForElementIndex(_elementOn3D, type, subIndex)
    assertD(type == bMeshElement.VERTEX)
    return subIndex
