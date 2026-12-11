# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpptank/d3d8/ptankd3d8.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpptank/d3d8/ptankd3d8.c` (1417 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# or Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. and Canon Inc. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 2001 Criterion Software Ltd.
# All Rights Reserved.
#
#
#
# ptankd3d8.c
#
# Copyright (C) 2001 Criterion Technologies.
#
#
# Purpose: D3D8 Billboard implementation.
#

#
# \ingroup rpptankd3d8
#
# \page rpptankd3d8overview D3D8 RpPTank Overview
#
# The D3D8 optimized verion of RpPTank uses point sprites when the hardware supports them.
# Please note that point sprites severely limits the capabilities of the billboards.
# Due to hardware limitations, only the following flags are respected:
#
# \li rpPTANKDFLAGPOSITION
# \li rpPTANKDFLAGNORMAL
# \li rpPTANKDFLAGSIZE (if the hardware supports the D3DFVF_PSIZE vertex format flag)
# \li rpPTANKDFLAGCOLOR
# \li rpPTANKDFLAGUSECENTER
# \li rpPTANKDFLAGARRAY
# \li rpPTANKDFLAGSTRUCTURE
#
# All the other flags are ignored. You can also specify a constant color or a constant
# size for all the billboards.
#
# \note As the D3D8 point sprites are always square, only the x size of the constant size
# will be taken into account.
#

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import d3d8  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)
from ptank import *  # noqa: F403 (it is fine)
from ptankprv import *  # noqa: F403 (it is fine)
from ptankg import *  # noqa: F403 (it is fine)

from ptankd3d8 import *  # noqa: F403 (it is fine)
from ptankplatform import *  # noqa: F403 (it is fine)

ALIGNPAD = 16

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

VALIDPOINTSPRITESFLAGS = (rpPTANKDFLAGPOSITION |
rpPTANKDFLAGNORMAL | \
rpPTANKDFLAGCOLOR | \
rpPTANKDFLAGUSECENTER | \
rpPTANKDFLAGCNSVTX2TEXCOORDS | \
rpPTANKDFLAGARRAY | \
rpPTANKDFLAGSTRUCTURE)

VALIDPOINTSPRITESSIZEFLAGS = (rpPTANKDFLAGPOSITION |
rpPTANKDFLAGNORMAL | \
rpPTANKDFLAGCOLOR | \
rpPTANKDFLAGSIZE | \
rpPTANKDFLAGUSECENTER | \
rpPTANKDFLAGCNSVTX2TEXCOORDS | \
rpPTANKDFLAGARRAY | \
rpPTANKDFLAGSTRUCTURE)

RGBATOD3D8COLOR = lambda col: ( ((((col).alpha)) << 24) |
((((col).red)) << 16) | \
((((col).green)) << 8) | \
(((col).blue)) )


# #if (0)  (preprocessor? i barely know her)

RwBool: "static" = None
rpPTankD3D8Instance(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)

void: "static" = None
rpPTankD3D8InsPosNCCSPR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)

void: "static" = None
rpPTankD3D8InsPosNCPSPR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)

void: "static" = None
rpPTankD3D8InsPosCCCSPR(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)

# #endif /* (0) */

RwBool: "static" = None
rpPTankD3D8Create(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 maxPCount, RwUInt32 dataFlags, RwUInt32 platFlags)


RwBool: "static" = None
rpPTankD3D8RenderCallBack(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount)
void: "static" = None
rpPTankD3D8InsPosNCCSNR_spr(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
void: "static" = None
rpPTankD3D8InsPosCCCSNR_spr(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)

void: "static" = None
rpPTankD3D8InsPosNCPSNR_spr(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
void: "static" = None
rpPTankD3D8InsPosCCPSNR_spr(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)

void: "static" = None
rpPTankD3D8InsNormals_spr(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)

void: "static" = None
rpPTankD3D8InsColor_spr(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)


RpPTankCallBacks defaultCB =
    None, /* Alloc, using default one */
    rpPTankD3D8Create,
    _rpPTankGENInstance,
    rpPTankD3D8RenderCallBack

#
# Global static variables
rpTankD3D8IndexBuffer = None
rpTankD3D8MaxIndex = 0

rpTankD3D8DynamicVertexBuffer = None
rpTankD3D8BaseIndex = 0

rpTankD3D8VideoCardMaxPointSize = 1.
rpTankD3D8VideoCardSizePerParticle = False

rpTankD3D8UsePointSprites = False

#
#
void: "__inline" = None
def SinCos(angle, sine, cosine):
    RWFUNCTION(RWSTRING("SinCos"))

    # #if defined(NOASM)
    *sine = RwSin(angle)
    *cosine = RwCos(angle)
    # #else
    __asm
        fld dword ptr angle
        fsincos
        mov eax, sine
        mov edx, cosine
        fstp dword ptr [edx]
        fstp dword ptr [eax]
    # #endif

    RWRETURNVOID()

void
rpPTankD3D8InsEnding(RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)
    RWFUNCTION( RWSTRING( "rpPTankD3D8InsEnding" ) )

    RwD3D8DynamicVertexBufferUnlock(rpTankD3D8DynamicVertexBuffer)

    RWRETURNVOID()

void
rpPTankD3D8InsSetup(RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)
    numVertices: "RwInt32" = None
    geom: "RpGeometry" = None
    flags: "RpGeometryFlag" = None
    material: "RpMaterial" = None
    right = &data.right
    up = &data.up
    strideVertex: "RwUInt32" = None
    camLTM: "RwMatrix" = None
    vertexData = None
    fvf: "RwUInt32" = None


    RWFUNCTION(RWSTRING("rpPTankD3D8InsSetup"))

    RWASSERT(atomic)
    RWASSERT(RpAtomicIsPTank(atomic))

    numVertices = actPCount * 4

    geom = RpAtomicGetGeometry(atomic)

    flags = RpGeometryGetFlags(geom)

    material = RpGeometryGetMaterial(geom, 0)

    if material.texture:
        if (flags & rxGEOMETRY_TEXTURED) == 0:
            RpGeometrySetFlags(geom, flags | rxGEOMETRY_TEXTURED)
    else:
        if (flags & rxGEOMETRY_TEXTURED) != 0:
            RpGeometrySetFlags(geom, flags & ~rxGEOMETRY_TEXTURED)

    # Get current camera matrix
    camLTM = RwFrameGetLTM(RwCameraGetFrame(RWSRCGLOBAL(curCamera)))

    #
    # Calculate FVF and Stride
    flags = RpGeometryGetFlags(geom)

    # What do we instance ??
    # Well every thing as it's a DYNAMIC buffer

    # Positions
    strideVertex = len(RwV3d)
    fvf = D3DFVF_XYZ
    data.instancePositions = True

    # Normals
    if flags & rxGEOMETRY_NORMALS:
        strideVertex += len(RwV3d)
        fvf |= D3DFVF_NORMAL

        data.instanceNormals = True

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        strideVertex += len(RwRGBA)
        fvf |= D3DFVF_DIFFUSE
        data.instanceColors = True

    # Texture coordinates
    if flags & rxGEOMETRY_TEXTURED:
        strideVertex += len(RwTexCoords)
        fvf |= D3DFVF_TEX1
        data.instanceUVs = True

    # Request and lock the needed vertex buffer
    # Setting up right and up vectors
    if (ptankGlobal.format.dataFlags & rpPTANKDFLAGCNSMATRIX ) == rpPTANKDFLAGCNSMATRIX:
        RwV3dAssign(right, RwMatrixGetRight(ptankGlobal.cMatrix))
        RwV3dAssign(up, RwMatrixGetUp(ptankGlobal.cMatrix))
    elif (ptankGlobal.format.dataFlags & rpPTANKDFLAGCNS2DROTATE) == rpPTANKDFLAGCNS2DROTATE:
        rightCamera: "RwV3d" = None
        upCamera: "RwV3d" = None
        RwReal sinA, cosA

        rightCamera.x = -camLTM.right.x
        rightCamera.y = -camLTM.right.y
        rightCamera.z = -camLTM.right.z

        upCamera.x = camLTM.up.x
        upCamera.y = camLTM.up.y
        upCamera.z = camLTM.up.z

        SinCos(ptankGlobal.cRotate, sinA, cosA)

        # Calculate world space size vectors
        right.x = (+ cosA) * rightCamera.x + (- sinA) * upCamera.x
        right.y = (+ cosA) * rightCamera.y + (- sinA) * upCamera.y
        right.z = (+ cosA) * rightCamera.z + (- sinA) * upCamera.z

        up.x = (+ sinA) * rightCamera.x + (+ cosA) * upCamera.x
        up.y = (+ sinA) * rightCamera.y + (+ cosA) * upCamera.y
        up.z = (+ sinA) * rightCamera.z + (+ cosA) * upCamera.z
    else:
        right.x = -camLTM.right.x
        right.y = -camLTM.right.y
        right.z = -camLTM.right.z

        up.x = camLTM.up.x
        up.y = camLTM.up.y
        up.z = camLTM.up.z

    if RwD3D8DynamicVertexBufferLock(strideVertex, numVertices, (void **)&rpTankD3D8DynamicVertexBuffer, (void **)&vertexData, rpTankD3D8BaseIndex):
        offset = 0

        if data.instancePositions:
            data.positionOut.data = vertexData
            data.positionOut.stride = strideVertex

        offset = len(RwV3d)

        if data.instanceNormals:
            data.normalsOut.data = (vertexData + len(RwV3d))
            data.normalsOut.stride = strideVertex

        if flags & rxGEOMETRY_NORMALS:
            offset += len(RwV3d)

        if data.instanceColors:
            data.colorsOut.data = (vertexData + offset)
            data.colorsOut.stride = strideVertex

        if flags & rxGEOMETRY_PRELIT:
            offset += len(RwRGBA)

        if data.instanceUVs:
            data.UVOut.data = (vertexData + offset)
            data.UVOut.stride = strideVertex

    rpTankD3D8UsePointSprites = False

    RWRETURNVOID()

void
rpPTankD3D8InsSetup_spr(RpPTANKInstanceSetupData *data, RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount, RwUInt32 instFlags)
    flags: "RpGeometryFlag" = None
    strideVertex: "RwUInt32" = None
    numVertices: "RwInt32" = None
    vertexData = None
    fvf: "RwUInt32" = None
    geom: "RpGeometry" = None
    # #if (0)
    right = &data.right
    up = &data.up
    # #endif /* (0) */
    RWFUNCTION(RWSTRING("rpPTankD3D8InsSetup_spr"))

    RWASSERT(atomic)
    RWASSERT(RpAtomicIsPTank(atomic))

    geom = RpAtomicGetGeometry(atomic)
    numVertices = actPCount

    flags = RpGeometryGetFlags(geom)

    if (flags & rxGEOMETRY_TEXTURED) != 0:
        RpGeometrySetFlags(geom, flags & ~rxGEOMETRY_TEXTURED)

    #
    # Calculate FVF and Stride
    flags = RpGeometryGetFlags(geom)

    # Positions
    strideVertex = len(RwV3d)
    fvf = D3DFVF_XYZ

    data.instancePositions = True

    # Normals
    if flags & rxGEOMETRY_NORMALS:
        strideVertex += len(RwV3d)
        fvf |= D3DFVF_NORMAL

        data.instanceNormals = True

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        strideVertex += len(RwRGBA)
        fvf |= D3DFVF_DIFFUSE

        data.instanceColors = True

    if (ptankGlobal.format.dataFlags & rpPTANKDFLAGSIZE) != 0:
        strideVertex += len(RwReal)
        fvf |= D3DFVF_PSIZE

    # Request and lock the needed vertex buffer
    if RwD3D8DynamicVertexBufferLock(strideVertex, numVertices, (void **)&rpTankD3D8DynamicVertexBuffer, (void **)&vertexData, rpTankD3D8BaseIndex):
        offset = 0

        if data.instancePositions:
            data.positionOut.data = vertexData
            data.positionOut.stride = strideVertex

        offset = len(RwV3d)

        if data.instanceNormals:
            data.normalsOut.data = (vertexData + len(RwV3d))
            data.normalsOut.stride = strideVertex

        if flags & rxGEOMETRY_NORMALS:
            offset += len(RwV3d)

        if (ptankGlobal.format.dataFlags & rpPTANKDFLAGSIZE) != 0:
            offset += len(RwReal)

        if data.instanceColors:
            data.colorsOut.data = (vertexData + offset)
            data.colorsOut.stride = strideVertex


    rpTankD3D8UsePointSprites = True

    RWRETURNVOID()

#
#
RwBool: "static" = None
rpPTankD3D8RenderCallBack(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 actPCount)
    lighting: "RwBool" = None
    geom: "RpGeometry" = None
    material: "RpMaterial" = None
    flags: "RpGeometryFlag" = None
    fvf: "RwUInt32" = None
    stride: "RwUInt32" = None
    shadeMode: "RwUInt32" = None
    useConstantColor = False
    RwBlendFunction srcBlend, dstBlend
    numVertices: "RwInt32" = None
    firstVertex: "RwInt32" = None

    RWFUNCTION(RWSTRING("rpPTankD3D8RenderCallBack"))

    geom = RpAtomicGetGeometry(atomic)
    material = RpGeometryGetMaterial(geom,0)
    flags = RpGeometryGetFlags(geom)

    #
    # Calculate FVF and Stride

    # Positions
    stride = len(RwV3d)
    fvf = D3DFVF_XYZ

    # Normals
    if flags & rxGEOMETRY_NORMALS:
        stride += len(RwV3d)
        fvf |= D3DFVF_NORMAL

    # Pre-lighting
    if flags & rxGEOMETRY_PRELIT:
        stride += len(RwRGBA)
        fvf |= D3DFVF_DIFFUSE

    # Texture coordinates
    if flags & rxGEOMETRY_TEXTURED:
        stride += len(RwTexCoords)
        fvf |= D3DFVF_TEX1

    if rpTankD3D8UsePointSprites and (ptankGlobal.format.dataFlags & rpPTANKDFLAGSIZE) != 0:
        stride += len(RwReal)
        fvf |= D3DFVF_PSIZE

    # Set lights
    _rwD3D8AtomicDefaultLightingCallback(atomic)

    #
    # Set the world transform to identity
    RwD3D8SetTransformWorld(None)


    #
    # Set needed render states
    RwD3D8GetRenderState(D3DRS_LIGHTING, lighting)
    RwD3D8GetRenderState(D3DRS_SHADEMODE, shadeMode)

    RwD3D8SetRenderState(D3DRS_NORMALIZENORMALS, False)

    if lighting:
        if flags & rxGEOMETRY_PRELIT:
            # Emmisive color from the vertex colors
            RwD3D8SetRenderState(D3DRS_COLORVERTEX, True)
            RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_COLOR1)
        else:
            # Emmisive color from material, set to black in the submit node
            RwD3D8SetRenderState(D3DRS_COLORVERTEX, False)
            RwD3D8SetRenderState(D3DRS_EMISSIVEMATERIALSOURCE, D3DMCS_MATERIAL)
    else:
        if (flags & rxGEOMETRY_PRELIT) == 0:
            color: "RwUInt32" = None

            useConstantColor = True

            color = RGBATOD3D8COLOR(&(ptankGlobal.cColor))

            RwD3D8SetRenderState(D3DRS_TEXTUREFACTOR, color)

            RwD3D8SetRenderState(D3DRS_SHADEMODE, D3DSHADE_FLAT)
        elif (ptankGlobal.format.dataFlags & (rpPTANKDFLAGVTXCOLOR | rpPTANKDFLAGCNSVTXCOLOR)) == 0:
            RwD3D8SetRenderState(D3DRS_SHADEMODE, D3DSHADE_FLAT)

    # As I don't relly in the bounding sphere I'll force clipping
    RwD3D8SetRenderState(D3DRS_CLIPPING, True)

    #
    # Set the Default Pixel shader
    RwD3D8SetPixelShader(0)

    #
    # Vertex shader
    RwD3D8SetVertexShader(fvf)

    #
    # Texture
    RwD3D8SetTexture(material.texture, 0)

    if useConstantColor:
        if material.texture:
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_MODULATE)
        else:
            RwD3D8SetTextureStageState(0, D3DTSS_COLOROP, D3DTOP_SELECTARG2)

        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_TFACTOR)

    #
    # Enable vertex alpha blend if needed
    if ptankGlobal.vertexAlphaBlend:
        RwRenderStateGet(rwRENDERSTATESRCBLEND, (void *)&srcBlend)
        RwRenderStateSet(rwRENDERSTATESRCBLEND, (ptankGlobal.srcBlend))

        RwRenderStateGet(rwRENDERSTATEDESTBLEND, (void *)&dstBlend)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, (ptankGlobal.dstBlend))

        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, True)

        if useConstantColor:
            if material.texture:
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_MODULATE)
            else:
                RwD3D8SetTextureStageState(0, D3DTSS_ALPHAOP, D3DTOP_SELECTARG2)

            RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_TFACTOR)
    else:
        RwRenderStateSet(rwRENDERSTATEVERTEXALPHAENABLE, False)

    if lighting:
        RwD3D8SetRenderState(D3DRS_DIFFUSEMATERIALSOURCE, D3DMCS_MATERIAL)

        RwD3D8SetSurfaceProperties(&(material.color), &(material.surfaceProps), True)

    # Set the stream source
    RwD3D8SetStreamSource(0, rpTankD3D8DynamicVertexBuffer, stride)

    # render particles
    if rpTankD3D8UsePointSprites:
        temp: "RwReal" = None

        RwD3D8SetRenderState(D3DRS_POINTSPRITEENABLE, True)
        RwD3D8SetRenderState(D3DRS_POINTSCALEENABLE, True)

        temp = ptankGlobal.cSize.x
        RwD3D8SetRenderState(D3DRS_POINTSIZE, *((temp)))

        temp = 0.00
        RwD3D8SetRenderState(D3DRS_POINTSIZE_MIN, *((temp)))

        temp = rpTankD3D8VideoCardMaxPointSize
        RwD3D8SetRenderState(D3DRS_POINTSIZE_MAX, *((temp)))

        temp = 0.00
        RwD3D8SetRenderState(D3DRS_POINTSCALE_A, *((temp)))

        temp = 0.00
        RwD3D8SetRenderState(D3DRS_POINTSCALE_B, *((temp)))

        temp = 0.50
        RwD3D8SetRenderState(D3DRS_POINTSCALE_C, *((temp)))

        # Draw the points sprites
        numVertices = actPCount
        firstVertex = rpTankD3D8BaseIndex

        while 1:
            if numVertices <= 0xffff:
                RwD3D8DrawPrimitive(D3DPT_POINTLIST, firstVertex, numVertices)

                break
            else:
                RwD3D8DrawPrimitive(D3DPT_POINTLIST, firstVertex, 0xffff)

                firstVertex += 0xffff
                numVertices -= 0xffff

        RwD3D8SetRenderState(D3DRS_POINTSPRITEENABLE, False)
        RwD3D8SetRenderState(D3DRS_POINTSCALEENABLE, False)
    else:
        MaxVerticesPacket = (0xffff & (~3))

        numVertices = actPCount * 4
        firstVertex = rpTankD3D8BaseIndex

        RWASSERT(rpTankD3D8IndexBuffer != None)

        # Draw the quads
        while 1:
            # Set the Index buffer
            RwD3D8SetIndices(rpTankD3D8IndexBuffer, firstVertex)

            # Draw the indexed primitives
            if numVertices <= MaxVerticesPacket:
                /* Check num of triangles */
                RwD3D8DrawIndexedPrimitive(D3DPT_TRIANGLELIST, 0, numVertices, 0, (numVertices / 2) * 3)

                break
            else:

                RwD3D8DrawIndexedPrimitive(D3DPT_TRIANGLELIST, 0, MaxVerticesPacket, 0, (MaxVerticesPacket / 2) * 3)

                numVertices -= MaxVerticesPacket
                firstVertex += MaxVerticesPacket

    # Restore render states
    if useConstantColor:
        RwD3D8SetTextureStageState(0, D3DTSS_COLORARG2, D3DTA_DIFFUSE)

        if ptankGlobal.vertexAlphaBlend:
            RwD3D8SetTextureStageState(0, D3DTSS_ALPHAARG2, D3DTA_DIFFUSE)

    RwD3D8SetRenderState(D3DRS_SHADEMODE, shadeMode)

    if ptankGlobal.vertexAlphaBlend:
        RwRenderStateSet(rwRENDERSTATESRCBLEND, srcBlend)
        RwRenderStateSet(rwRENDERSTATEDESTBLEND, dstBlend)

    RWRETURN(False)

#
#
RwBool: "static" = None
rpPTankD3D8Create(RpAtomic *atomic, RpPTankData *ptankGlobal, RwInt32 maxPCount, RwUInt32 dataFlags, RwUInt32 platFlags)
    result = True
    geom = None
    surfProp: "RwSurfaceProperties" = None
    material: "RpMaterial" = None
    geomFlag: "RwUInt32" = None
    triangle: "RpTriangle" = None

    RWFUNCTION(RWSTRING("rpPTankD3D8Create"))

    RWASSERT(atomic)
    RWASSERT(RpAtomicIsPTank(atomic))

    geomFlag = rpGEOMETRYPOSITIONS

    if (dataFlags & rpPTANKDFLAGNORMAL) == rpPTANKDFLAGNORMAL:
        geomFlag |= rpGEOMETRYLIGHT
        | rpGEOMETRYNORMALS
        | rpGEOMETRYMODULATEMATERIALCOLOR

    if (dataFlags & (rpPTANKDFLAGCOLOR | rpPTANKDFLAGVTXCOLOR | rpPTANKDFLAGCNSVTXCOLOR)) != 0:
        geomFlag |= rpGEOMETRYPRELIT

    # Check point sprites
    if (platFlags & rpPTANKD3D8FLAGSUSEPOINTSPRITES) == rpPTANKD3D8FLAGSUSEPOINTSPRITES:
        if rpTankD3D8VideoCardMaxPointSize <= 1.:
            RWMESSAGE(("Point Sprites not supported by current 3D Hardware"))

            platFlags &= ~rpPTANKD3D8FLAGSUSEPOINTSPRITES
        elif (ptankGlobal.format.dataFlags & (~VALIDPOINTSPRITESFLAGS)) != 0:
            if (ptankGlobal.format.dataFlags & (~VALIDPOINTSPRITESSIZEFLAGS)) != 0 or not rpTankD3D8VideoCardSizePerParticle:
                RWMESSAGE(("dataFlag not valid for Point Sprites"))

                platFlags &= ~rpPTANKD3D8FLAGSUSEPOINTSPRITES

    if (platFlags & rpPTANKD3D8FLAGSUSEPOINTSPRITES) != rpPTANKD3D8FLAGSUSEPOINTSPRITES:
        geomFlag |= rpGEOMETRYTEXTURED

    geom = RpGeometryCreateSpace(1.)

    RpGeometrySetFlags(geom, geomFlag)

    #
    # Create the material
    material = RpMaterialCreate()

    #
    # Set the surface reflection coefficients...
    surfProp.ambient = 0.3
    surfProp.diffuse = 1.0
    surfProp.specular = 1.0
    RpMaterialSetSurfaceProperties(material, surfProp)

    # Add the material to a dummy triangle
    RpGeometryTriangleSetMaterial(geom, triangle, material)

    #
    # Associate the geom with the atomic. This will increment the
    # geom's reference count by 1...
    RpAtomicSetGeometry(atomic, geom, 0)

    #
    # As a convenience, we can remove the application's ownership of the
    # geom, materials and textures it created by calling the corresponding
    # destroy functions. This will decrement their reference counts
    # without actually deleting the resources because they now have other
    # owners (the atomic owns the geom, the geom and its triangles
    # own the materials, each material owns a texture). Now we can simply use
    # RpClumpDestroy later when the application has finished with it...
    RpGeometryDestroy(geom)

    RpMaterialDestroy(material)

    if result:
        #
        # Check index buffer size if needed
        if (platFlags & rpPTANKD3D8FLAGSUSEPOINTSPRITES) != rpPTANKD3D8FLAGSUSEPOINTSPRITES:
            if rpTankD3D8IndexBuffer == None or rpTankD3D8MaxIndex < (maxPCount * 2 * 3):
                if rpTankD3D8IndexBuffer != None:
                    IDirect3DIndexBuffer8_Release(rpTankD3D8IndexBuffer)
                    rpTankD3D8IndexBuffer = None

                rpTankD3D8MaxIndex = (maxPCount * 2 * 3)

                if RwD3D8IndexBufferCreate(rpTankD3D8MaxIndex, (void **)&rpTankD3D8IndexBuffer):
                    indexData: "RxVertexIndex" = None

                    if SUCCEEDED(IDirect3DIndexBuffer8_Lock(rpTankD3D8IndexBuffer, 0, 0, (RwUInt8 **)&indexData, 0)):
                        i: "RwInt32" = None

                        for i in range(0, maxPCount):
                            indexData[0] = i * 4 + 0
                            indexData[1] = i * 4 + 1
                            indexData[2] = i * 4 + 2

                            indexData[3] = i * 4 + 0
                            indexData[4] = i * 4 + 2
                            indexData[5] = i * 4 + 3

                            indexData += 2 * 3

                        IDirect3DIndexBuffer8_Unlock(rpTankD3D8IndexBuffer)

    # Initialize constant color to black opaque
    ptankGlobal.cColor.red = 0
    ptankGlobal.cColor.green = 0
    ptankGlobal.cColor.blue = 0
    ptankGlobal.cColor.alpha = 0xff

    _rpPTankGENInstanceSelectCB(atomic)


    # Instancing Callback Patch
    if True:  # scoped block (python does not have those, so here is an if)
        PTankPrv: "RpPTankAtomicExtPrv" = None

        PTankPrv = RPATOMICPTANKPLUGINDATA(atomic)

        if (platFlags & rpPTANKD3D8FLAGSUSEPOINTSPRITES) == rpPTANKD3D8FLAGSUSEPOINTSPRITES:
            PTankPrv.insSetupCB =
            rpPTankD3D8InsSetup_spr

            if (ptankGlobal.format.dataFlags & rpPTANKDFLAGSIZE) != 0:
                if PTankPrv.insPosCB == rpPTankGENInsPosNCPSNR:
                    PTankPrv.insPosCB = (RpPTankGENInstancePosCallback)
                    rpPTankD3D8InsPosNCPSNR_spr
                elif PTankPrv.insPosCB == rpPTankGENInsPosCCPSNR:
                    PTankPrv.insPosCB = (RpPTankGENInstancePosCallback)
                    rpPTankD3D8InsPosCCPSNR_spr
                else:
                    RWASSERT(False and "Not supported point sprites instance funtion.")
            else:
                if PTankPrv.insPosCB == rpPTankGENInsPosNCCSNR:
                    PTankPrv.insPosCB = (RpPTankGENInstancePosCallback)
                    rpPTankD3D8InsPosNCCSNR_spr
                elif PTankPrv.insPosCB == rpPTankGENInsPosCCCSNR:
                    PTankPrv.insPosCB = (RpPTankGENInstancePosCallback)
                    rpPTankD3D8InsPosCCCSNR_spr
                else:
                    RWASSERT(False and "Not supported point sprites instance funtion.")

            if PTankPrv.insNormalsCB == rpPTankGENInsNormals:
                PTankPrv.insNormalsCB = (RpPTankGENInstanceCallback)
                rpPTankD3D8InsNormals_spr

            if PTankPrv.insColorsCB == rpPTankGENInsColorPP:
                PTankPrv.insColorsCB = (RpPTankGENInstanceCallback)
                rpPTankD3D8InsColor_spr
        else:
            PTankPrv.insSetupCB =
            rpPTankD3D8InsSetup

        PTankPrv.insEndingCB =
        rpPTankD3D8InsEnding


    RWRETURN(result)


#
#
void: "static" = None
rpPTankD3D8InsPosNCCSNR_spr(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
# no center, constant size, no rotation
if True:  # scoped block (python does not have those, so here is an if)
    i: "RwInt32" = None
    src: "RwV3d" = None
    dst: "RwV3d" = None
    uSrc: "RwUInt8" = None
    uStride: "RwUInt32" = None
    uDst: "RwUInt8" = None
    uDStride: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rpPTankD3D8InsPosNCCSNR_spr"))
    RWASSERT(True == rpTankD3D8UsePointSprites)

    uSrc = ptankGlobal.clusters[RPPTANKSIZEPOSITION].data
    uStride = ptankGlobal.clusters[RPPTANKSIZEPOSITION].stride

    uDst = dstCluster.data
    uDStride = dstCluster.stride

    if uStride == uDStride and uStride == len(RwV3d):
        memcpy(uDst, uSrc, pCount * len(RwV3d))
    else:
        for i in range(0, pCount):
            src = uSrc

            # vtx 0
            dst = uDst
            dst.x = src.x
            dst.y = src.y
            dst.z = src.z
            uDst += uDStride

            uSrc += uStride


    RWRETURNVOID()

void: "static" = None
rpPTankD3D8InsPosCCCSNR_spr(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
# no center, constant size, no rotation
if True:  # scoped block (python does not have those, so here is an if)
    i: "RwInt32" = None
    src: "RwV3d" = None
    dst: "RwV3d" = None
    uSrc: "RwUInt8" = None
    uStride: "RwUInt32" = None
    uDst: "RwUInt8" = None
    uDStride: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rpPTankD3D8InsPosCCCSNR_spr"))
    RWASSERT(True == rpTankD3D8UsePointSprites)

    uSrc = ptankGlobal.clusters[RPPTANKSIZEPOSITION].data
    uStride = ptankGlobal.clusters[RPPTANKSIZEPOSITION].stride

    uDst = dstCluster.data
    uDStride = dstCluster.stride

    for i in range(0, pCount):
        src = uSrc

        # vtx 0
        dst = uDst
        dst.x = src.x + ptankGlobal.cCenter.x
        dst.y = src.y + ptankGlobal.cCenter.y
        dst.z = src.z
        uDst += uDStride

        uSrc += uStride


    RWRETURNVOID()
void: "static" = None
rpPTankD3D8InsPosNCPSNR_spr(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
# no center, constant size, no rotation
if True:  # scoped block (python does not have those, so here is an if)
    i: "RwInt32" = None
    src: "RwV3d" = None
    srcSize: "RwV2d" = None
    dst: "RwV3d" = None
    dstSize: "RwReal" = None
    uSrc: "RwUInt8" = None
    uStride: "RwUInt32" = None
    uSize: "RwUInt8" = None
    uSStride: "RwUInt32" = None
    uDst: "RwUInt8" = None
    uDStride: "RwUInt32" = None
    uDstSize: "RwUInt8" = None

    RWFUNCTION(RWSTRING("rpPTankD3D8InsPosNCPSNR_spr"))
    RWASSERT(True == rpTankD3D8UsePointSprites)

    uSrc = ptankGlobal.clusters[RPPTANKSIZEPOSITION].data
    uStride = ptankGlobal.clusters[RPPTANKSIZEPOSITION].stride

    uSize = ptankGlobal.clusters[RPPTANKSIZESIZE].data
    uSStride = ptankGlobal.clusters[RPPTANKSIZESIZE].stride

    uDst = dstCluster.data
    uDStride = dstCluster.stride

    uDstSize = uDst + len(RwV3d)
    if ptankGlobal.format.dataFlags & rpPTANKDFLAGNORMAL:
        uDstSize += len(RwV3d)

    for i in range(0, pCount):
        src = uSrc
        srcSize = uSize

        # vtx 0
        dst = uDst
        dst.x = src.x
        dst.y = src.y
        dst.z = src.z
        uDst += uDStride

        dstSize = uDstSize
        *dstSize = srcSize.x
        uDstSize += uDStride

        uSrc += uStride
        uSize += uSStride

    RWRETURNVOID()

void: "static" = None
rpPTankD3D8InsPosCCPSNR_spr(RpPTankLockStruct *dstCluster, RwV3d *right, RwV3d *up, RwInt32 pCount, RpPTankData *ptankGlobal)
# no center, constant size, no rotation
if True:  # scoped block (python does not have those, so here is an if)
    i: "RwInt32" = None
    src: "RwV3d" = None
    srcSize: "RwV2d" = None
    dst: "RwV3d" = None
    dstSize: "RwReal" = None
    uSrc: "RwUInt8" = None
    uStride: "RwUInt32" = None
    uSize: "RwUInt8" = None
    uSStride: "RwUInt32" = None
    uDst: "RwUInt8" = None
    uDStride: "RwUInt32" = None
    uDstSize: "RwUInt8" = None

    RWFUNCTION(RWSTRING("rpPTankD3D8InsPosCCPSNR_spr"))
    RWASSERT(True == rpTankD3D8UsePointSprites)

    uSrc = ptankGlobal.clusters[RPPTANKSIZEPOSITION].data
    uStride = ptankGlobal.clusters[RPPTANKSIZEPOSITION].stride

    uSize = ptankGlobal.clusters[RPPTANKSIZESIZE].data
    uSStride = ptankGlobal.clusters[RPPTANKSIZESIZE].stride

    uDst = dstCluster.data
    uDStride = dstCluster.stride

    uDstSize = uDst + len(RwV3d)
    if ptankGlobal.format.dataFlags & rpPTANKDFLAGNORMAL:
        uDstSize += len(RwV3d)

    for i in range(0, pCount):
        src = uSrc
        srcSize = uSize

        # vtx 0
        dst = uDst
        dst.x = src.x + ptankGlobal.cCenter.x
        dst.y = src.y + ptankGlobal.cCenter.y
        dst.z = src.z
        uDst += uDStride

        dstSize = uDstSize
        *dstSize = srcSize.x
        uDstSize += uDStride

        uSrc += uStride
        uSize += uSStride

    RWRETURNVOID()

void: "static" = None
rpPTankD3D8InsNormals_spr(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
    i: "RwInt32" = None
    uDst: "RwUInt8" = None
    uDStride: "RwUInt32" = None
    uSrc: "RwUInt8" = None
    uSStride: "RwUInt32" = None
    RwV3d *src,*dst

    RWFUNCTION(RWSTRING("rpPTankD3D8InsNormals_spr"))
    RWASSERT(True == rpTankD3D8UsePointSprites)

    uDst = dstCluster.data
    uDStride = dstCluster.stride

    uSrc = ptankGlobal.clusters[RPPTANKSIZENORMAL].data
    uSStride = ptankGlobal.clusters[RPPTANKSIZENORMAL].stride

    for i in range(0, pCount):
        src = uSrc

        dst = uDst
        dst.x = src.x
        dst.y = src.y
        dst.z = src.z
        uDst += uDStride

        uSrc += uSStride

    RWRETURNVOID()

void: "static" = None
rpPTankD3D8InsColor_spr(RpPTankLockStruct *dstCluster, RwInt32 pCount, RpPTankData *ptankGlobal)
# 1 Color per particle
if True:  # scoped block (python does not have those, so here is an if)
    i: "RwInt32" = None
    src: "RwRGBA" = None
    dst: "RwUInt32" = None
    uDst: "RwUInt8" = None
    uDStride: "RwUInt32" = None
    uSrc: "RwUInt8" = None
    uSStride: "RwUInt32" = None

    RWFUNCTION(RWSTRING("rpPTankD3D8InsColor_spr"))
    RWASSERT(True == rpTankD3D8UsePointSprites)

    uDst = dstCluster.data
    uDStride = dstCluster.stride

    uSrc = ptankGlobal.clusters[RPPTANKSIZECOLOR].data
    uSStride = ptankGlobal.clusters[RPPTANKSIZECOLOR].stride

    for i in range(0, pCount):
        src = uSrc

        # vtx 0
        dst = uDst
        *dst = RGBATOD3D8COLOR(src)
        uDst += uDStride

        uSrc += uSStride


    RWRETURNVOID()


#
#
void *
def PTankOpen(object, offset, size):
    d3d8caps: "D3DCAPS8" = None

    RWFUNCTION(RWSTRING("PTankOpen"))

    d3d8caps = RwD3D8GetCaps()

    rpTankD3D8VideoCardMaxPointSize =
    (d3d8caps.MaxPointSize)

    rpTankD3D8VideoCardSizePerParticle =
    ((d3d8caps.FVFCaps & D3DFVFCAPS_PSIZE) != 0)

    RWRETURN(object)


#
#
void *
def PTankClose(object, offset, size):
    RWFUNCTION(RWSTRING("PTankClose"))

    if rpTankD3D8IndexBuffer != None:
        IDirect3DIndexBuffer8_Release(rpTankD3D8IndexBuffer)
        rpTankD3D8IndexBuffer = None

    rpTankD3D8MaxIndex = 0

    RWRETURN(object)
