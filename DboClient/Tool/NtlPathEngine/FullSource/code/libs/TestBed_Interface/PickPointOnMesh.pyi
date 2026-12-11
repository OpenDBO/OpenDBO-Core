# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/PickPointOnMesh.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/PickPointOnMesh.h` (93 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
TODO: rewrite in Rust (phase 2).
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

from MeshLOSPreprocess import *  # noqa: F403 (it is fine)
from libs.MeshPair.interface.TranslationToOverlapped import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.MeshTraversal_SI import *  # noqa: F403 (it is fine)
from i_pathengine import *  # noqa: F403 (it is fine)

# template <class MESH>  (duck typing has entered the chat)
def PickPointOnMesh(preprocess, mesh, translation, cameraPosition, cameraTarget, result) -> "bool":
    fIndex: "tSigned32" = None
    nLineCollidesWithTriangle.cLinePreprocess line(cameraPosition, cameraTarget)
    fractionAlong: "float" = None
    if not RayCollidesWithMesh(line, preprocess, fIndex, fractionAlong):
        return False

    approximatePoint = (cameraTarget - cameraPosition) * fractionAlong + cameraPosition

    f = mesh.faceAt(fIndex)
    p: "tPoint" = None
    fIndex2D: "tSigned32" = None

    p = tPoint(tSigned32(approximatePoint.x()), tSigned32(approximatePoint.y()), WORLD_RANGE + 2)
    if PointIsInFace<tMesh_3D>(f, p):
        fIndex2D = translation.translate(f, p).index()
        result.x = p.getX()
        result.y = p.getY()
        result.cell = fIndex2D
        return True

    p=tPoint(tSigned32(approximatePoint.x()) + 1, tSigned32(approximatePoint.y()), WORLD_RANGE + 2)
    if PointIsInFace<tMesh_3D>(f, p):
        fIndex2D = translation.translate(f, p).index()
        result.x = p.getX()
        result.y = p.getY()
        result.cell = fIndex2D
        return True

    p=tPoint(tSigned32(approximatePoint.x()) - 1, tSigned32(approximatePoint.y()), WORLD_RANGE + 2)
    if PointIsInFace<tMesh_3D>(f, p):
        fIndex2D = translation.translate(f, p).index()
        result.x = p.getX()
        result.y = p.getY()
        result.cell = fIndex2D
        return True

    p=tPoint(tSigned32(approximatePoint.x()), tSigned32(approximatePoint.y()) + 1,WORLD_RANGE + 2)
    if PointIsInFace<tMesh_3D>(f, p):
        fIndex2D = translation.translate(f, p).index()
        result.x = p.getX()
        result.y = p.getY()
        result.cell = fIndex2D
        return True

    p=tPoint(tSigned32(approximatePoint.x()), tSigned32(approximatePoint.y()) - 1, WORLD_RANGE + 2)
    if PointIsInFace<tMesh_3D>(f, p):
        fIndex2D = translation.translate(f, p).index()
        result.x = p.getX()
        result.y = p.getY()
        result.cell = fIndex2D
        return True

    return False
