# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/ValidateMeshConnections.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/common/TemplateMesh/ValidateMeshConnections.h` (146 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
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

# #ifndef VALIDATE_MESH_CONNECTIONS_INCLUDED  (preprocessor? i barely know her)
VALIDATE_MESH_CONNECTIONS_INCLUDED = True

# template <class M>  (duck typing has entered the chat)
def ValidateMeshConnections(mesh) -> "bool":
    tFace = typename M.face
    tEdge = typename M.edge
    tVertex = typename M.vertex

    f = mesh.beginFace()
    countFaces = 0
    countEdges1 = 0
    while f.valid():
        countFaces += 1

        # check edge chain
        e = M.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            countEdges1 += 1

            if e.next().prev() != e:
                return False

            # check connection back to face
            if e.face() != f:
                return False

            if e.twin().valid():
                # check connection back from twin
                if e.twin().twin() != e:
                    return False
                if e.twin().next().vertex() != e.vertex():
                    return False
                if e.twin().vertex() != e.next().vertex():
                    return False
                if e.twin().face() == f:
                    # could potentially be allowed, but in general is not
                    # and some code certainly depends on this not being true
                    return False

            # the below should be covered by the edge count check at the end,
            # but can be uncommented to help track down the actual edge corresponding to the error
            #            tVertex v = e.vertex();
            #            tEdge eAround = M::firstEdge(v);
            #            do
            #            {
            #                if(eAround == e)
            #                {
            #                    break;
            #                }
            #            }
            #            while(eAround.toNextAroundVertex());
            #            if(!eAround.valid())
            #            {
            #                return false;
            #            }
        while e.toNextInFace():

            f += 1

    if countFaces != mesh.faces():
        return False

    v = mesh.beginVertex()
    countVertices = 0
    countEdges2 = 0
    while v.valid():
        countVertices += 1

        if M.lastEdge(v).valid() and M.lastEdge(v).vertex() != v:
            return False

        # check edges around vertex
        e = M.firstEdge(v)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            countEdges2 += 1

            if e.prev().next() != e:
                return False

            if e.prev().twin().valid() and e.prev().twin().twin() != e.prev():
                return False

            if e.vertex() != v:
                return False
        while e.toNextAroundVertex():

            v += 1

    if countVertices != mesh.vertices():
        return False
    if countEdges1 != countEdges2:
        return False

    return True

# #endif
