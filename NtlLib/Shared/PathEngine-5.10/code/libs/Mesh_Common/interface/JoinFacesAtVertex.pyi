# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/Mesh_Common/interface/JoinFacesAtVertex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/Mesh_Common/interface/JoinFacesAtVertex.h` (116 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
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

# #ifndef JOIN_FACES_AT_VERTEX_INCLUDED  (preprocessor? i barely know her)
JOIN_FACES_AT_VERTEX_INCLUDED = True

from libs.Mesh_Common.interface.TriangulateFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Triangulate import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)

# template <class tEdge> bool  (duck typing has entered the chat)
def VertexWillBeConvex(e):
    return GetEdgeAxis(e.twin().prev()).side(GetEdgeAxis(e.next())) == SIDE_RIGHT

# template <class tMesh> void  (duck typing has entered the chat)
def HandleOnEdgeSpecialCase(mesh, e):
    tEdge = typename tMesh.edge

    e2 = e.prev().twin()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertD(GetEdgeAxis(e).side(GetEdgeAxis(e2)) == SIDE_RIGHT)
        mesh.joinFaces(e2)
        e2 = e.prev().twin()
    while GetEdgeAxis(e).side(GetEdgeAxis(e2)) != SIDE_CENTRE:

        e3 = e2.prev().twin()
    assertD(e3 != e)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        mesh.joinFaces(e3)
        e3 = e2.prev().twin()
    while e3 != e:
        mesh.unsplitEdge(e.twin())

# template <class tMesh, class tInterpolator> void  (duck typing has entered the chat)
def JoinFacesAtVertex_KeepConvex(mesh, v, interpolator):
    tEdge = typename tMesh.edge
    tFace = typename tMesh.face

    e: "tEdge" = None
    e = tMesh.firstEdge(v)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if CountEdgesAround(e) != 3:
            e1 = e.prev()
            e2 = e.next()
            tLine line(GetVertexPoint(e1), GetVertexPoint(e2))
            mesh.splitFace(e1, e2)
    while e.toNextAroundVertex():

        restart:
            pass  # TODO(snake): port the rest of this

    e = tMesh.firstEdge(v)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if EdgeCanBeFlipped(e):
            mesh.flipEdge(e)
            interpolator.interpolateEdge(e)
            interpolator.interpolateEdge(e.twin())
            raise GotoError('restart')  # python does not do goto. we are sorry.
    while e.toNextAroundVertex():

        e = tMesh.firstEdge(v)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not VertexWillBeConvex(e):
            HandleOnEdgeSpecialCase(mesh, e)
            return
    while e.toNextAroundVertex():

        f = mesh.joinFaces(v)
    TriangulateFace_ConvexWithInlineEdges(mesh, f)

class cNullInterpolator:
    # public:  (we are all consenting adults here)
    # template <class tEdge> void  (duck typing has entered the chat)
    def interpolateEdge(self, tEdge):
        pass  # TODO(snake): port the rest of this

# template <class tMesh> void  (duck typing has entered the chat)
def JoinFacesAtVertex_KeepConvex(mesh, v):
    nullInterpolator: "cNullInterpolator" = None
    JoinFacesAtVertex_KeepConvex(mesh, v, nullInterpolator)

# #endif
