# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/interface/PlaneEquation.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Mesh3D/interface/PlaneEquation.h` (119 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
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
from libs.Geometry.interface.Vector2F import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)

# template <class tMesh> void  (duck typing has entered the chat)
def MostExtremeXY(aFace, e1, e2):
    typename tMesh.edge candidate1,candidate2
    tPoint.tDistance bestdist,candidatedist
    candidate1 = tMesh.beginEdge(aFace)
    candidate2 = candidate1.next()
    e1 = candidate1
    e2 = candidate2
    bestdist = (GetVertexPoint(e2).point()-GetVertexPoint(e1).point()).lengthSquared()
    candidate2 += 1
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        while candidate2!=tMesh.beginEdge(aFace):
            candidatedist=
            (GetVertexPoint(candidate2).point()-GetVertexPoint(candidate1).point()).lengthSquared()
            if tMultiplier.compare(candidatedist, bestdist) == -1:
                e1=candidate1
                e2=candidate2
                bestdist=candidatedist
            candidate2 += 1
        candidate1 += 1
        candidate2=candidate1.next()
    while candidate1!=tMesh.beginEdge(aFace):
        pass  # TODO(snake): port the rest of this

    # template <class tMesh> void  (duck typing has entered the chat)
def CalculatePlaneEquation(aFace):
    # primary axis comes from most extreme points in horizontal
    typename tMesh.edge origin,primary
    MostExtremeXY<tMesh>(aFace,origin,primary)
    p_origin = GetVertexPoint(origin).point()
    cVector2F axis1(GetVertexPoint(primary).point() - p_origin)
    heightfor1 = primary.getZ() - origin.getZ()
        length = axis1.length()
        axis1/=length
        heightfor1/=length

    # secondary axis comes from summation of offsets to all other points from origin
    #    tPointF axis2=tPointF(0.0f,0.0f,0);
    cVector2F axis2(0.0, 0.0)
    heightfor2 = 0
    typename tMesh.edge i=origin.next()
    while i!=primary:
        axis2 += cVector2F(p_origin - GetVertexPoint(i).point())
        heightfor2 += origin.getZ() - i.getZ()
        i += 1
    i=primary.next()
    while i!=origin:
        axis2 += cVector2F(GetVertexPoint(i).point() - p_origin)
        heightfor2 += i.getZ() - origin.getZ()
        i += 1

    # make secondary axis normal to primary
    distalong: "float" = None
    distalong = axis2.dotProduct(axis1)
    axis2-=axis1*distalong
    heightfor2-=heightfor1*distalong
        length = axis2.length()
        axis2/=length
        heightfor2/=length

    # get height for unit vectors
    heightForX = axis1.x * heightfor1 + axis2.x * heightfor2
    heightForY = axis1.y * heightfor1 + axis2.y * heightfor2

    # move origin to 0,0
    float heightAtOrigin =
    origin.getZ()
    - p_origin.getX() * heightForX
    - p_origin.getY() * heightForY

    aFace.setPlaneEquation(heightAtOrigin, heightForX, heightForY)

# template <class tMesh> void  (duck typing has entered the chat)
def CalculatePlaneEquations(mesh):
    typename tMesh.face f = mesh.beginFace()
    while f.valid():
        if not f.isExternal():
            CalculatePlaneEquation<tMesh>(f)
        f += 1
