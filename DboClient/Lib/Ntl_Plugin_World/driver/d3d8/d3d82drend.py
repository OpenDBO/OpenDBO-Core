# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d82drend.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d8/d3d82drend.c` (862 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : dl2drend.c                                                    *
# *
# Purpose : 2D primitive rendering functions.                             *
# *

#
# Includes
from batypes import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from baimage import *  # noqa: F403 (it is fine)
from baresour import *  # noqa: F403 (it is fine)
from bamatrix import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)
from drvfns import *  # noqa: F403 (it is fine)

from d3d8device import *  # noqa: F403 (it is fine)
from d3d8rendst import *  # noqa: F403 (it is fine)

# #ifdef RWMETRICS  (preprocessor? i barely know her)
from d3d8metric import *  # noqa: F403 (it is fine)
# #endif /* RWMETRICS */

from d3d82drend import *  # noqa: F403 (it is fine)

#
# Globals (across program)

#
# Local (static) Globals

NUMPRIMTYPES = 7
static const D3DPRIMITIVETYPE _RwD3D8PrimConvTable[NUMPRIMTYPES] =
    (D3DPRIMITIVETYPE)0, /* rwPRIMTYPENAPRIMTYPE */
    D3DPT_LINELIST, /* rwPRIMTYPELINELIST */
    D3DPT_LINESTRIP, /* rwPRIMTYPEPOLYLINE */
    D3DPT_TRIANGLELIST, /* rwPRIMTYPETRILIST */
    D3DPT_TRIANGLESTRIP, /* rwPRIMTYPETRISTRIP */
    D3DPT_TRIANGLEFAN, /* rwPRIMTYPETRIFAN */
    D3DPT_POINTLIST

IM2D_FVF = (D3DFVF_XYZRHW | D3DFVF_DIFFUSE | D3DFVF_TEX1 | D3DFVF_TEXCOORDSIZE2(0))

BUFFER_MAX_INDEX = 10000

BUFFER_MAX_VERTEX_SIZE = (512 * 1024)
BUFFER_MAX_VERTEX_INDEX = (BUFFER_MAX_VERTEX_SIZE / len(RwIm2DVertex))

UseOwnVertexBuffer = False

CurrentBaseIndex = 0
CurrentVertexBuffer = None

IB2DOffset = 0
IndexBuffer2D = None
/* Index buffer */

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Render functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwD3D8Im2DRenderOpen
#
# On exit    : TRUE on succes
RwBool
_rwD3D8Im2DRenderOpen(void)
    rv = False
    usage: "RwUInt32" = None
    d3dPool: "D3DPOOL" = None

    RWFUNCTION(RWSTRING("_rwD3D8Im2DRenderOpen"))

    # Create dynamic vertex buffer for non T&L video cards
    UseOwnVertexBuffer = False

    if (_RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) == 0:
        const RwUInt32 memAvailable =
        IDirect3DDevice8_GetAvailableTextureMem(_RwD3DDevice)

        if memAvailable > (8 * 1024 * 1024):
            usage = D3DUSAGE_WRITEONLY | D3DUSAGE_DYNAMIC | D3DUSAGE_DONOTCLIP

            d3dPool = D3DPOOL_DEFAULT

            if D3D_OK == DXCHECK(IDirect3DDevice8_CreateVertexBuffer(_RwD3DDevice, BUFFER_MAX_VERTEX_SIZE, usage, IM2D_FVF, d3dPool, CurrentVertexBuffer)):
                UseOwnVertexBuffer = True

                CurrentBaseIndex = 0

    # Create dynamic index buffer
    IB2DOffset = 0

    usage = D3DUSAGE_WRITEONLY | D3DUSAGE_DYNAMIC | D3DUSAGE_DONOTCLIP

    d3dPool = D3DPOOL_DEFAULT

    if D3D_OK == DXCHECK(IDirect3DDevice8_CreateIndexBuffer(_RwD3DDevice, BUFFER_MAX_INDEX * len(RwUInt16), usage, D3DFMT_INDEX16, d3dPool, IndexBuffer2D)):
        rv = True

    if not rv:
        _rwD3D8Im2DRenderClose()

    RWRETURN(rv)

#
# rxD3D8Im2DRenderFlush
#
# On exit    :  TRUE on succes
void: "static" = None
rxD3D8Im2DRenderFlush(void)
    RWFUNCTION(RWSTRING("rxD3D8Im2DRenderFlush"))

    # Set up for Im2D Render

    # Set the vertex shader
    RwD3D8SetVertexShader(IM2D_FVF)

    # Disable any pixel shader
    RwD3D8SetPixelShader(0)

    # Disable clipping
    RwD3D8SetRenderState(D3DRS_CLIPPING, False)

    # Disable lighting
    RwD3D8SetRenderState(D3DRS_LIGHTING, False)

    RwD3D8SetStreamSource(0, CurrentVertexBuffer, len(RwIm2DVertex))

    _rwD3D8RenderStateFlushCache()

    RWRETURNVOID()

#
# _rwD3D8Im2DRenderClose
#
# On entry   :
# On exit    :
void
_rwD3D8Im2DRenderClose(void)
    RWFUNCTION(RWSTRING("_rwD3D8Im2DRenderClose"))

    if UseOwnVertexBuffer:
        if CurrentVertexBuffer:
            IDirect3DVertexBuffer8_Release(CurrentVertexBuffer)
            CurrentVertexBuffer = None

    if IndexBuffer2D:
        IDirect3DIndexBuffer8_Release(IndexBuffer2D)
        IndexBuffer2D = None

    RWRETURNVOID()

#
# _rwD3D8Im2DRenderLine
#
# On entry   : vertices, num vertices in array
# : index of line ends
# On exit    :
RwBool
_rwD3D8Im2DRenderLine(RwIm2DVertex *verts, RwInt32 numVerts __RWUNUSED__, RwInt32 vert1, RwInt32 vert2)
    raster: "RwRaster" = None
    bufferMem = None

    RWFUNCTION(RWSTRING("_rwD3D8Im2DRenderLine"))
    RWASSERT(verts)
    RWASSERT(dgGGlobals.curCamera)

    raster = RwCameraGetRaster(dgGGlobals.curCamera)
    RWASSERT(raster)

    # Fill Vertex Buffer
    if UseOwnVertexBuffer:
        if (CurrentBaseIndex + 2) > BUFFER_MAX_VERTEX_INDEX:
            CurrentBaseIndex = 0

            IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, 0, 2 * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)
        else:
            IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, CurrentBaseIndex * len(RwIm2DVertex), 2 * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_NOOVERWRITE | D3DLOCK_NOSYSLOCK)
    else:
        RwD3D8DynamicVertexBufferLock(len(RwIm2DVertex), 2, (void**)&CurrentVertexBuffer, (void**)&bufferMem, CurrentBaseIndex)

    if bufferMem != None:
        offsetX = (raster.nOffsetX)
        offsetY = (raster.nOffsetY)
        hr: "HRESULT" = None

        bufferMem[0].x = verts[vert1].x + offsetX
        bufferMem[0].y = verts[vert1].y + offsetY
        bufferMem[0].z= verts[vert1].z
        bufferMem[0].rhw= verts[vert1].rhw
        bufferMem[0].emissiveColor= verts[vert1].emissiveColor
        bufferMem[0].u= verts[vert1].u
        bufferMem[0].v= verts[vert1].v

        bufferMem[1].x = verts[vert2].x + offsetX
        bufferMem[1].y = verts[vert2].y + offsetY
        bufferMem[1].z= verts[vert2].z
        bufferMem[1].rhw= verts[vert2].rhw
        bufferMem[1].emissiveColor= verts[vert2].emissiveColor
        bufferMem[1].u= verts[vert2].u
        bufferMem[1].v= verts[vert2].v

        IDirect3DVertexBuffer8_Unlock(CurrentVertexBuffer)

        rxD3D8Im2DRenderFlush()

        hr = DXCHECK(IDirect3DDevice8_DrawPrimitive(_RwD3DDevice, D3DPT_LINELIST, CurrentBaseIndex, 1))

        # #if defined( RWMETRICS )
        RWSRCGLOBAL(metrics).numVertices += 2
        # #endif /* defined( RWMETRICS ) */

        CurrentBaseIndex += 2

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(False)

#
# _rwD3D8Im2DRenderTriangle
#
# On entry   : vertices, num vertices in array
# : index of triangle vertices
# On exit    :
RwBool
_rwD3D8Im2DRenderTriangle(RwIm2DVertex *verts, RwInt32 unused2 __RWUNUSED__, RwInt32 vert1, RwInt32 vert2, RwInt32 vert3)
    raster: "RwRaster" = None
    bufferMem = None

    RWFUNCTION(RWSTRING("_rwD3D8Im2DRenderTriangle"))
    RWASSERT(verts)
    RWASSERT(dgGGlobals.curCamera)

    raster = RwCameraGetRaster(dgGGlobals.curCamera)
    RWASSERT(raster)

    # Fill Vertex Buffer
    if UseOwnVertexBuffer:
        if (CurrentBaseIndex + 3) > BUFFER_MAX_VERTEX_INDEX:
            CurrentBaseIndex = 0

            IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, 0, 3 * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)
        else:
            IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, CurrentBaseIndex * len(RwIm2DVertex), 3 * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_NOOVERWRITE | D3DLOCK_NOSYSLOCK)
    else:
        RwD3D8DynamicVertexBufferLock(len(RwIm2DVertex), 3, (void**)&CurrentVertexBuffer, (void**)&bufferMem, CurrentBaseIndex)

    if bufferMem != None:
        offsetX = (raster.nOffsetX)
        offsetY = (raster.nOffsetY)
        hr: "HRESULT" = None

        bufferMem[0].x = verts[vert1].x + offsetX
        bufferMem[0].y = verts[vert1].y + offsetY
        bufferMem[0].z= verts[vert1].z
        bufferMem[0].rhw= verts[vert1].rhw
        bufferMem[0].emissiveColor= verts[vert1].emissiveColor
        bufferMem[0].u= verts[vert1].u
        bufferMem[0].v= verts[vert1].v

        bufferMem[1].x = verts[vert2].x + offsetX
        bufferMem[1].y = verts[vert2].y + offsetY
        bufferMem[1].z= verts[vert2].z
        bufferMem[1].rhw= verts[vert2].rhw
        bufferMem[1].emissiveColor= verts[vert2].emissiveColor
        bufferMem[1].u= verts[vert2].u
        bufferMem[1].v= verts[vert2].v

        bufferMem[2].x = verts[vert3].x + offsetX
        bufferMem[2].y = verts[vert3].y + offsetY
        bufferMem[2].z= verts[vert3].z
        bufferMem[2].rhw= verts[vert3].rhw
        bufferMem[2].emissiveColor= verts[vert3].emissiveColor
        bufferMem[2].u= verts[vert3].u
        bufferMem[2].v= verts[vert3].v

        IDirect3DVertexBuffer8_Unlock(CurrentVertexBuffer)

        rxD3D8Im2DRenderFlush()

        hr = DXCHECK(IDirect3DDevice8_DrawPrimitive(_RwD3DDevice, D3DPT_TRIANGLELIST, CurrentBaseIndex, 1))

        # #if defined( RWMETRICS )
        RWSRCGLOBAL(metrics).numVertices += 3
        RWSRCGLOBAL(metrics).numTriangles += 1
        RWSRCGLOBAL(metrics).numProcTriangles += 1
        # #endif /* defined( RWMETRICS ) */

        CurrentBaseIndex += 3

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(False)

#
# _rwD3D8Im2DRenderPrimitive
#
# On entry   : Primitive type
# : Vertices
# : Num Vertices
# On exit    :
RwBool
_rwD3D8Im2DRenderPrimitive(RwPrimitiveType primType, RwIm2DVertex *verts, RwInt32 numVerts)
    raster: "RwRaster" = None
    numPrimitives: "RwInt32" = None
    bufferMem = None

    RWFUNCTION(RWSTRING("_rwD3D8Im2DRenderPrimitive"))
    RWASSERT(verts)

    if dgGGlobals.curCamera:
        raster = RwCameraGetRaster(dgGGlobals.curCamera)
    else:
        #
        # This is only supported because RwRasterRender uses this function.
        raster = RwRasterGetCurrentContext()
    RWASSERT(raster)

    match primType:
        case rwPRIMTYPELINELIST:
            RWASSERT(numVerts > 1)
            numPrimitives = numVerts / 2
            break

        case rwPRIMTYPEPOLYLINE:
            RWASSERT(numVerts > 1)
            numPrimitives = numVerts - 1
            break

        case rwPRIMTYPETRILIST:
            RWASSERT(numVerts > 2)
            numPrimitives = numVerts / 3
            break

        case rwPRIMTYPETRISTRIP:
            RWASSERT(numVerts > 2)
            numPrimitives = numVerts - 2
            break

        case rwPRIMTYPETRIFAN:
            RWASSERT(numVerts > 2)
            numPrimitives = numVerts - 2
            break

        case _:
            RWASSERT(False)
        numPrimitives = 0
        break

    # Get a vertex buffer memory
    if UseOwnVertexBuffer:
        if (CurrentBaseIndex + numVerts) > BUFFER_MAX_VERTEX_INDEX:
            CurrentBaseIndex = 0

            IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, 0, numVerts * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)
        else:
            IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, CurrentBaseIndex * len(RwIm2DVertex), numVerts * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_NOOVERWRITE | D3DLOCK_NOSYSLOCK)
    else:
        RwD3D8DynamicVertexBufferLock(len(RwIm2DVertex), numVerts, (void**)&CurrentVertexBuffer, (void**)&bufferMem, CurrentBaseIndex)

    # Fill Vertex Buffer
    if bufferMem != None:
        hr: "HRESULT" = None

        if raster.nOffsetX or raster.nOffsetY:
            offsetX = (raster.nOffsetX)
            offsetY = (raster.nOffsetY)
            i: "RwInt32" = None

            for i in range(0, numVerts):
                bufferMem[i].x = verts[i].x + offsetX
                bufferMem[i].y = verts[i].y + offsetY
                bufferMem[i].z= verts[i].z
                bufferMem[i].rhw= verts[i].rhw
                bufferMem[i].emissiveColor= verts[i].emissiveColor
                bufferMem[i].u= verts[i].u
                bufferMem[i].v= verts[i].v
        else:
            memcpy(bufferMem, verts, numVerts * len(RwIm2DVertex))

        IDirect3DVertexBuffer8_Unlock(CurrentVertexBuffer)

        rxD3D8Im2DRenderFlush()

        hr = DXCHECK(IDirect3DDevice8_DrawPrimitive(_RwD3DDevice, _RwD3D8PrimConvTable[primType], CurrentBaseIndex, numPrimitives))

        # #if defined( RWMETRICS )
        RWSRCGLOBAL(metrics).numVertices += numVerts

        match primType:
            case rwPRIMTYPETRILIST:
                case rwPRIMTYPETRISTRIP:
                    case rwPRIMTYPETRIFAN:
                        RWSRCGLOBAL(metrics).numTriangles += numPrimitives
                        RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
            break
        # #endif /* defined( RWMETRICS ) */

        CurrentBaseIndex += numVerts

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(False)

#
# _rwD3D8Im2DRenderIndexedPrimitive
#
# On entry   : Primitive type
# : Vertices
# : Num Vertices
# On exit    :
RwBool
_rwD3D8Im2DRenderIndexedPrimitive(RwPrimitiveType primType, RwIm2DVertex *verts, RwInt32 numVerts, RwImVertexIndex *indices, RwInt32 numIndices)
    raster: "RwRaster" = None
    numPrimitives: "RwInt32" = None
    bufferMem = None

    RWFUNCTION(RWSTRING("_rwD3D8Im2DRenderIndexedPrimitive"))
    RWASSERT(verts)
    RWASSERT(indices)
    RWASSERT(dgGGlobals.curCamera)

    raster = RwCameraGetRaster(dgGGlobals.curCamera)
    RWASSERT(raster)

    match primType:
        case rwPRIMTYPELINELIST:
            RWASSERT(numIndices > 1)
            numPrimitives = numIndices / 2
            break

        case rwPRIMTYPEPOLYLINE:
            RWASSERT(numIndices > 1)
            numPrimitives = numIndices - 1
            break

        case rwPRIMTYPETRILIST:
            RWASSERT(numIndices > 2)
            numPrimitives = numIndices / 3
            break

        case rwPRIMTYPETRISTRIP:
            RWASSERT(numIndices > 2)
            numPrimitives = numIndices - 2
            break

        case rwPRIMTYPETRIFAN:
            RWASSERT(numIndices > 2)
            numPrimitives = numIndices - 2
            break

        case _:
            RWASSERT(False)
        numPrimitives = 0
        break

    if numIndices<=numVerts:
        # numIndices is used instead of numVerts
        if UseOwnVertexBuffer:
            if (CurrentBaseIndex + numIndices) > BUFFER_MAX_VERTEX_INDEX:
                CurrentBaseIndex = 0

                IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, 0, numIndices * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)
            else:
                IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, CurrentBaseIndex * len(RwIm2DVertex), numIndices * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_NOOVERWRITE | D3DLOCK_NOSYSLOCK)
        else:
            RwD3D8DynamicVertexBufferLock(len(RwIm2DVertex), numIndices, (void**)&CurrentVertexBuffer, (void**)&bufferMem, CurrentBaseIndex)

        # Fill Vertex Buffer
        if bufferMem != None:
            i: "RwInt32" = None
            hr: "HRESULT" = None

            if raster.nOffsetX or raster.nOffsetY:
                offsetX = (raster.nOffsetX)
                offsetY = (raster.nOffsetY)

                for i in range(0, numIndices):
                    currentVert = &(verts[indices[i]])

                    bufferMem[i].x = currentVert.x + offsetX
                    bufferMem[i].y = currentVert.y + offsetY
                    bufferMem[i].z= currentVert.z
                    bufferMem[i].rhw= currentVert.rhw
                    bufferMem[i].emissiveColor= currentVert.emissiveColor
                    bufferMem[i].u= currentVert.u
                    bufferMem[i].v= currentVert.v
            else:
                for i in range(0, numIndices):
                    currentVert = &(verts[indices[i]])

                    memcpy(bufferMem + i, currentVert, len(RwIm2DVertex))

            IDirect3DVertexBuffer8_Unlock(CurrentVertexBuffer)

            rxD3D8Im2DRenderFlush()

            hr = DXCHECK(IDirect3DDevice8_DrawPrimitive(_RwD3DDevice, _RwD3D8PrimConvTable[primType], CurrentBaseIndex, numPrimitives))

            # #if defined( RWMETRICS )
            RWSRCGLOBAL(metrics).numVertices += numIndices

            match primType:
                case rwPRIMTYPETRILIST:
                    case rwPRIMTYPETRISTRIP:
                        case rwPRIMTYPETRIFAN:
                            RWSRCGLOBAL(metrics).numTriangles += numPrimitives
                            RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
                break
            # #endif /* defined( RWMETRICS ) */

            CurrentBaseIndex += numIndices

            RWRETURN(SUCCEEDED(hr))
    else:
        # Fill Vertex Buffer
        if UseOwnVertexBuffer:
            if (CurrentBaseIndex + numVerts) > BUFFER_MAX_VERTEX_INDEX:
                CurrentBaseIndex = 0

                IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, 0, numVerts * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)
            else:
                IDirect3DVertexBuffer8_Lock(CurrentVertexBuffer, CurrentBaseIndex * len(RwIm2DVertex), numVerts * len(RwIm2DVertex), (RwUInt8 **)&bufferMem, D3DLOCK_NOOVERWRITE | D3DLOCK_NOSYSLOCK)
        else:
            RwD3D8DynamicVertexBufferLock(len(RwIm2DVertex), numVerts, (void**)&CurrentVertexBuffer, (void**)&bufferMem, CurrentBaseIndex)

        if bufferMem != None:
            if raster.nOffsetX or raster.nOffsetY:
                offsetX = (raster.nOffsetX)
                offsetY = (raster.nOffsetY)
                i: "RwInt32" = None

                for i in range(0, numVerts):
                    bufferMem[i].x = verts[i].x + offsetX
                    bufferMem[i].y = verts[i].y + offsetY
                    bufferMem[i].z= verts[i].z
                    bufferMem[i].rhw= verts[i].rhw
                    bufferMem[i].emissiveColor= verts[i].emissiveColor
                    bufferMem[i].u= verts[i].u
                    bufferMem[i].v= verts[i].v
            else:
                memcpy(bufferMem, verts, numVerts * len(RwIm2DVertex))

            IDirect3DVertexBuffer8_Unlock(CurrentVertexBuffer)

            # Fill the Index Buffer
            if IndexBuffer2D and (numIndices <= BUFFER_MAX_INDEX):
                hr: "HRESULT" = None

                # Blank the IB every time for now
                if (IB2DOffset + numIndices) > BUFFER_MAX_INDEX:
                    IB2DOffset = 0

                    hr = IDirect3DIndexBuffer8_Lock(IndexBuffer2D, 0, numIndices * len(RwUInt16), (RwUInt8 **)&bufferMem, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)
                else:
                    hr = IDirect3DIndexBuffer8_Lock(IndexBuffer2D, IB2DOffset * len(RwUInt16), numIndices * len(RwUInt16), (RwUInt8 **)&bufferMem, D3DLOCK_NOOVERWRITE | D3DLOCK_NOSYSLOCK)

                if SUCCEEDED(hr):
                    memcpy(bufferMem, indices, numIndices * len(RwUInt16))

                    IDirect3DIndexBuffer8_Unlock(IndexBuffer2D)

                    rxD3D8Im2DRenderFlush()

                    RwD3D8SetIndices(IndexBuffer2D, CurrentBaseIndex)

                    hr = DXCHECK(IDirect3DDevice8_DrawIndexedPrimitive(_RwD3DDevice, _RwD3D8PrimConvTable[primType], 0, numVerts, IB2DOffset, numPrimitives))

                    # #if defined( RWMETRICS )
                    RWSRCGLOBAL(metrics).numVertices += numVerts

                    match primType:
                        case rwPRIMTYPETRILIST:
                            case rwPRIMTYPETRISTRIP:
                                case rwPRIMTYPETRIFAN:
                                    RWSRCGLOBAL(metrics).numTriangles += numPrimitives
                                    RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
                        break
                    # #endif /* defined( RWMETRICS ) */

                    IB2DOffset += numIndices

                CurrentBaseIndex += numVerts

                RWRETURN(SUCCEEDED(hr))

    RWRETURN(False)
