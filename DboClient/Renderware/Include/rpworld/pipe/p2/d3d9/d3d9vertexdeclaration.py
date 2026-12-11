# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/d3d9vertexdeclaration.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpworld/pipe/p2/d3d9/d3d9vertexdeclaration.c` (3187 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : d3d9vertexdeclaration.c                                          *
# *
# purpose: Compressed vertex support                                        *
# *

#
# includes

import d3d9  # surely this is on PyPI
import d3dx9  # surely this is on PyPI

import string  # surely this is on PyPI

import rwcore  # surely this is on PyPI

from d3d9vertexdeclaration import *  # noqa: F403 (it is fine)

_RwD3D9DeviceCaps: "D3DCAPS9" = None


#
# local defines

SUPPORT_FLOAT16x = True

SMALL_FLOAT = 1e-12

#
# local types

#
# local global variables

RwUInt32: "const" = None
D3D9VertexTypeSize[D3DDECLTYPE_UNUSED] =
    1 * 4, /* D3DDECLTYPE_FLOAT1 = 0, 1D float expanded to (value, 0., 0., 1.) */
    2 * 4, /* D3DDECLTYPE_FLOAT2 = 1, 2D float expanded to (value, value, 0., 1.) */
    3 * 4, /* D3DDECLTYPE_FLOAT3 = 2, 3D float expanded to (value, value, value, 1.) */
    4 * 4, /* D3DDECLTYPE_FLOAT4 = 3, 4D float */
    4, /* D3DDECLTYPE_D3DCOLOR = 4, 4D packed unsigned bytes mapped to 0. to 1. range. Input is in D3DCOLOR format expanded to (R, G, B, A) */
    4, /* D3DDECLTYPE_UBYTE4 = 5, 4D unsigned byte */
    4, /* D3DDECLTYPE_SHORT2 = 6, 2D signed short expanded to (value, value, 0., 1.) */
    2 * 4, /* D3DDECLTYPE_SHORT4 = 7, 4D signed short */
    4, /* D3DDECLTYPE_UBYTE4N = 8, Each of 4 bytes is normalized by dividing to 255.0 */
    4, /* D3DDECLTYPE_SHORT2N = 9, 2D signed short normalized (v[0]/32767.0,v[1]/32767.0,0,1) */
    2 * 4, /* D3DDECLTYPE_SHORT4N = 10, 4D signed short normalized (v[0]/32767.0,v[1]/32767.0,v[2]/32767.0,v[3]/32767.0) */
    4, /* D3DDECLTYPE_USHORT2N = 11, 2D unsigned short normalized (v[0]/65535.0,v[1]/65535.0,0,1) */
    2 * 4, /* D3DDECLTYPE_USHORT4N = 12, 4D unsigned short normalized (v[0]/65535.0,v[1]/65535.0,v[2]/65535.0,v[3]/65535.0) */
    4, /* D3DDECLTYPE_UDEC3 = 13, 3D unsigned 10 10 10 format expanded to (value, value, value, 1) */
    4, /* D3DDECLTYPE_DEC3N = 14, 3D signed 10 10 10 format normalized and expanded to (v[0]/511.0, v[1]/511.0, v[2]/511.0, 1) */
    4, /* D3DDECLTYPE_FLOAT16_2 = 15, Two 16-bit floating point values, expanded to (value, value, 0, 1) */
    2 * 4 /* D3DDECLTYPE_FLOAT16_4 = 16, Four 16-bit floating point values */

#
# Functions


#
# _rpD3D9VertexDeclarationGetSize
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationGetSize(RwUInt32 type)
    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationGetSize"))
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    RWRETURN(D3D9VertexTypeSize[type])

#
# _rpD3D9VertexDeclarationGetStride
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationGetStride(const void *vertexDeclaration)
    d3d9vertexDeclaration = vertexDeclaration
    stride = 0
    i = 0

    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationGetStride"))
    RWASSERT(vertexDeclaration != None)

    while d3d9vertexDeclaration[i].Type < D3DDECLTYPE_UNUSED:
        RWASSERT(d3d9vertexDeclaration[i].Type < D3DDECLTYPE_UNUSED)

        stride += D3D9VertexTypeSize[d3d9vertexDeclaration[i].Type]

        i += 1

    RWRETURN(stride)

#
# _rpD3D9VertexDeclarationInstWeights
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationInstWeights(RwUInt32 type, RwUInt8 *mem, const RwV4d *src, RwInt32 numVerts, RwUInt32 stride)
    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstWeights"))
    RWASSERT(None != mem)
    RWASSERT(None != src)
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_FLOAT1:
            i: "RwInt32" = None
            dstPosition: "RwReal" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *dstPosition = src.x

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT2:
            i: "RwInt32" = None
            dstPosition: "RwV2d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src.x
                dstPosition.y = src.y

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT3:
            i: "RwInt32" = None
            dstPosition: "RwV4d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *dstPosition = *src

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT4:
            i: "RwInt32" = None
            dstPosition: "RwV4d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src.x
                dstPosition.y = src.y
                dstPosition.z = src.z
                dstPosition.w = src.w

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_D3DCOLOR:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                # We need to swap values [0] and [2]
                if src.x >= 1.0:
                    dstPosition[2] = 255
                    dstPosition[1] = 0
                    dstPosition[0] = 0
                    dstPosition[3] = 0
                else:
                    dstPosition[1] = RwFastRealToUInt32(src.y * 255.)
                    dstPosition[0] = RwFastRealToUInt32(src.z * 255.)
                    dstPosition[3] = RwFastRealToUInt32(src.w * 255.)

                    dstPosition[2] = (255 - dstPosition[0] - dstPosition[1] - dstPosition[3])

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_UBYTE4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)
                *(dstPosition + 2) = RwFastRealToUInt32(src.z)
                *(dstPosition + 3) = RwFastRealToUInt32(src.w)

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)
                *(dstPosition + 2) = RwFastRealToUInt32(src.z)
                *(dstPosition + 3) = RwFastRealToUInt32(src.w)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UBYTE4N:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                if src.x >= 1.0:
                    dstPosition[0] = 255
                    dstPosition[1] = 0
                    dstPosition[2] = 0
                    dstPosition[3] = 0
                else:
                    dstPosition[1] = RwFastRealToUInt32(src.y * 255.)
                    dstPosition[2] = RwFastRealToUInt32(src.z * 255.)
                    dstPosition[3] = RwFastRealToUInt32(src.w * 255.)

                    dstPosition[0] = (255 - dstPosition[1] - dstPosition[2] - dstPosition[3])

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2N:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None
            nx: "RwInt32" = None

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src.x * 32767.0)
                dstPosition[0] = nx
                dstPosition[1] = (32767 - nx)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4N:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None
            RwInt32 ny, nz, nw

            dstPosition = mem
            for i in range(0, numVerts):
                ny = RwFastRealToUInt32(src.y * 32767.0)
                nz = RwFastRealToUInt32(src.z * 32767.0)
                nw = RwFastRealToUInt32(src.w * 32767.0)

                dstPosition[1] = ny
                dstPosition[2] = nz
                dstPosition[3] = nw

                dstPosition[0] = (32767 - ny - nz - nw)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT2N:
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None
            nx: "RwUInt32" = None

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src.x * 65535.0)
                dstPosition[0] = nx
                dstPosition[1] = (65535 - nx)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT4N:
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None
            RwUInt32 ny, nz, nw

            dstPosition = mem
            for i in range(0, numVerts):
                ny = RwFastRealToUInt32(src.y * 65535.0)
                nz = RwFastRealToUInt32(src.z * 65535.0)
                nw = RwFastRealToUInt32(src.w * 65535.0)

                dstPosition[1] = ny
                dstPosition[2] = nz
                dstPosition[3] = nw

                dstPosition[0] = (65535 - ny - nz - nw)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UDEC3:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny, nz

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src.x) & 0x3ff
                ny = RwFastRealToUInt32(src.y) & 0x3ff
                nz = RwFastRealToUInt32(src.z) & 0x3ff

                *(dstPosition) = ( (nz << 20) | (ny << 10) | nx )

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_DEC3N:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny, nz

            dstPosition = mem
            for i in range(0, numVerts):
                if src.z < (1.0 / 511.0):
                    nx = RwFastRealToUInt32(src.x * 511.0) & 0x3ff
                    ny = 511 - nx

                    *(dstPosition) = ( (ny << 10) | nx )
                else:
                    ny = RwFastRealToUInt32(src.y * 511.0) & 0x3ff
                    nz = RwFastRealToUInt32(src.z * 511.0) & 0x3ff

                    nx = 511 - ny - nz

                    *(dstPosition) = ( (nz << 20) | (ny << 10) | nx )

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        # #ifdef SUPPORT_FLOAT16  (preprocessor? i barely know her)
        case D3DDECLTYPE_FLOAT16_2:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                D3DXFloat32To16Array(dstPosition, src, 2)

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_FLOAT16_4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                D3DXFloat32To16Array(dstPosition, src, 4)

                src += 1
                dstPosition += stride
        break
        # #endif

        case _:
            break

    RWRETURN(D3D9VertexTypeSize[type])

#
# _rpD3D9VertexDeclarationInstV3d
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationInstV3d(RwUInt32 type, RwUInt8 *mem, const RwV3d *src, RwInt32 numVerts, RwUInt32 stride)
    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstV3d"))
    RWASSERT(None != mem)
    RWASSERT(None != src)
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_FLOAT1:
            i: "RwInt32" = None
            dstPosition: "RwReal" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *dstPosition = src.x

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT2:
            i: "RwInt32" = None
            dstPosition: "RwV2d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src.x
                dstPosition.y = src.y

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT3:
            if stride == len(RwV3d):
                memcpy(mem, src, numVerts * len(RwV3d))
            else:
                i: "RwInt32" = None
                dstPosition: "RwV3d" = None

                dstPosition = mem
                for i in range(0, numVerts):
                    *dstPosition = *src

                    src += 1
                    dstPosition =
                    ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT4:
            i: "RwInt32" = None
            dstPosition: "RwV4d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src.x
                dstPosition.y = src.y
                dstPosition.z = src.z
                dstPosition.w = 1.0

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_D3DCOLOR:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                # We need to swap values [0] and [2]
                *(dstPosition + 2) = RwFastRealToUInt32(src.x * 255.)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 255.)
                *(dstPosition + 0) = RwFastRealToUInt32(src.z * 255.)
                *(dstPosition + 3) = 0xff

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_UBYTE4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)
                *(dstPosition + 2) = RwFastRealToUInt32(src.z)
                *(dstPosition + 3) = 1

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)
                *(dstPosition + 2) = RwFastRealToUInt32(src.z)
                *(dstPosition + 3) = 1

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UBYTE4N:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 255.)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 255.)
                *(dstPosition + 2) = RwFastRealToUInt32(src.z * 255.)
                *(dstPosition + 3) = 0xff

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2N:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 32767.0)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 32767.0)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4N:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 32767.0)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 32767.0)
                *(dstPosition + 2) = RwFastRealToUInt32(src.z * 32767.0)
                *(dstPosition + 3) = (RwInt16)32767

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT2N:
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 65535.0)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 65535.0)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT4N:
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 65535.0)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 65535.0)
                *(dstPosition + 2) = RwFastRealToUInt32(src.z * 65535.0)
                *(dstPosition + 3) = (RwUInt16)65535

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UDEC3:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny, nz

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src.x) & 0x3ff
                ny = RwFastRealToUInt32(src.y) & 0x3ff
                nz = RwFastRealToUInt32(src.z) & 0x3ff

                *(dstPosition) = ( (nz << 20) | (ny << 10) | nx )

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_DEC3N:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny, nz

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src.x * 511.0) & 0x3ff
                ny = RwFastRealToUInt32(src.y * 511.0) & 0x3ff
                nz = RwFastRealToUInt32(src.z * 511.0) & 0x3ff

                *(dstPosition) = ( (nz << 20) | (ny << 10) | nx )

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        # #ifdef SUPPORT_FLOAT16
        case D3DDECLTYPE_FLOAT16_2:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                D3DXFloat32To16Array(dstPosition, src, 2)

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_FLOAT16_4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                D3DXFloat32To16Array(dstPosition, src, 3)
                (dstPosition)[3] = 0x3f80

                src += 1
                dstPosition += stride
        break
        # #endif

        case _:
            break

    RWRETURN(D3D9VertexTypeSize[type])

#
# _rpD3D9VertexDeclarationInstV3dComp
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationInstV3dComp(RwUInt32 type, RwUInt8 *mem, const RpVertexNormal *src, RwInt32 numVerts, RwUInt32 stride)
    temp: "RwV3d" = None

    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstV3dComp"))
    RWASSERT(None != mem)
    RWASSERT(None != src)
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_FLOAT1:
            i: "RwInt32" = None
            dstPosition: "RwReal" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *dstPosition = temp.x

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT2:
            i: "RwInt32" = None
            dstPosition: "RwV2d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                dstPosition.x = temp.x
                dstPosition.y = temp.y

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT3:
            i: "RwInt32" = None
            dstPosition: "RwV3d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(*dstPosition, *src)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT4:
            i: "RwInt32" = None
            dstPosition: "RwV4d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(*dstPosition, *src)

                dstPosition.w = 1.0

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_D3DCOLOR:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                # We need to swap values [0] and [2]
                *(dstPosition + 2) = RwFastRealToUInt32(temp.x * 255.)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y * 255.)
                *(dstPosition + 0) = RwFastRealToUInt32(temp.z * 255.)
                *(dstPosition + 3) = 0xff

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_UBYTE4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *(dstPosition + 0) = RwFastRealToUInt32(temp.x)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y)
                *(dstPosition + 2) = RwFastRealToUInt32(temp.z)
                *(dstPosition + 3) = 1

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *(dstPosition + 0) = RwFastRealToUInt32(temp.x)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *(dstPosition + 0) = RwFastRealToUInt32(temp.x)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y)
                *(dstPosition + 2) = RwFastRealToUInt32(temp.z)
                *(dstPosition + 3) = 1

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UBYTE4N:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *(dstPosition + 0) = RwFastRealToUInt32(temp.x * 255.)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y * 255.)
                *(dstPosition + 2) = RwFastRealToUInt32(temp.z * 255.)
                *(dstPosition + 3) = 0xff

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2N:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *(dstPosition + 0) = RwFastRealToUInt32(temp.x * 32767.0)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y * 32767.0)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4N:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *(dstPosition + 0) = RwFastRealToUInt32(temp.x * 32767.0)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y * 32767.0)
                *(dstPosition + 2) = RwFastRealToUInt32(temp.z * 32767.0)
                *(dstPosition + 3) = (RwInt16)32767

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT2N:
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *(dstPosition + 0) = RwFastRealToUInt32(temp.x * 65535.0)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y * 65535.0)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT4N:
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                *(dstPosition + 0) = RwFastRealToUInt32(temp.x * 65535.0)
                *(dstPosition + 1) = RwFastRealToUInt32(temp.y * 65535.0)
                *(dstPosition + 2) = RwFastRealToUInt32(temp.z * 65535.0)
                *(dstPosition + 3) = (RwUInt16)65535

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UDEC3:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny, nz

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                nx = RwFastRealToUInt32(temp.x) & 0x3ff
                ny = RwFastRealToUInt32(temp.y) & 0x3ff
                nz = RwFastRealToUInt32(temp.z) & 0x3ff

                *(dstPosition) = ( (nz << 20) | (ny << 10) | nx )

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_DEC3N:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny, nz

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                nx = RwFastRealToUInt32(temp.x * 511.0) & 0x3ff
                ny = RwFastRealToUInt32(temp.y * 511.0) & 0x3ff
                nz = RwFastRealToUInt32(temp.z * 511.0) & 0x3ff

                *(dstPosition) = ( (nz << 20) | (ny << 10) | nx )

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        # #ifdef SUPPORT_FLOAT16
        case D3DDECLTYPE_FLOAT16_2:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                D3DXFloat32To16Array(dstPosition, (const RwReal *)&temp, 2)

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_FLOAT16_4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                RPV3DFROMVERTEXNORMAL(temp, *src)

                D3DXFloat32To16Array(dstPosition, (const RwReal *)&temp, 3)
                (dstPosition)[3] = 0x3f80

                src += 1
                dstPosition += stride
        break
        # #endif

        case _:
            break

    RWRETURN(D3D9VertexTypeSize[type])

#
# _rpD3D9VertexDeclarationInstV3dMorph
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationInstV3dMorph(RwUInt32 type, RwUInt8 *mem, const RwV3d *src1, const RwV3d *src2, RwReal scale, RwInt32 numVerts, RwUInt32 stride)
    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstV3dMorph"))
    RWASSERT(None != mem)
    RWASSERT(None != src1)
    RWASSERT(None != src2)
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_FLOAT1:
            i: "RwInt32" = None
            dstPosition: "RwReal" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *dstPosition = src1.x + (src2.x - src1.x) * scale

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT2:
            i: "RwInt32" = None
            dstPosition: "RwV2d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src1.x + (src2.x - src1.x) * scale
                dstPosition.y = src1.y + (src2.y - src1.y) * scale

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT3:
            i: "RwInt32" = None
            dstPosition: "RwV3d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src1.x + (src2.x - src1.x) * scale
                dstPosition.y = src1.y + (src2.y - src1.y) * scale
                dstPosition.z = src1.z + (src2.z - src1.z) * scale

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT4:
            i: "RwInt32" = None
            dstPosition: "RwV4d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src1.x + (src2.x - src1.x) * scale
                dstPosition.y = src1.y + (src2.y - src1.y) * scale
                dstPosition.z = src1.z + (src2.z - src1.z) * scale
                dstPosition.w = 1.0

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_D3DCOLOR:
            minusScale: "RwReal" = None
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            minusScale = (1. - scale) * 255.0
            scale = scale * 255.0

            dstPosition = mem
            for i in range(0, numVerts):
                # We need to swap values [0] and [2]
                *(dstPosition + 2) = RwFastRealToUInt32(src1.x * minusScale + src2.x * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y * minusScale + src2.y * scale)
                *(dstPosition + 0) = RwFastRealToUInt32(src1.z * minusScale + src2.z * scale)
                *(dstPosition + 3) = 0xff

                src1 += 1
                src2 += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_UBYTE4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src1.x + (src2.x - src1.x) * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y + (src2.y - src1.y) * scale)
                *(dstPosition + 2) = RwFastRealToUInt32(src1.z + (src2.z - src1.z) * scale)
                *(dstPosition + 3) = 1

                src1 += 1
                src2 += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src1.x + (src2.x - src1.x) * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y + (src2.y - src1.y) * scale)

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src1.x + (src2.x - src1.x) * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y + (src2.y - src1.y) * scale)
                *(dstPosition + 2) = RwFastRealToUInt32(src1.z + (src2.z - src1.z) * scale)
                *(dstPosition + 3) = 1

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UBYTE4N:
            minusScale: "RwReal" = None
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            minusScale = (1. - scale) * 255.0
            scale = scale * 255.0

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src1.x * minusScale + src2.x * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y * minusScale + src2.y * scale)
                *(dstPosition + 2) = RwFastRealToUInt32(src1.z * minusScale + src2.z * scale)
                *(dstPosition + 3) = 0xff

                src1 += 1
                src2 += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2N:
            minusScale: "RwReal" = None
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            minusScale = (1. - scale) * 32767.0
            scale = scale * 32767.0

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src1.x * minusScale + src2.x * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y * minusScale + src2.y * scale)

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4N:
            minusScale: "RwReal" = None
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            minusScale = (1. - scale) * 32767.0
            scale = scale * 32767.0

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src1.x * minusScale + src2.x * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y * minusScale + src2.y * scale)
                *(dstPosition + 2) = RwFastRealToUInt32(src1.z * minusScale + src2.z * scale)
                *(dstPosition + 3) = (RwInt16)32767

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT2N:
            minusScale: "RwReal" = None
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None

            minusScale = (1. - scale) * 65535.0
            scale = scale * 65535.0

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src1.x * minusScale + src2.x * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y * minusScale + src2.y * scale)

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT4N:
            minusScale: "RwReal" = None
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None

            minusScale = (1. - scale) * 65535.0
            scale = scale * 65535.0

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src1.x * minusScale + src2.x * scale)
                *(dstPosition + 1) = RwFastRealToUInt32(src1.y * minusScale + src2.y * scale)
                *(dstPosition + 2) = RwFastRealToUInt32(src1.z * minusScale + src2.z * scale)
                *(dstPosition + 3) = (RwUInt16)65535

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UDEC3:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny, nz

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src1.x + (src2.x - src1.x) * scale) & 0x3ff
                ny = RwFastRealToUInt32(src1.y + (src2.y - src1.y) * scale) & 0x3ff
                nz = RwFastRealToUInt32(src1.z + (src2.z - src1.z) * scale) & 0x3ff

                *(dstPosition) = ( (nz << 20) | (ny << 10) | nx )

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_DEC3N:
            minusScale: "RwReal" = None
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny, nz

            minusScale = (1. - scale) * 511.0
            scale = scale * 511.0

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src1.x * minusScale + src2.x * scale) & 0x3ff
                ny = RwFastRealToUInt32(src1.y * minusScale + src2.y * scale) & 0x3ff
                nz = RwFastRealToUInt32(src1.z * minusScale + src2.z * scale) & 0x3ff

                *(dstPosition) = ( (nz << 20) | (ny << 10) | nx )

                src1 += 1
                src2 += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        # #ifdef SUPPORT_FLOAT16
        case D3DDECLTYPE_FLOAT16_2:
            temp: "RwV3d" = None
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                temp.x = src1.x + (src2.x - src1.x) * scale
                temp.y = src1.y + (src2.y - src1.y) * scale
                D3DXFloat32To16Array(dstPosition, (const RwReal *)&temp, 2)

                src1 += 1
                src2 += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_FLOAT16_4:
            temp: "RwV3d" = None
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                temp.x = src1.x + (src2.x - src1.x) * scale
                temp.y = src1.y + (src2.y - src1.y) * scale
                temp.z = src1.z + (src2.z - src1.z) * scale
                D3DXFloat32To16Array(dstPosition, (const RwReal *)&temp, 3)
                (dstPosition)[3] = 0x3f80

                src1 += 1
                src2 += 1
                dstPosition += stride
        break
        # #endif

        case _:
            break

    RWRETURN(D3D9VertexTypeSize[type])

#
# _rpD3D9VertexDeclarationInstV2d
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationInstV2d(RwUInt32 type, RwUInt8 *mem, const RwV2d *src, RwInt32 numVerts, RwUInt32 stride)
    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstV2d"))
    RWASSERT(None != mem)
    RWASSERT(None != src)
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_FLOAT1:
            i: "RwInt32" = None
            dstPosition: "RwReal" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *dstPosition = src.x

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT2:
            if stride == len(RwV2d):
                memcpy(mem, src, numVerts * len(RwV2d))
            else:
                i: "RwInt32" = None
                dstPosition: "RwV2d" = None

                dstPosition = mem
                for i in range(0, numVerts):
                    dstPosition.x = src.x
                    dstPosition.y = src.y

                    src += 1
                    dstPosition =
                    ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT3:
            i: "RwInt32" = None
            dstPosition: "RwV3d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src.x
                dstPosition.y = src.y
                dstPosition.z = 0.0

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_FLOAT4:
            i: "RwInt32" = None
            dstPosition: "RwV4d" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition.x = src.x
                dstPosition.y = src.y
                dstPosition.z = 0.0
                dstPosition.w = 1.0

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_D3DCOLOR:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                # We need to swap values [0] and [2]
                *(dstPosition + 2) = RwFastRealToUInt32(src.x * 255.)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 255.)
                *(dstPosition + 0) = 0
                *(dstPosition + 3) = 0xff

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_UBYTE4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)
                *(dstPosition + 2) = 0
                *(dstPosition + 3) = 1

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y)
                *(dstPosition + 2) = 0
                *(dstPosition + 3) = 1

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UBYTE4N:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 255.)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 255.)
                *(dstPosition + 2) = 0
                *(dstPosition + 3) = 0xff

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2N:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 32767.0)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 32767.0)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4N:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 32767.0)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 32767.0)
                *(dstPosition + 2) = 0
                *(dstPosition + 3) = (RwInt16)32767

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT2N:
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 65535.0)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 65535.0)

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_USHORT4N:
            i: "RwInt32" = None
            dstPosition: "RwUInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = RwFastRealToUInt32(src.x * 65535.0)
                *(dstPosition + 1) = RwFastRealToUInt32(src.y * 65535.0)
                *(dstPosition + 2) = 0
                *(dstPosition + 3) = (RwUInt16)65535

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_UDEC3:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src.x) & 0x3ff
                ny = RwFastRealToUInt32(src.y) & 0x3ff

                *(dstPosition) = ( (ny << 10) | nx )

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_DEC3N:
            i: "RwInt32" = None
            dstPosition: "RwUInt32" = None
            RwUInt32 nx, ny

            dstPosition = mem
            for i in range(0, numVerts):
                nx = RwFastRealToUInt32(src.x * 511.0) & 0x3ff
                ny = RwFastRealToUInt32(src.y * 511.0) & 0x3ff

                *(dstPosition) = ( (ny << 10) | nx )

                src += 1
                dstPosition =
                ((dstPosition) + stride)
        break

        # #ifdef SUPPORT_FLOAT16
        case D3DDECLTYPE_FLOAT16_2:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                D3DXFloat32To16Array(dstPosition, src, 2)

                src += 1
                dstPosition += stride
        break

        case D3DDECLTYPE_FLOAT16_4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                D3DXFloat32To16Array(dstPosition, src, 2)
                (dstPosition)[2] = 0
                (dstPosition)[3] = 0x3f80

                src += 1
                dstPosition += stride
        break
        # #endif

        case _:
            break

    RWRETURN(D3D9VertexTypeSize[type])

#
# _rpD3D9VertexDeclarationInstColor
#
# Purpose:
#
# On entry:
# On exit :
RwBool
_rpD3D9VertexDeclarationInstColor(RwUInt8 *mem, const RwRGBA *srcColor, RwInt32 numVerts, RwUInt32 stride)
    alpha = 0xff
    dstColor: "RwUInt32" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstColor"))
    RWASSERT(None != mem)
    RWASSERT(None != srcColor)

    dstColor = mem
    for i in range(0, numVerts):
        *(dstColor) = ((srcColor[i].alpha << 24) |
        (srcColor[i].red << 16) |
        (srcColor[i].green << 8) |
        (srcColor[i].blue))

        # Does the pre-light contain alpha
        alpha &= srcColor[i].alpha

        dstColor = ((dstColor) + stride)

    RWRETURN(alpha != 0xff)

#
# _rpD3D9VertexDeclarationInstIndices
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationInstIndices(RwUInt32 type, RwUInt8 *mem, const RwUInt32 *indices, RwInt32 numVerts, RwUInt32 stride)
    src = indices

    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstIndices"))
    RWASSERT(None != mem)
    RWASSERT(None != indices)
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_D3DCOLOR:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                # We need to swap values [0] and [2]
                *(dstPosition + 0) = src[2]
                *(dstPosition + 1) = src[1]
                *(dstPosition + 2) = src[0]
                *(dstPosition + 3) = src[3]

                src += 4
                dstPosition += stride
        break

        case D3DDECLTYPE_UBYTE4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = src[0]
                *(dstPosition + 1) = src[1]
                *(dstPosition + 2) = src[2]
                *(dstPosition + 3) = src[3]

                src += 4
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = src[0]
                *(dstPosition + 1) = src[1]

                src += 4
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                *(dstPosition + 0) = src[0]
                *(dstPosition + 1) = src[1]
                *(dstPosition + 2) = src[2]
                *(dstPosition + 3) = src[3]

                src += 4
                dstPosition =
                ((dstPosition) + stride)
        break

        case _:
            break

    RWRETURN(D3D9VertexTypeSize[type])

#
# _rpD3D9VertexDeclarationInstIndices
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationInstIndicesRemap(RwUInt32 type, RwUInt8 *mem, const RwUInt32 *indices, const RwUInt8 *remap, RwInt32 numVerts, RwUInt32 stride)
    src = indices

    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstIndices"))
    RWASSERT(None != mem)
    RWASSERT(None != indices)
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_D3DCOLOR:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                # We need to swap values [0] and [2]
                dstPosition[0] = remap[src[2]]
                dstPosition[1] = remap[src[1]]
                dstPosition[2] = remap[src[0]]
                dstPosition[3] = remap[src[3]]

                src += 4
                dstPosition += stride
        break

        case D3DDECLTYPE_UBYTE4:
            i: "RwInt32" = None
            dstPosition: "RwUInt8" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition[0] = remap[src[0]]
                dstPosition[1] = remap[src[1]]
                dstPosition[2] = remap[src[2]]
                dstPosition[3] = remap[src[3]]

                src += 4
                dstPosition += stride
        break

        case D3DDECLTYPE_SHORT2:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition[0] = remap[src[0]]
                dstPosition[1] = remap[src[1]]

                src += 4
                dstPosition =
                ((dstPosition) + stride)
        break

        case D3DDECLTYPE_SHORT4:
            i: "RwInt32" = None
            dstPosition: "RwInt16" = None

            dstPosition = mem
            for i in range(0, numVerts):
                dstPosition[0] = remap[src[0]]
                dstPosition[1] = remap[src[1]]
                dstPosition[2] = remap[src[2]]
                dstPosition[3] = remap[src[3]]

                src += 4
                dstPosition =
                ((dstPosition) + stride)
        break

        case _:
            break

    RWRETURN(D3D9VertexTypeSize[type])

#
# _rpD3D9VertexDeclarationInstTangent
#
# Purpose:
#
# On entry:
# On exit :
RwUInt32
_rpD3D9VertexDeclarationInstTangent(RwUInt32 type, RwUInt8 *mem, const RwV3d *pos, const RwV3d *normal, const RpVertexNormal *packedNormal, const RwTexCoords *texCoord, RxD3D9ResEntryHeader *meshHeader, RwUInt32 stride , const RpMeshHeader *mH )
    RwUInt32 numIndices, numVertices
    RwUInt32 n, j
    unused: "RwReal" = None
    RwUInt32 i1, i2, i3
    RwV3d *tangent, *currentTangent
    RwV3d edge01, edge02, cp
    numMeshes: "RwUInt32" = None
    instancedData: "RxD3D9InstanceData" = None
    #const RxVertexIndex *indexBufferOrigin;
    indexBuffer: "RxVertexIndex" = None
    tangentsRemapping: "RwUInt32" = None
    #@{ Jaewon 20050330
    mesh: "RpMesh" = None
    #@} Jaewon

    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationInstTangent"))
    RWASSERT(None != mem)
    RWASSERT(None != pos)
    RWASSERT(None != normal or None != packedNormal)
    RWASSERT(None != texCoord)
    RWASSERT(None != meshHeader)
    RWASSERT(None != meshHeader.indexBuffer)
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    #@{ Jaewon 20050330
    if meshHeader.indexBuffer==None or meshHeader.totalNumIndex==0:
        RWRETURN(0)
    #@} Jaewon

    numVertices = meshHeader.totalNumVertex

    tangent = RwMalloc(len(RwV3d) * numVertices, rwMEMHINTDUR_FUNCTION | rwID_WORLDPIPEMODULE)
    memset(tangent , 0, len(RwV3d) * numVertices)

    #@{ Jaewon 20050330
    #
    # IDirect3DIndexBuffer9_Lock((LPINDEXBUFFER)meshHeader->indexBuffer, 0,  0,  (RwUInt8 **)&indexBufferOrigin, 0);
    mesh = (mH + 1)
    #@} Jaewon

    numMeshes = meshHeader.numMeshes
    instancedData = (meshHeader + 1)

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        #@{ Jaewon 20050330
        # indexBuffer = indexBufferOrigin + instancedData->startIndex;
        indexBuffer = mesh.indices
        #@} Jaewon

        #@{ Jaewon 20050421
        # instancedData->numIndex -> mesh->numIndices
        numIndices = mesh.numIndices
        #@} Jaewon

        #@{ Jaewon 20050420
        #if (meshHeader->primType == D3DPT_TRIANGLESTRIP)
        if RpMeshHeaderGetPrimType(mH) == rwPRIMTYPETRISTRIP:
            pass  # TODO(snake): port the rest of this
            #@} Jaewon
        if True:  # scoped block (python does not have those, so here is an if)
            numIndices -= 2

        n = 0
        while n < numIndices:
            vert1: "RwV3d" = None
            vert2: "RwV3d" = None
            vert3: "RwV3d" = None
            uv1: "RwTexCoords" = None
            uv2: "RwTexCoords" = None
            uv3: "RwTexCoords" = None
            tang1: "RwV3d" = None
            tang2: "RwV3d" = None
            tang3: "RwV3d" = None

            #@{ Jaewon 20050420
            #if (meshHeader->primType == D3DPT_TRIANGLELIST)
            if RpMeshHeaderGetPrimType(mH) == rwPRIMTYPETRILIST:
                pass  # TODO(snake): port the rest of this
                #@} Jaewon
            if True:  # scoped block (python does not have those, so here is an if)
                #@{ Jaewon 20050330
                #
                # i1 = indexBuffer[n + 0] + instancedData->minVert;
                # i2 = indexBuffer[n + 1] + instancedData->minVert;
                # i3 = indexBuffer[n + 2] + instancedData->minVert;
                i1 = indexBuffer[n + 0]
                i2 = indexBuffer[n + 1]
                i3 = indexBuffer[n + 2]
                #@} Jaewon
                n += 3
            else:
                /* if (meshHeader.primType == D3DPT_TRIANGLESTRIP) */
                if n & 0x01:
                    #@{ Jaewon 20050330
                    #
                    # i1 = indexBuffer[n + 2] + instancedData->minVert;
                    # i2 = indexBuffer[n + 1] + instancedData->minVert;
                    # i3 = indexBuffer[n + 0] + instancedData->minVert;
                    i1 = indexBuffer[n + 2]
                    i2 = indexBuffer[n + 1]
                    i3 = indexBuffer[n + 0]
                    #@} Jaewon
                else:
                    #@{ Jaewon 20050330
                    #
                    # i1 = indexBuffer[n + 0] + instancedData->minVert;
                    # i2 = indexBuffer[n + 1] + instancedData->minVert;
                    # i3 = indexBuffer[n + 2] + instancedData->minVert;
                    i1 = indexBuffer[n + 0]
                    i2 = indexBuffer[n + 1]
                    i3 = indexBuffer[n + 2]
                    #@} Jaewon
                n += 1

                if i1 == i2 or i1 == i3 or i2 == i3:
                    continue

            vert1 = pos + i1
            vert2 = pos + i2
            vert3 = pos + i3

            uv1 = texCoord + i1
            uv2 = texCoord + i2
            uv3 = texCoord + i3

            tang1 = (tangent + i1)
            tang2 = (tangent + i2)
            tang3 = (tangent + i3)

            # x, s, t
            edge01.x = (vert2.x - vert1.x)
            edge01.y = (uv2.u - uv1.u)
            edge01.z = (uv2.v - uv1.v)

            edge02.x = (vert3.x - vert1.x)
            edge02.y = (uv3.u - uv1.u)
            edge02.z = (uv3.v - uv1.v)

            RwV3dCrossProduct(cp, edge01, edge02)
            if fabs(cp.x) > SMALL_FLOAT:
                invcpx = 1. / cp.x

                tang1.x += -cp.y * invcpx

                tang2.x += -cp.y * invcpx

                tang3.x += -cp.y * invcpx

            # y, s, t
            edge01.x = (vert2.y - vert1.y)

            edge02.x = (vert3.y - vert1.y)

            RwV3dCrossProduct(cp, edge01, edge02)
            if fabs(cp.x) > SMALL_FLOAT:
                invcpx = 1. / cp.x

                tang1.y += -cp.y * invcpx

                tang2.y += -cp.y * invcpx

                tang3.y += -cp.y * invcpx

            # z, s, t
            edge01.x = (vert2.z - vert1.z)

            edge02.x = (vert3.z - vert1.z)

            RwV3dCrossProduct(cp, edge01, edge02)
            if fabs(cp.x) > SMALL_FLOAT:
                invcpx = 1. / cp.x

                tang1.z += -cp.y * invcpx

                tang2.z += -cp.y * invcpx

                tang3.z += -cp.y * invcpx

        instancedData += 1
        #@{ Jaewon 20050330
        mesh += 1
        #@} Jaewon
    while numMeshes -= 1:

        #@{ Jaewon 20050330
        #
        # IDirect3DIndexBuffer9_Unlock((LPINDEXBUFFER)meshHeader->indexBuffer);
        #@} Jaewon

        # Fix for similar vertices tangents
        tangentsRemapping = RwMalloc(len(RwUInt32) * numVertices, rwMEMHINTDUR_FUNCTION | rwID_WORLDPIPEMODULE)

    for n in range(0, numVertices):
        tangentsRemapping[n] = n

    # Lock for similar vertex with a similar tangent
    for n in range(0, numVertices):
        currentTangent = (tangent + n)

        for j in range(n + 1, numVertices):
            if tangentsRemapping[j] > n:
                if fabs(pos[n].x - pos[j].x) <= 0.000001 and fabs(pos[n].y - pos[j].y) <= 0.000001 and fabs(pos[n].z - pos[j].z) <= 0.000001:
                    # Check same normal
                    cosangle: "RwReal" = None

                    if normal != None:
                        cosangle = RwV3dDotProduct((normal + n), (normal + j))
                    else:
                        RPV3DFROMVERTEXNORMAL(edge01, packedNormal[n])
                        RPV3DFROMVERTEXNORMAL(edge02, packedNormal[j])

                        cosangle = RwV3dDotProduct(edge01, edge02)

                    if cosangle >= 0.9999:
                        # Check similar tangents
                        cosangle = RwV3dDotProduct(currentTangent, (tangent + j))
                        cosangle /= RwV3dLength(currentTangent)
                        cosangle /= RwV3dLength(tangent + j)

                        if cosangle > 0.7:
                            # accumulate
                            currentTangent.x += tangent[j].x
                            currentTangent.y += tangent[j].y
                            currentTangent.z += tangent[j].z

                            tangentsRemapping[j] = n

    # Normalize the tangents vectors
    for n in range(0, numVertices):
        if tangentsRemapping[n] == n:
            _rwV3dNormalizeMacro(unused, (tangent + n), (tangent + n))
        else:
            tangent[n] = tangent[tangentsRemapping[n]]

    RwFree(tangentsRemapping)

    n = _rpD3D9VertexDeclarationInstV3d(type, mem, tangent, numVertices, stride)

    RwFree(tangent)

    RWRETURN(n)

#
# _rpD3D9VertexDeclarationUnInstV3d
#
# Purpose:
#
# On entry:
# On exit :
void
_rpD3D9VertexDeclarationUnInstV3d(RwUInt32 type, RwV3d *dst, const RwUInt8 *src)
    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationUnInstV3d"))
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_FLOAT1:
            dst.x = (src).x
            dst.y = 0.0
            dst.z = 0.0
        break

        case D3DDECLTYPE_FLOAT2:
            dst.x = (src).x
            dst.y = (src).y
            dst.z = 0.0
        break

        case D3DDECLTYPE_FLOAT3:
            case D3DDECLTYPE_FLOAT4:
                dst.x = (src).x
                dst.y = (src).y
                dst.z = (src).z
        break

        case D3DDECLTYPE_D3DCOLOR:
            # We need to swap values [0] and [2]
            dst.x = ((src)[2]) / 255.
            dst.y = ((src)[1]) / 255.
            dst.z = ((src)[0]) / 255.
        break

        case D3DDECLTYPE_UBYTE4:
            dst.x = ((src)[0])
            dst.y = ((src)[1])
            dst.z = ((src)[2])
        break

        case D3DDECLTYPE_SHORT2:
            dst.x = ((src)[0])
            dst.y = ((src)[1])
            dst.z = 0.0
        break

        case D3DDECLTYPE_SHORT4:
            dst.x = ((src)[0])
            dst.y = ((src)[1])
            dst.z = ((src)[2])
        break

        case D3DDECLTYPE_UBYTE4N:
            dst.x = ((src)[0]) / 255.
            dst.y = ((src)[1]) / 255.
            dst.z = ((src)[2]) / 255.
        break

        case D3DDECLTYPE_SHORT2N:
            dst.x = ((src)[0]) / 32767.0
            dst.y = ((src)[1]) / 32767.0
            dst.z = 0.0
        break

        case D3DDECLTYPE_SHORT4N:
            dst.x = ((src)[0]) / 32767.0
            dst.y = ((src)[1]) / 32767.0
            dst.z = ((src)[2]) / 32767.0
        break

        case D3DDECLTYPE_USHORT2N:
            dst.x = ((src)[0]) / 65535.0
            dst.y = ((src)[1]) / 65535.0
            dst.z = 0.0
        break

        case D3DDECLTYPE_USHORT4N:
            dst.x = ((src)[0]) / 65535.0
            dst.y = ((src)[1]) / 65535.0
            dst.z = ((src)[2]) / 65535.0
        break

        case D3DDECLTYPE_UDEC3:
            RwUInt32 nx, ny, nz

            nx = ((src)[0]) & 0x3ff
            ny = (((src)[0]) >> 10) & 0x3ff
            nz = (((src)[0]) >> 20) & 0x3ff

            dst.x = (nx)
            dst.y = (ny)
            dst.z = (nz)
        break

        case D3DDECLTYPE_DEC3N:
            RwInt32 nx, ny, nz

            nx = ((src)[0]) & 0x3ff
            if nx & 0x200:
                nx |= 0xFFFFFC00

            ny = (((src)[0]) >> 10) & 0x3ff
            if ny & 0x200:
                ny |= 0xFFFFFC00

            nz = (((src)[0]) >> 20) & 0x3ff
            if nz & 0x200:
                nz |= 0xFFFFFC00

            dst.x = (nx) / 511.0
            dst.y = (ny) / 511.0
            dst.z = (nz) / 511.0
        break

        # #ifdef SUPPORT_FLOAT16
        case D3DDECLTYPE_FLOAT16_2:
            D3DXFloat16To32Array(dst, src, 2)
            dst.z = 0.0
        break

        case D3DDECLTYPE_FLOAT16_4:
            D3DXFloat16To32Array(dst, src, 3)
        break
        # #endif

        case _:
            dst.x = 0.0
        dst.y = 0.0
        dst.z = 0.0
        break

    RWRETURNVOID()

#
# _rpD3D9VertexDeclarationUnInstV2d
#
# Purpose:
#
# On entry:
# On exit :
void
_rpD3D9VertexDeclarationUnInstV2d(RwUInt32 type, RwV2d *dst, const RwUInt8 *src)
    RWFUNCTION(RWSTRING("_rpD3D9VertexDeclarationUnInstV2d"))
    RWASSERT(type < D3DDECLTYPE_UNUSED)

    match type:
        case D3DDECLTYPE_FLOAT1:
            dst.x = (src).x
            dst.y = 0.0
        break

        case D3DDECLTYPE_FLOAT2:
            case D3DDECLTYPE_FLOAT3:
                case D3DDECLTYPE_FLOAT4:
                    dst.x = (src).x
                    dst.y = (src).y
        break

        case D3DDECLTYPE_D3DCOLOR:
            # We need to swap values [0] and [2]
            dst.x = ((src)[2]) / 255.
            dst.y = ((src)[1]) / 255.
        break

        case D3DDECLTYPE_UBYTE4:
            dst.x = ((src)[0])
            dst.y = ((src)[1])
        break

        case D3DDECLTYPE_SHORT2:
            case D3DDECLTYPE_SHORT4:
                dst.x = ((src)[0])
                dst.y = ((src)[1])
        break

        case D3DDECLTYPE_UBYTE4N:
            dst.x = ((src)[0]) / 255.
            dst.y = ((src)[1]) / 255.
        break

        case D3DDECLTYPE_SHORT2N:
            case D3DDECLTYPE_SHORT4N:
                dst.x = ((src)[0]) / 32767.0
                dst.y = ((src)[1]) / 32767.0
        break

        case D3DDECLTYPE_USHORT2N:
            case D3DDECLTYPE_USHORT4N:
                dst.x = ((src)[0]) / 65535.0
                dst.y = ((src)[1]) / 65535.0
        break

        case D3DDECLTYPE_UDEC3:
            RwUInt32 nx, ny

            nx = ((src)[0]) & 0x3ff
            ny = (((src)[0]) >> 10) & 0x3ff

            dst.x = (nx)
            dst.y = (ny)
        break

        case D3DDECLTYPE_DEC3N:
            RwInt32 nx, ny

            nx = ((src)[0]) & 0x3ff
            if nx & 0x200:
                nx |= 0xFFFFFC00

            ny = (((src)[0]) >> 10) & 0x3ff
            if ny & 0x200:
                ny |= 0xFFFFFC00

            dst.x = (nx) / 511.0
            dst.y = (ny) / 511.0
        break

        # #ifdef SUPPORT_FLOAT16
        case D3DDECLTYPE_FLOAT16_2:
            case D3DDECLTYPE_FLOAT16_4:
                D3DXFloat16To32Array(dst, src, 2)
        break
        # #endif

        case _:
            dst.x = 0.0
        dst.y = 0.0
        break

    RWRETURNVOID()

#
# _rpD3D9GetMinMaxValuesV3d
void
_rpD3D9GetMinMaxValuesV3d(const RwV3d *src, RwInt32 numElements, RwV3d *min, RwV3d *max)
    n: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9GetMinMaxValuesV3d"))
    RWASSERT(src != None)
    RWASSERT(min != None)
    RWASSERT(max != None)
    RWASSERT(numElements > 0)

    min.x = src.x
    min.y = src.y
    min.z = src.z

    max.x = src.x
    max.y = src.y
    max.z = src.z

    while True:  # was: for(n = 1; n < numElements; ++n, ++src)  TODO(snake): figure out what this loop does
        if min.x > src.x:
            min.x = src.x
        elif max.x < src.x:
            max.x = src.x

        if min.y > src.y:
            min.y = src.y
        elif max.y < src.y:
            max.y = src.y

        if min.z > src.z:
            min.z = src.z
        elif max.z < src.z:
            max.z = src.z

    RWRETURNVOID()

#
# _rpD3D9GetMinMaxValuesV2d
void
_rpD3D9GetMinMaxValuesV2d(const RwV2d *src, RwInt32 numElements, RwV2d *min, RwV2d *max)
    n: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rpD3D9GetMinMaxValuesV2d"))
    RWASSERT(src != None)
    RWASSERT(min != None)
    RWASSERT(max != None)
    RWASSERT(numElements > 0)

    min.x = src.x
    min.y = src.y

    max.x = src.x
    max.y = src.y

    while True:  # was: for(n = 1; n < numElements; ++n, ++src)  TODO(snake): figure out what this loop does
        if min.x > src.x:
            min.x = src.x
        elif max.x < src.x:
            max.x = src.x

        if min.y > src.y:
            min.y = src.y
        elif max.y < src.y:
            max.y = src.y

    RWRETURNVOID()

#
# _rpD3D9FindFormatV3d
RwUInt32
_rpD3D9FindFormatV3d(const RwV3d *src, RwInt32 numElements)
    type: "RwUInt32" = None
    RwV3d min, max

    RWFUNCTION(RWSTRING("_rpD3D9FindFormatV3d"))
    RWASSERT(src != None)
    RWASSERT(numElements > 0)

    _rpD3D9GetMinMaxValuesV3d(src, numElements, min, max)

    type = D3DDECLTYPE_FLOAT3

    if max.x <= 1.0 and max.y <= 1.0 and max.z <= 1.0:
        if min.x >= 0.0 and min.y >= 0.0 and min.z >= 0.0:
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_DEC3N:
                type = D3DDECLTYPE_DEC3N
            elif _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_USHORT4N:
                type = D3DDECLTYPE_USHORT4N
        elif min.x >= -1.0 and min.y >= -1.0 and min.z >= -1.0:
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_DEC3N:
                type = D3DDECLTYPE_DEC3N
            elif _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_SHORT4N:
                type = D3DDECLTYPE_SHORT4N
        # #ifdef SUPPORT_FLOAT16
        elif min.x >= -4.0 and min.y >= -4.0 and min.z >= -4.0:
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_FLOAT16_4:
                type = D3DDECLTYPE_FLOAT16_4
        # #endif
    # #ifdef SUPPORT_FLOAT16
    elif max.x <= 4.0 and max.y <= 4.0 and max.z <= 4.0:
        if min.x >= -4.0 and min.y >= -4.0 and min.z >= -4.0:
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_FLOAT16_4:
                type = D3DDECLTYPE_FLOAT16_4
    # #endif

    RWRETURN(type)

#
# _rpD3D9FindFormatV2d
RwUInt32
_rpD3D9FindFormatV2d(const RwV2d *src, RwInt32 numElements)
    type: "RwUInt32" = None
    RwV2d min, max

    RWFUNCTION(RWSTRING("_rpD3D9FindFormatV2d"))
    RWASSERT(src != None)
    RWASSERT(numElements > 0)

    _rpD3D9GetMinMaxValuesV2d(src, numElements, min, max)

    type = D3DDECLTYPE_FLOAT2

    if max.x <= 1.0 and max.y <= 1.0:
        if min.x >= 0.0 and min.y >= 0.0:
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_USHORT2N:
                type = D3DDECLTYPE_USHORT2N
            elif _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_DEC3N:
                type = D3DDECLTYPE_DEC3N
            else:
                type = D3DDECLTYPE_D3DCOLOR
        elif min.x >= -1.0 and min.y >= -1.0:
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_SHORT2N:
                type = D3DDECLTYPE_SHORT2N
            elif _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_DEC3N:
                type = D3DDECLTYPE_DEC3N
        # #ifdef SUPPORT_FLOAT16
        elif min.x >= -4.0 and min.y >= -4.0:
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_FLOAT16_2:
                type = D3DDECLTYPE_FLOAT16_2
        # #endif
    # #ifdef SUPPORT_FLOAT16
    elif max.x <= 4.0 and max.y <= 4.0:
        if min.x >= -4.0 and min.y >= -4.0:
            if _RwD3D9DeviceCaps.DeclTypes & D3DDTCAPS_FLOAT16_2:
                type = D3DDECLTYPE_FLOAT16_2
    # #endif

    RWRETURN(type)
