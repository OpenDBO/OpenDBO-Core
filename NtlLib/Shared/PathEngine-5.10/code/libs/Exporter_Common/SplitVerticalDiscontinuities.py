# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Exporter_Common/SplitVerticalDiscontinuities.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Exporter_Common/SplitVerticalDiscontinuities.cpp` (98 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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
from SplitVerticalDiscontinuities import *  # noqa: F403 (it is fine)
from libs.Mesh3D.interface.tMesh_3D import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

void
def SplitVerticalDiscontinuities(mesh):
    splitWithTri: "list" = None
    splitWithQuad: "list" = None
    e = mesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e.face().isExternal() or not e.twin().valid() or e.twin().face().isExternal():
            continue
        if e.getZ() == e.twin().next().getZ():
            continue
        if e.next().getZ() == e.twin().getZ():
            splitWithTri.push_back(e)
            continue
        if e.getZ() > e.twin().next().getZ():
            continue
        assertD(e.next().getZ() < e.twin().getZ())
        splitWithQuad.push_back(e)
    while e.toNextInMesh():

        i: "tSigned32" = None
    for i in range(0, SizeL(splitWithTri)):
        e1 = splitWithTri[i]
        e2 = e1.twin()
        mesh.breakEdge(e1)
        edgeData = [None] * 3  # was tMesh_3D_FaceTracked.tEdgeData[3]
        vertexData = [None] * 3  # was tMesh_3D_FaceTracked.tVertexData[3]

        vertexData[0] = *e1.next().vertex()
        vertexData[1] = *e1.vertex()
        vertexData[2] = *e2.next().vertex()
        edgeData[0] = *e1.next()
        edgeData[1] = *e1
        edgeData[2] = *e2.next()
        added = mesh.addFace(tMesh_3D_FaceTracked.tFaceData(), 3, edgeData, vertexData)
        mesh.connectEdges(e1, tMesh_3D_FaceTracked.beginEdge(added))
        mesh.connectEdges(e2, tMesh_3D_FaceTracked.beginEdge(added).prev())

        # note that third edge is left disconnected
    for i in range(0, SizeL(splitWithQuad)):
        e1 = splitWithQuad[i]
        e2 = e1.twin()
        mesh.breakEdge(e1)
        edgeData = [None] * 3  # was tMesh_3D_FaceTracked.tEdgeData[3]
        vertexData = [None] * 3  # was tMesh_3D_FaceTracked.tVertexData[3]

        vertexData[0] = *e1.next().vertex()
        vertexData[1] = *e1.vertex()
        vertexData[2] = *e2.next().vertex()
        edgeData[0] = *e1.next()
        edgeData[1] = *e1
        edgeData[2] = *e2.next()
        added1 = mesh.addFace(tMesh_3D_FaceTracked.tFaceData(), 3, edgeData, vertexData)
        mesh.connectEdges(e1, tMesh_3D_FaceTracked.beginEdge(added1))

        vertexData[0] = *e2.next().vertex()
        vertexData[1] = *e2.vertex()
        vertexData[2] = *e1.next().vertex()
        edgeData[0] = *e2.next()
        edgeData[1] = *e2
        edgeData[2] = *e1.next()
        added2 = mesh.addFace(tMesh_3D_FaceTracked.tFaceData(), 3, edgeData, vertexData)
        mesh.connectEdges(e2, tMesh_3D_FaceTracked.beginEdge(added2))

        mesh.connectEdges(tMesh_3D_FaceTracked.beginEdge(added1).prev(), tMesh_3D_FaceTracked.beginEdge(added2).prev())

        # note that third edge of both tris are left disconnected
