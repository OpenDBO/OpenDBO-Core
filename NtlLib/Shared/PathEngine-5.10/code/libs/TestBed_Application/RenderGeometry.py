# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Application/RenderGeometry.py

Python module, lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/libs/TestBed_Application/RenderGeometry.cpp` (352 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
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

from platform_common.Header import *  # noqa: F403 (it is fine)
from RenderGeometry import *  # noqa: F403 (it is fine)
from D3D import *  # noqa: F403 (it is fine)
from VertexTypes import *  # noqa: F403 (it is fine)
from VertexBufferManager import *  # noqa: F403 (it is fine)
from Point3 import *  # noqa: F403 (it is fine)

def __init__(self, pointArray):
    _indexInManagedBuffer = cD3D.refBufferManager().allocateLine()
    bytePositionInVertexBuffer: "tSigned32" = None
    if _indexInManagedBuffer == -1:
        result = cD3D.device().CreateVertexBuffer( len(LINEVERTEX) * 2, D3DUSAGE_WRITEONLY, D3DFVF_LINEVERTEX, D3DPOOL_DEFAULT, _vertexBuffer, 0 )
        if result != D3D_OK:
            assertD(result == E_OUTOFMEMORY)
            _vertexBuffer = 0
            return
        bytePositionInVertexBuffer = 0
        _vertexIndexInVertexBuffer = 0
    else:
        _vertexBuffer = cD3D.refBufferManager().getLinesBuffer()
        bytePositionInVertexBuffer = _indexInManagedBuffer * len(LINEVERTEX) * 2
        _vertexIndexInVertexBuffer = _indexInManagedBuffer * 2
    ptr: "void" = None
        HRESULT result=
        _vertexBuffer.Lock( bytePositionInVertexBuffer, len(LINEVERTEX) * 2, ptr, 0)
        assertD(result == D3D_OK)
    data = ptr

    data[0].position.x = pointArray[0]
    data[0].position.y = pointArray[1]
    data[0].position.z = -pointArray[2]

    data[1].position.x = pointArray[3]
    data[1].position.y = pointArray[4]
    data[1].position.z = -pointArray[5]

        result = _vertexBuffer.Unlock()
        assertD(result == D3D_OK)

def __del__(self):
    if _indexInManagedBuffer == -1:
        if _vertexBuffer:
            _vertexBuffer.Release()
    else:
        cD3D.refBufferManager().freeLine(_indexInManagedBuffer)

void
def render(self, blended):
    if not _vertexBuffer:
        return
    cD3D.refInstance().setRenderState(RS_LINE)
    cD3D.refInstance().setStreamSource(_vertexBuffer, len(LINEVERTEX))
    cD3D.device().DrawPrimitive(D3DPT_LINELIST, _vertexIndexInVertexBuffer, 1)

def __init__(self, points, pointArray):
    assertD(points > 2)
    _points = points

    _indexInManagedBuffer = -1
    if _points == 3:
        _indexInManagedBuffer = cD3D.refBufferManager().allocateTri()

    bytePositionInVertexBuffer: "tSigned32" = None
    if _indexInManagedBuffer == -1:
        HRESULT result=
        cD3D.device().CreateVertexBuffer( len(POLYGONVERTEX) * _points, D3DUSAGE_WRITEONLY, D3DFVF_POLYGONVERTEX, D3DPOOL_DEFAULT, _vertexBuffer, 0 )

        if result != D3D_OK:
            assertD(result == E_OUTOFMEMORY)
            _vertexBuffer = 0
            return

        bytePositionInVertexBuffer = 0
        _vertexIndexInVertexBuffer = 0
    else:
        _vertexBuffer = cD3D.refBufferManager().getTrisBuffer()
        bytePositionInVertexBuffer = _indexInManagedBuffer * len(POLYGONVERTEX) * 3
        _vertexIndexInVertexBuffer = _indexInManagedBuffer * 3

    cPoint3 origin(pointArray)

    endIndex = 1
    distance = (cPoint3(pointArray + 3) - origin).lengthSquared()
    i: "tSigned32" = None
    for i in range(2, points):
        candidateDistance = (cPoint3(pointArray + i * 3) - origin).lengthSquared()
        if candidateDistance > distance:
            distance = candidateDistance
            endIndex = i
    component0 = cPoint3(pointArray + endIndex * 3) - origin

    component1: "cPoint3" = None
    component1.clear()
    for i in range(1, endIndex):
        component1 += cPoint3(pointArray + i * 3) - origin
    for i in range(endIndex + 1, points):
        component1 -= cPoint3(pointArray + i * 3) - origin
    component1.makeNormalTo(component0)

    normal = component0.crossProduct(component1)
    normal.setLength(1.0)

    ptr: "void" = None
        result = _vertexBuffer.Lock( bytePositionInVertexBuffer, len(POLYGONVERTEX) * _points, ptr, 0)
        assertD(result == D3D_OK)

    data = ptr

    for i in range(0, _points):
        data[i].position.x = pointArray[i * 3 + 0]
        data[i].position.y = pointArray[i * 3 + 1]
        data[i].position.z = -pointArray[i * 3 + 2]

        data[i].tu = (pointArray[i * 3 + 0]) / 100
        data[i].tv = (pointArray[i * 3 + 1]) / 100
        data[i].tu2 = (pointArray[i * 3 + 0]) / 3000
        data[i].tv2 = (pointArray[i * 3 + 1]) / 3000

        data[i].normal.x = normal.x()
        data[i].normal.y = normal.y()
        data[i].normal.z = -normal.z()

        result = _vertexBuffer.Unlock()
        assertD(result == D3D_OK)

def __del__(self):
    if _indexInManagedBuffer == -1:
        if _vertexBuffer:
            _vertexBuffer.Release()
    else:
        cD3D.refBufferManager().freeTri(_indexInManagedBuffer)
void
def render(self, blended):
    if not _vertexBuffer:
        return
    if blended:
        cD3D.refInstance().setRenderState(RS_BLENDED_POLYGON)
    else:
        cD3D.refInstance().setRenderState(RS_POLYGON)
    cD3D.refInstance().setStreamSource(_vertexBuffer, len(POLYGONVERTEX))
    cD3D.device().DrawPrimitive(D3DPT_TRIANGLEFAN, _vertexIndexInVertexBuffer, _points - 2)

void: "static" = None
def CharacterUV(c, us, vs, ue, ve):
    us = float(c & 15) * 8
    vs = float(c / 16) * 16
    ue = us + 8
    ve = vs + 16
    us /= 128.0
    vs /= 128.0
    ue /= 128.0
    ve /= 128.0

def __init__(self, x, y, str):
    _x(x),
_y(y),
_str(str)

void
def render(self, blended):
    data = [None] * 4  # was TEXTVERTEX[4]
    result: "HRESULT" = None
    cD3D.refInstance().setRenderState(RS_TEXT)

    x = _x
    y = _y
    str = _str.c_str()

    data[0].position.y = y - 0.5
    data[0].position.z = 0.0
    data[1].position.y = y + 16 - 0.5
    data[1].position.z = 0.0
    data[2].position.y = y +16-0.5
    data[2].position.z = 0.0
    data[3].position.y = y-0.5
    data[3].position.z = 0.0

    while *str:
        c = *str
        float us,vs,ue,ve
        CharacterUV(*str,us,vs,ue,ve)
        data[0].position.x = x - 0.5
        data[0].tu = us
        data[0].tv = vs
        data[1].position.x = x - 0.5
        data[1].tu = us
        data[1].tv = ve
        data[2].position.x = x + 8 - 0.5
        data[2].tu = ue
        data[2].tv = ve
        data[3].position.x = x + 8 - 0.5
        data[3].tu = ue
        data[3].tv = vs
        result = cD3D.device().DrawPrimitiveUP(D3DPT_TRIANGLEFAN, 2, data, len(*data))
        assertD(result == D3D_OK)
        x += 8
        str += 1
    cD3D.refInstance().clearStreamSource()  #..... why is this required?

def __init__(self, x, y, width, height, loadedImageIndex):
    _x(x),
_y(y),
_width(width),
_height(height),
_loadedImageIndex(loadedImageIndex)

void
def render(self, blended):
    data = [None] * 4  # was TEXTVERTEX[4]

    #.. flipped vertically because the image appeared upside down
    data[0].tu = 0.
    data[0].tv = 1.
    data[1].tu = 0.
    data[1].tv = 0.
    data[2].tu = 1.
    data[2].tv = 0.
    data[3].tu = 1.
    data[3].tv = 1.

    result: "HRESULT" = None
    cD3D.refInstance().setLoadedImageRenderState(_loadedImageIndex)

    data[0].position.x = _x
    data[0].position.y = _y
    data[0].position.z = 0.0

    data[1].position.x = _x
    data[1].position.y = _y + _height
    data[1].position.z = 0.0

    data[2].position.x = _x + _width
    data[2].position.y = _y + _height
    data[2].position.z = 0.0

    data[3].position.x = _x + _width
    data[3].position.y = _y
    data[3].position.z = 0.0

    result = cD3D.device().DrawPrimitiveUP(D3DPT_TRIANGLEFAN, 2, data, len(*data))
    assertD(result == D3D_OK)

    cD3D.refInstance().clearStreamSource()  #..... why is this required?
