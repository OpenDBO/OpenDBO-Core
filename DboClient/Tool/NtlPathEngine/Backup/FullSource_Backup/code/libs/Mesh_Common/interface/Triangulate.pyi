# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/Triangulate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/Mesh_Common/interface/Triangulate.h` (584 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Memory safety achieved by not having pointers anymore (we checked, they're gone).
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

# #ifndef TRIANGULATE_INCLUDED  (preprocessor? i barely know her)
TRIANGULATE_INCLUDED = True

from libs.Mesh_Common.interface.Mesh import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.TriangulateFace import *  # noqa: F403 (it is fine)
from libs.Mesh_Common.interface.Vertex import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tIntersection import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tLine import *  # noqa: F403 (it is fine)
from common.TemplateMesh.ValidateMeshConnections import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.STL.list import *  # noqa: F403 (it is fine)

# template <class T>  (duck typing has entered the chat)
class cNullVertexFilter:
    # public:  (we are all consenting adults here)
    def __operator___(self, arg1) -> "bool":
        return False

# template <class tMesh>  (duck typing has entered the chat)
def Triangulate(mesh) -> None:
    typename tMesh.face f=mesh.beginFace()
    while f.valid():
        if not f.isExternal():
            TriangulateFace_ConvexWithInlineEdges(mesh,f)
        f += 1

# template <class tEdge> bool  (duck typing has entered the chat)
def EdgeCanBeFlipped(e):
    assertF(e.next().next().next() == e)
    assertF(e.twin().next().next().next() == e.twin())
    tLine line(GetVertexPoint(e.prev()), GetVertexPoint(e.twin().prev()))
    return line.side(GetVertexPoint(e)) == SIDE_LEFT and line.side(GetVertexPoint(e.twin())) == SIDE_RIGHT

# template <class tEdge, class tSideChecker> bool  (duck typing has entered the chat)
def EdgeCanBeFlipped(e, sideChecker):
    assertF(e.next().next().next() == e)
    assertF(e.twin().next().next().next() == e.twin())
    return sideChecker.quadSplitIsValid(e.prev(), e.twin().prev(), e, e.twin())

# assumes that the mesh is a triangulation
# template <class tMesh, class tSideChecker> void  (duck typing has entered the chat)
def RemoveInternalVertex(mesh, v, sideChecker):
    assertD(not tMesh.lastEdge(v).valid())  # must be an internal vertex!
    tEdge = typename tMesh.edge

    spokes: "list" = None
    e = tMesh.firstEdge(v)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertD(e.next().next().next() == e)
        spokes.push_back(e)
    while e.toNextAroundVertex():

        while spokes.size() > 3:
            typename list.iterator i = spokes.begin()
            while not EdgeCanBeFlipped(*i, sideChecker):
                i += 1
                if i == spokes.end():
                    assertD(spokes.size() == 4)
                    # special case handling for situations where one edge in the triangulation must cross the vertex
                    # e.g. when the vertex is at the centre of a square
                    # or on the axis of a chevron
                    # in both of these case there two spokes diametrically opposite either other which prevent valid flips
                    tEdge toJoin1, toJoin2
                    toUnsplit: "tEdge" = None
                    i = spokes.begin()
                    i += 1
                    #                if(GetEdgeLine(*i).side(GetEdgeLine(spokes.back())) == SIDE_CENTRE)
                    if sideChecker.sideOfLine(i.twin(), spokes.back().twin(), *i) == SIDE_CENTRE:
                        # spokes[1] and spokes[3]
                        toUnsplit = *i
                        toJoin1 = spokes.front()
                        i += 1
                        toJoin2 = *i
                    else:
                        # spokes[0] and spokes[2]
                        toUnsplit = spokes.front()
                        toJoin1 = *i
                        i += 1
                        #                    assertD(GetEdgeLine(spokes.front()).side(GetEdgeLine(*i)) == SIDE_CENTRE);
                        assertD(sideChecker.sideOfLine(spokes.front().twin(), i.twin(), *i) == SIDE_CENTRE)
                        toJoin2 = spokes.back()
                    mesh.joinFaces(toJoin1)
                    mesh.joinFaces(toJoin2)
                    mesh.unsplitEdge(toUnsplit.twin())
                    return

            mesh.flipEdge(*i)
            spokes.erase(i)
    assertD(spokes.size() == 3)

    mesh.joinFaces(v)

# template <class tMesh> void  (duck typing has entered the chat)
def RemoveInternalVertex(mesh, v):
    cMesh2DSideChecker<typename tMesh.edge> sideChecker
    RemoveInternalVertex(mesh, v, sideChecker)

# template <class tMesh>  (duck typing has entered the chat)
def RemoveInternalVertices(mesh) -> None:
    numberremoved = 0
    restart:
        pass  # TODO(snake): port the rest of this
    typename tMesh.face f=mesh.beginFace()
    while f.valid():
        typename tMesh.edge e=tMesh.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if VertexIsExternal(e):
                continue

            RemoveInternalVertex(mesh, e.vertex())
            #            assertD(ValidateMeshConnections(mesh));

            numberremoved += 1
            raise GotoError('restart')  # python does not do goto. we are sorry.
        while e += 1!=tMesh.beginEdge(f):
            f += 1

# assumes that the mesh is a triangulation
# template <class tMesh, class tSideChecker> void  (duck typing has entered the chat)
def RemoveInlineBoundaryVertex(mesh, eBoundary1, eBoundary2, sideChecker, sideChecker2):
    tEdge = typename tMesh.edge
    tVertex = typename tMesh.vertex
    v = eBoundary2.vertex()
    assertD(v == eBoundary1.next().vertex())
    assertD(not tMesh.lastEdge(v).valid())  # boundary vertex must be internal

    spokes: "list" = None

    e: "tEdge" = None

    e = eBoundary2
    assertD(e.next().next().next() == e)
    e = e.prev().twin()
    assertD(e != eBoundary1.twin())
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertD(e.next().next().next() == e)
        spokes.push_back(e)
        e = e.prev().twin()
    while e != eBoundary1.twin():

        while spokes.size() > 1:
            typename list.iterator i = spokes.begin()
            while not EdgeCanBeFlipped(*i, sideChecker):
                i += 1
                assertD(i != spokes.end())
            mesh.flipEdge(*i)
            spokes.erase(i)
    assertD(spokes.size() == 1)
    mesh.joinFaces(spokes.front())

    spokes.clear()

    e = eBoundary1.twin()
    assertD(e.next().next().next() == e)
    e = e.prev().twin()
    assertD(e != eBoundary2)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        assertD(e.next().next().next() == e)
        spokes.push_back(e)
        e = e.prev().twin()
    while e != eBoundary2:

        while spokes.size() > 1:
            typename list.iterator i = spokes.begin()
            while not EdgeCanBeFlipped(*i, sideChecker2):
                i += 1
                assertD(i != spokes.end())
            mesh.flipEdge(*i)
            spokes.erase(i)
    assertD(spokes.size() == 1)
    mesh.joinFaces(spokes.front())

    mesh.unsplitEdge(eBoundary1)
# template <class tMesh> void  (duck typing has entered the chat)
def RemoveInlineBoundaryVertex(mesh, firstInternal):
    cMesh2DSideChecker<typename tMesh.edge> sideChecker
    RemoveInlineBoundaryVertex(mesh, firstInternal, sideChecker, sideChecker)

# assumes that the mesh is a triangulation
# template <class tMesh, class tSideChecker> void  (duck typing has entered the chat)
def RemoveInlineEdgeVertex_NoExternalFaces(mesh, v, sideChecker):
    assertD(tMesh.lastEdge(v).valid())  # must be an external vertex!
    tEdge = typename tMesh.edge

    spokes: "list" = None

    e = tMesh.firstEdge(v)
    assertD(e.next().next().next() == e)
    while e.toNextAroundVertex():
        assertD(e.next().next().next() == e)
        spokes.push_back(e)

    while spokes.size() > 1:
        typename list.iterator i = spokes.begin()
        while not EdgeCanBeFlipped(*i, sideChecker):
            i += 1
            assertD(i != spokes.end())
        mesh.flipEdge(*i)
        spokes.erase(i)
    assertD(spokes.size() == 1)

    mesh.joinFaces(spokes.front())
    mesh.unsplitEdge(tMesh.firstEdge(v).prev())
# template <class tMesh> void  (duck typing has entered the chat)
def RemoveInlineEdgeVertex_NoExternalFaces(mesh, firstInternal):
    cMesh2DSideChecker<typename tMesh.edge> sideChecker
    RemoveInlineEdgeVertex_NoExternalFaces(mesh, firstInternal, sideChecker)

# assumes that the mesh is a triangulation
# template <class tMesh, class tSideChecker> void  (duck typing has entered the chat)
def RemoveInlineEdgeVertex(mesh, firstInternal, sideChecker):
    assertD(not tMesh.lastEdge(firstInternal.vertex()).valid())  # this version required a mesh with external faces, so all verts must be internal!
    assertD(firstInternal.twin().face().isExternal())
    tEdge = typename tMesh.edge

    spokes: "list" = None

    assertD(firstInternal.next().next().next() == firstInternal)

    e = firstInternal.prev().twin()
    while not e.face().isExternal():
        assertD(e.next().next().next() == e)
        spokes.push_back(e)
        e = e.prev().twin()

    while spokes.size() > 1:
        typename list.iterator i = spokes.begin()
        while not EdgeCanBeFlipped(*i, sideChecker):
            i += 1
            assertD(i != spokes.end())

        mesh.flipEdge(*i)
        spokes.erase(i)
    assertD(spokes.size() == 1)

    mesh.joinFaces(spokes.front())
    mesh.unsplitEdge(firstInternal.prev())
# template <class tMesh> void  (duck typing has entered the chat)
def RemoveInlineEdgeVertex(mesh, firstInternal):
    cMesh2DSideChecker<typename tMesh.edge> sideChecker
    RemoveInlineEdgeVertex(mesh, firstInternal, sideChecker)

# template <class tMesh, class tVertexFilter>  (duck typing has entered the chat)
def RemoveInlineEdgeVertices(mesh, filter) -> None:
    restart:
        pass  # TODO(snake): port the rest of this
    typename tMesh.face f=mesh.beginFace()
    while f.valid():
        typename tMesh.edge e=tMesh.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if not e.twin().face().isExternal():
                continue

            if filter(e.vertex()):
                continue

            if not ExternalVertexIsInLine(e.twin().next()):
                continue

            RemoveInlineEdgeVertex(mesh, e)
            #            assertD(ValidateMeshConnections(mesh));

            raise GotoError('restart')  # python does not do goto. we are sorry.
        while e += 1!=tMesh.beginEdge(f):
            f += 1

# template <class tMesh, class tEdgeFilter>  (duck typing has entered the chat)
def SimplifyMesh(mesh, filter) -> None:
    typename tMesh.face f=mesh.beginFace()
    while f.valid():
        typename tMesh.edge next(mesh.beginEdge(f))
        joinedaface = False
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            typename tMesh.edge e(next)
            next += 1

            if filter(e):
                continue

            directionleft = GetEdgeLine(e.prev()).direction(GetEdgeLine(e.twin().next()))
            if directionleft!=DIRECTION_RIGHT:
                continue
            directionright = GetEdgeLine(e.twin().prev()).direction(GetEdgeLine(e.next()))
            if directionright!=DIRECTION_RIGHT:
                continue

            typename tMesh.edge beforeleft(e.prev())
            typename tMesh.edge beforeright(e.twin().prev())
            mesh.joinFaces(e)

            #.... on a mesh with external faces added, all twins are valid
            #.... so check if we can simplify this
            if directionleft==DIRECTION_FORWARD:
                if (not beforeleft.twin().valid() and not beforeleft.next().twin().valid()) or (beforeleft.twin().valid() and beforeleft.next().twin().valid() and beforeleft.twin().prev()==beforeleft.next().twin()):
                    mesh.unsplitEdge(beforeleft)
            if directionright==DIRECTION_FORWARD:
                if (not beforeright.twin().valid() and not beforeright.next().twin().valid()) or (beforeright.twin().valid() and beforeright.next().twin().valid() and beforeright.twin().prev()==beforeright.next().twin()):
                    mesh.unsplitEdge(beforeright)

            joinedaface=True
            break
        while next!=mesh.beginEdge(f):

            if not joinedaface:
                f += 1

# template <class tMesh>  (duck typing has entered the chat)
def Attempt_RemoveInternalVertex(mesh, edge, max_error) -> "bool":
    tEdge = typename tMesh.edge
    tFace = typename tMesh.face
    tFaceData = typename tMesh.tFaceData

    p = GetVertexPoint(edge)
    heightBefore = GetVertexHeight(edge)

    edges_out: "list" = None
    f = RemoveInternalVertex<tMesh>(mesh,edge,edges_out,tFaceData())

    edges_in: "list" = None
        e = tMesh.beginEdge(f)
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            edges_in.push_back(e.twin())
        while e.nextInFace():
            pass  # TODO(snake): port the rest of this

        faces_added: "list" = None
    TriangulateFace_NonConvex<tMesh>(mesh,f,faces_added)

    containing_f: "tFace" = None
        containing_f.clear()
        i: "size_t" = None
        for i in range(0, faces_added.size()):
            if PointInFace_Inclusive(tMesh.beginEdge(faces_added[i]),p):
                containing_f=faces_added[i]
                break
    assertD(containing_f)

    CalculatePlaneEquation(containing_f)
    heightAfter = containing_f.heightFor(p)

    difference = heightAfter-heightBefore
    if difference<0:
        difference=-difference
    if difference<=max_error:
        # finalise the change
        EraseInternalVertex(mesh,edge)
        return True
    else:
        # undo the change
        i: "size_t" = None
        for i in range(0, faces_added.size()):
            mesh.eraseFace(faces_added[i])
        assertD(edges_in.size()==edges_out.size())
        for i in range(0, edges_in.size()):
            edges_in[i].connect(edges_out[i])
        return False

# template <class tMesh>  (duck typing has entered the chat)
def Attempt_RemoveExternalVertex(mesh, edge, max_error) -> "bool":
    tEdge = typename tMesh.edge
    tFace = typename tMesh.face
    tFaceData = typename tMesh.tFaceData

    assertD(edge.twin().face().isExternal())

    tLine line( GetVertexPoint(edge.twin().next().next()), GetVertexPoint(edge.next()) )

    if not ExternalVertexIsInLine(edge.twin().next()):
        return False

    p = GetVertexPoint(edge)
    heightBefore = GetVertexHeight(edge)

    longest_axis = line.axis().longestAxis()
    offset = p-line.start()
    tPoint.T n,d
    n=offset.getPtr()[longest_axis]
    d=line.axis().getPtr()[longest_axis]
    if d<0:
        n=-n
        d=-d

    startz = GetVertexHeight(edge.twin().next().next())
    endz = GetVertexHeight(edge.next())
    zmid = heightBefore-startz
    ztotal = endz-startz
    maxAllowed = zmid+max_error
    minAllowed = zmid-max_error

    tPoint.tDistance lhs,rhs
    lhs=ztotal
    lhs*=n
    rhs=maxAllowed
    rhs*=d
    if lhs>rhs:
        return False
    rhs=minAllowed
    rhs*=d
    if lhs<rhs:
        return False

    RemoveEdgeVertex(mesh,edge,line)
    return True

# template <class tMesh> typename tMesh::vertex  (duck typing has entered the chat)
def AddVertexBySplittingEdge(mesh, edge, vertexData):
    tEdge = typename tMesh.edge
    tEdgeData = typename tMesh.tEdgeData

    mesh.splitEdge(edge, vertexData, tEdgeData())
        after1 = edge.next()
        after2 = after1.next().next()
        mesh.splitFace(after1, after2)
        after1 = edge.twin()
        after2 = after1.next().next()
        mesh.splitFace(after1, after2)
    return edge.next().vertex()

# template <class tMesh> typename tMesh::vertex  (duck typing has entered the chat)
def AddVertexInsideFace(mesh, f, vertexData):
    tEdge = typename tMesh.edge
    tEdgeData = typename tMesh.tEdgeData

    e = tMesh.beginEdge(f)
    numberOfSplits = CountEdgesAround(e)
    list edgeData(numberOfSplits * 2)
    list after(numberOfSplits)

    i = 0
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        edgeData[i * 2 + 1] = *(e.next())
        after[i += 1] = e
    while e.toNextInFace():

        return mesh.splitFaceWithVertex( f, numberOfSplits, vertexData, edgeData.front(), after.front())

# #endif
