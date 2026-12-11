# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/TemplateMesh/External.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/TemplateMesh/External.h` (126 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef EXTERNAL_INCLUDED  (preprocessor? i barely know her)
EXTERNAL_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)

#.. optimise - construct free vertices first and then add faces around these

# template <class tMesh>  (duck typing has entered the chat)
def AddExternalFace(mesh, edge) -> "typename tMesh.face":
    tEdgeData = typename tMesh.tEdgeData
    tVertexData = typename tMesh.tVertexData
    tFaceData = typename tMesh.tFaceData
    tEdge = typename tMesh.edge
    edgevector: "list" = None
    vertexvector: "list" = None
    connectvector: "list" = None

    typename tMesh.edge e=edge
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertD(not e.twin().valid())
        connectvector.push_back(e)
        edgevector.push_back(*e.next())
        vertexvector.push_back(*e.next().vertex())
        e=e.prevExternal()
    while e!=edge:

        typename tMesh.face addedface = mesh.addFaceAtEnd(tFaceData.externalFace(), SizeL(edgevector), edgevector.front(), vertexvector.front())

    e = tMesh.beginEdge(addedface)
    i = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # some code depends on existing vertices not being deleted here
        # mesh.connectEdges() guarantees that the vertices connected to the first edge passed in will not be deleted
        mesh.connectEdges(connectvector[i], e)
        i += 1
    while e += 1!=tMesh.beginEdge(addedface):

        return addedface

# template <class tMesh>  (duck typing has entered the chat)
def AddExternalFaces(mesh) -> None:
    if mesh.empty():
        return

    typename tMesh.edge e = mesh.beginEdge()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if not e.twin().valid():
            typename tMesh.face added = AddExternalFace(mesh, e)
    while e.toNextInMesh():
        pass  # TODO(snake): port the rest of this

    # template <class tMesh>  (duck typing has entered the chat)
def RemoveExternalFaces(mesh) -> None:
    typename tMesh.face f = mesh.beginFace()
    while f.valid():
        typename tMesh.face nextF = f
        nextF += 1

        if f.isExternal():
            mesh.eraseFace(f)

        f = nextF

# template <class tMesh> tSigned32  (duck typing has entered the chat)
def CountInternalFaces(mesh):
    typename tMesh.face f = mesh.beginFace()
    assertD(f.valid())
    assertD(not f.isExternal())
    result = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        result += 1
        f += 1
        assertD(f.valid())
    while not f.isExternal():
        return result

# template <class T>  (duck typing has entered the chat)
def VertexIsExternal(start) -> "bool":
    e = start
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        if e.face().isExternal():
            return True
        e=e.twin().next()
    while e!=start:
        return False

# #endif
