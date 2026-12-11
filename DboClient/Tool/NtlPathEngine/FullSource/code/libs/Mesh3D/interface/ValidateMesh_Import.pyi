# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/interface/ValidateMesh_Import.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/interface/ValidateMesh_Import.h` (149 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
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

from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint_Multiplication import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.interface.Error import *  # noqa: F403 (it is fine)
from common.AttributesBuilder import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.utility import *  # noqa: F403 (it is fine)

# template <class tMesh> bool  (duck typing has entered the chat)
def ValidateMesh_Import_AllowDeadEntries(mesh, faceMappings=0):
    attributes: "cAttributesBuilder" = None
    typename tMesh.edge e
    typename tMesh.face f

    if mesh.empty():
        Error("NonFatal", "Mesh Validation: Mesh must contain at least one polygon. Validation fails.",attributes.get())
        return False

    # external faces must all be at end of face ordering
    # asserts are used here, because external faces are added after import
    f = mesh.beginFace()
    while 1:
        assertD(f.valid())
        if f.isExternal():
            f += 1
            break
        f += 1
    while f.valid():
        assertD(f.isExternal())
        f += 1

    e=mesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        tSigned32 x,y
        p = GetVertexPoint(e)
        x=p.getX()
        y=p.getY()

        if x<-WORLD_RANGE or x>WORLD_RANGE or y<-WORLD_RANGE or y>WORLD_RANGE:
            if faceMappings:
                indexIn3D = e.face().index()
                attributes.add("meshPart", (*faceMappings)[indexIn3D].first)
                attributes.add("faceIndex", (*faceMappings)[indexIn3D].second)
            p = GetVertexPoint(e)
            attributes.add("x", p.getX())
            attributes.add("y", p.getY())
            attributes.add("allowed_range", WORLD_RANGE)
            Error("NonFatal", "Mesh Validation: Vertex is outside allowed range. Validation Fails.",attributes.get())
            return False
    while e.toNextInMesh():


        f=mesh.beginFace()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if f.isExternal():
            continue

        e = tMesh.beginEdge(f)
        if CountEdgesAround(e) != 3:
            if faceMappings:
                indexIn3D = f.index()
                attributes.add("meshPart", (*faceMappings)[indexIn3D].first)
                attributes.add("faceIndex", (*faceMappings)[indexIn3D].second)
            Error("NonFatal", "Mesh Validation: Face has number of edges not equal to 3. Validation Fails.",attributes.get())
            return False

        tLine line(GetVertexPoint(e),GetVertexPoint(e.next()))
        test = GetVertexPoint(e.prev())
        if line.side(test)!=SIDE_RIGHT:
            if faceMappings:
                indexIn3D = f.index()
                attributes.add("meshPart", (*faceMappings)[indexIn3D].first)
                attributes.add("faceIndex", (*faceMappings)[indexIn3D].second)
            Error("NonFatal", "Mesh Validation: Face has zero area or is not clockwise (as seen from above). Validation Fails.",attributes.get())
            return False
    while (f += 1).valid():

        return True

# template <class tMesh> bool  (duck typing has entered the chat)
def ValidateMesh_Import(mesh, faceMappings=0):
    assertD(not mesh.hasDeadEntries())
    return ValidateMesh_Import_AllowDeadEntries(mesh, faceMappings)

# template <class tMesh> bool  (duck typing has entered the chat)
def MeshContainsHeightDifferencesAtVertices(mesh):
    typename tMesh.vertex v = mesh.beginVertex()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        typename tMesh.edge e = tMesh.firstEdge(v)
        h = e.getZ()
        while e.toNextAroundVertex():
            if e.getZ() != h:
                return True
    while (v += 1).valid():
        return False
