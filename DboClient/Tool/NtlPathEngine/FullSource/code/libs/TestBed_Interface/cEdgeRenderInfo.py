# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/cEdgeRenderInfo.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/TestBed_Interface/cEdgeRenderInfo.cpp` (92 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from platform_common.Header import *  # noqa: F403 (it is fine)
from cEdgeRenderInfo import *  # noqa: F403 (it is fine)

from libs.TestBed_Application.D3D import *  # noqa: F403 (it is fine)
from interface.Singletons_TestBed import *  # noqa: F403 (it is fine)
from libs.Geometry.interface.Intersection_PointLike import *  # noqa: F403 (it is fine)
from platform_common.PointMultiplication import *  # noqa: F403 (it is fine)
from cTestBed import *  # noqa: F403 (it is fine)

def __init__(self):
    super().__init__()  # was a C++ initializer list: _vertexBuffer(NULL)
    def _vertexCount() -> ",":
        pass  # TODO(snake): port the rest of this


def __del__(self):
    if _vertexBuffer:
        _vertexBuffer.Release()

def PushVector3F(self, vector) -> None:
    _edgeElements.push_back( vector )

def BuildVertexBuffer(self) -> None:
    if _vertexBuffer == None:
        buf = [None] * 256  # was char[256]
        sprintf_s( buf, 256, "BufferSize : %d byte", len(LINEVERTEX) * _edgeElements.size() )
        # nSingletons::pathEngineI().getErrorHandler()->handle(buf2, buf, NULL );

        result = cD3D.device().CreateVertexBuffer( len(LINEVERTEX) * _edgeElements.size(), D3DUSAGE_DYNAMIC, D3DFVF_LINEVERTEX, D3DPOOL_DEFAULT, _vertexBuffer, 0 )

        if result != D3D_OK:
            assertD(result == E_OUTOFMEMORY)
            nSingletons.pathEngineI().getErrorHandler().handle(buf, "Create Vertec Buffer Failed", None )
            _vertexBuffer = 0
            return

        ptr: "void" = None
            HRESULT result =
            _vertexBuffer.Lock( 0, len(LINEVERTEX) * _edgeElements.size(), ptr, 0)
            assertD(result == D3D_OK)

        data = ptr

        _vertexCount = 0
        for each( cVector3F vector3 in _edgeElements )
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
