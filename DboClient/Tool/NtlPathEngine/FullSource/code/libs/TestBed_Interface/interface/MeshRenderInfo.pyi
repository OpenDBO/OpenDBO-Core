# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/interface/MeshRenderInfo.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/interface/MeshRenderInfo.h` (252 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Power level of this module: over 9000 lines per second (interpreted).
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

# #ifndef MESH_RENDER_INFO_INCLUDED  (preprocessor? i barely know her)
MESH_RENDER_INFO_INCLUDED = True

from libs.Mesh3D.interface.tMesh_3D_Header import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Vector3F import *  # noqa: F403 (it is fine)
from common.TemplateMesh.Helper import *  # noqa: F403 (it is fine)
from common.STL.vector import *  # noqa: F403 (it is fine)
from common.interface.Assert import *  # noqa: F403 (it is fine)

from cEdgeRenderInfo import *  # noqa: F403 (it is fine)

iGraphicsInterface = object  # forward declaration (python: "what is a forward declaration")
iRenderGeometry = object  # forward declaration (python: "what is a forward declaration")
cGeometrySet = object  # forward declaration (python: "what is a forward declaration")
iFaceVertexMesh = object  # forward declaration (python: "what is a forward declaration")

class cMeshRenderInfo:
    self._geometrySet: "cGeometrySet" = None
    list _edgeElements
    list _faceElements
    self._gip: "iGraphicsInterface" = None

    # public:  (we are all consenting adults here)

    def __init__(self):
        _geometrySet = 0
        _gip = 0
    def __del__(self): ...

    # template <class tMesh> void  (duck typing has entered the chat)
    def build(self, mesh, gip):
        tFace = typename tMesh.face
        tEdge = typename tMesh.edge

        _gip=gip
        clear()

        _geometrySet = gip.newGeometrySet()

        f = mesh.beginFace()

        _faceElements.resize(mesh.faceSize(), 0)

        # Face 정보는 구성하지 않는다.
        # for(f=mesh.beginFace();f.valid();++f)
        # {
        # if(f->isExternal())
        # {
        # continue;
        # }
        # tEdge e;
        # e = mesh.beginEdge(f);
        # tSigned32 edgesAround = CountEdgesAround(e);
        # std::vector<float> pointarray(edgesAround * 3);
        # float* ptr;
        # ptr = &pointarray.front();
        # do
        # {
        # cVector3F p = GetVertexPoint3F(e);
        # ptr++ = p.x();
        # ptr++ = p.y();
        # ptr++ = p.z();
        # }
        # while(++e != mesh.beginEdge(f));
        # _faceElements[f.index()]=gip->newPolygon(edgesAround, &pointarray.front(), _geometrySet);
        # }
        while True:  # was: for(f=mesh.beginFace();f.valid();++f)  TODO(snake): figure out what this loop does
            e = mesh.beginEdge(f)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                data = [None] * 6  # was float[6]
                ptr = data
                nexte = e.next()
                p: "cVector3F" = None
                p = GetVertexPoint3F(e)
                *ptr += 1 = p.x()
                *ptr += 1 = p.y()
                *ptr += 1 = p.z()
                p = GetVertexPoint3F(nexte)
                *ptr += 1 = p.x()
                *ptr += 1 = p.y()
                *ptr += 1 = p.z()
                if e.index() >= SizeL(_edgeElements):
                    _edgeElements.resize(e.index()+1, 0)
                _edgeElements[e.index()] = gip.newLine(data, _geometrySet)
            while e += 1!=mesh.beginEdge(f):
                pass  # TODO(snake): port the rest of this

        # template <class tMesh> void  (duck typing has entered the chat)
    def build(self, mesh, gip, pEdgeRenderInfo):
        tFace = typename tMesh.face
        tEdge = typename tMesh.edge

        _gip=gip
        clear()

        _geometrySet = gip.newGeometrySet()

        f = mesh.beginFace()

        _faceElements.resize(mesh.faceSize(), 0)

        # Face 정보는 구성하지 않는다.
        # for(f=mesh.beginFace();f.valid();++f)
        # {
        # if(f->isExternal())
        # {
        # continue;
        # }
        # tEdge e;
        # e = mesh.beginEdge(f);
        # tSigned32 edgesAround = CountEdgesAround(e);
        # std::vector<float> pointarray(edgesAround * 3);
        # float* ptr;
        # ptr = &pointarray.front();
        # do
        # {
        # cVector3F p = GetVertexPoint3F(e);
        # ptr++ = p.x();
        # ptr++ = p.y();
        # ptr++ = p.z();
        # }
        # while(++e != mesh.beginEdge(f));
        # _faceElements[f.index()]=gip->newPolygon(edgesAround, &pointarray.front(), _geometrySet);
        # }
        while True:  # was: for(f=mesh.beginFace();f.valid();++f)  TODO(snake): figure out what this loop does
            e = mesh.beginEdge(f)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                data = [None] * 6  # was float[6]
                ptr = data
                nexte = e.next()

                p: "cVector3F" = None
                p = GetVertexPoint3F(e)
                p.z() = -p.z()
                pEdgeRenderInfo.PushVector3F( p )

                p = GetVertexPoint3F(nexte)
                p.z() = -p.z()
                pEdgeRenderInfo.PushVector3F( p )
            while e += 1!=mesh.beginEdge(f):
                pass  # TODO(snake): port the rest of this

        # template <class tMesh, class tVertices> void  (duck typing has entered the chat)
    def build(self, mesh, vertices, gip):
        tFace = typename tMesh.face
        tEdge = typename tMesh.edge

        _gip=gip
        clear()

        _geometrySet = gip.newGeometrySet()

        f = mesh.beginFace()

        _faceElements.resize(mesh.faceSize(), 0)

        while True:  # was: for(f=mesh.beginFace();f.valid();++f)  TODO(snake): figure out what this loop does
            if f.isExternal():
                continue
            e: "tEdge" = None
            e = mesh.beginEdge(f)
            edgesAround = CountEdgesAround(e)
            list pointarray(edgesAround * 3)
            ptr: "float" = None
            ptr = pointarray.front()
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                p = GetVertexPoint3F(vertices, e)
                *ptr += 1 = p.x()
                *ptr += 1 = p.y()
                *ptr += 1 = p.z()
            while e += 1 != mesh.beginEdge(f):
                _faceElements[f.index()]=gip.newPolygon(edgesAround, pointarray.front(), _geometrySet)
        while True:  # was: for(f=mesh.beginFace();f.valid();++f)  TODO(snake): figure out what this loop does
            e = mesh.beginEdge(f)
            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                data = [None] * 6  # was float[6]
                ptr = data
                nexte = e.next()
                p: "cVector3F" = None
                p = GetVertexPoint3F(vertices, e)
                *ptr += 1 = p.x()
                *ptr += 1 = p.y()
                *ptr += 1 = p.z()
                p = GetVertexPoint3F(vertices, nexte)
                *ptr += 1 = p.x()
                *ptr += 1 = p.y()
                *ptr += 1 = p.z()
                if e.index() >= SizeL(_edgeElements):
                    _edgeElements.resize(e.index()+1, 0)
                _edgeElements[e.index()] = gip.newLine(data, _geometrySet)
            while e += 1!=mesh.beginEdge(f):
                pass  # TODO(snake): port the rest of this

        # template <class tMesh>  (duck typing has entered the chat)
    def __init__(self, mesh, gip):
        _geometrySet = 0
        _gip = 0
        build(mesh,gip)

    def build(self, mesh3D) -> None: ...
    def build(self, meshFaceVertex) -> None: ...

    def clear(self) -> None: ...

    def drawFaces(self) -> None: ...
    def drawEdges(self) -> None: ...
    def drawFace(self, index) -> None: ...
    def drawEdge(self, index) -> None: ...

# #endif
