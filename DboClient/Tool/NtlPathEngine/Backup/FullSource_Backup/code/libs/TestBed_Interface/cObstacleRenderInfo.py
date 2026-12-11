# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/cObstacleRenderInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/libs/TestBed_Interface/cObstacleRenderInfo.cpp` (206 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from platform_common.Header import *  # noqa: F403 (it is fine)
from cObstacleRenderInfo import *  # noqa: F403 (it is fine)

from libs.TestBed_Application.interface.iGraphicsInterface import *  # noqa: F403 (it is fine)
from libs.TestBed_Application.D3D import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.tPoint3 import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Point2 import *  # noqa: F403 (it is fine)

from interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from cTestBed import *  # noqa: F403 (it is fine)
from DrawMesh import *  # noqa: F403 (it is fine)


cVector2F: "static" = None
def ApproximateIntersectionObs(i):
    tPoint.tDistance n, d
    i.getAxisFraction(n, d)
    result = i.refLine().axis()
    result *= tMultiplier.asFloat(n)
    result /= tMultiplier.asFloat(d)
    result += i.refLine().start()
    return result
cVector2F: "static" = None
def ApproximateIntersectionObs(line1, line2):
    return ApproximateIntersectionObs(tIntersection(line1, line2))

def __init__(self):
    super().__init__()  # was a C++ initializer list: _vertexBuffer(NULL)
    def _vertexCount() -> ",":
        pass  # TODO(snake): port the rest of this


def __del__(self):
    if _vertexBuffer:
        _vertexBuffer.Release()

def PushVector3F(self, vector) -> None:
    _obstacleElements.push_back( vector )

def Build(self, circuits, gip, translation) -> None:
    i: "tMeshCircuits.const_iterator" = None
    for i in range(circuits.begin(), circuits.end()):
        BuildMeshCurSequence( **i, gip, translation )

def BuildMeshCurSequence(self, cut_sequence, gip, translation) -> None:
    i: "tMeshCutSequence.const_iterator" = None
    for i in range(cut_sequence.begin(), cut_sequence.end()):
        BuildMeshCut( **i, gip, translation )

def BuildMeshCut(self, cut, gip, translation) -> None:
    e = cut.getStartElement()
    startFace: "tFace_3D" = None
    approximateStartPoint: "cVector2F" = None
    startFace.clear()
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        BuildCircuitElement_SI( gip, translation, *e, startFace, approximateStartPoint )
        e = e.getNext()
    while e and e != cut.getStartElement():
        pass  # TODO(snake): port the rest of this

    def BuildCircuitElement_SI(self, gip, translation, el, startFace, approximateStartPoint) -> None:
        if not startFace.valid():
            if el.enters():
                assertD(not startFace.valid())
                entryEdge = el.entryEdge()
                startFace = translation.translateEntry(entryEdge, el.refLine()).face()
                approximateStartPoint = ApproximateIntersectionObs(el.refLine(), GetEdgeLine(entryEdge))
            else:
                intersection: "tIntersection" = None
                el.cornerIntersection(intersection)
                startFace = translation.translate(el.faceCrossed(0), intersection)
                approximateStartPoint = ApproximateIntersectionObs(intersection)

        endFace: "tFace_3D" = None
        approximateEndPoint: "cVector2F" = None
        if el.exits():
            exitEdge = el.exitEdge()
            endFace = translation.translateEntry(exitEdge, el.refLine().reversed()).face()
            approximateEndPoint = ApproximateIntersectionObs(el.refLine(), GetEdgeLine(exitEdge))
        else:
            intersection: "tIntersection" = None
            el.nextCornerIntersection(intersection)
            cIntersection_PointLike pl(intersection)
            endFace = translation.translate(el.lastFaceCrossed(), pl)
            approximateEndPoint = ApproximateIntersectionObs(intersection)

        while startFace != endFace:
            crossed = NextEdgeCrossed_SI(tMesh_3D.beginEdge(startFace), el.refLine())
            p = ApproximateIntersectionObs(el.refLine(), GetEdgeLine(crossed))
            BuildLineInFace(gip, startFace, approximateStartPoint, p)
            startFace = crossed.twin().face()
            assertD(not startFace.isExternal())
            approximateStartPoint = p

        BuildLineInFace(gip, startFace, approximateStartPoint, approximateEndPoint)
        approximateStartPoint = approximateEndPoint
        startFace = endFace

def BuildLineInFace(self, gip, f, p1, p2) -> None:
    z1 = nSingletons.testBed().refMesh().heightAtPointIn3DFace(f.index(), p1.x, p1.y)
    z2 = nSingletons.testBed().refMesh().heightAtPointIn3DFace(f.index(), p2.x, p2.y)
    PushVector3F( cVector3F(p1.x, p1.y, z1) )
    PushVector3F( cVector3F(p2.x, p2.y, z2) )

def BuildVertexBuffer(self) -> None:
    if _vertexBuffer == None:
        char buf[256], buf2[256]
        sprintf_s( buf, 256, "Vertex Buffer create start count : %d", _obstacleElements.size() )
        sprintf_s( buf2, 256, "BufferSize : %d byte", len(LINEVERTEX) * _obstacleElements.size() )
        # nSingletons::pathEngineI().getErrorHandler()->handle(buf2, buf, NULL );

        result = cD3D.device().CreateVertexBuffer( len(LINEVERTEX) * _obstacleElements.size(), D3DUSAGE_DYNAMIC, D3DFVF_LINEVERTEX, D3DPOOL_DEFAULT, _vertexBuffer, 0 )

        if result != D3D_OK:
            assertD(result == E_OUTOFMEMORY)
            nSingletons.pathEngineI().getErrorHandler().handle(buf2, "Create Vertec Buffer Failed", None )
            _vertexBuffer = 0
            return

        ptr: "void" = None
            HRESULT result =
            _vertexBuffer.Lock( 0, len(LINEVERTEX) * _obstacleElements.size(), ptr, 0)
            assertD(result == D3D_OK)

        data = ptr

        _vertexCount = 0
        for each( cVector3F vector3 in _obstacleElements )
            data[_vertexCount].position.x = vector3.x()
            data[_vertexCount].position.y = vector3.y()

            # OBstacle의 높이가 맞지 않는다.
            data[_vertexCount].position.z = vector3.z()
            _vertexCount += 1

            result = _vertexBuffer.Unlock()
            assertD(result == D3D_OK)

def Render(self) -> None:
    cD3D.refInstance().setRenderState(RS_LINE)
    cD3D.refInstance().setStreamSource(_vertexBuffer, len(LINEVERTEX))
    cD3D.device().DrawPrimitive(D3DPT_LINELIST, 0, _vertexCount/2)
