# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/CopyMesh3DPart.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh3D/CopyMesh3DPart.cpp` (178 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Ported in a single weekend fuelled entirely by senzu beans.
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
from interface.CopyMesh3DPart import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.Containers.CollapsedVectorVector import *  # noqa: F403 (it is fine)
from common.STL.algorithm import *  # noqa: F403 (it is fine)

tEdge_3D: "static" = None
def FindEdgeInFaceWithVertex(f, vd):
    e = tMesh_3D.beginEdge(f)
    while *e.vertex() != vd:
        iterate = e.toNextInFace()
        assertD(iterate)  # fails if no edge found with the given vertex data
    return e

void: "static" = None
def CopyFaceAndConnect(copyFrom, index, copyTo, faceRemap):
    f = copyFrom.faceAt(index)
    edges = CountEdgesAround(tMesh_3D.beginEdge(f))

    # optimise - move allocations outside loop in calling code
    list edgeData(edges)
    list vertexData(edges)

    edgeData.resize(0)
    vertexData.resize(0)
    e = tMesh_3D.beginEdge(f)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        edgeData.push_back(*e)
        vertexData.push_back(*e.vertex())
    while e.toNextInFace():
        copiedF = copyTo.addFaceAtEnd( *f, edges, edgeData.front(), vertexData.front() )

    e = tMesh_3D.beginEdge(f)
    copiedE = tMesh_3D.beginEdge(copiedF)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        twinF = e.twin().face()
        if not twinF.isExternal():
            twinIndex = twinF.index()
            remappedTwinIndex = faceRemap[twinIndex]
            if remappedTwinIndex != -1:
                connectToF = copyTo.faceAt(remappedTwinIndex)
                connectToE = FindEdgeInFaceWithVertex(connectToF, *copiedE.next().vertex())
                copyTo.connectEdges(copiedE, connectToE)
        copiedE.toNextInFace()
    while e.toNextInFace():
        pass  # TODO(snake): port the rest of this


    void
def CopyMesh3DPart(mesh3D, subsetsLookup, subsetIndex, mesh3DResult, faceRemap):
    assertD(mesh3DResult.empty())
    #    assertD(SizeL(faceRemap) == mesh3D.faces()); // only needs to be big enough to fit internal faces
    assertD(SizeL(faceRemap) == subsetsLookup.size())
    i: "tSigned32" = None

    std.fill(faceRemap.begin(), faceRemap.end(), -1)

    # loop over all faces
    # for faces in subset:
    #  enter into remap,
    #  copy to part
    #  and connect edges where the twins face has already been copied

    for i in range(0, subsetsLookup.size()):
        while True:  # was: for(tSigned32 j = 0; j != subsetsLookup.subVectorSize(i); j += 2)  TODO(snake): figure out what this loop does
            if subsetsLookup[i][j] == subsetIndex:
                faceRemap[i] = mesh3DResult.faces()
                assertD(faceRemap[i] == subsetsLookup[i][j + 1])
                CopyFaceAndConnect(mesh3D, i, mesh3DResult, faceRemap)
                break

void
def AddFaceToCopiedMesh3DPart(mesh3D, fIndex, mesh3DResult, faceRemap):
    assertD(faceRemap[fIndex] == -1)
    faceRemap[fIndex] = mesh3DResult.faces()
    CopyFaceAndConnect(mesh3D, fIndex, mesh3DResult, faceRemap)

cMeshElement<tMesh_3D>
def TranslateToCopiedMesh3DPart(toTranslate, faceRemap, originalMesh, part):
    match toTranslate.type():
        case _:
            invalid()
        case bMeshElement::
            FACE:
                pass  # TODO(snake): port the rest of this
        return part.faceAt(faceRemap[toTranslate.asFace().index()])
        case bMeshElement::
            EDGE:
                pass  # TODO(snake): port the rest of this
            e = toTranslate.asEdge()
            remappedFIndex = faceRemap[e.face().index()]
            if remappedFIndex == -1:
                e = e.twin()
                remappedFIndex = faceRemap[e.face().index()]
                assertD(remappedFIndex != -1)  # element is not on copied portion of mesh
            remappedF = part.faceAt(remappedFIndex)
            return FindEdgeInFaceWithVertex(remappedF, *e.vertex())
        case bMeshElement::
            VERTEX:
                pass  # TODO(snake): port the rest of this
            v = toTranslate.asVertex()
            e = tMesh_3D.firstEdge(v)
            remappedFIndex: "tSigned32" = None
            # iterate through faces around the vertex, to find one that got copied
            while 1:
                remappedFIndex = faceRemap[e.face().index()]
                if remappedFIndex != -1:
                    break
                iterate = e.toNextAroundVertex()
                assertD(iterate)  # vertex is not on copied portion of mesh
            remappedF = part.faceAt(remappedFIndex)
            return FindEdgeInFaceWithVertex(remappedF, *e.vertex()).vertex()
