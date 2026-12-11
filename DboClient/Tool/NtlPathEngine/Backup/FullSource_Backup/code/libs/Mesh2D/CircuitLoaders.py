# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/CircuitLoaders.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh2D/CircuitLoaders.cpp` (262 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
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
from CircuitLoaders import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.Mesh2DPersistence import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.CircuitElement import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshCut import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.GeometryPersistence import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.DocumentHandler import *  # noqa: F403 (it is fine)
from libs.ParseXML.interface.ParseXML import *  # noqa: F403 (it is fine)
from common.interface.Attributes import *  # noqa: F403 (it is fine)
from common.CLib.string import *  # noqa: F403 (it is fine)

def __init__(self, mesh):
    _mesh(mesh)

void
def init(self, attributes):
    value: "char" = None
    _startCapped = False
    value = GetValueForAttribute(attributes, "entry")
    if value == 0:
        # internal circuit
        _loops = True
        value = GetValueForAttribute(attributes, "start_face")
        assertD(value)
        FaceFromString(_mesh, value, _startFace)
        value = GetValueForAttribute(attributes, "startCap")
        if value:
            _loops = False
            _startCapped = True
            LineFromString(value, _startCap)
    else:
        assertD(GetValueForAttribute(attributes, "start_face") == 0)
        _loops = False
        edgeIndex = ValueAsLong(attributes, "entry")
        _entry_SI = _mesh.edgeAt(edgeIndex)
    _lines.clear()
    _intersects.clear()
    _hasIntersect.clear()
    _unconnected = ValueAsBoolWithDefault(attributes, "unconnected", False)

iXMLHandler*
def element(self, el, attributes):
    if strcmp(el, "element") == 0:
        value = GetValueForAttribute(attributes, "line")
        assertD(value)
        _lines.push_back(tLine())
        LineFromString(value, _lines.back())
        _intersects.push_back(tLine())
        _hasIntersect.push_back(False)
        value = GetValueForAttribute(attributes, "intersect")
        if value:
            LineFromString(value, _intersects.back())
            _hasIntersect.back() = True
        else:
            value = GetValueForAttribute(attributes, "endCap")
            if value:
                LineFromString(value, _intersects.back())
                _hasIntersect.back() = True
    return 0

void
def completed(self):
    assertD(not _lines.empty())

    ce: "cCircuitElement" = None
    previous = 0
    first = 0

    pos: "cMeshElement<tMesh>" = None
    j: "size_t" = None
    for j in range(0, _lines.size()):
        next_j = j+1
        if next_j==_lines.size():
            next_j=0

        traversal: "cEdgesTraversal" = None

        if j == 0:
            if _loops:
                traversal.init_InFace(_startFace)
            elif _startCapped:
                traversal.init_InFace(_startFace)
            else:
                traversal.init_Entry(_entry_SI)
        else:
            traversal.init_InFace(previous.lastFaceCrossed())

        intersect: "tLine" = None
        useIntersect: "bool" = None
        if _hasIntersect[j]:
            intersect = _intersects[j]
            useIntersect = True
        elif j + 1 < _lines.size() or _loops:
            intersect = _lines[next_j]
            useIntersect = True
        else:
            useIntersect = False

        f = traversal.lastFaceCrossed()
        edgeCrossed: "tEdge" = None
        if useIntersect:
            cIntersection_PointLike target(_lines[j], intersect)
            while TraverseToTarget_SI<tMesh>(f, _lines[j], target, edgeCrossed):
                traversal.pushEdgeCrossing(edgeCrossed)
        else:
            while TraverseToExit_SI<tMesh>(f, _lines[j], edgeCrossed):
                traversal.pushEdgeCrossing(edgeCrossed)
            traversal.pushExit(edgeCrossed)

        ce = cCircuitElement
        if j == 0 and _startCapped:
            if _hasIntersect[j]:
                ce.init_WithStartAndEndCaps(_lines[j], _startCap, _intersects[j], traversal)
            else:
                ce.init_WithStartCap(_lines[j], _startCap, traversal)
        else:
            if _hasIntersect[j]:
                ce.init_WithEndCap(_lines[j], _intersects[j], traversal)
            else:
                ce.init(_lines[j], traversal)
        if previous:
            previous.connectTo(*ce)
        previous=ce

        if j==0:
            first=ce

    if not _unconnected:
        previous.connectTo(*first)

    _result = cMeshCut(first)

cHandle<cMeshCut>
def getResult(self):
    return _result

# ========================

def __init__(self, mesh):
    _cutLoader(mesh)

void
def init(self, attributes):
    _result = tMeshCircuits

cHandle<tMeshCircuits>
def getResult(self):
    return _result

iXMLHandler*
def element(self, el, attributes):
    if getDepth() == 0 and strcmp(el, "circuit") == 0:
        _result._list.push_back(tMeshCutSequence)
        return self
    if getDepth() == 1 and strcmp(el, "cut") == 0:
        _cutLoader.init(attributes)
        return &_cutLoader
    return 0

void
def elementCompleted(self, elementHandler):
    if elementHandler != self:
        assertD(getDepth() == 1)
        assertD(elementHandler == _cutLoader)
        _result._list.back()._list.push_back(_cutLoader.getResult())
