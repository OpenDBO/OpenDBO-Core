# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/edgerender.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/d3d9/edgerender.c` (1099 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



import d3d9  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from toon import *  # noqa: F403 (it is fine)
from edgerender import *  # noqa: F403 (it is fine)

from toonvertexshader import *  # noqa: F403 (it is fine)
from toonvertexshaderflat import *  # noqa: F403 (it is fine)

RPTOON_MAX_VERTICES_BATCH = 10000

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    pos: "RwV3d" = None
    color: "RwUInt32" = None

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    pos: "RwV3d" = None

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    pos: "RwV3d" = None
    normal: "RwV3d" = None
    color: "RwUInt32" = None
    inkcoef: "RwV2d" = None

# typedef struct
if True:  # scoped block (python does not have those, so here is an if)
    pos: "RwV3d" = None
    normal: "RwV3d" = None
    thickness: "RwReal" = None


IndexBuffer = None
VertexBuffer = None
Offset = 0
NumVertices = 0
MaxVertices = 0
MaxBatch = 0

VertexData = None
VertexFlatData = None
VertexShaderData = None
VertexShaderFlatData = None

VertexDeclaration = None
VertexDeclarationFlat = None

VertexShaderDeclaration = None
VertexShader = None

VertexShaderDeclarationFlat = None
VertexShaderFlat = None

OldShadeMode: "RwUInt32" = None
OldDither: "RwUInt32" = None

#
# _rpToonEdgeRenderInit
void
_rpToonEdgeRenderInit(void)
    d3dCaps: "D3DCAPS9" = None
    declaration = [None] * 20  # was D3DVERTEXELEMENT9[20]
    RwUInt32 declarationIndex, stride
    indices: "RwUInt16" = None
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpToonEdgeRenderInit"))

    # Create index buffer
    RwD3D9IndexBufferCreate(((RPTOON_MAX_VERTICES_BATCH / 4) * 6), IndexBuffer)
    RWASSERT(IndexBuffer != None)

    IDirect3DIndexBuffer9_Lock(IndexBuffer, 0, 0, (RwUInt8 **)&indices, D3DLOCK_NOSYSLOCK)


    for i in range(0, (RPTOON_MAX_VERTICES_BATCH / 4)):
        indices[0] = i * 4 + 0
        indices[1] = i * 4 + 1
        indices[2] = i * 4 + 2

        indices[3] = i * 4 + 2
        indices[4] = i * 4 + 1
        indices[5] = i * 4 + 3

        indices += 6

    IDirect3DIndexBuffer9_Unlock(IndexBuffer)

    # Create vertex declarations
    declarationIndex = 0

    declaration[declarationIndex].Stream = 0
    declaration[declarationIndex].Offset = 0
    declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
    declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
    declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
    declaration[declarationIndex].UsageIndex = 0
    declarationIndex += 1
    stride = len(RwV3d)

    declaration[declarationIndex].Stream = 0
    declaration[declarationIndex].Offset = stride
    declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
    declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
    declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
    declaration[declarationIndex].UsageIndex = 0
    declarationIndex += 1
    stride += len(RwRGBA)

    declaration[declarationIndex].Stream = 0xFF
    declaration[declarationIndex].Offset = 0
    declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
    declaration[declarationIndex].Method = 0
    declaration[declarationIndex].Usage = 0
    declaration[declarationIndex].UsageIndex = 0

    RWASSERT(len(EdgeVertex) == stride)

    RwD3D9CreateVertexDeclaration(declaration, VertexDeclaration)

    # Flat
    declarationIndex = 0

    declaration[declarationIndex].Stream = 0
    declaration[declarationIndex].Offset = 0
    declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
    declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
    declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
    declaration[declarationIndex].UsageIndex = 0
    declarationIndex += 1
    stride = len(RwV3d)

    declaration[declarationIndex].Stream = 0xFF
    declaration[declarationIndex].Offset = 0
    declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
    declaration[declarationIndex].Method = 0
    declaration[declarationIndex].Usage = 0
    declaration[declarationIndex].UsageIndex = 0

    RWASSERT(len(EdgeVertexFlat) == stride)

    RwD3D9CreateVertexDeclaration(declaration, VertexDeclarationFlat)

    # Vertex shaders
    d3dCaps = RwD3D9GetCaps()

    if (d3dCaps.VertexShaderVersion & 0xFFFF) >= 0x0101 and (d3dCaps.PixelShaderVersion & 0xFFFF) >= 0x0101:
        declarationIndex = 0

        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = 0
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        stride = len(RwV3d)

        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = stride
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_NORMAL
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        stride += len(RwV3d)

        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = stride
        declaration[declarationIndex].Type = D3DDECLTYPE_D3DCOLOR
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_COLOR
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        stride += len(RwRGBA)

        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = stride
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT2
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        stride += len(RwV2d)

        declaration[declarationIndex].Stream = 0xFF
        declaration[declarationIndex].Offset = 0
        declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
        declaration[declarationIndex].Method = 0
        declaration[declarationIndex].Usage = 0
        declaration[declarationIndex].UsageIndex = 0

        RWASSERT(len(EdgeVertexShader) == stride)

        RwD3D9CreateVertexDeclaration(declaration, VertexShaderDeclaration)

        RwD3D9CreateVertexShader(dwToonVertexShader, VertexShader)

        # Flat version
        declarationIndex = 0

        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = 0
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_POSITION
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        stride = len(RwV3d)

        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = stride
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT3
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_NORMAL
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        stride += len(RwV3d)

        declaration[declarationIndex].Stream = 0
        declaration[declarationIndex].Offset = stride
        declaration[declarationIndex].Type = D3DDECLTYPE_FLOAT1
        declaration[declarationIndex].Method = D3DDECLMETHOD_DEFAULT
        declaration[declarationIndex].Usage = D3DDECLUSAGE_TEXCOORD
        declaration[declarationIndex].UsageIndex = 0
        declarationIndex += 1
        stride += len(RwReal)

        declaration[declarationIndex].Stream = 0xFF
        declaration[declarationIndex].Offset = 0
        declaration[declarationIndex].Type = D3DDECLTYPE_UNUSED
        declaration[declarationIndex].Method = 0
        declaration[declarationIndex].Usage = 0
        declaration[declarationIndex].UsageIndex = 0

        RWASSERT(len(EdgeVertexShaderFlat) == stride)

        RwD3D9CreateVertexDeclaration(declaration, VertexShaderDeclarationFlat)

        RwD3D9CreateVertexShader(dwToonVertexShaderFlat, VertexShaderFlat)

    RWRETURNVOID()

#
# _rpToonEdgeRenderClean
void
_rpToonEdgeRenderClean(void)
    RWFUNCTION(RWSTRING("_rpToonEdgeRenderClean"))

    if IndexBuffer:
        IDirect3DIndexBuffer9_Release(IndexBuffer)
        IndexBuffer = None

    if VertexShaderFlat != None:
        RwD3D9DeleteVertexShader(VertexShaderFlat)

        VertexShaderFlat = None

    if VertexShaderDeclarationFlat != None:
        RwD3D9DeleteVertexDeclaration(VertexShaderDeclarationFlat)

        VertexShaderDeclarationFlat = None

    if VertexShader != None:
        RwD3D9DeleteVertexShader(VertexShader)

        VertexShader = None

    if VertexShaderDeclaration != None:
        RwD3D9DeleteVertexDeclaration(VertexShaderDeclaration)

        VertexShaderDeclaration = None

    if VertexDeclarationFlat != None:
        RwD3D9DeleteVertexDeclaration(VertexDeclarationFlat)

        VertexDeclarationFlat = None

    if VertexDeclaration != None:
        RwD3D9DeleteVertexDeclaration(VertexDeclaration)

        VertexDeclaration = None

    RWRETURNVOID()

#
# _rpToonEdgeRenderPushState
void
_rpToonEdgeRenderPushState(void)
    RWFUNCTION(RWSTRING("_rpToonEdgeRenderPushState"))

    RwD3D9GetRenderState(D3DRS_SHADEMODE, OldShadeMode)
    RwD3D9GetRenderState(D3DRS_DITHERENABLE, OldDither)

    RwD3D9SetRenderState(D3DRS_SHADEMODE, D3DSHADE_FLAT)
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, False)

    RwD3D9SetTexture(None, 0)

    RWRETURNVOID()

#
# _rpToonEdgeRenderPopState
void
_rpToonEdgeRenderPopState(void)
    RWFUNCTION(RWSTRING("_rpToonEdgeRenderPopState"))

    RwD3D9SetRenderState(D3DRS_SHADEMODE, OldShadeMode)
    RwD3D9SetRenderState(D3DRS_DITHERENABLE, OldDither)

    RWRETURNVOID()

#
# GetScreenSpaceProjection
void
def GetScreenSpaceProjection(projection, transform):
    camera: "RwCamera" = None
    cameraFrame: "RwFrame" = None

    RWFUNCTION(RWSTRING("GetScreenSpaceProjection"))

    camera = RwCameraGetCurrentCamera()
    RWASSERT(0 != camera)

    cameraFrame = RwCameraGetFrame(camera)
    RWASSERT(0 != cameraFrame)

    if transform != None:
        invCamLTM: "RwMatrix" = None

        RwMatrixInvert( invCamLTM, RwFrameGetLTM(cameraFrame))

        RwMatrixMultiply( projection.matrix, transform, invCamLTM )
    else:
        RwMatrixInvert( projection.matrix, RwFrameGetLTM(cameraFrame))

    RWRETURNVOID()

#
# _rpToonEdgeRenderPrepareSubmit
void
_rpToonEdgeRenderPrepareSubmit(RwUInt32 maxNumEdges)
    camera: "RwCamera" = None
    cameraFrame: "RwFrame" = None

    RWFUNCTION(RWSTRING("_rpToonEdgeRenderPrepareSubmit"))

    camera = RwCameraGetCurrentCamera()
    RWASSERT(0 != camera)

    cameraFrame = RwCameraGetFrame(camera)
    RWASSERT(0 != cameraFrame)

    # World matrix
    RwD3D9SetTransformWorld(RwFrameGetLTM(cameraFrame))

    # Disable vertex alpha blending
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    # Disable lighting
    RwD3D9SetRenderState(D3DRS_LIGHTING, False)

    RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    # Set color ops
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    # Set the vertex Declaration
    RwD3D9SetVertexDeclaration(VertexDeclaration)

    # Disable any vertex shader
    RwD3D9SetVertexShader(None)

    # Disable any pixel shader
    RwD3D9SetPixelShader(None)

    RwD3D9SetIndices(IndexBuffer)

    NumVertices = 0

    MaxVertices = maxNumEdges * 4

    if MaxVertices > RPTOON_MAX_VERTICES_BATCH:
        MaxBatch = RPTOON_MAX_VERTICES_BATCH
    elif MaxVertices > 1000:
        MaxBatch = ((maxNumEdges / 4) * 4); /* We need a multiple of for */

    if MaxBatch:
        RwD3D9DynamicVertexBufferLock(len(EdgeVertex), MaxBatch, (void**)&VertexBuffer, (RwUInt8 **)&VertexData, Offset)

    RWRETURNVOID()

void
_rpToonEdgeRenderSubmit(void)
    RWFUNCTION(RWSTRING("_rpToonEdgeRenderSubmit"))

    if MaxBatch:
        RwD3D9DynamicVertexBufferUnlock(VertexBuffer)

    if NumVertices == 0:
        # early out to avoid crashing driver
        RWRETURNVOID()

    RWASSERT(NumVertices <= MaxBatch)

    RwD3D9SetStreamSource(0, VertexBuffer, 0, len(EdgeVertex))

    RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, Offset, 0, NumVertices, 0, (NumVertices / 2))


    RWRETURNVOID()

void
_rpToonEdgeRenderAppendQuad(const RwV3d *vIn0, const RwV3d *vIn1, const RwV2d *vOut0, const RwV2d *vOut1, RwRGBA color)
    d3dcolor: "RwUInt32" = None

    RWFUNCTION( RWSTRING( "_rpToonEdgeRenderAppendQuad" ) )

    RWASSERT(NumVertices <= MaxVertices)

    if NumVertices >= MaxBatch:
        _rpToonEdgeRenderSubmit()

        NumVertices = 0

        MaxVertices -= MaxBatch

        MaxBatch = min(MaxVertices, RPTOON_MAX_VERTICES_BATCH)
        RWASSERT(MaxBatch > 0)

        RwD3D9DynamicVertexBufferLock(len(EdgeVertex), MaxBatch, (void**)&VertexBuffer, (RwUInt8 **)&VertexData, Offset)

    d3dcolor = ((color.alpha) << 24) |
    ((color.red) << 16) |
    ((color.green) << 8) |
    color.blue

    VertexData.pos.x = vIn0.x
    VertexData.pos.y = vIn0.y
    VertexData.pos.z = vIn0.z
    VertexData.color = d3dcolor
    VertexData += 1

    VertexData.pos.x = vIn1.x
    VertexData.pos.y = vIn1.y
    VertexData.pos.z = vIn1.z
    VertexData.color = d3dcolor
    VertexData += 1

    VertexData.pos.x = vOut0.x
    VertexData.pos.y = vOut0.y
    VertexData.pos.z = vIn0.z
    VertexData.color = d3dcolor
    VertexData += 1

    VertexData.pos.x = vOut1.x
    VertexData.pos.y = vOut1.y
    VertexData.pos.z = vIn1.z
    VertexData.color = d3dcolor
    VertexData += 1

    NumVertices += 4

    RWRETURNVOID()

#
# _rpToonEdgeRenderPrepareSubmit
void
_rpToonEdgeRenderPrepareFlatSubmit(RwUInt32 maxNumEdges, RwRGBA color)
    camera: "RwCamera" = None
    cameraFrame: "RwFrame" = None
    inkColor: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpToonEdgeRenderPrepareSubmit"))

    camera = RwCameraGetCurrentCamera()
    RWASSERT(0 != camera)

    cameraFrame = RwCameraGetFrame(camera)
    RWASSERT(0 != cameraFrame)

    # World matrix
    RwD3D9SetTransformWorld(RwFrameGetLTM(cameraFrame))

    # Disable vertex alpha blending
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    # Disable lighting
    RwD3D9SetRenderState(D3DRS_LIGHTING, False)

    RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    inkColor = ((color.alpha) << 24) |
    ((color.red) << 16) |
    ((color.green) << 8) |
    color.blue

    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, inkColor)

    # Set color ops
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    # Set the vertex Declaration
    RwD3D9SetVertexDeclaration(VertexDeclarationFlat)

    # Disable any vertex shader
    RwD3D9SetVertexShader(None)

    # Disable any pixel shader
    RwD3D9SetPixelShader(None)

    RwD3D9SetIndices(IndexBuffer)

    NumVertices = 0

    MaxVertices = maxNumEdges * 4

    if MaxVertices > RPTOON_MAX_VERTICES_BATCH:
        MaxBatch = RPTOON_MAX_VERTICES_BATCH
    elif MaxVertices > 1000:
        MaxBatch = ((maxNumEdges / 4) * 4); /* We need a multiple of for */

    if MaxBatch:
        RwD3D9DynamicVertexBufferLock(len(EdgeVertexFlat), MaxBatch, (void**)&VertexBuffer, (RwUInt8 **)&VertexFlatData, Offset)

    RWRETURNVOID()

void
_rpToonEdgeRenderFlatSubmit(void)
    RWFUNCTION(RWSTRING("_rpToonEdgeRenderFlatSubmit"))

    if MaxBatch:
        RwD3D9DynamicVertexBufferUnlock(VertexBuffer)

    if NumVertices == 0:
        # early out to avoid crashing driver
        RWRETURNVOID()

    RWASSERT(NumVertices <= MaxBatch)

    RwD3D9SetStreamSource(0, VertexBuffer, 0, len(EdgeVertexFlat))

    RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, Offset, 0, NumVertices, 0, (NumVertices / 2))


    RWRETURNVOID()

void
_rpToonEdgeRenderAppendFlatQuad(const RwV3d *vIn0, const RwV3d *vIn1, const RwV2d *vOut0, const RwV2d *vOut1)
    RWFUNCTION( RWSTRING( "_rpToonEdgeRenderAppendFlatQuad" ) )

    RWASSERT(NumVertices <= MaxVertices)

    if NumVertices >= MaxBatch:
        _rpToonEdgeRenderFlatSubmit()

        NumVertices = 0

        MaxVertices -= MaxBatch

        MaxBatch = min(MaxVertices, RPTOON_MAX_VERTICES_BATCH)
        RWASSERT(MaxBatch > 0)

        RwD3D9DynamicVertexBufferLock(len(EdgeVertexFlat), MaxBatch, (void**)&VertexBuffer, (RwUInt8 **)&VertexFlatData, Offset)

    VertexFlatData.pos.x = vIn0.x
    VertexFlatData.pos.y = vIn0.y
    VertexFlatData.pos.z = vIn0.z
    VertexFlatData += 1

    VertexFlatData.pos.x = vIn1.x
    VertexFlatData.pos.y = vIn1.y
    VertexFlatData.pos.z = vIn1.z
    VertexFlatData += 1

    VertexFlatData.pos.x = vOut0.x
    VertexFlatData.pos.y = vOut0.y
    VertexFlatData.pos.z = vIn0.z
    VertexFlatData += 1

    VertexFlatData.pos.x = vOut1.x
    VertexFlatData.pos.y = vOut1.y
    VertexFlatData.pos.z = vIn1.z
    VertexFlatData += 1

    NumVertices += 4

    RWRETURNVOID()

#
# _rpToonEdgeRenderPrepareVertexShaderSubmit
void
_rpToonEdgeRenderPrepareVertexShaderSubmit(RwUInt32 maxNumEdges)
    RWFUNCTION(RWSTRING("_rpToonEdgeRenderPrepareVertexShaderSubmit"))

    # Disable vertex alpha blending
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    # Enable clipping
    RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    # Set color ops
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    # Set the vertex Declaration
    RwD3D9SetVertexDeclaration(VertexShaderDeclaration)

    # Disable any vertex shader
    RwD3D9SetVertexShader(VertexShader)

    # Disable any pixel shader
    RwD3D9SetPixelShader(None)

    RwD3D9SetIndices(IndexBuffer)

    NumVertices = 0

    MaxVertices = maxNumEdges * 4

    if MaxVertices > RPTOON_MAX_VERTICES_BATCH:
        MaxBatch = RPTOON_MAX_VERTICES_BATCH
    elif MaxVertices > 1000:
        MaxBatch = ((maxNumEdges / 4) * 4); /* We need a multiple of for */

    if MaxBatch:
        RwD3D9DynamicVertexBufferLock(len(EdgeVertexShader), MaxBatch, (void**)&VertexBuffer, (RwUInt8 **)&VertexShaderData, Offset)

    RWRETURNVOID()

void
_rpToonEdgeRenderAppendVertexShaderQuad(const RwV3d *vPos0, const RwV3d *vPos1, const RwV3d *vNormal0, const RwV3d *vNormal1, RwReal vertexThicknesses0, RwReal vertexThicknesses1, const RpToonInk *ink)
    d3dcolor: "RwUInt32" = None

    RWFUNCTION( RWSTRING( "_rpToonEdgeRenderAppendVertexShaderQuad" ) )

    RWASSERT(NumVertices <= MaxVertices)

    if NumVertices >= MaxBatch:
        _rpToonEdgeRenderVertexShaderSubmit()

        NumVertices = 0

        MaxVertices -= MaxBatch

        MaxBatch = min(MaxVertices, RPTOON_MAX_VERTICES_BATCH)
        RWASSERT(MaxBatch > 0)

        RwD3D9DynamicVertexBufferLock(len(EdgeVertexShader), MaxBatch, (void**)&VertexBuffer, (RwUInt8 **)&VertexShaderData, Offset)

    d3dcolor = ((ink.color.alpha) << 24) |
    ((ink.color.red) << 16) |
    ((ink.color.green) << 8) |
    ink.color.blue

    VertexShaderData.pos.x = vPos0.x
    VertexShaderData.pos.y = vPos0.y
    VertexShaderData.pos.z = vPos0.z
    VertexShaderData.normal.x = vNormal0.x
    VertexShaderData.normal.y = vNormal0.y
    VertexShaderData.normal.z = vNormal0.z
    VertexShaderData.color = d3dcolor
    VertexShaderData.inkcoef.x = 0.0
    VertexShaderData.inkcoef.y = 0.0
    VertexShaderData += 1

    VertexShaderData.pos.x = vPos1.x
    VertexShaderData.pos.y = vPos1.y
    VertexShaderData.pos.z = vPos1.z
    VertexShaderData.normal.x = vNormal1.x
    VertexShaderData.normal.y = vNormal1.y
    VertexShaderData.normal.z = vNormal1.z
    VertexShaderData.color = d3dcolor
    VertexShaderData.inkcoef.x = 0.0
    VertexShaderData.inkcoef.y = 0.0
    VertexShaderData += 1

    if ink.perspectiveScale_b != 0.0:
        RwReal auxCoef1, auxCoef2

        auxCoef1 = (ink.farScale_factor) * (ink.perspectiveScale_b)
        auxCoef2 = (ink.farScale_factor) * ((ink.perspectiveScale_a) - (ink.perspectiveScale_b) * (ink.perspectiveScale_zMin))

        VertexShaderData.pos.x = vPos0.x
        VertexShaderData.pos.y = vPos0.y
        VertexShaderData.pos.z = vPos0.z
        VertexShaderData.normal.x = vNormal0.x
        VertexShaderData.normal.y = vNormal0.y
        VertexShaderData.normal.z = vNormal0.z
        VertexShaderData.color = d3dcolor
        VertexShaderData.inkcoef.x = vertexThicknesses0 * auxCoef1
        VertexShaderData.inkcoef.y = vertexThicknesses0 * auxCoef2
        VertexShaderData += 1

        VertexShaderData.pos.x = vPos1.x
        VertexShaderData.pos.y = vPos1.y
        VertexShaderData.pos.z = vPos1.z
        VertexShaderData.normal.x = vNormal1.x
        VertexShaderData.normal.y = vNormal1.y
        VertexShaderData.normal.z = vNormal1.z
        VertexShaderData.color = d3dcolor
        VertexShaderData.inkcoef.x = vertexThicknesses1 * auxCoef1
        VertexShaderData.inkcoef.y = vertexThicknesses1 * auxCoef2
        VertexShaderData += 1
    else:
        auxCoef: "RwReal" = None

        auxCoef = (ink.farScale_factor) * (ink.perspectiveScale_a)

        VertexShaderData.pos.x = vPos0.x
        VertexShaderData.pos.y = vPos0.y
        VertexShaderData.pos.z = vPos0.z
        VertexShaderData.normal.x = vNormal0.x
        VertexShaderData.normal.y = vNormal0.y
        VertexShaderData.normal.z = vNormal0.z
        VertexShaderData.color = d3dcolor
        VertexShaderData.inkcoef.x = 0.0
        VertexShaderData.inkcoef.y = vertexThicknesses0 * auxCoef
        VertexShaderData += 1

        VertexShaderData.pos.x = vPos1.x
        VertexShaderData.pos.y = vPos1.y
        VertexShaderData.pos.z = vPos1.z
        VertexShaderData.normal.x = vNormal1.x
        VertexShaderData.normal.y = vNormal1.y
        VertexShaderData.normal.z = vNormal1.z
        VertexShaderData.color = d3dcolor
        VertexShaderData.inkcoef.x = 0.0
        VertexShaderData.inkcoef.y = vertexThicknesses1 * auxCoef
        VertexShaderData += 1

    NumVertices += 4

    RWRETURNVOID()

void
_rpToonEdgeRenderVertexShaderSubmit(void)
    RWFUNCTION(RWSTRING("_rpToonEdgeRenderVertexShaderSubmit"))

    if MaxBatch:
        RwD3D9DynamicVertexBufferUnlock(VertexBuffer)

    if NumVertices == 0:
        # early out to avoid crashing driver
        RWRETURNVOID()

    RWASSERT(NumVertices <= MaxBatch)

    RwD3D9SetStreamSource(0, VertexBuffer, 0, len(EdgeVertexShader))

    RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, Offset, 0, NumVertices, 0, (NumVertices / 2))


    RWRETURNVOID()

#
# _rpToonEdgeRenderPrepareVertexShaderFlatSubmit
void
_rpToonEdgeRenderPrepareVertexShaderFlatSubmit(RwUInt32 maxNumEdges, RwRGBA color)
    inkColor: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rpToonEdgeRenderPrepareVertexShaderFlatSubmit"))

    # Disable vertex alpha blending
    RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    # Enable clipping
    RwD3D9SetRenderState(D3DRS_CLIPPING, True)

    inkColor = ((color.alpha) << 24) |
    ((color.red) << 16) |
    ((color.green) << 8) |
    color.blue

    RwD3D9SetRenderState(D3DRS_TEXTUREFACTOR, inkColor)

    # Set color ops
    RwD3D9SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)
    RwD3D9SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)

    # Set the vertex Declaration
    RwD3D9SetVertexDeclaration(VertexShaderDeclarationFlat)

    # Disable any vertex shader
    RwD3D9SetVertexShader(VertexShaderFlat)

    # Disable any pixel shader
    RwD3D9SetPixelShader(None)

    RwD3D9SetIndices(IndexBuffer)

    NumVertices = 0

    MaxVertices = maxNumEdges * 4

    if MaxVertices > RPTOON_MAX_VERTICES_BATCH:
        MaxBatch = RPTOON_MAX_VERTICES_BATCH
    elif MaxVertices > 1000:
        MaxBatch = ((maxNumEdges / 4) * 4); /* We need a multiple of for */

    if MaxBatch:
        RwD3D9DynamicVertexBufferLock(len(EdgeVertexShaderFlat), MaxBatch, (void**)&VertexBuffer, (RwUInt8 **)&VertexShaderFlatData, Offset)

    RWRETURNVOID()

void
_rpToonEdgeRenderAppendVertexShaderFlatQuad(const RwV3d *vPos0, const RwV3d *vPos1, const RwV3d *vNormal0, const RwV3d *vNormal1, RwReal vertexThicknesses0, RwReal vertexThicknesses1)
    RWFUNCTION( RWSTRING( "_rpToonEdgeRenderAppendVertexShaderFlatQuad" ) )

    RWASSERT(NumVertices <= MaxVertices)

    if NumVertices >= MaxBatch:
        _rpToonEdgeRenderVertexShaderFlatSubmit()

        NumVertices = 0

        MaxVertices -= MaxBatch

        MaxBatch = min(MaxVertices, RPTOON_MAX_VERTICES_BATCH)
        RWASSERT(MaxBatch > 0)

        RwD3D9DynamicVertexBufferLock(len(EdgeVertexShaderFlat), MaxBatch, (void**)&VertexBuffer, (RwUInt8 **)&VertexShaderFlatData, Offset)

    VertexShaderFlatData.pos.x = vPos0.x
    VertexShaderFlatData.pos.y = vPos0.y
    VertexShaderFlatData.pos.z = vPos0.z
    VertexShaderFlatData.normal.x = 0.0
    VertexShaderFlatData.normal.y = 0.0
    VertexShaderFlatData.normal.z = 1.0
    VertexShaderFlatData.thickness = 0.0
    VertexShaderFlatData += 1

    VertexShaderFlatData.pos.x = vPos1.x
    VertexShaderFlatData.pos.y = vPos1.y
    VertexShaderFlatData.pos.z = vPos1.z
    VertexShaderFlatData.normal.x = 0.0
    VertexShaderFlatData.normal.y = 0.0
    VertexShaderFlatData.normal.z = 1.0
    VertexShaderFlatData.thickness = 0.0
    VertexShaderFlatData += 1

    VertexShaderFlatData.pos.x = vPos0.x
    VertexShaderFlatData.pos.y = vPos0.y
    VertexShaderFlatData.pos.z = vPos0.z
    VertexShaderFlatData.normal.x = vNormal0.x
    VertexShaderFlatData.normal.y = vNormal0.y
    VertexShaderFlatData.normal.z = vNormal0.z
    VertexShaderFlatData.thickness = vertexThicknesses0
    VertexShaderFlatData += 1

    VertexShaderFlatData.pos.x = vPos1.x
    VertexShaderFlatData.pos.y = vPos1.y
    VertexShaderFlatData.pos.z = vPos1.z
    VertexShaderFlatData.normal.x = vNormal1.x
    VertexShaderFlatData.normal.y = vNormal1.y
    VertexShaderFlatData.normal.z = vNormal1.z
    VertexShaderFlatData.thickness = vertexThicknesses1
    VertexShaderFlatData += 1

    NumVertices += 4

    RWRETURNVOID()

void
_rpToonEdgeRenderVertexShaderFlatSubmit(void)
    RWFUNCTION(RWSTRING("_rpToonEdgeRenderVertexShaderFlatSubmit"))

    if MaxBatch:
        RwD3D9DynamicVertexBufferUnlock(VertexBuffer)

    if NumVertices == 0:
        # early out to avoid crashing driver
        RWRETURNVOID()

    RWASSERT(NumVertices <= MaxBatch)

    RwD3D9SetStreamSource(0, VertexBuffer, 0, len(EdgeVertexShaderFlat))

    RwD3D9DrawIndexedPrimitive(D3DPT_TRIANGLELIST, Offset, 0, NumVertices, 0, (NumVertices / 2))


    RWRETURNVOID()
