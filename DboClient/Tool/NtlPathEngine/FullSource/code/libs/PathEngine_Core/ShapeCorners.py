# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ShapeCorners.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/PathEngine_Core/ShapeCorners.cpp` (71 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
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
from ShapeCorners import *  # noqa: F403 (it is fine)
from interface.LocalisedConvexShape import *  # noqa: F403 (it is fine)
from interface.QueryContext import *  # noqa: F403 (it is fine)
from interface.CornerProvider import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.tMesh import *  # noqa: F403 (it is fine)
from libs.Mesh2D.interface.MeshTraversal import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)

void
def AddShapeCorners(qc, shape, addTo):
    faces = shape.refFacesOverlapped()
    i: "tSigned32" = None
    for i in range(0, shape.poly().sides()):
        p = shape.poly().vertex_WrappedAround(i + 1)
        j: "tSigned32" = None
        for j in range(0, SizeL(faces)):
            f = qc.refMesh().faceAt(faces[j])
            if not PointIsInFace<tMesh>(f, p):
                continue
            addTo.push_back(f, p, p - shape.poly().vertex(i), shape.poly().vertex_WrappedAround(i + 2) - p)

void
def AddShapeCorners(qc, shape, boundsMin, boundsMax, addTo):
    faces = shape.refFacesOverlapped()
    i: "tSigned32" = None
    for i in range(0, shape.sides()):
        p = shape.poly().vertex_WrappedAround(i + 1)
        if not p.insideOrOnBounds(boundsMin, boundsMax):
            continue
        j: "tSigned32" = None
        for j in range(0, SizeL(faces)):
            f = qc.refMesh().faceAt(faces[j])
            if not PointIsInFace<tMesh>(f, p):
                continue
            addTo.push_back(f, p, p - shape.poly().vertex(i), shape.poly().vertex_WrappedAround(i + 2) - p)
