# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/d3d9/nodeD3D9SubmitNoLight.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/d3d9/nodeD3D9SubmitNoLight.c` (907 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Submitting object space triangles to the D3D9 custom pipelines
#
# Copyright (c) Criterion Software Limited

#
# *
# module : nodeD3D9SubmitNoLight.c                                         *
# *
# purpose:                                                                 *
# *

#
# includes

import d3d9  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from bapipe import *  # noqa: F403 (it is fine)
from pip2model import *  # noqa: F403 (it is fine)

from p2core import *  # noqa: F403 (it is fine)
from p2stdcls import *  # noqa: F403 (it is fine)

from drvfns import *  # noqa: F403 (it is fine)
from d3d9device import *  # noqa: F403 (it is fine)
from d3d9rendst import *  # noqa: F403 (it is fine)
from d3d9vertexbuffer import *  # noqa: F403 (it is fine)

from nodeD3D9SubmitNoLight import *  # noqa: F403 (it is fine)

#
# local defines

BUFFER_MAX_INDEX = 131070

RxD3D9Im3DVertex = struct _rxD3D9Im3DVertex
@dataclass  # was a struct
class _rxD3D9Im3DVertex:
    self.x: "RwReal" = None
    self.y: "RwReal" = None
    self.z: "RwReal" = None
    self.color: "RwUInt32" = None
    self.u: "RwReal" = None
    self.v: "RwReal" = None

_rxD3D9Im3DVertexNoTex = struct _rxD3D9Im3DVertexNoTex
@dataclass  # was a struct
class _rxD3D9Im3DVertexNoTex:
    self.x: "RwReal" = None
    self.y: "RwReal" = None
    self.z: "RwReal" = None
    self.color: "RwUInt32" = None

#
# Global variables

#
# Local static variables

_rwD3D9ImmPool = None

static const D3DPRIMITIVETYPE _RwD3D9PrimConv[6] =
    (D3DPRIMITIVETYPE)0, /* rwPRIMTYPENAPRIMTYPE */
    D3DPT_LINELIST, /* rwPRIMTYPELINELIST */
    D3DPT_LINESTRIP, /* rwPRIMTYPEPOLYLINE */
    D3DPT_TRIANGLELIST, /* rwPRIMTYPETRILIST */
    D3DPT_TRIANGLESTRIP, /* rwPRIMTYPETRISTRIP */
    D3DPT_TRIANGLEFAN /* rwPRIMTYPETRIFAN */

CurrentBaseIndex3D = 0
CurrentVertexBuffer3D = None
/* Vertex buffer */

IB3DOffset = 0
IndexBuffer3D = None
/* Index buffer */

VertexDeclIm3DOld = None
VertexDeclIm3D = None
VertexDeclIm3DNoTex = None

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwD3D9Im3DRenderClose
#
# On entry   :
# On exit    :
void
_rwD3D9Im3DRenderClose(void)
    RWFUNCTION(RWSTRING("_rwD3D9Im3DRenderClose"))

    if IndexBuffer3D:
        IDirect3DIndexBuffer9_Release(IndexBuffer3D)
        IndexBuffer3D = None

    if VertexDeclIm3DNoTex != None:
        RwD3D9DeleteVertexDeclaration(VertexDeclIm3DNoTex)
        VertexDeclIm3DNoTex = None

    if VertexDeclIm3D != None:
        RwD3D9DeleteVertexDeclaration(VertexDeclIm3D)
        VertexDeclIm3D = None

    if VertexDeclIm3DOld != None:
        RwD3D9DeleteVertexDeclaration(VertexDeclIm3DOld)
        VertexDeclIm3DOld = None

    RWRETURNVOID()

#
# _rwD3D9Im3DRenderOpen
#
# On entry   :
# On exit    :
RwBool
_rwD3D9Im3DRenderOpen(void)
    rv = False
    usage: "RwUInt32" = None
    d3dPool: "D3DPOOL" = None

    RWFUNCTION(RWSTRING("_rwD3D9Im3DRenderOpen"))

    IB3DOffset = 0

    usage = D3DUSAGE_WRITEONLY | D3DUSAGE_DYNAMIC

    if _RwD3D9DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT:
        d3dPool = D3DPOOL_DEFAULT
    else:
        d3dPool = D3DPOOL_SYSTEMMEM

    if D3D_OK == IDirect3DDevice9_CreateIndexBuffer(_RwD3DDevice, BUFFER_MAX_INDEX * len(RwUInt16), usage, D3DFMT_INDEX16, d3dPool, IndexBuffer3D, None):
        rv = True

    if not rv:
        _rwD3D9Im3DRenderClose()
    else:
        declaration = [None] * 5  # was D3DVERTEXELEMENT9[5]
        RwUInt32 declarationIndex, offset

        #
        # Old Format
        declarationIndex = 0
        offset = 0

        # Positions
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwV3d)

        # Normals
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_NORMAL
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwV3d)

        # Pre-lighting
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwRGBA)

        # Texture coordinates
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT2
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwV2d)

        declaration[declarationIndex].Stream = 0xFF
        declaration[declarationIndex].Offset = 0
        declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
        declaration[declarationIndex].Method = 0
        declaration[declarationIndex].Usage = 0
        declaration[declarationIndex].UsageIndex = 0

        RWASSERT(offset == len(RwIm3DVertex))

        RwD3D9CreateVertexDeclaration(declaration, VertexDeclIm3DOld)

        #
        # New Format
        declarationIndex = 0
        offset = 0

        # Positions
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwV3d)

        # Pre-lighting
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwRGBA)

        # Texture coordinates
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT2
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwV2d)

        declaration[declarationIndex].Stream = 0xFF
        declaration[declarationIndex].Offset = 0
        declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
        declaration[declarationIndex].Method = 0
        declaration[declarationIndex].Usage = 0
        declaration[declarationIndex].UsageIndex = 0

        RWASSERT(offset == len(RxD3D9Im3DVertex))

        RwD3D9CreateVertexDeclaration(declaration, VertexDeclIm3D)


        #
        # New Format no texture coords
        declarationIndex = 0
        offset = 0

        # Positions
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwV3d)

        # Pre-lighting
        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = offset
        declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        offset += len(RwRGBA)

        declaration[declarationIndex].Stream = 0xFF
        declaration[declarationIndex].Offset = 0
        declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
        declaration[declarationIndex].Method = 0
        declaration[declarationIndex].Usage = 0
        declaration[declarationIndex].UsageIndex = 0

        RWASSERT(offset == len(_rxD3D9Im3DVertexNoTex))

        RwD3D9CreateVertexDeclaration(declaration, VertexDeclIm3DNoTex)

    RWRETURN(rv)

#
# rxD3D9SubmitNode
RwBool: "static" = None
rxD3D9SubmitNode(RxPipelineNodeInstance *self __RWUNUSED__, const RxPipelineNodeParam *params __RWUNUSED__)
    verts: "RwIm3DVertex" = None
    stash: "_rwIm3DPoolStash" = None
    indices: "RwImVertexIndex" = None
    useTexCoords: "RwBool" = None
    vertexDecl: "LPDIRECT3DVERTEXDECLARATION9" = None
    stride: "RwUInt32" = None
    numVerts: "RwUInt32" = None
    numPrimitives: "RwUInt32" = None
    numIndices: "RwUInt32" = None
    primitiveType: "RwUInt32" = None
    hr = E_FAIL

    RWFUNCTION(RWSTRING("rxD3D9SubmitNode"))

    stash = _rwD3D9ImmPool.stash

    verts = _rwD3D9ImmPool.elements
    RWASSERT(None != verts)

    # Check vertex type
    if stash.flags & rwIM3D_VERTEXUV:
        useTexCoords = True

        vertexDecl = VertexDeclIm3D

        stride = len(RxD3D9Im3DVertex)
    else:
        useTexCoords = False

        vertexDecl = VertexDeclIm3DNoTex

        stride = len(_rxD3D9Im3DVertexNoTex)

    # Set blending modes
    if stash.flags & rwIM3D_ALLOPAQUE:
        _rwD3D9RenderStateVertexAlphaEnable(False)
    else:
        _rwD3D9RenderStateVertexAlphaEnable(True)

    # World matrix
    RwD3D9SetTransformWorld(stash.ltm)

    # Disable lighting
    RwD3D9SetRenderState(D3DRS_LIGHTING, False)

    RwD3D9SetRenderState(D3DRS_NORMALIZENORMALS, False)

    # Enable clipping if needed
    if stash.flags & rwIM3D_NOCLIP:
        RwD3D9SetRenderState(D3DRS_CLIPPING, False)
    else:
        RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    # Set color ops
    if _rwD3D9RWGetRasterStage(0) == None:
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)
    else:
        RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG1, D3DTA_TEXTURE)
        RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    # Set the vertex Declaration
    RwD3D9SetVertexDeclaration(vertexDecl)

    # Disable any vertex shader
    RwD3D9SetVertexShader(None)

    # Disable any pixel shader
    RwD3D9SetPixelShader(None)

    primitiveType = _RwD3D9PrimConv[stash.primType]

    numVerts = _rwD3D9ImmPool.numElements

    if numVerts > 0:
        if (None != stash.indices) and (stash.numIndices > 0):
            # #if (defined (RWDEBUG))  (preprocessor? i barely know her)
            RWASSERT((rwPRIMTYPELINELIST == stash.primType) or (rwPRIMTYPEPOLYLINE == stash.primType) or (rwPRIMTYPETRILIST == stash.primType) or (rwPRIMTYPETRISTRIP == stash.primType) or (rwPRIMTYPETRIFAN == stash.primType))
            # #endif /* (defined (RWDEBUG)) */

            indices = stash.indices
            RWASSERT(None != indices)

            numIndices = stash.numIndices

            match primitiveType:
                case D3DPT_LINELIST:
                    RWASSERT(numIndices > 1)
                    numPrimitives = numIndices / 2
                    break

                case D3DPT_LINESTRIP:
                    RWASSERT(numIndices > 1)
                    numPrimitives = numIndices - 1
                    break

                case D3DPT_TRIANGLELIST:
                    RWASSERT(numIndices > 2)
                    numPrimitives = numIndices / 3
                    break

                case D3DPT_TRIANGLESTRIP:
                    RWASSERT(numIndices > 2)
                    numPrimitives = numIndices - 2
                    break

                case D3DPT_TRIANGLEFAN:
                    RWASSERT(numIndices > 2)
                    numPrimitives = numIndices - 2
                    break

            # Check for inefficient index primitive
            if numIndices<=numVerts and numIndices<=8:
                # Use numIndices instead of numVerts
                bufferMem: "void" = None

                # Fill Vertex Buffer
                if RwD3D9DynamicVertexBufferLock( stride, numIndices, (void**)&CurrentVertexBuffer3D, bufferMem, CurrentBaseIndex3D):
                    vertexDes = bufferMem
                    i: "RwUInt32" = None

                    if useTexCoords:
                        for i in range(0, numIndices):
                            vertexSrc = (verts + indices[i])

                            vertexDes[0] = vertexSrc[0]
                            vertexDes[1] = vertexSrc[1]
                            vertexDes[2] = vertexSrc[2]

                            (vertexDes)[3] = (vertexSrc)[6]

                            vertexDes[4] = vertexSrc[7]
                            vertexDes[5] = vertexSrc[8]

                            vertexDes+=6
                    else:
                        for i in range(0, numIndices):
                            vertexSrc = (verts + indices[i])

                            vertexDes[0] = vertexSrc[0]
                            vertexDes[1] = vertexSrc[1]
                            vertexDes[2] = vertexSrc[2]

                            (vertexDes)[3] = (vertexSrc)[6]

                            vertexDes+=4

                    RwD3D9DynamicVertexBufferUnlock(CurrentVertexBuffer3D)

                    RwD3D9SetStreamSource(0, CurrentVertexBuffer3D, 0, stride)

                    _rwD3D9RenderStateFlushCache()

                    hr = DXCHECK(IDirect3DDevice9_DrawPrimitive(_RwD3DDevice, primitiveType, CurrentBaseIndex3D, numPrimitives))
            else:
                # Check index buffer
                if IndexBuffer3D and (numIndices <= BUFFER_MAX_INDEX):
                    bufferMem: "void" = None

                    # Fill Vertex Buffer
                    if RwD3D9DynamicVertexBufferLock( stride, numVerts, (void**)&CurrentVertexBuffer3D, bufferMem, CurrentBaseIndex3D):
                        vertexDes = bufferMem
                        vertexSrc = (verts)
                        i = numVerts

                        if useTexCoords:
                            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                vertexDes[0] = vertexSrc[0]
                                vertexDes[1] = vertexSrc[1]
                                vertexDes[2] = vertexSrc[2]

                                (vertexDes)[3] = (vertexSrc)[6]

                                vertexDes[4] = vertexSrc[7]
                                vertexDes[5] = vertexSrc[8]

                                vertexDes+=6
                                vertexSrc+=9
                                i -= 1
                            while i:
                                pass  # TODO(snake): port the rest of this
                            else:
                                while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                                    vertexDes[0] = vertexSrc[0]
                                    vertexDes[1] = vertexSrc[1]
                                    vertexDes[2] = vertexSrc[2]

                                    (vertexDes)[3] = (vertexSrc)[6]

                                    vertexDes+=4
                                    vertexSrc+=9
                                    i -= 1
                                while i:
                                    pass  # TODO(snake): port the rest of this

                            RwD3D9DynamicVertexBufferUnlock(CurrentVertexBuffer3D)

                        # Fill the Index Buffer
                        if (IB3DOffset + numIndices) > BUFFER_MAX_INDEX:
                            IB3DOffset = 0

                            hr = IDirect3DIndexBuffer9_Lock(IndexBuffer3D, 0, numIndices * len(RwUInt16), (RwUInt8 **)&bufferMem, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)
                        else:
                            hr = IDirect3DIndexBuffer9_Lock(IndexBuffer3D, IB3DOffset * len(RwUInt16), numIndices * len(RwUInt16), (RwUInt8 **)&bufferMem, D3DLOCK_NOOVERWRITE | D3DLOCK_NOSYSLOCK)

                        if SUCCEEDED(hr):
                            memcpy(bufferMem, indices, numIndices * len(RwUInt16))

                            IDirect3DIndexBuffer9_Unlock(IndexBuffer3D)

                            RwD3D9SetStreamSource(0, CurrentVertexBuffer3D, 0, stride)

                            RwD3D9SetIndices(IndexBuffer3D)

                            _rwD3D9RenderStateFlushCache()

                            hr = DXCHECK(IDirect3DDevice9_DrawIndexedPrimitive(_RwD3DDevice, primitiveType, CurrentBaseIndex3D, 0, numVerts, IB3DOffset, numPrimitives))

                            IB3DOffset += numIndices

            if FAILED(hr):
                RwD3D9SetVertexDeclaration(VertexDeclIm3DOld)
                RwD3D9SetStreamSource(0, None, 0, 0)
                RwD3D9SetIndices(None)

                _rwD3D9RenderStateFlushCache()

                DXCHECK(IDirect3DDevice9_DrawIndexedPrimitiveUP(_RwD3DDevice, primitiveType, 0, numVerts, numPrimitives, indices, D3DFMT_INDEX16, verts, len(RwIm3DVertex)))
        else:
            bufferMem: "void" = None

            match primitiveType:
                case D3DPT_LINELIST:
                    RWASSERT(numVerts > 1)
                    numPrimitives = numVerts / 2
                    break

                case D3DPT_LINESTRIP:
                    RWASSERT(numVerts > 1)
                    numPrimitives = numVerts - 1
                    break

                case D3DPT_TRIANGLELIST:
                    RWASSERT(numVerts > 2)
                    numPrimitives = numVerts / 3
                    break

                case D3DPT_TRIANGLESTRIP:
                    RWASSERT(numVerts > 2)
                    numPrimitives = numVerts - 2
                    break

                case D3DPT_TRIANGLEFAN:
                    RWASSERT(numVerts > 2)
                    numPrimitives = numVerts - 2
                    break


            # Fill Vertex Buffer
            if RwD3D9DynamicVertexBufferLock( stride, numVerts, (void**)&CurrentVertexBuffer3D, bufferMem, CurrentBaseIndex3D):
                vertexDes = bufferMem
                vertexSrc = (verts)
                i = numVerts

                if useTexCoords:
                    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                        vertexDes[0] = vertexSrc[0]
                        vertexDes[1] = vertexSrc[1]
                        vertexDes[2] = vertexSrc[2]

                        (vertexDes)[3] = (vertexSrc)[6]

                        vertexDes[4] = vertexSrc[7]
                        vertexDes[5] = vertexSrc[8]

                        vertexDes+=6
                        vertexSrc+=9
                        i -= 1
                    while i:
                        pass  # TODO(snake): port the rest of this
                    else:
                        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                            vertexDes[0] = vertexSrc[0]
                            vertexDes[1] = vertexSrc[1]
                            vertexDes[2] = vertexSrc[2]

                            (vertexDes)[3] = (vertexSrc)[6]

                            vertexDes+=4
                            vertexSrc+=9
                            i -= 1
                        while i:
                            pass  # TODO(snake): port the rest of this

                    RwD3D9DynamicVertexBufferUnlock(CurrentVertexBuffer3D)

                RwD3D9SetStreamSource(0, CurrentVertexBuffer3D, 0, stride)

                _rwD3D9RenderStateFlushCache()

                hr = DXCHECK(IDirect3DDevice9_DrawPrimitive(_RwD3DDevice, primitiveType, CurrentBaseIndex3D, numPrimitives))

            if FAILED(hr):
                RwD3D9SetVertexDeclaration(VertexDeclIm3DOld)
                RwD3D9SetStreamSource(0, None, 0, 0)

                _rwD3D9RenderStateFlushCache()

                DXCHECK(IDirect3DDevice9_DrawPrimitiveUP(_RwD3DDevice, primitiveType, numPrimitives, verts, len(RwIm3DVertex)))

        # #if defined( RWMETRICS )
        match primitiveType:
            case D3DPT_TRIANGLELIST:
                case D3DPT_TRIANGLESTRIP:
                    case D3DPT_TRIANGLEFAN:
                        RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
            break
        # #endif /* defined( RWMETRICS ) */

    RWRETURN(True)

#
# D3D9ImmInstanceNode
RwBool: "static" = None
def D3D9ImmInstanceNode(__RWUNUSED__, params):
    RWFUNCTION(RWSTRING("D3D9ImmInstanceNode"))

    _rwD3D9ImmPool = RxPipelineNodeParamGetData(params)

    RWRETURN(True)

#
# \ingroup cored3d9
# \ref RxNodeDefinitionGetD3D9ImmInstance returns a pointer to a node.
#
# \return pointer to a node on success, NULL otherwise.
#
# \see RxNodeDefinitionGetD3D9ImmInstance

#
# RxNodeDefinitionGetD3D9ImmInstance
RxNodeDefinition *
def RxNodeDefinitionGetD3D9ImmInstance():
    _ImmInstance_csl = RWSTRING("ImmInstance.csl")
    nodeImmInstanceCSL = [  # initializer list, now a list
        _ImmInstance_csl, /* Name */,
        [ /* Nodemethods */,
        D3D9ImmInstanceNode, /* +nodebody -= 1 */,
        None, /* +nodeinit -= 1 */,
        None, /* +nodeterm -= 1 */,
        None, /* +pipelinenodeinit -= 1 */,
        None, /* +pipelineNodeTerm -= 1 */,
        None, /* +pipelineNodeConfig -= 1 */,
        None, /* +configMsgHandler -= 1 */,
        ]
    ,
    { /* Io */
    0, /* +NumClustersOfInterest -= 1 */
    None, /* +ClustersOfInterest -= 1 */
    None, /* +InputRequirements -= 1 */
    0, /* +NumOutputs -= 1 */
    None /* +Outputs -= 1 */
,
0, /* PipelineNodePrivateDataSize */
rxNODEDEFCONST, /* editable */
0 /* inPipes */

def RWAPIFUNCTION(RxNodeDefinitionGetD3D9ImmInstance): ...

def RWRETURN(nodeImmInstanceCSL): ...

#
# \ingroup cored3d9
# \ref RxNodeDefinitionGetD3D9SubmitNoLight returns a pointer to a node
# to dispatch polygons using D3D9 transform facilities.
#
# The node supports the submission of line lists and strips, and of triangle
# lists, strips and fans.
#
# \return pointer to a node to submit triangles to the rasterizer on success,
# NULL otherwise.
#
# \see RxNodeDefinitionGetD3D9ImmInstance
RxNodeDefinition *
def RxNodeDefinitionGetD3D9SubmitNoLight():
    _SubmitNoLight_csl = RWSTRING("nodeD3D9SubmitNoLight.csl")
    nodeD3D9SubmitNoLight = [  # initializer list, now a list
        _SubmitNoLight_csl, /* Name */,
        [ /* Nodemethods */,
        rxD3D9SubmitNode, /* +nodebody -= 1 */,
        None, /* +nodeinit -= 1 */,
        None, /* +nodeterm -= 1 */,
        None, /* +pipelinenodeinit -= 1 */,
        None, /* +pipelineNodeTerm -= 1 */,
        None, /* +pipelineNodeConfig -= 1 */,
        None, /* +configMsgHandler -= 1 */,
        ]
    ,
    { /* Io */
    0, /* +NumClustersOfInterest -= 1 */
    None, /* +ClustersOfInterest -= 1 */
    None, /* +InputRequirements -= 1 */
    0, /* +NumOutputs -= 1 */
    None /* +Outputs -= 1 */
,
0, /* PipelineNodePrivateDataSize */
rxNODEDEFCONST, /* editable */
0 /* inPipes */

def RWAPIFUNCTION(RxNodeDefinitionGetD3D9SubmitNoLight): ...

def RWRETURN(nodeD3D9SubmitNoLight): ...
