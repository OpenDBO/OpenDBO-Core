# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/tMesh_TranslationBSP.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/MeshPair/tMesh_TranslationBSP.cpp` (46 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from interface.tMesh_TranslationBSP import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)

def __init__(self):
    _e3D.clear()
    _splitterIndex = -1
def __init__(self, e):
    _e3D = e
    _splitterIndex = -1

tLine
def GetEdgeLine(edge):
    return GetEdgeLine(edge._e3D)
tPoint
def GetEdgeAxis(edge):
    return GetEdgeAxis(edge._e3D)
tIntersection
def GetVertexPoint(edge):
    l = GetEdgeLine(edge._e3D)
    if l.side(GetEdgeLine(edge.prev()._e3D)) != SIDE_CENTRE:
        return tIntersection(GetEdgeLine(edge._e3D), GetEdgeLine(edge.prev()._e3D))
    return tIntersection(GetEdgeLine(edge._e3D), GetEdgeLine(edge.twin().next()._e3D))
