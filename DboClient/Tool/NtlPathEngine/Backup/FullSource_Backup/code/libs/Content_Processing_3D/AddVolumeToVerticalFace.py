# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/AddVolumeToVerticalFace.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Content_Processing_3D/AddVolumeToVerticalFace.cpp` (64 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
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
from AddVolumeToVerticalFace import *  # noqa: F403 (it is fine)
from tMesh_Simple3D import *  # noqa: F403 (it is fine)
from Plane import *  # noqa: F403 (it is fine)
from GetOriginAndNormal import *  # noqa: F403 (it is fine)
from DynamicFraction import *  # noqa: F403 (it is fine)

void
def AddVolumeToVerticalFace(mesh):
    # find an offset to place a point slightly behind the plane of the face
    plane: "cPlane" = None
    GetOriginAndNormal(mesh.beginFace(), plane)
    tPoint3 offset(1, 0, 0, 1)
    dp = plane._normal.dotProduct(offset)
    if dp.isZero():
        offset = tPoint3(0, 1, 0, 1)
        dp = plane._normal.dotProduct(offset)
        assertD(not dp.isZero())
    if not dp.isNegative():
        #        offset = -offset; //... why does this fail to compile?
        offset.reverse()

    list vertexData(3)
    list edgeData(3)

    # add faces around and connect to the original face

    e = mesh.beginEdge()
    p = GetVertexPoint3(e) + offset
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        vertexData[0] = *e.next().vertex()
        vertexData[1] = *e.vertex()
        vertexData[2] = p
        f = mesh.addFace(tMesh_Simple3D.tFaceData(), 3, edgeData.front(), vertexData.front())
        mesh.connectEdges(e, tMesh_Simple3D.beginEdge(f))
    while e.toNextInFace():

        # connect the new faces to each other

        e = mesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        mesh.connectEdges(e.twin().next(), e.prev().twin().prev())
    while e.toNextInFace():
        pass  # TODO(snake): port the rest of this
