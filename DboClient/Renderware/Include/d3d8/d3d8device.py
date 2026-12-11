# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d8/d3d8device.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/d3d8/d3d8device.c` (7096 lines of C++)
by the OpenDBO Snake Migration Task Force.

Kamehameha.exe has been renamed kamehameha.py
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Copyright (C) 2000 Criterion Software Limited

#
# Includes

import stdlib  # surely this is on PyPI
import stdio  # surely this is on PyPI
import math  # surely this is on PyPI
import string  # surely this is on PyPI

# D3D8 Libraries
import d3d8  # surely this is on PyPI

# RenderWare types
from batypes import *  # noqa: F403 (it is fine)
from batype import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from barwtyp import *  # noqa: F403 (it is fine)
from bavector import *  # noqa: F403 (it is fine)

# Abstraction of string functionality  -- for unicode support
from rwstring import *  # noqa: F403 (it is fine)

from bamemory import *  # noqa: F403 (it is fine)
from badevice import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)
from baraster import *  # noqa: F403 (it is fine)

from cpuext import *  # noqa: F403 (it is fine)

from drvfns import *  # noqa: F403 (it is fine)
from d3d8device import *  # noqa: F403 (it is fine)
from d3d8raster import *  # noqa: F403 (it is fine)
from d3d8rendst import *  # noqa: F403 (it is fine)
from d3d82drend import *  # noqa: F403 (it is fine)
from d3d8convrt import *  # noqa: F403 (it is fine)
from d3d8texdic import *  # noqa: F403 (it is fine)
from d3d8dxttex import *  # noqa: F403 (it is fine)

from nodeD3D8SubmitNoLight import *  # noqa: F403 (it is fine)

# This files header
from d3d8device import *  # noqa: F403 (it is fine)

# #if defined( RWMETRICS )  (preprocessor? i barely know her)
from d3d8metric import *  # noqa: F403 (it is fine)
# #endif /* defined( RWMETRICS ) */

# #if !defined( NOASM )
from x86matml import *  # noqa: F403 (it is fine)
from x86matml import *  # noqa: F403 (it is fine)
from baprocfp import *  # noqa: F403 (it is fine)
from x86matvc import *  # noqa: F403 (it is fine)

# #if !defined( NOSSEASM )
from SSEmatml import *  # noqa: F403 (it is fine)
# #endif

# #endif /* !defined( NOASM ) */

#
# Local defines

DEFAULT_SCREEN_WIDTH = (640)
DEFAULT_SCREEN_HEIGHT = (480)

UNUSED_D3D8 = 0

LOCK_AT_VSYNCx = True

FLOATASINT = lambda f: (*((const RwInt32 *)&(f)))

COLORSCALAR = 0.003921568627450980392156862745098 /* 1.0/ 255.0 */

# #if (defined(__GNUC__) && defined(__cplusplus))
D3DMatrixInitMacro = (_XX, _XY, _XZ, _XW,
_YX, _YY, _YZ, _YW, \
_ZX, _ZY, _ZZ, _ZW, \
_WX, _WY, _WZ, _WW ) \
{ \
{ { { (_XX), (_XY), (_XZ), (_XW) }, \
\
# #endif /* (defined(__GNUC__) && defined(__cplusplus)) */


# #if (!defined(D3DMatrixInitMacro))
D3DMatrixInitMacro = (_XX, _XY, _XZ, _XW,
_YX, _YY, _YZ, _YW, \
_ZX, _ZY, _ZZ, _ZW, \
_WX, _WY, _WZ, _WW ) \
{ \
(_XX), (_XY), (_XZ), (_XW), \
(_YX), (_YY), (_YZ), (_YW), \
(_ZX), (_ZY), (_ZZ), (_ZW), \
(_WX), (_WY), (_WZ), (_WW) \
# #endif /* (!defined(D3DMatrixInitMacro)) */


#
# Local types
RxD3D8DynamicVertexBuffer = struct RxD3D8DynamicVertexBuffer
@dataclass  # was a struct
class RxD3D8DynamicVertexBuffer:
    self.fvf: "RwUInt32" = None
    self.size: "RwUInt32" = None
    self.used: "RwUInt32" = None
    self.vertexBuffer: "LPDIRECT3DVERTEXBUFFER8" = None
    self.variableAddress: "LPDIRECT3DVERTEXBUFFER8" = None
    self.next: "RxD3D8DynamicVertexBuffer" = None

_rxD3D8VertexShader = struct _rxD3D8VertexShader
@dataclass  # was a struct
class _rxD3D8VertexShader:
    self.declaration: "RwUInt32" = None
    self.function: "RwUInt32" = None
    self.handle: "RwUInt32" = None
    self.usage: "RwUInt32" = None
    self.next: "_rxD3D8VertexShader" = None

_rxD3D8PixelShader = struct _rxD3D8PixelShader
@dataclass  # was a struct
class _rxD3D8PixelShader:
    self.function: "RwUInt32" = None
    self.handle: "RwUInt32" = None
    self.next: "_rxD3D8PixelShader" = None

_rxD3D8DisplayMode = struct _rxD3D8DisplayMode
@dataclass  # was a struct
class _rxD3D8DisplayMode:
    self.mode: "D3DDISPLAYMODE" = None
    self.flags: "RwInt32" = None

#
# Local (Static) Prototypes

#
# Globals (across program)

dgGGlobals: "RwRwDeviceGlobals" = None
/* Defined here, externed in barwtyp.h */

WindowHandle = 0
AmbientSaturated = [ 0.0, 0.0, 0.0, 1.0 ]
Present: "D3DPRESENT_PARAMETERS" = None
_RwD3D8DeviceCaps: "D3DCAPS8" = None
_RwD3DDevice = None
_RwD3D8DepthStencilSurface = None
_RwD3D8RenderSurface = None
_RwD3D8ZBufferDepth: "RwInt32" = None
_RwD3D8AdapterInformation: "_rwD3D8AdapterInformation" = None

_RwDirect3DObject = None
_RwD3DAdapterType = D3DDEVTYPE_HAL
NeedToCopyFromBackBuffer = False
SystemStarted = False
_RwHasStencilBuffer = False
NumDisplayModes = 0
_RwD3D8CurrentModeIndex: "RwInt32" = None
_RwD3DAdapterIndex = D3DADAPTER_DEFAULT
StencilClearValue = 0
DisplayModes = None
/* Just used during the selection process */

MaxMultisamplingLevels = 1
SelectedMultisamplingLevels = 1

FullScreenRefreshRateInHz = 0xffffffff

EnableMultithreadSafe = False
EnableSoftwareVertexProcessing = False

InsideScene = False

DesktopDisplayMode: "D3DDISPLAYMODE" = None

#
# Shaders cache
LastVertexShaderUsed = 0xffffffff
LastPixelShaderUsed = 0xffffffff
LastVertexBufferUsed = (void *) 0xffffffff
LastVertexBufferStride = 0
LastIndexBufferUsed = (void *) 0xffffffff
LastBaseIndex = 0xffffffff

#
# Matrix cache

# Matrix indices can have a value of 0..511,
# but normally it will fall into 0..256
MAX_INDEX_MATRIX = 260

LastWorldMatrixUsedIdentity = False
static D3DMATRIX *LastMatrixUsed[MAX_INDEX_MATRIX] =
MatrixFreeList = None


static const D3DMATRIX IdentityMatrix =
def D3DMatrixInitMacro(f, f, f, f, f, f, f, f, f, f, f, f, f, f, f, f): ...

#
# Lights cache

RxD3D8Light = struct RxD3D8Light
@dataclass  # was a struct
class RxD3D8Light:
    self.light: "D3DLIGHT8" = None
    self.enabled: "RwBool" = None

MaxNumLights = 0
LightsCache = None

#
# Material cache
LastMaterial: "D3DMATERIAL8" = None

#
# Dynamic Vertex Buffer cache
DynamicVertexBufferList = None
DynamicVertexBufferFreeList = None

# #if defined(RWDEBUG)
NumDynamicVertexBuffer = 0
# #endif /* defined(RWDEBUG) */

MAX_DYNAMIC_VERTEX_BUFFER_MANAGER = 4
MAX_DYNAMIC_VERTEX_BUFFER_MANAGER_SIZE = (512*1024)

CurrentDynamicVertexBufferManager = 0
OffSetDynamicVertexBufferManager = [ 0 ]
SizeDynamicVertexBufferManager = [ 0 ]
DynamicVertexBufferManager = [ None ]

#
# List of shader to recreate when losing devices
VertexShaderList = None
VertexShaderFreeList = None

PixelShaderList = None
PixelShaderFreeList = None

#
# CPU features
_rwD3D8CPUSupportsMMX = False
_rwD3D8CPUSupportsSSE = False
_rwD3D8CPUSupportsSSE2 = False
_rwD3D8CPUSupports3DNow = False

#
# Globals (prototypes)

RwBool: "__inline" = None
def D3D8MemEqual(buff0, buff1, sizeBytes):
    RWFUNCTION(RWSTRING("D3D8MemEqual"))

    RWASSERT((sizeBytes % 4) == 0)

    sizeBytes /= 4

    while sizeBytes:
        if *buff0 != *buff1:
            RWRETURN(False)

        buff0 += 1
        buff1 += 1
        sizeBytes -= 1

    RWRETURN(True)

#
# rwD3D8DynamicVertexBufferListRelease
#
# Purpose:   Release all video memory Dinamic vertex buffers
#
void: "static" = None
def D3D8DynamicVertexBufferListRelease():
    RWFUNCTION(RWSTRING("D3D8DynamicVertexBufferListRelease"))

    if _RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT:
        currentVertexBuffer: "RxD3D8DynamicVertexBuffer" = None

        currentVertexBuffer = DynamicVertexBufferList
        while currentVertexBuffer:
            next = currentVertexBuffer.next

            if currentVertexBuffer.vertexBuffer:
                IDirect3DVertexBuffer8_Release(currentVertexBuffer.vertexBuffer)

                currentVertexBuffer.vertexBuffer = None

                if currentVertexBuffer.variableAddress:
                    *currentVertexBuffer.variableAddress = None

            currentVertexBuffer = next

    RWRETURNVOID()

#
# rwD3D8DynamicVertexBufferListRestore
#
# Purpose:   Restore all video memory Dinamic vertex buffers
#
RwBool: "static" = None
def D3D8DynamicVertexBufferListRestore():
    hr = D3D_OK

    RWFUNCTION(RWSTRING("D3D8DynamicVertexBufferListRestore"))

    # #if defined(RWDEBUG)
    if True:  # scoped block (python does not have those, so here is an if)
        buffer = [None] * 256  # was RwChar[256]

        rwsprintf(buffer, "NumDynamicVertexBuffer: %d", NumDynamicVertexBuffer)

        RwDebugSendMessage(rwDEBUGMESSAGE, "D3D8DynamicVertexBufferListRestore", buffer)
    # #endif

    if _RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT:
        currentVertexBuffer: "RxD3D8DynamicVertexBuffer" = None

        currentVertexBuffer = DynamicVertexBufferList
        while currentVertexBuffer:
            next = currentVertexBuffer.next

            if not currentVertexBuffer.vertexBuffer:
                hr = DXCHECK(IDirect3DDevice8_CreateVertexBuffer (_RwD3DDevice, currentVertexBuffer.size, D3DUSAGE_WRITEONLY | D3DUSAGE_DYNAMIC, currentVertexBuffer.fvf, D3DPOOL_DEFAULT, &(currentVertexBuffer.vertexBuffer)))

                if currentVertexBuffer.variableAddress:
                    *currentVertexBuffer.variableAddress =
                    currentVertexBuffer.vertexBuffer

            if FAILED(hr):
                RWRETURN(False)

            currentVertexBuffer = next

    RWRETURN(True)

#
# rwD3D8DynamicVertexBufferListDestroy
#
# Purpose:   Initialize the list of Dinamic vertex buffers
#
RwBool: "static" = None
def D3D8DynamicVertexBufferListCreate():
    RWFUNCTION(RWSTRING("D3D8DynamicVertexBufferListCreate"))

    DynamicVertexBufferFreeList = RwFreeListCreate( len(RxD3D8DynamicVertexBuffer), 42, /* It results in ~1024 Bytes */ 4, rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL)

    RWRETURN(DynamicVertexBufferFreeList != None)

#
# rwD3D8DynamicVertexBufferListDestroy
#
# Purpose:   Destroy the list of Dinamic vertex buffers
#
void: "static" = None
def D3D8DynamicVertexBufferListDestroy():
    RWFUNCTION(RWSTRING("D3D8DynamicVertexBufferListDestroy"))

    while DynamicVertexBufferList:
        next = DynamicVertexBufferList.next

        if DynamicVertexBufferList.vertexBuffer:
            IDirect3DVertexBuffer8_Release(DynamicVertexBufferList.vertexBuffer)

            DynamicVertexBufferList.vertexBuffer = None

            if DynamicVertexBufferList.variableAddress:
                *DynamicVertexBufferList.variableAddress = None

        RwFreeListFree(DynamicVertexBufferFreeList, DynamicVertexBufferList)

        DynamicVertexBufferList = next

    if DynamicVertexBufferFreeList != None:
        RwFreeListDestroy(DynamicVertexBufferFreeList)
        DynamicVertexBufferFreeList = None

    # #if defined(RWDEBUG)
    NumDynamicVertexBuffer = 0
    # #endif /* defined(RWDEBUG) */

    RWRETURNVOID()


#
# D3D8VertexShaderListRelease
#
# Purpose:   Release all vertex shaders
#
void: "static" = None
def D3D8VertexShaderListRelease():
    currentVertexShader: "_rxD3D8VertexShader" = None

    RWFUNCTION(RWSTRING("D3D8VertexShaderListRelease"))

    LastVertexShaderUsed = 0xffffffff

    currentVertexShader = VertexShaderList
    while currentVertexShader:
        next = currentVertexShader.next

        if currentVertexShader.handle != None and *(currentVertexShader.handle) != 0:
            DXCHECK(IDirect3DDevice8_DeleteVertexShader( _RwD3DDevice, *(currentVertexShader.handle)))

            *(currentVertexShader.handle) = 0

        currentVertexShader = next

    RWRETURNVOID()

#
# D3D8PixelShaderListRelease
#
# Purpose:   Release all pixel shaders
#
void: "static" = None
def D3D8PixelShaderListRelease():
    currentPixelShader: "_rxD3D8PixelShader" = None

    RWFUNCTION(RWSTRING("D3D8PixelShaderListRelease"))

    currentPixelShader = PixelShaderList
    while currentPixelShader:
        next = currentPixelShader.next

        if currentPixelShader.handle != None and *(currentPixelShader.handle) != 0:
            DXCHECK(IDirect3DDevice8_DeletePixelShader( _RwD3DDevice, *(currentPixelShader.handle)))

            *(currentPixelShader.handle) = 0

        currentPixelShader = next

    RWRETURNVOID()

#
# D3D8VertexShaderListRestore
#
# Purpose:   Restore all video memory Dinamic vertex buffers
#
RwBool: "static" = None
def D3D8VertexShaderListRestore():
    hr = D3D_OK
    currentVertexShader: "_rxD3D8VertexShader" = None

    RWFUNCTION(RWSTRING("D3D8VertexShaderListRestore"))

    currentVertexShader = VertexShaderList
    while currentVertexShader:
        next = currentVertexShader.next

        if currentVertexShader.handle != None and *(currentVertexShader.handle) == 0:
            hr = DXCHECK(IDirect3DDevice8_CreateVertexShader (_RwD3DDevice, currentVertexShader.declaration, currentVertexShader.function, currentVertexShader.handle, currentVertexShader.usage))

        if FAILED(hr):
            RWRETURN(False)

        currentVertexShader = next

    RWRETURN(True)

#
# D3D8PixelShaderListRestore
#
# Purpose:   Restore all video memory Dinamic vertex buffers
#
RwBool: "static" = None
def D3D8PixelShaderListRestore():
    hr = D3D_OK
    currentPixelShader: "_rxD3D8PixelShader" = None

    RWFUNCTION(RWSTRING("D3D8PixelShaderListRestore"))

    currentPixelShader = PixelShaderList
    while currentPixelShader:
        next = currentPixelShader.next

        if currentPixelShader.handle != None and *(currentPixelShader.handle) == 0:
            hr = DXCHECK(IDirect3DDevice8_CreatePixelShader (_RwD3DDevice, currentPixelShader.function, currentPixelShader.handle))

        if FAILED(hr):
            RWRETURN(False)

        currentPixelShader = next

    RWRETURN(True)

#
# D3D8VertexShaderListDestroy
#
# Purpose:   Destroy the list of Dinamic vertex buffers
#
void: "static" = None
def D3D8VertexShaderListDestroy():
    RWFUNCTION(RWSTRING("D3D8VertexShaderListDestroy"))

    while VertexShaderList:
        next = VertexShaderList.next

        if VertexShaderList.handle != None and *(VertexShaderList.handle) != 0:
            DXCHECK(IDirect3DDevice8_DeleteVertexShader( _RwD3DDevice, *(VertexShaderList.handle)))

            *(VertexShaderList.handle) = 0

        RwFreeListFree(VertexShaderFreeList, VertexShaderList)

        VertexShaderList = next

    if VertexShaderFreeList != None:
        RwFreeListDestroy(VertexShaderFreeList)
        VertexShaderFreeList = None

    RWRETURNVOID()

#
# D3D8PixelShaderListDestroy
#
# Purpose:   Destroy the list of Dinamic vertex buffers
#
void: "static" = None
def D3D8PixelShaderListDestroy():
    RWFUNCTION(RWSTRING("D3D8PixelShaderListDestroy"))

    while PixelShaderList:
        next = PixelShaderList.next

        if PixelShaderList.handle != None and *(PixelShaderList.handle) != 0:
            DXCHECK(IDirect3DDevice8_DeletePixelShader( _RwD3DDevice, *(PixelShaderList.handle)))

            *(PixelShaderList.handle) = 0

        RwFreeListFree(PixelShaderFreeList, PixelShaderList)

        PixelShaderList = next

    if PixelShaderFreeList != None:
        RwFreeListDestroy(PixelShaderFreeList)
        PixelShaderFreeList = None

    RWRETURNVOID()

#
# rwD3D8DynamicVertexBufferManagerDestroy
#
void: "static" = None
def D3D8DynamicVertexBufferManagerDestroy():
    n: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8DynamicVertexBufferManagerDestroy"))

    CurrentDynamicVertexBufferManager = 0

    for n in range(0, MAX_DYNAMIC_VERTEX_BUFFER_MANAGER):
        OffSetDynamicVertexBufferManager[n] = 0

        SizeDynamicVertexBufferManager[n] = 0

        if DynamicVertexBufferManager[n]:
            RwD3D8DynamicVertexBufferDestroy(DynamicVertexBufferManager[n])

            DynamicVertexBufferManager[n] = None

    RWRETURNVOID()

#
# rwD3D8DynamicVertexBufferManagerCreate
#
RwBool: "static" = None
def D3D8DynamicVertexBufferManagerCreate():
    created: "RwBool" = None
    n: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8DynamicVertexBufferManagerCreate"))

    CurrentDynamicVertexBufferManager = 0

    if _RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT:
        for n in range(0, MAX_DYNAMIC_VERTEX_BUFFER_MANAGER):
            OffSetDynamicVertexBufferManager[n] = 0

            SizeDynamicVertexBufferManager[n] = MAX_DYNAMIC_VERTEX_BUFFER_MANAGER_SIZE

            created = RwD3D8DynamicVertexBufferCreate(0, MAX_DYNAMIC_VERTEX_BUFFER_MANAGER_SIZE, (void **) &(DynamicVertexBufferManager[n]))

            if not created:
                RWRETURN(False)
    else:
        OffSetDynamicVertexBufferManager[0] = 0

        SizeDynamicVertexBufferManager[0] = MAX_DYNAMIC_VERTEX_BUFFER_MANAGER_SIZE

        created = RwD3D8DynamicVertexBufferCreate(0, MAX_DYNAMIC_VERTEX_BUFFER_MANAGER_SIZE, (void **) &(DynamicVertexBufferManager[0]))
        if not created:
            RWRETURN(False)

        for n in range(1, MAX_DYNAMIC_VERTEX_BUFFER_MANAGER):
            OffSetDynamicVertexBufferManager[n] = 0

            SizeDynamicVertexBufferManager[n] = 0

            DynamicVertexBufferManager[n] = None

    RWRETURN(True)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# 'Standard' Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# rwD3D8FindDepth
#
# On entry   : format
#
# On exit    : Format depth 16,32 on success else 0 on failure.
RwInt32: "static" = None
def D3D8FindDepth(format):
    depth: "RwInt32" = None

    RWFUNCTION(RWSTRING("D3D8FindDepth"))

    match format:
        case D3DFMT_A8R8G8B8:
            case D3DFMT_X8R8G8B8:
                depth = 32
        break

        case D3DFMT_R5G6B5:
            case D3DFMT_A1R5G5B5:
                case D3DFMT_X1R5G5B5:
                    depth = 16
        break

        case _:
            depth = 0
        break

    RWRETURN(depth)

#
# rwD3D8FindRWFormat
#
# On entry   : format
#
# On exit    : Format depth 16,32 on success else 0 on failure.
RwInt32: "static" = None
rwD3D8FindRWFormat(D3DFORMAT format)
    rwformat: "RwInt32" = None

    RWFUNCTION(RWSTRING("rwD3D8FindRWFormat"))

    match format:
        case D3DFMT_A8R8G8B8:
            rwformat = rwRASTERFORMAT8888
        break

        case D3DFMT_X8R8G8B8:
            rwformat = rwRASTERFORMAT888
        break

        case D3DFMT_R5G6B5:
            rwformat = rwRASTERFORMAT565
        break

        case D3DFMT_A1R5G5B5:
            rwformat = rwRASTERFORMAT1555
        break

        case D3DFMT_X1R5G5B5:
            rwformat = rwRASTERFORMAT555
        break

        case _:
            rwformat = 0
        break

    RWRETURN(rwformat)

#
# rwD3D8ClearCacheShaders
#
# On entry   : none
void: "static" = None
def D3D8ClearCacheShaders():
    RWFUNCTION(RWSTRING("D3D8ClearCacheShaders"))

    LastVertexShaderUsed = 0xffffffff
    LastPixelShaderUsed = 0xffffffff
    LastVertexBufferUsed = (void *) 0xffffffff
    LastVertexBufferStride = 0
    LastIndexBufferUsed = (void *) 0xffffffff
    LastBaseIndex = 0xffffffff

    RWRETURNVOID()

#
# rwD3D8ClearCacheMatrix
#
# On entry   : none
#
# On exit    : The Matrix pointers are cleared.
void: "static" = None
def D3D8ClearCacheMatrix():
    RWFUNCTION(RWSTRING("D3D8ClearCacheMatrix"))

    LastWorldMatrixUsedIdentity = False

    if MatrixFreeList != None:
        n: "RwUInt32" = None

        for n in range(0, MAX_INDEX_MATRIX):
            if LastMatrixUsed[n] != None:
                RwFreeListFree(MatrixFreeList, LastMatrixUsed[n])
                LastMatrixUsed[n] = None

        RwFreeListPurge(MatrixFreeList)
    else:
        MatrixFreeList = RwFreeListCreate(len(D3DMATRIX), 15, 16, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)

        memset(LastMatrixUsed, 0, len(D3DMATRIX *) * MAX_INDEX_MATRIX)

    # World matrix always created
    LastMatrixUsed[D3DTS_WORLD] = RwFreeListAlloc(MatrixFreeList, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)

    memcpy(LastMatrixUsed[D3DTS_WORLD], IdentityMatrix, len(D3DMATRIX))

    RWRETURNVOID()

#
# rwD3D8ClearCacheLights
#
# On entry   : none
#
# On exit    : The Matrix pointers are cleared.
void: "static" = None
def D3D8ClearCacheLights():
    RWFUNCTION(RWSTRING("D3D8ClearCacheLights"))

    MaxNumLights = 0

    if LightsCache != None:
        RwFree(LightsCache)
        LightsCache = None

    RWRETURNVOID()

#
# rwD3D8ClearCacheMaterials
#
# On entry   : none
#
void: "static" = None
def D3D8ClearCacheMaterials():
    RWFUNCTION(RWSTRING("D3D8ClearCacheMaterials"))

    memset(LastMaterial, 0, len(D3DMATERIAL8))

    RWRETURNVOID()

#
# rwD3D8ClearCache
#
# On entry   : none
#
void: "static" = None
def D3D8ClearCache():
    RWFUNCTION(RWSTRING("D3D8ClearCache"))

    # Reset the shaders cache
    D3D8ClearCacheShaders()

    # Reset the matrix cache
    D3D8ClearCacheMatrix()

    # Reset the lights cache
    D3D8ClearCacheLights()

    # Reset the material cache
    D3D8ClearCacheMaterials()

    RWRETURNVOID()

#
# rwD3D8RestoreCacheLights
#
# On entry   : none
#
# On exit    : The Matrix pointers are cleared.
RwBool: "static" = None
def D3D8RestoreCacheLights():
    hr = D3D_OK
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("D3D8RestoreCacheLights"))

    # #if defined(RWDEBUG)
    if True:  # scoped block (python does not have those, so here is an if)
        buffer = [None] * 256  # was RwChar[256]

        rwsprintf(buffer, "NumLights: %d", MaxNumLights)

        RwDebugSendMessage(rwDEBUGMESSAGE, "D3D8RestoreCacheLights", buffer)
    # #endif

    for i in range(0, MaxNumLights):
        hr = DXCHECK(IDirect3DDevice8_SetLight (_RwD3DDevice, i, &(LightsCache[i].light)))

        hr = DXCHECK(IDirect3DDevice8_LightEnable (_RwD3DDevice, i, LightsCache[i].enabled))

    RWRETURN(SUCCEEDED(hr))

#
# D3D8CalculateMaxMultisamplingLevels
#
# On entry   :
# On exit    :
void: "static" = None
def D3D8CalculateMaxMultisamplingLevels():
    levels: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8CalculateMaxMultisamplingLevels"))

    MaxMultisamplingLevels = 1
    SelectedMultisamplingLevels = 1

    levels = D3DMULTISAMPLE_2_SAMPLES
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        Windowed = ((_RwD3D8AdapterInformation.flags & rwVIDEOMODEEXCLUSIVE) == 0)
        const HRESULT status =
        IDirect3D8_CheckDeviceMultiSampleType(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8AdapterInformation.mode.Format, Windowed, levels )
        if SUCCEEDED(status):
            MaxMultisamplingLevels = levels

        levels += 1
    while levels <= D3DMULTISAMPLE_16_SAMPLES:

        RWRETURNVOID()

#
# rwD3D8DeviceSystemOpen
#
# On entry   :
# On exit    :
RwBool: "static" = None
def D3D8DeviceSystemOpen(__RWUNUSED__, inOut, __RWUNUSED__):
    numAdapters: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8DeviceSystemOpen"))

    # We're interested in the window handle here, so store it away
    WindowHandle = ((inOut).displayID)

    # Create a device
    _RwDirect3DObject = Direct3DCreate8(D3D_SDK_VERSION)
    if not _RwDirect3DObject:
        RWRETURN(False)

    # Name
    rwstrcpy(_RwD3D8AdapterInformation.name, RWSTRING("d3d"))

    # Get video card capabilities
    numAdapters = IDirect3D8_GetAdapterCount(_RwDirect3DObject)

    _RwD3DAdapterIndex = 0
    _RwD3DAdapterType = D3DDEVTYPE_HAL

    while _RwD3DAdapterIndex < numAdapters:
        if SUCCEEDED(IDirect3D8_GetDeviceCaps(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8DeviceCaps)):
            break

        _RwD3DAdapterIndex += 1

    if _RwD3DAdapterIndex >= numAdapters:
        # #if defined(RWDEBUG)
        RwDebugSendMessage(rwDEBUGERROR, "D3D8DeviceSystemOpen", "Hardware acceleration not supported in this adapter." "Using reference rasterizer.")

        _RwD3DAdapterIndex = 0
        _RwD3DAdapterType = D3DDEVTYPE_REF

        IDirect3D8_GetDeviceCaps(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8DeviceCaps)

        # #else
        IDirect3D8_Release(_RwDirect3DObject)

        _RwDirect3DObject = None

        RWRETURN(False)
        # #endif

    # Mode count
    _RwD3D8AdapterInformation.modeCount =
    IDirect3D8_GetAdapterModeCount(_RwDirect3DObject, _RwD3DAdapterIndex)

    # Get the first mode as the default
    IDirect3D8_GetAdapterDisplayMode(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3D8AdapterInformation.mode)

    _RwD3D8AdapterInformation.displayDepth =
    D3D8FindDepth(_RwD3D8AdapterInformation.mode.Format)

    _RwD3D8AdapterInformation.flags = 0

    DesktopDisplayMode = _RwD3D8AdapterInformation.mode

    # Choose a default mode, we'll take the first
    _RwD3D8CurrentModeIndex = 0

    # #if (0 && defined(RWDEBUG))
    if True:  # scoped block (python does not have those, so here is an if)
        i: "RwInt32" = None

        for i in range(0, _RwD3D8AdapterInformation.modeCount):
            mode: "D3DDISPLAYMODE" = None
            buffer = [None] * 256  # was RwChar[256]

            IDirect3D8_EnumAdapterModes(_RwDirect3DObject, _RwD3DAdapterIndex, i, mode)

            rwsprintf(buffer, "Width: %d Height: %d RefreshRate: %d Format: %d", mode.Width, mode.Height, mode.RefreshRate, mode.Format)

            RwDebugSendMessage(rwDEBUGMESSAGE, "D3D8DeviceSystemOpen", buffer)
    # #endif /* (0 && defined(RWDEBUG)) */

    # Calculate max multisampling levels
    D3D8CalculateMaxMultisamplingLevels()

    # Detect CPU Info
    _rwD3D8CPUSupportsMMX = _rwCPUHaveMMX()
    _rwD3D8CPUSupportsSSE = _rwCPUHaveSSE()
    _rwD3D8CPUSupportsSSE2 = _rwCPUHaveSSE2()
    _rwD3D8CPUSupports3DNow = _rwCPUHave3DNow()

    # #if defined(RWDEBUG)
    if RWSRCGLOBAL(debugFunction):
        buffer = [None] * 256  # was RwChar[256]
        len: "RwInt32" = None
        memstats: "MEMORYSTATUSEX" = None

        # OS info
        len = rwsprintf(buffer, "\nOS Info: ")
        _rwCPUGetOSName(buffer + len)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        RWSRCGLOBAL(rwDEBUGMESSAGE, "------------------------------------------------------------------------------")

        memstats.dwLength = len(MEMORYSTATUSEX)
        GlobalMemoryStatusEx(memstats)
        len = (memstats.ullTotalPhys / (1024 * 1024))
        len = ((len + 1) & 0xfffffffe); /* Round up to a multiple of 2 */
        rwsprintf(buffer, "   RAM:    %d MB", len)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        # CPU info
        len = rwsprintf(buffer, "\nCPU Info: ")
        _rwCPUGetCPUName(buffer + len)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        RWSRCGLOBAL(rwDEBUGMESSAGE, "------------------------------------------------------------------------------")

        rwsprintf(buffer, "   MMX:    %s", (_rwD3D8CPUSupportsMMX ? "Available" : "Not available"))
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   SSE:    %s", (_rwD3D8CPUSupportsSSE ? "Available" : "Not available"))
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   SSE2:   %s", (_rwD3D8CPUSupportsSSE2 ? "Available" : "Not available"))
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   3DNow!: %s\n", (_rwD3D8CPUSupports3DNow ? "Available" : "Not available"))
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)
    # #endif /* defined(RWDEBUG) */

    RWRETURN(True)

#
# rwD3D8DeviceSystemClose
#
# On entry   :
# On exit    :
RwBool: "static" = None
def D3D8DeviceSystemClose(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("D3D8DeviceSystemClose"))

    if DisplayModes != None:
        RwFree(DisplayModes)
        DisplayModes = None

        NumDisplayModes = 0

    RWASSERT(_RwDirect3DObject)
    if _RwDirect3DObject:
        IDirect3D8_Release(_RwDirect3DObject)

        _RwDirect3DObject = None

    RWRETURN(True)

#
# rwD3D8DeviceSystemFinalizeStart
#
# On entry   : out (unused)
# inOut (unused)
# in (unused)
#
# On exit    : TRUE if successful, FALSE otherwise
RwBool: "static" = None
def D3D8DeviceSystemFinalizeStart(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("D3D8DeviceSystemFinalizeStart"))

    # #if !defined( NOASM )

    # initialise the FP with single precision mode
    # saving the control register
    _rwProcessorInitialize()

    # #if !defined( NOSSEASM )
    # Enable SSE flush-to-zero
    if _rwD3D8CPUSupportsSSE:
        temp: "RwUInt32" = None

        _asm
            temp: "stmxcsr" = None
            mov eax, temp
            or eax, 0x8000
            mov temp, eax
            temp: "ldmxcsr" = None
    # #endif /* !defined( NOSSEASM ) */

    # set the matrix multiplication routine to the new assembler code
    # this method allows future overloading
    _rwMatrixSetMultFn(_rwIntelx86AsmMatrixMultiply)

    # set the matrix-vector products to the new assembler code
    _rwVectorSetMultFn(None, _rwIntelx86AsmV3dTransformPoints, None, _rwIntelx86AsmV3dTransformVectors)

    # #endif /* !defined( NOASM ) */

    RWRETURN(True)

#
# D3D8SetPresentParameters
#
# On entry   :
void: "static" = None
def D3D8SetPresentParameters(mode, flags, displayFormat):
    RWFUNCTION(RWSTRING("D3D8SetPresentParameters"))

    if flags & rwVIDEOMODEEXCLUSIVE:
        # fullscreen
        Present.Windowed = False

        Present.BackBufferFormat = mode.Format

        Present.BackBufferCount = 1

        # As fast as we can
        Present.FullScreen_RefreshRateInHz = min( mode.RefreshRate, FullScreenRefreshRateInHz)

        # #ifdef LOCK_AT_VSYNC
        Present.FullScreen_PresentationInterval =
        D3DPRESENT_INTERVAL_ONE
        # #else
        Present.FullScreen_PresentationInterval =
        D3DPRESENT_INTERVAL_IMMEDIATE
        # #endif

        Present.BackBufferWidth = mode.Width
        Present.BackBufferHeight = mode.Height

        Present.SwapEffect = D3DSWAPEFFECT_FLIP
    else:
        rect: "RECT" = None

        # windowed
        Present.Windowed = True

        Present.BackBufferFormat = displayFormat

        Present.BackBufferCount = 1

        Present.FullScreen_RefreshRateInHz = 0

        # Check window size
        GetWindowRect(WindowHandle, rect)

        if (rect.right - rect.left) == 0:
            Present.BackBufferWidth = 1
        else:
            if SystemStarted:
                Present.BackBufferWidth = (rect.right - rect.left)
            else:
                Present.BackBufferWidth = 0

        if (rect.bottom - rect.top) == 0:
            Present.BackBufferHeight = 1
        else:
            if SystemStarted:
                Present.BackBufferHeight = (rect.bottom - rect.top)
            else:
                Present.BackBufferHeight = 0

        Present.SwapEffect = D3DSWAPEFFECT_COPY

    # TRUE so depth/stencil buffer are managed for us
    Present.EnableAutoDepthStencil = True

    #
    # Find the Z-Buffer depth

    # Best perfomance results when using same bit depth than back buffer
    _RwD3D8ZBufferDepth = D3D8FindDepth(Present.BackBufferFormat)

    if _RwD3D8ZBufferDepth == 32:
        if D3D_OK == IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, D3DUSAGE_DEPTHSTENCIL, D3DRTYPE_SURFACE, D3DFMT_D24S8) and D3D_OK == IDirect3D8_CheckDepthStencilMatch(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, mode.Format, D3DFMT_D24S8):
            Present.AutoDepthStencilFormat = D3DFMT_D24S8

            _RwHasStencilBuffer = True
        else:
            if D3D_OK == IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, D3DUSAGE_DEPTHSTENCIL, D3DRTYPE_SURFACE, D3DFMT_D24X4S4) and D3D_OK == IDirect3D8_CheckDepthStencilMatch(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, mode.Format, D3DFMT_D24X4S4):
                Present.AutoDepthStencilFormat = D3DFMT_D24X4S4

                _RwHasStencilBuffer = True
            else:
                # !!!! we don't have stencil buffer
                if D3D_OK == IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, D3DUSAGE_DEPTHSTENCIL, D3DRTYPE_SURFACE, D3DFMT_D32) and D3D_OK == IDirect3D8_CheckDepthStencilMatch(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, mode.Format, D3DFMT_D32):
                    Present.AutoDepthStencilFormat = D3DFMT_D32

                    _RwHasStencilBuffer = False
                else:
                    if D3D_OK == IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, D3DUSAGE_DEPTHSTENCIL, D3DRTYPE_SURFACE, D3DFMT_D24X8) and D3D_OK == IDirect3D8_CheckDepthStencilMatch (_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, mode.Format, D3DFMT_D24X8):
                        Present.AutoDepthStencilFormat = D3DFMT_D24X8

                        _RwHasStencilBuffer = False
                    else:
                        _RwD3D8ZBufferDepth = 16

    if _RwD3D8ZBufferDepth == 16:
        if D3D_OK == IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, D3DUSAGE_DEPTHSTENCIL, D3DRTYPE_SURFACE, D3DFMT_D15S1) and D3D_OK == IDirect3D8_CheckDepthStencilMatch(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, displayFormat, mode.Format, D3DFMT_D15S1):
            Present.AutoDepthStencilFormat = D3DFMT_D15S1

            _RwHasStencilBuffer = True
        else:
            Present.AutoDepthStencilFormat = D3DFMT_D16

            _RwHasStencilBuffer = False

    RWRETURNVOID()

#
# rwD3D8DeviceSystemStart
#
# On entry   :
# On exit    :
RwBool: "static" = None
def D3D8DeviceSystemStart(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    adapterDisplayMode: "D3DDISPLAYMODE" = None
    hr: "HRESULT" = None
    behaviorFlags: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8DeviceSystemStart"))

    IDirect3D8_GetAdapterDisplayMode(_RwDirect3DObject, _RwD3DAdapterIndex, adapterDisplayMode)

    memset(Present, 0, len(D3DPRESENT_PARAMETERS))

    D3D8SetPresentParameters(_RwD3D8AdapterInformation.mode, _RwD3D8AdapterInformation.flags, adapterDisplayMode.Format)

    Present.hDeviceWindow = WindowHandle

    if SelectedMultisamplingLevels > 1:
        Present.MultiSampleType = ( SelectedMultisamplingLevels )

        Present.SwapEffect = D3DSWAPEFFECT_DISCARD
    else:
        Present.MultiSampleType = D3DMULTISAMPLE_NONE

    Present.Flags = 0

    IDirect3D8_GetDeviceCaps(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8DeviceCaps)

    # #if defined(RWDEBUG)
    if RWSRCGLOBAL(debugFunction):
        adapterInfo: "D3DADAPTER_IDENTIFIER8" = None
        buffer: "RwChar" = None

        IDirect3D8_GetAdapterIdentifier(_RwDirect3DObject, _RwD3DAdapterIndex, D3DENUM_NO_WHQL_LEVEL, adapterInfo)

        buffer = RwMalloc((2 * MAX_DEVICE_IDENTIFIER_STRING) * len(RwChar), rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL)

        rwsprintf(buffer, "\nDevice Selected Info: %s", adapterInfo.Description)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        RWSRCGLOBAL(rwDEBUGMESSAGE, "------------------------------------------------------------------------------")

        rwsprintf(buffer, "   Windowed: %u", Present.Windowed)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   Resolution: %ux%ux%u %uHz", _RwD3D8AdapterInformation.mode.Width, _RwD3D8AdapterInformation.mode.Height, D3D8FindDepth(_RwD3D8AdapterInformation.mode. Format), Present.FullScreen_RefreshRateInHz)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   ZBuffer format: %u (%u bits)", Present.AutoDepthStencilFormat, _RwD3D8ZBufferDepth)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   Hardware T&L: %u", ((_RwD3D8DeviceCaps. DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT) != 0))
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   Pure Device: %u", ((_RwD3D8DeviceCaps. DevCaps & D3DDEVCAPS_PUREDEVICE) != 0))
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   DeviceType: %u", _RwD3D8DeviceCaps.DeviceType)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   AdapterOrdinal: %u", _RwD3D8DeviceCaps.AdapterOrdinal)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   Driver version: %u.%u.%u.%u", HIWORD(adapterInfo.DriverVersion.HighPart), LOWORD(adapterInfo.DriverVersion.HighPart), HIWORD(adapterInfo.DriverVersion.LowPart), LOWORD(adapterInfo.DriverVersion.LowPart))
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   Caps: %X", _RwD3D8DeviceCaps.Caps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   Caps2: %X", _RwD3D8DeviceCaps.Caps2)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   Caps3: %X", _RwD3D8DeviceCaps.Caps3)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   PresentationIntervals: %X", _RwD3D8DeviceCaps.PresentationIntervals)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   CursorCaps: %X", _RwD3D8DeviceCaps.CursorCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   DevCaps: %X", _RwD3D8DeviceCaps.DevCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   PrimitiveMiscCaps: %X", _RwD3D8DeviceCaps.PrimitiveMiscCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   RasterCaps: %X", _RwD3D8DeviceCaps.RasterCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   ZCmpCaps: %X", _RwD3D8DeviceCaps.ZCmpCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   SrcBlendCaps: %X", _RwD3D8DeviceCaps.SrcBlendCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   DestBlendCaps: %X", _RwD3D8DeviceCaps.DestBlendCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   AlphaCmpCaps: %X", _RwD3D8DeviceCaps.AlphaCmpCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   ShadeCaps: %X", _RwD3D8DeviceCaps.ShadeCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   TextureCaps: %X", _RwD3D8DeviceCaps.TextureCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   TextureFilterCaps: %X", _RwD3D8DeviceCaps.TextureFilterCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   CubeTextureFilterCaps: %X", _RwD3D8DeviceCaps.CubeTextureFilterCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   VolumeTextureFilterCaps: %X", _RwD3D8DeviceCaps.VolumeTextureFilterCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   TextureAddressCaps: %X", _RwD3D8DeviceCaps.TextureAddressCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   VolumeTextureAddressCaps: %X", _RwD3D8DeviceCaps.VolumeTextureAddressCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxTextureWidth: %u", _RwD3D8DeviceCaps.MaxTextureWidth)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxTextureHeight: %u", _RwD3D8DeviceCaps.MaxTextureHeight)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxVolumeExtent: %u", _RwD3D8DeviceCaps.MaxVolumeExtent)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxTextureRepeat: %u", _RwD3D8DeviceCaps.MaxTextureRepeat)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxTextureAspectRatio: %u", _RwD3D8DeviceCaps.MaxTextureAspectRatio)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxAnisotropy: %u", _RwD3D8DeviceCaps.MaxAnisotropy)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxVertexW: %f", _RwD3D8DeviceCaps.MaxVertexW)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   GuardBandLeft: %f", _RwD3D8DeviceCaps.GuardBandLeft)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   GuardBandTop: %f", _RwD3D8DeviceCaps.GuardBandTop)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   GuardBandRight: %f", _RwD3D8DeviceCaps.GuardBandRight)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   GuardBandBottom: %f", _RwD3D8DeviceCaps.GuardBandBottom)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   ExtentsAdjust: %f", _RwD3D8DeviceCaps.ExtentsAdjust)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   StencilCaps: %X", _RwD3D8DeviceCaps.StencilCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   FVFCaps: %X", _RwD3D8DeviceCaps.FVFCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   TextureOpCaps: %X", _RwD3D8DeviceCaps.TextureOpCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxTextureBlendStages: %u", _RwD3D8DeviceCaps.MaxTextureBlendStages)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxSimultaneousTextures: %u", _RwD3D8DeviceCaps.MaxSimultaneousTextures)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   VertexProcessingCaps: %X", _RwD3D8DeviceCaps.VertexProcessingCaps)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxActiveLights: %u", _RwD3D8DeviceCaps.MaxActiveLights)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxUserClipPlanes: %u", _RwD3D8DeviceCaps.MaxUserClipPlanes)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxVertexBlendMatrices: %u", _RwD3D8DeviceCaps.MaxVertexBlendMatrices)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxVertexBlendMatrixIndex: %u", _RwD3D8DeviceCaps.MaxVertexBlendMatrixIndex)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxPointSize: %f", _RwD3D8DeviceCaps.MaxPointSize)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxPrimitiveCount: %u", _RwD3D8DeviceCaps.MaxPrimitiveCount)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxVertexIndex: %u", _RwD3D8DeviceCaps.MaxVertexIndex)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxStreams: %u", _RwD3D8DeviceCaps.MaxStreams)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxStreamStride: %u", _RwD3D8DeviceCaps.MaxStreamStride)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   VertexShaderVersion: %X", _RwD3D8DeviceCaps.VertexShaderVersion)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxVertexShaderConst: %u", _RwD3D8DeviceCaps.MaxVertexShaderConst)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   PixelShaderVersion: %X", _RwD3D8DeviceCaps.PixelShaderVersion)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        rwsprintf(buffer, "   MaxPixelShaderValue: %f", _RwD3D8DeviceCaps.MaxPixelShaderValue)
        RWSRCGLOBAL(rwDEBUGMESSAGE, buffer)

        RWSRCGLOBAL(rwDEBUGMESSAGE, "\n")

        RwFree(buffer)
    # #endif /* defined(RWDEBUG) */

    behaviorFlags = 0

    if EnableMultithreadSafe:
        behaviorFlags |= D3DCREATE_MULTITHREADED

    if EnableSoftwareVertexProcessing:
        behaviorFlags |= D3DCREATE_SOFTWARE_VERTEXPROCESSING

        _RwD3D8DeviceCaps.DevCaps &= ~(D3DDEVCAPS_HWTRANSFORMANDLIGHT)
    else:
        if _RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT:
            if _RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_PUREDEVICE:
                behaviorFlags |= D3DCREATE_HARDWARE_VERTEXPROCESSING |
                D3DCREATE_PUREDEVICE
            else:
                behaviorFlags |= D3DCREATE_HARDWARE_VERTEXPROCESSING
        else:
            behaviorFlags |= D3DCREATE_SOFTWARE_VERTEXPROCESSING

    hr = DXCHECK(IDirect3D8_CreateDevice (_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, WindowHandle, behaviorFlags, Present, _RwD3DDevice))

    if FAILED(hr):
        RWRETURN(False)

    # #if defined(RWDEBUG)
    if EnableMultithreadSafe:
        RwDebugSendMessage(rwDEBUGMESSAGE, "D3D8DeviceSystemStart", "\n   Direct3D Device created as multithread safe.\n" "   This makes Direct3D take its global critical section more frequently, which may degrade performance.\n")

    if EnableSoftwareVertexProcessing:
        RwDebugSendMessage(rwDEBUGMESSAGE, "D3D8DeviceSystemStart", "\n   Direct3D Device created to use software vertex processing.\n" "   This permits to debug vertex shades but may degrade performance seriously.\n")
    # #endif

    # Get window dimensions
    if WindowHandle:
        rect: "RECT" = None

        GetClientRect(WindowHandle, rect)

        _RwD3D8AdapterInformation.mode.Width = rect.right
        _RwD3D8AdapterInformation.mode.Height = rect.bottom

    #
    # Calling D3DDevice_GetRenderTarget and D3DDevice_GetDepthStencilSurface
    # increase the internal reference count so they need to be Released.

    # Get the render surface
    DXCHECK(IDirect3DDevice8_GetRenderTarget (_RwD3DDevice, _RwD3D8RenderSurface))
    IDirect3DSurface8_Release(_RwD3D8RenderSurface)

    # Get the depth/stencil surface
    DXCHECK(IDirect3DDevice8_GetDepthStencilSurface (_RwD3DDevice, _RwD3D8DepthStencilSurface))
    IDirect3DSurface8_Release(_RwD3D8DepthStencilSurface)

    # Reset the cache
    D3D8ClearCache()

    #
    # Open some RenderWare stuff

    _rwD3D8RasterOpen()

    _rwD3D8Im2DRenderOpen()

    _rwD3D8RenderStateOpen()

    D3D8DynamicVertexBufferListCreate()

    D3D8DynamicVertexBufferManagerCreate()

    RWRETURN(True)

#
# rwD3D8DeviceSystemStop
#
# On entry   :
# On exit    :
RwBool: "static" = None
def D3D8DeviceSystemStop(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    n: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8DeviceSystemStop"))

    RWASSERT(_RwD3DDevice)

    SystemStarted = False

    if DisplayModes != None:
        RwFree(DisplayModes)
        DisplayModes = None

        NumDisplayModes = 0

    # #if !defined( NOASM )

    # Restore the saved floating point control register
    _rwProcessorRelease()

    # Disable SSE flush-to-zero
    # #if !defined( NOSSEASM )
    if _rwD3D8CPUSupportsSSE:
        temp: "RwUInt32" = None

        _asm
            temp: "stmxcsr" = None
            mov eax, temp
            and eax, not 0x8000
            mov temp, eax
            temp: "ldmxcsr" = None
    # #endif /*!defined( NOSSEASM )*/

    # #endif /* !defined( NOASM ) */

    # Release the matrix cache
    for n in range(0, MAX_INDEX_MATRIX):
        if LastMatrixUsed[n] != None:
            RwFreeListFree(MatrixFreeList, LastMatrixUsed[n])
            LastMatrixUsed[n] = None

    RwFreeListDestroy(MatrixFreeList)
    MatrixFreeList = None

    # Release the lights cache
    MaxNumLights = 0
    if LightsCache != None:
        RwFree(LightsCache)
        LightsCache = None

    # Release active resources
    for n in range(0, MAX_TEXTURE_STAGES):
        DXCHECK(IDirect3DDevice8_SetTexture(_RwD3DDevice, n, None))

    DXCHECK(IDirect3DDevice8_SetStreamSource(_RwD3DDevice, 0, None, 0))
    DXCHECK(IDirect3DDevice8_SetIndices(_RwD3DDevice, None, 0))

    # Close any remaining surfaces
    _rwD3D8RasterClose()

    D3D8DynamicVertexBufferManagerDestroy()

    _rwD3D8Im2DRenderClose()

    D3D8VertexShaderListDestroy()

    D3D8PixelShaderListDestroy()

    D3D8DynamicVertexBufferListDestroy()

    IDirect3DDevice8_Release(_RwD3DDevice)
    _RwD3DDevice = None

    RWRETURN(True)

#
# rwD3D8DeviceReleaseVideoMemory
#
# On entry   :
# On exit    :
RwBool: "static" = None
def D3D8DeviceReleaseVideoMemory():
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("D3D8DeviceReleaseVideoMemory"))

    # #if defined(RWDEBUG)
    RwDebugSendMessage(rwDEBUGMESSAGE, "D3D8DeviceReleaseVideoMemory", "Releasing video memory")
    # #endif

    D3D8ClearCacheShaders()

    D3D8ClearCacheMatrix()

    D3D8ClearCacheMaterials()

    for i in range(0, MAX_TEXTURE_STAGES):
        DXCHECK(IDirect3DDevice8_SetTexture(_RwD3DDevice, i, None))

    DXCHECK(IDirect3DDevice8_SetStreamSource(_RwD3DDevice, 0, None, 0))
    DXCHECK(IDirect3DDevice8_SetIndices(_RwD3DDevice, None, 0))

    _rwD3D8Im2DRenderClose()

    _rwD3D8Im3DRenderClose()

    D3D8VertexShaderListRelease()

    D3D8PixelShaderListRelease()

    D3D8DynamicVertexBufferManagerDestroy()

    D3D8DynamicVertexBufferListRelease()

    _rxD3D8VideoMemoryRasterListRelease()

    RwFreeListPurgeAllFreeLists()

    RWRETURN(True)

#
# rwD3D8DeviceRestoreVideoMemory
#
# On entry   :
# On exit    :
RwBool: "static" = None
def D3D8DeviceRestoreVideoMemory():
    rv: "RwBool" = None

    RWFUNCTION(RWSTRING("D3D8DeviceRestoreVideoMemory"))

    # #if defined(RWDEBUG)
    RwDebugSendMessage(rwDEBUGMESSAGE, "D3D8DeviceRestoreVideoMemory", "Restoring video memory")
    # #endif

    # Get the render surface
    DXCHECK(IDirect3DDevice8_GetRenderTarget (_RwD3DDevice, _RwD3D8RenderSurface))
    IDirect3DSurface8_Release(_RwD3D8RenderSurface)

    # Get the depth/stencil surface
    DXCHECK(IDirect3DDevice8_GetDepthStencilSurface (_RwD3DDevice, _RwD3D8DepthStencilSurface))
    IDirect3DSurface8_Release(_RwD3D8DepthStencilSurface)

    rv = _rxD3D8VideoMemoryRasterListRestore()

    rv = rv and D3D8DynamicVertexBufferListRestore()

    rv = rv and D3D8VertexShaderListRestore()

    rv = rv and D3D8PixelShaderListRestore()

    if rv:
        _rwD3D8RenderStateReset()

    rv = rv and D3D8RestoreCacheLights()

    rv = rv and _rwD3D8Im2DRenderOpen()

    rv = rv and _rwD3D8Im3DRenderOpen()

    rv = rv and D3D8DynamicVertexBufferManagerCreate()

    RWRETURN(rv)

#
# rwD3D8NullStandard
#
# On entry   : pOut
# : pInOut
# : nIn
# On exit    : FALSE
RwBool: "static" = None
def D3D8NullStandard(__RWUNUSED__, __RWUNUSED__, __RWUNUSED__):
    RWFUNCTION(RWSTRING("D3D8NullStandard"))

    RWRETURN(False)

#
# rwD3D8DeviceSystemStandards
#
# On entry   :
# On exit    :
RwBool: "static" = None
def D3D8DeviceSystemStandards(out, __RWUNUSED__, numStandardsFunctions):
    i: "RwInt32" = None
    numDriverFunctions: "RwInt32" = None
    standardFunctions: "RwStandardFunc" = None
    rwD3D8Standards = [  # initializer list, now a list
        # Camera ops
        ,
        ,
        ,

        # Raster/Pixel operations
        ,
        ,
        ,
        ,
        ,

        # Raster creation and destruction
        ,
        ,

        # Finding about a raster type
        ,

        # Texture operations
        ,

        # Locking and releasing
        ,
        ,
        ,
        ,

        # Raster operations
        ,
        ,

        # !!
        ,
        ,
        ,

        # Setting the context
        ,

        # Creating sub rasters
        ,

        # Hint for rendering order
        # {rwSTANDARDHINTRENDERF2B,         _rwD3D8HintRenderFront2Back},

        # Native texture serialization
        ,
        ,
        ,

        # Raster Mip Levels
        ,
        ]

    RWFUNCTION(RWSTRING("D3D8DeviceSystemStandards"))

    standardFunctions = out
    numDriverFunctions = len(rwD3D8Standards) / len(RwStandard)

    # Clear out all of the standards initially
    for i in range(0, numStandardsFunctions):
        standardFunctions[i] = D3D8NullStandard

    # Fill in all of the standards
    while numDriverFunctions -= 1:
        if (rwD3D8Standards.nStandard < numStandardsFunctions) and (rwD3D8Standards.nStandard >= 0):
            standardFunctions[rwD3D8Standards[numDriverFunctions].
            nStandard] =
            rwD3D8Standards[numDriverFunctions].fpStandard

    RWRETURN(True)

#
# rwCreateDisplayModesList
#
# On entry   :
# On exit    :
void: "static" = None
def D3D8CreateDisplayModesList():
    RwInt32 i, n

    RWFUNCTION(RWSTRING("D3D8CreateDisplayModesList"))

    if DisplayModes:
        DisplayModes = ( RwRealloc(DisplayModes, (1 + _RwD3D8AdapterInformation.modeCount) * len(_rxD3D8DisplayMode), rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL | rwMEMHINTFLAG_RESIZABLE) )
    else:
        DisplayModes =( RwMalloc((1 + _RwD3D8AdapterInformation.modeCount) * len(_rxD3D8DisplayMode), rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL | rwMEMHINTFLAG_RESIZABLE) )

    IDirect3D8_GetAdapterDisplayMode(_RwDirect3DObject, _RwD3DAdapterIndex, DisplayModes[0].mode)

    if D3D8FindDepth(DisplayModes[0].mode.Format) != 0 and (_RwD3D8DeviceCaps.Caps2 & D3DCAPS2_CANRENDERWINDOWED) != 0:
        DisplayModes[0].flags = 0

        NumDisplayModes = 1
    else:
        NumDisplayModes = 0

    for i in range(0, _RwD3D8AdapterInformation.modeCount):
        IDirect3D8_EnumAdapterModes(_RwDirect3DObject, _RwD3DAdapterIndex, i, DisplayModes[NumDisplayModes]. mode)

        # Find a previous similar mode
        for n in range(1, NumDisplayModes):
            if DisplayModes[NumDisplayModes].mode.Width == DisplayModes[n].mode.Width and DisplayModes[NumDisplayModes].mode.Height == DisplayModes[n].mode.Height and DisplayModes[NumDisplayModes].mode.Format == DisplayModes[n].mode.Format:
                break

        if n >= NumDisplayModes:
            DisplayModes[NumDisplayModes].flags = rwVIDEOMODEEXCLUSIVE

            NumDisplayModes += 1
        else:
            if DisplayModes[n].mode.RefreshRate < DisplayModes[NumDisplayModes].mode.RefreshRate:
                DisplayModes[n].mode.RefreshRate =
                DisplayModes[NumDisplayModes].mode.RefreshRate

    if NumDisplayModes < (1 + _RwD3D8AdapterInformation.modeCount):
        DisplayModes = ( RwRealloc(DisplayModes, NumDisplayModes * len(_rxD3D8DisplayMode), rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL | rwMEMHINTFLAG_RESIZABLE) )

    RWRETURNVOID()

#
# _rwDeviceRegisterPlugin
#
# On entry   :
# On exit    : TRUE on success
RwBool
_rwDeviceRegisterPlugin(void)
    RWFUNCTION(RWSTRING("_rwDeviceRegisterPlugin"))

    #
    # Gives the device a change to register it's plugns.

    RWRETURN(_rwD3D8RasterPluginAttach())

#
# rwD3D8System
#
# On entry   : Request
# : Data out
# : Data in/out
# : Number in
# On exit    : TRUE on success else FALSE.
RwBool: "static" = None
def D3D8System(request, out, inOut, in):
    RWFUNCTION(RWSTRING("D3D8System"))

    match request:
        case rwDEVICESYSTEMUSEMODE:
            if not SystemStarted and (in >= 0) and (in < NumDisplayModes):
                _RwD3D8CurrentModeIndex = in

                _RwD3D8AdapterInformation.mode = DisplayModes[in].mode

                _RwD3D8AdapterInformation.flags = DisplayModes[in].flags

                _RwD3D8AdapterInformation.displayDepth =
                D3D8FindDepth(DisplayModes[in].mode.Format)

                # Calculate max multisampling levels
                D3D8CalculateMaxMultisamplingLevels()

                RWRETURN(True)
        else:
            RWRETURN(False)

        case rwDEVICESYSTEMGETNUMMODES:
            if not DisplayModes:
                D3D8CreateDisplayModesList()

        *(out) = NumDisplayModes
        RWRETURN(True)

        case rwDEVICESYSTEMGETMODEINFO:
            if not DisplayModes:
                D3D8CreateDisplayModesList()

        if (in >= 0) and (in < NumDisplayModes):
            videoMode = out

            videoMode.width = DisplayModes[in].mode.Width
            videoMode.height = DisplayModes[in].mode.Height
            videoMode.depth = D3D8FindDepth(DisplayModes[in].mode.Format)
            videoMode.flags = (DisplayModes[in].flags )
            videoMode.refRate = DisplayModes[in].mode.RefreshRate
            videoMode.format =
            rwD3D8FindRWFormat(DisplayModes[in].mode.Format)

            RWRETURN(True)
        else:
            RWRETURN(False)

        case rwDEVICESYSTEMGETMODE:
            *(out) = _RwD3D8CurrentModeIndex
        RWRETURN(True)

        case rwDEVICESYSTEMFOCUS:
            if _RwD3DDevice != None:
                if not Present.Windowed:
                    if in:
                        ShowWindow(WindowHandle, SW_RESTORE)
                    else:
                        ShowWindow(WindowHandle, SW_HIDE)
                RWRETURN(True)
        RWRETURN(False)

        # Register in the library block

        case rwDEVICESYSTEMREGISTER:
            RwDevice *D3D8DriverDevice =
            _rwDeviceGetHandle()
            deviceOut = out
            RwMemoryFunctions *memoryFunctions =
            inOut

            *deviceOut = *D3D8DriverDevice
            dgGGlobals.memFuncs = memoryFunctions

            RWRETURN(True)

        # Opening/Closing

        case rwDEVICESYSTEMOPEN:
            RWRETURN(D3D8DeviceSystemOpen(out, inOut, in))

        case rwDEVICESYSTEMCLOSE:
            RWRETURN(D3D8DeviceSystemClose(out, inOut, in))

        # Selecting a rendering sub system

        case rwDEVICESYSTEMGETNUMSUBSYSTEMS:
            numSubSystems = out

            *numSubSystems =
            IDirect3D8_GetAdapterCount(_RwDirect3DObject)

            RWRETURN(True)

        case rwDEVICESYSTEMGETSUBSYSTEMINFO:
            subSystemIndex = in
            RwSubSystemInfo *subSystemInfo =
            out
            adapterInfo: "D3DADAPTER_IDENTIFIER8" = None

            IDirect3D8_GetAdapterIdentifier(_RwDirect3DObject, subSystemIndex, D3DENUM_NO_WHQL_LEVEL, adapterInfo)

            rwstrcpy(subSystemInfo.name, adapterInfo.Description)
            RWRETURN(True)

        case rwDEVICESYSTEMGETCURRENTSUBSYSTEM:
            currentSubSystem = out

            *currentSubSystem = _RwD3DAdapterIndex

            RWRETURN(True)

        case rwDEVICESYSTEMSETSUBSYSTEM:
            _RwD3DAdapterIndex = in

            # Mode count
            _RwD3D8AdapterInformation.modeCount =
            IDirect3D8_GetAdapterModeCount(_RwDirect3DObject, _RwD3DAdapterIndex)

            # Get the current mode as the default
            IDirect3D8_GetAdapterDisplayMode(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3D8AdapterInformation. mode)

            # Recreate list of modes
            D3D8CreateDisplayModesList()

            # Calculate max multisampling levels
            D3D8CalculateMaxMultisamplingLevels()

            RWRETURN(True)

        # Starting stopping

        # Start means that this bit of hardware has been selected for
        # rendering - so get it into a state ready for rendering

        case rwDEVICESYSTEMSTART:
            SystemStarted = D3D8DeviceSystemStart(out, inOut, in)

            RWRETURN(SystemStarted)

        case rwDEVICESYSTEMSTOP:
            RWRETURN(D3D8DeviceSystemStop(out, inOut, in))

        # standard device functions

        case rwDEVICESYSTEMSTANDARDS:
            RWRETURN(D3D8DeviceSystemStandards(out, inOut, in))

        case rwDEVICESYSTEMINITPIPELINE:
            break

        case rwDEVICESYSTEMGETTEXMEMSIZE:
            break

        case rwDEVICESYSTEMFINALIZESTART:
            RWRETURN(D3D8DeviceSystemFinalizeStart(out, inOut, in))
        break

        case rwDEVICESYSTEMINITIATESTOP:
            break

        case rwDEVICESYSTEMGETMAXTEXTURESIZE:
            maxTextureSize = out


            # return the maximum dimension of a texture
            if _RwD3D8DeviceCaps.MaxTextureWidth >= _RwD3D8DeviceCaps.MaxTextureHeight:
                *maxTextureSize = _RwD3D8DeviceCaps.MaxTextureWidth
            else:
                *maxTextureSize = _RwD3D8DeviceCaps.MaxTextureHeight

            RWRETURN( True )
        break

        case rwDEVICESYSTEMRXPIPELINEREQUESTPIPE:
            break

        # #if defined( RWMETRICS )
        case rwDEVICESYSTEMGETMETRICBLOCK:
            # return the platform specific metrics block
            *((out)) = _rwD3D8MetricsGet()

            RWRETURN(True)
        break
        # #endif /* defined( RWMETRICS ) */
        case rwDEVICESYSTEMGETID:
            *out = rwDEVICE_D3D8
            RWRETURN(True)

    RWRETURN(False)

#
# _rwD3D8CheckError
#
# On entry   : DX error value, printf debug info if different of D3D_OK
#
# On exit    : the same error value
# #if defined(RWDEBUG)
HRESULT
_rwD3D8CheckError(HRESULT hr, const RwChar * function, const char *file, RwUInt32 line)
    RWFUNCTION(RWSTRING("_rwD3D8CheckError"))

    if FAILED(hr):
        match hr:
            case D3DERR_CONFLICTINGRENDERSTATE:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The currently set render states cannot be used together.")
            break
            case D3DERR_CONFLICTINGTEXTUREFILTER:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The current texture filters cannot be used together.")
            break
            case D3DERR_CONFLICTINGTEXTUREPALETTE:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The current textures cannot be used simultaneously. This generally occurs when a multitexture device requires that all palletized textures simultaneously enabled also share the same palette.")
            break
            case D3DERR_DEVICELOST:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The device is lost and cannot be restored at the current time, so rendering is not possible.")
            break
            case D3DERR_DEVICENOTRESET:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The device cannot be reset.")
            break
            case D3DERR_DRIVERINTERNALERROR:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "Internal driver error.")
            break
            case D3DERR_INVALIDCALL:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The method call is invalid. For example, a method's parameter may have an invalid value.")
            break
            case D3DERR_INVALIDDEVICE:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The requested device type is not valid.")
            break
            case D3DERR_MOREDATA:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "There is more data available than the specified buffer size can hold.")
            break
            case D3DERR_NOTAVAILABLE:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "This device does not support the queried technique.")
            break
            case D3DERR_NOTFOUND:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The requested item was not found.")
            break
            case D3DERR_OUTOFVIDEOMEMORY:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "Direct3D does not have enough display memory to perform the operation.")
            break
            case D3DERR_TOOMANYOPERATIONS:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The application is requesting more texture-filtering operations than the device supports.")
            break
            case D3DERR_UNSUPPORTEDALPHAARG:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The device does not support a specified texture-blending argument for the alpha channel.")
            break
            case D3DERR_UNSUPPORTEDALPHAOPERATION:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The device does not support a specified texture-blending operation for the alpha channel.")
            break
            case D3DERR_UNSUPPORTEDCOLORARG:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The device does not support a specified texture-blending argument for color values.")
            break
            case D3DERR_UNSUPPORTEDCOLOROPERATION:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The device does not support a specified texture-blending operation for color values.")
            break
            case D3DERR_UNSUPPORTEDFACTORVALUE:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The device does not support the specified texture factor value.")
            break
            case D3DERR_UNSUPPORTEDTEXTUREFILTER:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The device does not support the specified texture filter.")
            break
            case D3DERR_WRONGTEXTUREFORMAT:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "The pixel format of the texture surface is not valid.")
            break
            case E_FAIL:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "An undetermined error occurred inside the Direct3D subsystem.")
            break
            case E_INVALIDARG:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "An invalid parameter was passed to the returning function")
            break
            case E_OUTOFMEMORY:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "Direct3D could not allocate sufficient memory to complete the call.")
            break

            case _:
                _rwDebugSendMessage(rwDEBUGERROR, file, line, function, "Unknow error.")

    RWRETURN(hr)
# #endif

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# System handler
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwD3D8CameraClear
#
# On entry   : Camera
# : RwRGBA colour to clear to
# : Buffer mask to clear
# On exit    : TRUE on success

RwBool
_rwD3D8CameraClear(void *camera, void *color, RwInt32 clearFlags)
    raster: "RwRaster" = None
    topRaster: "RwRaster" = None
    topRasterExt: "_rwD3D8RasterExt" = None
    zRaster: "RwRaster" = None
    zTopRaster: "RwRaster" = None
    zrasExt: "_rwD3D8RasterExt" = None
    packedColor = 0
    hr: "HRESULT" = None
    rect: "RECT" = None
    clearFlagsConvTable = [  # initializer list, now a list
        0, /* Nothing */,
        D3DCLEAR_TARGET, /* Clear Frame buffer only */,
        D3DCLEAR_ZBUFFER, /* Clear Z buffer only */,
        D3DCLEAR_TARGET | D3DCLEAR_ZBUFFER, /* Clear Frame & Z buffer */,
        D3DCLEAR_STENCIL, /* Clear Stencil buffer */,
        D3DCLEAR_TARGET | D3DCLEAR_STENCIL, /* Clear Frame & Stencil buffer */,
        D3DCLEAR_ZBUFFER | D3DCLEAR_STENCIL, /* Clear Z Buffer & Stencil */,
        D3DCLEAR_TARGET | D3DCLEAR_ZBUFFER | D3DCLEAR_STENCIL, /* Clear Frame, Z & stencil */,
        ]

    RWFUNCTION(RWSTRING("_rwD3D8CameraClear"))

    # The clear color
    if rwCAMERACLEARIMAGE & clearFlags:
        col = color

        RWASSERT(None != color)

        # Pack the clear color
        packedColor = (((col.alpha) << 24) | ((col.red) << 16) | ((col.green) << 8) | (col.blue))

    raster = RwCameraGetRaster(camera)

    #
    # Got to get the top level raster as this is the only one with a
    # texture surface
    topRaster = RwRasterGetParent(raster)

    topRasterExt = RASTEREXTFROMRASTER(topRaster)

    if topRasterExt.swapChain:
        viewport: "D3DVIEWPORT8" = None

        GetClientRect(topRasterExt.window, rect)

        if not rect.right or not rect.bottom:
            RWRETURN(False)
        else:
            if rect.right != topRaster.originalWidth or rect.bottom != topRaster.originalHeight:
                if raster == topRaster:
                    RwD3D8CameraAttachWindow(camera, topRasterExt.window)

                    # Update raster pointers
                    raster = RwCameraGetRaster(camera)
                    topRaster = RwRasterGetParent(raster)
                    topRasterExt = RASTEREXTFROMRASTER(topRaster)

                zRaster = RwCameraGetZRaster(camera)
            else:
                zRaster = RwCameraGetZRaster(camera)

                if zRaster and zRaster == RwRasterGetParent(zRaster):
                    if rect.right != zRaster.width or rect.bottom != zRaster.height:
                        RwCameraSetZRaster(camera, None)

                        RwRasterDestroy(zRaster)

                        zRaster =
                        RwRasterCreate(rect.right, rect.bottom, 0, rwRASTERTYPEZBUFFER)

                        if zRaster:
                            RwCameraSetZRaster(camera, zRaster)

            # Set the render & depth/stencil surface
            if zRaster:
                zTopRaster = RwRasterGetParent(zRaster)

                zrasExt = RASTEREXTFROMRASTER(zTopRaster)

                DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, topRasterExt.texture, zrasExt.texture))
            else:
                DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, topRasterExt.texture, None))

            # Initialize the viewport to clear
            viewport.X = 0
            viewport.Y = 0
            viewport.Width = raster.width
            viewport.Height = raster.height
            viewport.MinZ = MINZBUFFERVALUE
            viewport.MaxZ = MAXZBUFFERVALUE

            # Set the viewport to clear
            DXCHECK(IDirect3DDevice8_SetViewport (_RwD3DDevice, viewport))

            # Clear
            DXCHECK(IDirect3DDevice8_Clear (_RwD3DDevice, 0, None, clearFlagsConvTable[clearFlags], packedColor, MAXZBUFFERVALUE, StencilClearValue))

            # Set the render & depth/stencil surface
            DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, _RwD3D8RenderSurface, _RwD3D8DepthStencilSurface))
    else:
        # Check if the size of the main window has changed
        GetClientRect(WindowHandle, rect)

        if not rect.right or not rect.bottom or IsIconic(WindowHandle):
            RWRETURN(False)
        elif rect.right != _RwD3D8AdapterInformation.mode.Width or rect.bottom != _RwD3D8AdapterInformation.mode.Height:
            D3D8DeviceReleaseVideoMemory()

            hr = IDirect3DDevice8_TestCooperativeLevel(_RwD3DDevice)

            if SUCCEEDED(hr) and Present.Windowed:
                Present.BackBufferWidth = rect.right
                Present.BackBufferHeight = rect.bottom

            hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

            if SUCCEEDED(hr):
                if not D3D8DeviceRestoreVideoMemory():
                    D3D8DeviceReleaseVideoMemory()

                    hr = E_FAIL

            if FAILED(hr):
                if Present.Windowed:
                    # #if defined(RWDEBUG)
                    buffer = [None] * 256  # was RwChar[256]

                    rwsprintf(buffer, "Not enough memory to resize the window to %dx%d." "Switching back to %dx%d", rect.right, rect.bottom, _RwD3D8AdapterInformation.mode.Width, _RwD3D8AdapterInformation.mode.Height)

                    RwDebugSendMessage(rwDEBUGMESSAGE, "_rwD3D8CameraClear", buffer)
                    # #endif

                    Present.BackBufferWidth = _RwD3D8AdapterInformation.mode.Width
                    Present.BackBufferHeight = _RwD3D8AdapterInformation.mode.Height

                    hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

                    if FAILED(hr):
                        RWRETURN(False)

                    # Change window size
                    rect.right = rect.left + _RwD3D8AdapterInformation.mode.Width
                    rect.bottom = rect.top + _RwD3D8AdapterInformation.mode.Height

                    if GetWindowLong(WindowHandle, GWL_STYLE) & WS_MAXIMIZE:
                        SetWindowLong(WindowHandle, GWL_STYLE, GetWindowLong(WindowHandle, GWL_STYLE) & ~WS_MAXIMIZE)

                    AdjustWindowRectEx(rect, GetWindowLong(WindowHandle, GWL_STYLE), (GetMenu(WindowHandle)!=None), GetWindowLong(WindowHandle, GWL_EXSTYLE))

                    SetWindowPos(WindowHandle, 0, rect.left, rect.bottom, rect.right-rect.left, rect.bottom-rect.top, SWP_NOMOVE | SWP_NOZORDER)

                    D3D8DeviceRestoreVideoMemory()
                else:
                    RWRETURN(False)
            else:
                _RwD3D8AdapterInformation.mode.Width = rect.right
                _RwD3D8AdapterInformation.mode.Height = rect.bottom

        # Check raster type
        if rwRASTERTYPECAMERATEXTURE == topRaster.cType:
            surfaceLevel: "LPSURFACE" = None
            d3d8Desc: "D3DSURFACE_DESC" = None
            viewport: "D3DVIEWPORT8" = None
            d3d8ClearFlags: "RwUInt32" = None

            if topRasterExt.cube:
                IDirect3DCubeTexture8_GetCubeMapSurface(topRasterExt.texture, topRasterExt.face, 0, surfaceLevel)
            else:
                IDirect3DTexture8_GetSurfaceLevel(topRasterExt.texture, 0, surfaceLevel)

            IDirect3DSurface8_GetDesc(surfaceLevel, d3d8Desc)

            # Set the render & depth/stencil surface
            if d3d8Desc.Usage == D3DUSAGE_RENDERTARGET:
                zRaster = RwCameraGetZRaster(camera)
                if zRaster:
                    #
                    # Got to get the top level raster as this is the only one with a
                    # texture surface
                    zTopRaster = RwRasterGetParent(zRaster)

                    zrasExt = RASTEREXTFROMRASTER(zTopRaster)

                    hr = DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, surfaceLevel, zrasExt.texture))
                else:
                    hr = DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, surfaceLevel, None))
            else:
                hr = E_FAIL

            # Initialize the viewport to clear
            viewport.X = raster.nOffsetX
            viewport.Y = raster.nOffsetY
            viewport.Width = raster.width
            viewport.Height = raster.height
            viewport.MinZ = MINZBUFFERVALUE
            viewport.MaxZ = MAXZBUFFERVALUE

            # Set the viewport to clear
            DXCHECK(IDirect3DDevice8_SetViewport (_RwD3DDevice, viewport))

            # check clear flags
            d3d8ClearFlags = clearFlagsConvTable[clearFlags]

            if d3d8ClearFlags & (D3DCLEAR_ZBUFFER | D3DCLEAR_STENCIL):
                if RwCameraGetZRaster(camera) == None:
                    d3d8ClearFlags &= ~(D3DCLEAR_ZBUFFER | D3DCLEAR_STENCIL)

            # Clear
            DXCHECK(IDirect3DDevice8_Clear (_RwD3DDevice, 0, None, d3d8ClearFlags, packedColor, MAXZBUFFERVALUE, StencilClearValue))

            # If the set render target fails, we need to copy from the back buffer
            if FAILED(hr):
                rectSrc: "RECT" = None

                rectSrc.left = raster.nOffsetX
                rectSrc.top = raster.nOffsetY
                rectSrc.right = rectSrc.left + raster.width
                rectSrc.bottom = rectSrc.top + raster.height

                hr = DXCHECK(IDirect3DDevice8_CopyRects (_RwD3DDevice, _RwD3D8RenderSurface, rectSrc, 1, surfaceLevel, None))

            # Set the render & depth/stencil surface
            DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, _RwD3D8RenderSurface, _RwD3D8DepthStencilSurface))

            # Release the cleared surface
            IDirect3DSurface8_Release(surfaceLevel)
        else:
            viewport: "D3DVIEWPORT8" = None
            d3d8ClearFlags = 0

            # Initialize the viewport to clear
            viewport.X = raster.nOffsetX
            viewport.Y = raster.nOffsetY
            viewport.Width = raster.width
            viewport.Height = raster.height
            viewport.MinZ = MINZBUFFERVALUE
            viewport.MaxZ = MAXZBUFFERVALUE

            # Set the viewport to clear
            DXCHECK(IDirect3DDevice8_SetViewport (_RwD3DDevice, viewport))

            # Clear
            if rwCAMERACLEARIMAGE & clearFlags:
                d3d8ClearFlags |= D3DCLEAR_TARGET

            if rwCAMERACLEARZ & clearFlags:
                d3d8ClearFlags |= D3DCLEAR_ZBUFFER

                if _RwHasStencilBuffer:
                    d3d8ClearFlags |= D3DCLEAR_STENCIL
            elif rwCAMERACLEARSTENCIL & clearFlags:
                if _RwHasStencilBuffer:
                    d3d8ClearFlags |= D3DCLEAR_STENCIL

            DXCHECK(IDirect3DDevice8_Clear (_RwD3DDevice, 0, None, d3d8ClearFlags, packedColor, MAXZBUFFERVALUE, StencilClearValue))

    RWRETURN(True)

#
# _rwD3D8BeginScene
#
# On exit    : TRUE on success
RwBool
_rwD3D8BeginScene(void)
    RWFUNCTION(RWSTRING("_rwD3D8BeginScene"))

    if not InsideScene:
        hr: "HRESULT" = None

        hr = IDirect3DDevice8_TestCooperativeLevel(_RwD3DDevice)

        if hr == D3DERR_DEVICENOTRESET:
            # #if defined(RWDEBUG)
            RwDebugSendMessage(rwDEBUGMESSAGE, "_rwD3D8BeginScene", "DEVICE LOST")
            # #endif

            D3D8DeviceReleaseVideoMemory()

            hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

            if hr == D3DERR_INVALIDCALL:
                # Check to see if the desktop has changed its depth
                if Present.Windowed:
                    adapterDisplayMode: "D3DDISPLAYMODE" = None

                    IDirect3D8_GetAdapterDisplayMode(_RwDirect3DObject, _RwD3DAdapterIndex, adapterDisplayMode)

                    Present.BackBufferFormat =
                    _RwD3D8AdapterInformation.mode.Format =
                    adapterDisplayMode.Format

                    _RwD3D8AdapterInformation.displayDepth =
                    D3D8FindDepth(_RwD3D8AdapterInformation.mode.Format)

                    hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))
                else:
                    pass  # TODO(snake): port the rest of this
                    # Ops!!! really bad situation

            if SUCCEEDED(hr):
                D3D8DeviceRestoreVideoMemory()

        if SUCCEEDED(hr):
            hr = DXCHECK(IDirect3DDevice8_BeginScene(_RwD3DDevice))

            if SUCCEEDED(hr):
                InsideScene = True

    RWRETURN(InsideScene)

#
# \ingroup rwengined3d8
# \ref RwD3D8EngineGetMaxMultiSamplingLevels returns the maximum available
# levels of multisampling for the current subsystem and video mode.
#
# Call this function \e after \ref RwEngineOpen and \e before \ref RwEngineStart.
#
# \return Returns maximum levels of multisampling for the current
# subsystem and video mode. A value of \e 1 means that the current
# subsystem and video mode doesn't support multisampling.
#
# \see RwD3D8EngineSetMultiSamplingLevels
# \see RwEngineOpen
# \see RwEngineSetSubSystem
# \see RwEngineSetVideoMode
# \see RwEngineStart
#
RwUInt32
def RwD3D8EngineGetMaxMultiSamplingLevels():
    RWAPIFUNCTION(RWSTRING("RwD3D8EngineGetMaxMultiSamplingLevels"))

    RWRETURN(MaxMultisamplingLevels)

#
# \ingroup rwengined3d8
# \ref RwD3D8EngineSetMultiSamplingLevels sets the number of multisampling levels
# for the current subsystem and video mode.
#
# Call this function \e after \ref RwEngineOpen and \e before \ref RwEngineStart.
#
# If the current subsystem and video mode doesn't support the specified number of
# multisampling levels, RWD3D8 will choose the highest number of supported multisampling
# levels \e below that which was specified.
#
# Note that changing the current subsystem or the current video mode will reset
# the number of multisampling levels to 1.
#
# \param numLevels Number of multisampling levels.
# A value of \e 1 means that multisampling is disabled.
#
# \see RwD3D8EngineGetMaxMultiSamplingLevels
# \see RwEngineOpen
# \see RwEngineSetSubSystem
# \see RwEngineSetVideoMode
# \see RwEngineStart
#
void
def RwD3D8EngineSetMultiSamplingLevels(numLevels):
    RWAPIFUNCTION(RWSTRING("RwD3D8EngineSetMultiSamplingLevels"))

    if numLevels < D3DMULTISAMPLE_2_SAMPLES:
        SelectedMultisamplingLevels = 1
    else:
        SelectedMultisamplingLevels = min(numLevels, MaxMultisamplingLevels)

    while SelectedMultisamplingLevels >= D3DMULTISAMPLE_2_SAMPLES:
        Windowed = ((_RwD3D8AdapterInformation.flags & rwVIDEOMODEEXCLUSIVE) == 0)

        const HRESULT status =
        IDirect3D8_CheckDeviceMultiSampleType(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8AdapterInformation.mode.Format, Windowed, SelectedMultisamplingLevels )

        if SUCCEEDED(status):
            break

        SelectedMultisamplingLevels -= 1

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8EngineSetRefreshRate sets the rate in Hertz at which the display adapter
# refreshes the screen.
#
# Call this function \e after \ref RwEngineOpen and \e before \ref RwEngineStart.
#
# If the current subsystem and video mode doesn't support the specified
# refresh rate, RWD3D8 will choose the highest supported refresh rate \e below
# that which was specified.
#
# \param refreshRate The rate in Hertz at which the display adapter refreshes the screen.
# A value of \e 0 means use the default video card refresh rate.
#
# \see RwEngineOpen
# \see RwEngineSetSubSystem
# \see RwEngineSetVideoMode
# \see RwEngineStart
#
void
def RwD3D8EngineSetRefreshRate(refreshRate):
    RWAPIFUNCTION(RWSTRING("RwD3D8EngineSetRefreshRate"))

    FullScreenRefreshRateInHz = refreshRate

    if FullScreenRefreshRateInHz:
        nCloserMatch: "RwUInt32" = None
        mode: "D3DDISPLAYMODE" = None
        n: "RwInt32" = None

        nCloserMatch = 0
        for n in range(0, _RwD3D8AdapterInformation.modeCount):
            IDirect3D8_EnumAdapterModes(_RwDirect3DObject, _RwD3DAdapterIndex, n, mode)

            if mode.RefreshRate == FullScreenRefreshRateInHz:
                nCloserMatch = FullScreenRefreshRateInHz

                break
            elif mode.RefreshRate < FullScreenRefreshRateInHz:
                if nCloserMatch < mode.RefreshRate:
                    nCloserMatch = mode.RefreshRate

        if FullScreenRefreshRateInHz != nCloserMatch:
            # #if defined(RWDEBUG)
            buffer = [None] * 256  # was RwChar[256]

            if nCloserMatch:
                rwsprintf(buffer, "A refresh rate of %dHz is not supported, using %dHz instead.", FullScreenRefreshRateInHz, nCloserMatch)
            else:
                rwsprintf(buffer, "A refresh rate of %dHz is not supported," " using the video card default refresh rate.", FullScreenRefreshRateInHz)

            RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D8EngineSetRefreshRate", buffer)
            # #endif

            FullScreenRefreshRateInHz = nCloserMatch

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8EngineSetMultiThreadSafe indicates that the application requests Direct3D
# to be multithread safe. This makes Direct3D take its global critical section more frequently,
# which can degrade performance.
#
# Call this function \e after \ref RwEngineOpen and \e before \ref RwEngineStart.
#
# \param enable TRUE if the Direct3D device should be created as multithread safe, FALSE otherwise.
#
# \see RwEngineOpen
# \see RwEngineStart
#
void
def RwD3D8EngineSetMultiThreadSafe(enable):
    RWAPIFUNCTION(RWSTRING("RwD3D8EngineSetMultiThreadSafe"))

    EnableMultithreadSafe = enable

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8EngineSetSoftwareVertexProcessing indicates that the application requests Direct3D
# to use software vertex processing.
#
# Call this function \e after \ref RwEngineOpen and \e before \ref RwEngineStart.
#
# \param enable TRUE if the Direct3D device should be created to use software vertex processing,
# FALSE otherwise.
#
# \see RwEngineOpen
# \see RwEngineStart
#
void
def RwD3D8EngineSetSoftwareVertexProcessing(enable):
    RWAPIFUNCTION(RWSTRING("RwD3D8EngineSetSoftwareVertexProcessing"))

    EnableSoftwareVertexProcessing = enable

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8ChangeVideoMode is used to force an immediate change of video mode.
#
# This function should be called before any graphics are rendered or
# immediately after \ref RwRasterShowRaster or \ref RwCameraShowRaster and
# before the next frame is submitted.
#
# \note This function can not be called before \ref RwEngineStart.
#
# \param modeIndex  An \ref RwInt32 value equal to the video mode's index.
#
# \return Returns TRUE if successful, FALSE otherwise.
#
# \see RwEngineGetNumVideoModes
# \see RwEngineGetCurrentVideoMode
# \see RwEngineGetVideoModeInfo
RwBool
def RwD3D8ChangeVideoMode(modeIndex):
    RWAPIFUNCTION(RWSTRING("RwD3D8ChangeVideoMode"))
    RWASSERT(SystemStarted != False)
    RWASSERT(InsideScene == False)

    if SystemStarted and (modeIndex >= 0) and (modeIndex < NumDisplayModes):
        if _RwD3D8CurrentModeIndex != modeIndex:
            oldPresent: "D3DPRESENT_PARAMETERS" = None
            hr: "HRESULT" = None

            oldPresent = Present

            D3D8DeviceReleaseVideoMemory()

            hr = IDirect3DDevice8_TestCooperativeLevel(_RwD3DDevice)

            D3D8SetPresentParameters(DisplayModes[modeIndex].mode, DisplayModes[modeIndex].flags, DesktopDisplayMode.Format)

            hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

            if SUCCEEDED(hr):
                if D3D8DeviceRestoreVideoMemory() == False:
                    D3D8DeviceReleaseVideoMemory()

                    hr = E_FAIL

            if FAILED(hr):
                # #if defined(RWDEBUG)
                buffer = [None] * 256  # was RwChar[256]

                rwsprintf(buffer, "Not enough memory to resize video mode to %dx%d." "Switching back to %dx%d", DisplayModes[modeIndex].mode.Width, DisplayModes[modeIndex].mode.Height, _RwD3D8AdapterInformation.mode.Width, _RwD3D8AdapterInformation.mode.Height)

                RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D8ChangeVideoMode", buffer)
                # #endif

                Present = oldPresent

                hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

                if FAILED(hr):
                    RWRETURN(False)

                D3D8DeviceRestoreVideoMemory()
            else:
                rect: "RECT" = None

                _RwD3D8CurrentModeIndex = modeIndex

                _RwD3D8AdapterInformation.mode = DisplayModes[modeIndex].mode

                _RwD3D8AdapterInformation.flags = DisplayModes[modeIndex].flags

                _RwD3D8AdapterInformation.displayDepth =
                D3D8FindDepth(DisplayModes[modeIndex].mode.Format)

                # Change window size
                if Present.Windowed == False:
                    rect.left = 0
                    rect.top = 0
                    rect.right = rect.left + _RwD3D8AdapterInformation.mode.Width
                    rect.bottom = rect.top + _RwD3D8AdapterInformation.mode.Height

                    AdjustWindowRectEx(rect, GetWindowLong(WindowHandle, GWL_STYLE), (GetMenu(WindowHandle)!=None), GetWindowLong(WindowHandle, GWL_EXSTYLE))

                    SetWindowPos(WindowHandle, 0, rect.left, rect.bottom, rect.right-rect.left, rect.bottom-rect.top, SWP_NOMOVE | SWP_NOZORDER)
                else:
                    SetWindowLong(WindowHandle, GWL_STYLE, WS_OVERLAPPEDWINDOW | WS_VISIBLE)

                    rect.left = 0
                    rect.top = 0
                    rect.right = rect.left + Present.BackBufferWidth
                    rect.bottom = rect.top + Present.BackBufferHeight

                    AdjustWindowRectEx(rect, GetWindowLong(WindowHandle, GWL_STYLE), (GetMenu(WindowHandle)!=None), GetWindowLong(WindowHandle, GWL_EXSTYLE))

                    SetWindowPos(WindowHandle, 0, rect.left, rect.bottom, rect.right-rect.left, rect.bottom-rect.top, SWP_NOMOVE | SWP_NOZORDER | SWP_FRAMECHANGED)

                    GetClientRect(WindowHandle, rect)

                    _RwD3D8AdapterInformation.mode.Width = rect.right
                    _RwD3D8AdapterInformation.mode.Height = rect.bottom

    RWRETURN(True)

#
# \ingroup rwcamerad3d8
# \ref RwD3D8CameraAttachWindow can be used to attach an \ref RwCamera to
# a specific window handle so that multiple windows may be rendered to in
# one instance of RenderWare Graphics.
#
# Call this function \e before the camera rendering function in your application's
# render loop. The preferred order of use is:
# -# create a window
# -# create a camera
# -# attach the window
# -# render through camera
#
# \param camera Void pointer to the camera to attach the window to.
# \param hwnd   Void pointer to the window handle to attach to the camera.
#
# \return Returns TRUE if successful, FALSE otherwise.
#
# \see RwCameraBeginUpdate
# \see RwCameraEndUpdate
# \see RwCameraClear
# \see RwCameraShowRaster
# \see RwCameraCreate
#
RwBool
def RwD3D8CameraAttachWindow(camera, hwnd):
    rv = False

    RWAPIFUNCTION(RWSTRING("RwD3D8CameraAttachWindow"))
    RWASSERT(camera)

    if Present.Windowed:
        if WindowHandle != hwnd:
            raster: "RwRaster" = None
            zRaster: "RwRaster" = None
            present: "D3DPRESENT_PARAMETERS" = None
            swapChain: "LPDIRECT3DSWAPCHAIN8" = None

            raster = RwCameraGetRaster(camera)

            if raster:
                RwCameraSetRaster(camera, None)

                RwRasterDestroy(raster)

            zRaster = RwCameraGetZRaster(camera)

            if zRaster:
                RwCameraSetZRaster(camera, None)

                RwRasterDestroy(zRaster)

            present = Present

            present.hDeviceWindow = hwnd
            present.BackBufferWidth = 0
            present.BackBufferHeight = 0
            present.EnableAutoDepthStencil = False

            if D3D_OK == DXCHECK(IDirect3DDevice8_CreateAdditionalSwapChain (_RwD3DDevice, present, swapChain)):
                surfaceLevel: "LPSURFACE" = None
                d3dDesc: "D3DSURFACE_DESC" = None
                rasterExt: "_rwD3D8RasterExt" = None

                IDirect3DSwapChain8_GetBackBuffer(swapChain, 0, D3DBACKBUFFER_TYPE_MONO, surfaceLevel)

                IDirect3DSurface8_GetDesc(surfaceLevel, d3dDesc)

                raster =
                RwRasterCreate(d3dDesc.Width, d3dDesc.Height, 0, rwRASTERTYPECAMERA | rwRASTERDONTALLOCATE)
                if raster:
                    raster.width = d3dDesc.Width
                    raster.height = d3dDesc.Height
                    raster.depth = D3D8FindDepth(d3dDesc.Format)

                    rasterExt = RASTEREXTFROMRASTER(raster)

                    rasterExt.texture = surfaceLevel
                    rasterExt.window = hwnd
                    rasterExt.swapChain = swapChain

                    RwCameraSetRaster(camera, raster)

                zRaster =
                RwRasterCreate(d3dDesc.Width, d3dDesc.Height, 0, rwRASTERTYPEZBUFFER)

                if zRaster:
                    RwCameraSetZRaster(camera, zRaster)

                IDirect3DSurface8_Release(surfaceLevel)

                rv = True
        # #if defined(RWDEBUG)
        else:
            RwDebugSendMessage(rwDEBUGMESSAGE, "RwD3D8CameraAttachWindow", "This function should not be called for the main window!.")
        # #endif

    RWRETURN(rv)

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Camera Begin/End
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# _rwD3D8CameraBeginUpdate
#
# Start update to camera
#
# On entry   : NULL
# : pCamera - camera to start update to
# : 0
# On exit    : TRUE on success

RwBool
_rwD3D8CameraBeginUpdate(void *out __RWUNUSED__, void *cameraIn, RwInt32 in __RWUNUSED__)
    camera: "RwCamera" = None
    camLTM: "RwMatrix" = None
    viewMatrix: "D3DMATRIX" = None
    projMatrix = IdentityMatrix
    raster: "RwRaster" = None
    topRaster: "RwRaster" = None
    topRasterExt: "_rwD3D8RasterExt" = None
    zRaster: "RwRaster" = None
    zTopRaster: "RwRaster" = None
    zRasterExt: "_rwD3D8RasterExt" = None
    viewport: "D3DVIEWPORT8" = None
    hr: "HRESULT" = None
    rect: "RECT" = None

    RWFUNCTION(RWSTRING("_rwD3D8CameraBeginUpdate"))

    # #if !defined( NOASM )

    # set the FPU to single precision
    _rwProcessorForceSinglePrecision()

    # #endif /* !defined( NOASM ) */

    #
    # Save the camera pointer
    camera = cameraIn
    dgGGlobals.curCamera = camera

    #
    # View matrix - (camera matrix)
    camLTM = RwFrameGetLTM(RwCameraGetFrame(camera))

    RwMatrixInvert((RwMatrix *)&viewMatrix, camLTM)

    viewMatrix.m[0][0] = -viewMatrix.m[0][0]
    viewMatrix.m[0][3] = 0.0

    viewMatrix.m[1][0] = -viewMatrix.m[1][0]
    viewMatrix.m[1][3] = 0.0

    viewMatrix.m[2][0] = -viewMatrix.m[2][0]
    viewMatrix.m[2][3] = 0.0

    viewMatrix.m[3][0] = -viewMatrix.m[3][0]
    viewMatrix.m[3][3] = 1.0

    RwD3D8SetTransform(D3DTS_VIEW, viewMatrix)

    #
    # Projection matrix
    projMatrix.m[0][0] = camera.recipViewWindow.x
    projMatrix.m[1][1] = camera.recipViewWindow.y

    # Shear X, Y by view offset with Z invariant
    projMatrix.m[2][0] =
    camera.recipViewWindow.x * camera.viewOffset.x
    projMatrix.m[2][1] =
    camera.recipViewWindow.y * camera.viewOffset.y

    # Translate to shear origin
    projMatrix.m[3][0] =
    -camera.recipViewWindow.x * camera.viewOffset.x

    projMatrix.m[3][1] =
    -camera.recipViewWindow.y * camera.viewOffset.y

    # Projection type
    if camera.projectionType == rwPARALLEL:
        projMatrix.m[2][2] =
        1.0 / (camera.farPlane - camera.nearPlane)
        projMatrix.m[2][3] = 0.0
        projMatrix.m[3][3] = 1.0
    else:
        projMatrix.m[2][2] =
        camera.farPlane / (camera.farPlane - camera.nearPlane)
        projMatrix.m[2][3] = 1.0
        projMatrix.m[3][3] = 0.0

    projMatrix.m[3][2] = -projMatrix.m[2][2] * camera.nearPlane

    RwD3D8SetTransform(D3DTS_PROJECTION, projMatrix)

    #
    # Set the render target
    raster = RwCameraGetRaster(camera)

    #
    # Got to get the top level raster as this is the only one with a
    # texture surface
    topRaster = RwRasterGetParent(raster)

    topRasterExt = RASTEREXTFROMRASTER(topRaster)

    if topRasterExt.swapChain:
        GetClientRect(topRasterExt.window, rect)

        if not rect.right or not rect.bottom:
            RWRETURN(False)
        else:
            if rect.right != topRaster.originalWidth or rect.bottom != topRaster.originalHeight:
                if raster == topRaster:
                    RwD3D8CameraAttachWindow(camera, topRasterExt.window)

                    # Update raster pointers
                    raster = RwCameraGetRaster(camera)
                    topRaster = RwRasterGetParent(raster)
                    topRasterExt = RASTEREXTFROMRASTER(topRaster)

                zRaster = RwCameraGetZRaster(camera)
            else:
                zRaster = RwCameraGetZRaster(camera)

                if zRaster and zRaster == RwRasterGetParent(zRaster):
                    if rect.right != zRaster.width or rect.bottom != zRaster.height:
                        RwCameraSetZRaster(camera, None)

                        RwRasterDestroy(zRaster)

                        zRaster =
                        RwRasterCreate(rect.right, rect.bottom, 0, rwRASTERTYPEZBUFFER)

                        if zRaster:
                            RwCameraSetZRaster(camera, zRaster)

            if zRaster:
                zTopRaster = RwRasterGetParent(zRaster)

                zRasterExt = RASTEREXTFROMRASTER(zTopRaster)

                DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, topRasterExt.texture, zRasterExt.texture))
            else:
                DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, topRasterExt.texture, None))
    else:
        # Check if the main window has changed its size
        GetClientRect(WindowHandle, rect)

        if not rect.right or not rect.bottom or IsIconic(WindowHandle):
            RWRETURN(False)
        elif rect.right != _RwD3D8AdapterInformation.mode.Width or rect.bottom != _RwD3D8AdapterInformation.mode.Height:
            D3D8DeviceReleaseVideoMemory()

            hr = IDirect3DDevice8_TestCooperativeLevel(_RwD3DDevice)

            if SUCCEEDED(hr) and Present.Windowed:
                Present.BackBufferWidth = rect.right
                Present.BackBufferHeight = rect.bottom

            hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

            if SUCCEEDED(hr):
                if not D3D8DeviceRestoreVideoMemory():
                    D3D8DeviceReleaseVideoMemory()

                    hr = E_FAIL

            if FAILED(hr):
                if Present.Windowed:
                    # #if defined(RWDEBUG)
                    buffer = [None] * 256  # was RwChar[256]

                    rwsprintf(buffer, "Not enough memory to resize the window to %dx%d." "Switching back to %dx%d", rect.right, rect.bottom, _RwD3D8AdapterInformation.mode.Width, _RwD3D8AdapterInformation.mode.Height)

                    RwDebugSendMessage(rwDEBUGMESSAGE, "_rwD3D8CameraBeginUpdate", buffer)
                    # #endif

                    Present.BackBufferWidth = _RwD3D8AdapterInformation.mode.Width
                    Present.BackBufferHeight = _RwD3D8AdapterInformation.mode.Height

                    hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

                    if FAILED(hr):
                        RWRETURN(False)

                    # Change window size
                    rect.right = rect.left + _RwD3D8AdapterInformation.mode.Width
                    rect.bottom = rect.top + _RwD3D8AdapterInformation.mode.Height

                    if GetWindowLong(WindowHandle, GWL_STYLE) & WS_MAXIMIZE:
                        SetWindowLong(WindowHandle, GWL_STYLE, GetWindowLong(WindowHandle, GWL_STYLE) & ~WS_MAXIMIZE)

                    AdjustWindowRectEx(rect, GetWindowLong(WindowHandle, GWL_STYLE), (GetMenu(WindowHandle)!=None), GetWindowLong(WindowHandle, GWL_EXSTYLE))

                    SetWindowPos(WindowHandle, 0, rect.left, rect.bottom, rect.right-rect.left, rect.bottom-rect.top, SWP_NOMOVE | SWP_NOZORDER)

                    D3D8DeviceRestoreVideoMemory()
                else:
                    RWRETURN(False)
            else:
                _RwD3D8AdapterInformation.mode.Width = rect.right
                _RwD3D8AdapterInformation.mode.Height = rect.bottom

        # Check if it's a camera texture
        if rwRASTERTYPECAMERATEXTURE == topRaster.cType:
            surfaceLevel: "LPSURFACE" = None
            d3d8Desc: "D3DSURFACE_DESC" = None

            # Set the render & depth/stencil surface
            if topRasterExt.cube:
                IDirect3DCubeTexture8_GetCubeMapSurface(topRasterExt.texture, topRasterExt.face, 0, surfaceLevel)
            else:
                IDirect3DTexture8_GetSurfaceLevel(topRasterExt.texture, 0, surfaceLevel)

            IDirect3DSurface8_GetDesc(surfaceLevel, d3d8Desc)

            if d3d8Desc.Usage == D3DUSAGE_RENDERTARGET:
                zRaster = RwCameraGetZRaster(camera)
                if zRaster:
                    #
                    # Got to get the top level raster as this is the only one with a
                    # texture surface
                    zTopRaster = RwRasterGetParent(zRaster)

                    zRasterExt = RASTEREXTFROMRASTER(zTopRaster)

                    hr = DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, surfaceLevel, zRasterExt.texture))
                else:
                    hr = DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, surfaceLevel, None))
            else:
                hr = E_FAIL

            if FAILED(hr):
                NeedToCopyFromBackBuffer = True

            IDirect3DSurface8_Release(surfaceLevel)

    #
    # Set the viewport
    viewport.X = raster.nOffsetX
    viewport.Y = raster.nOffsetY
    viewport.Width = raster.width
    viewport.Height = raster.height
    viewport.MinZ = MINZBUFFERVALUE
    viewport.MaxZ = MAXZBUFFERVALUE

    DXCHECK(IDirect3DDevice8_SetViewport(_RwD3DDevice, viewport))

    #
    # Begin a scene and exit
    RWRETURN(_rwD3D8BeginScene())

#
# _rwD3D8CameraEndUpdate
#
# End update to camera, and tidy up
#
# On entry   : NULL
# : pCamera - camera to end update to
# : 0
# On exit    : TRUE on success

RwBool
_rwD3D8CameraEndUpdate(void *out __RWUNUSED__, void *cameraIn, RwInt32 nIn __RWUNUSED__)
    raster: "RwRaster" = None
    topRaster: "RwRaster" = None
    topRasterExt: "_rwD3D8RasterExt" = None

    RWFUNCTION(RWSTRING("_rwD3D8CameraEndUpdate"))

    raster = RwCameraGetRaster(dgGGlobals.curCamera)

    #
    # Got to get the top level raster as this is the only one with a
    # texture surface
    topRaster = RwRasterGetParent(raster)

    topRasterExt = RASTEREXTFROMCONSTRASTER(topRaster)

    if topRasterExt.swapChain:
        # Set the render & depth/stencil surface
        DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, _RwD3D8RenderSurface, _RwD3D8DepthStencilSurface))
    else:
        # If the cameras raster was a camera texture, set the render target and
        # depth/stencil surfaces back
        if rwRASTERTYPECAMERATEXTURE == (topRaster.cType):
            if NeedToCopyFromBackBuffer:
                surfaceLevel: "LPSURFACE" = None
                rectSrc: "RECT" = None

                if topRasterExt.cube:
                    IDirect3DCubeTexture8_GetCubeMapSurface(topRasterExt.texture, topRasterExt.face, 0, surfaceLevel)
                else:
                    IDirect3DTexture8_GetSurfaceLevel(topRasterExt.texture, 0, surfaceLevel)

                # Copy from the backbuffer to the camera texture
                rectSrc.left = raster.nOffsetX
                rectSrc.top = raster.nOffsetY
                rectSrc.right = rectSrc.left + raster.width
                rectSrc.bottom = rectSrc.top + raster.height

                DXCHECK(IDirect3DDevice8_CopyRects (_RwD3DDevice, _RwD3D8RenderSurface, rectSrc, 1, surfaceLevel, None))

                IDirect3DSurface8_Release(surfaceLevel)

                NeedToCopyFromBackBuffer = False

            # Set the render & depth/stencil surface
            DXCHECK(IDirect3DDevice8_SetRenderTarget (_RwD3DDevice, _RwD3D8RenderSurface, _RwD3D8DepthStencilSurface))

    # Remove current camera, so we don't use a camera if it becomes destroyed
    # (since we don't get a look in at destruction time).
    dgGGlobals.curCamera = None

    RWRETURN(True)

#
# _rwD3D8RasterShowRaster
#
# Show raster to screen
#
# On entry   : Raster
# : Device specific parameter - HWND
# On exit    : TRUE on success

RwBool
_rwD3D8RasterShowRaster(void *raster __RWUNUSED__, void *inOut __RWUNUSED__, RwInt32 flags)
    doReset = False
    topRaster: "RwRaster" = None
    topRasterExt: "_rwD3D8RasterExt" = None
    hr: "HRESULT" = None

    RWFUNCTION(RWSTRING("_rwD3D8RasterShowRaster"))

    if InsideScene:
        hr = DXCHECK(IDirect3DDevice8_EndScene(_RwD3DDevice))

        InsideScene = False

    # #ifdef RWMETRICS
    # We're done with these now
    _rwD3D8MetricsReset()
    # #endif /* RWMETRICS */

    # Check if we need to change the VSync present flags
    if (flags & rwRASTERFLIPWAITVSYNC) != 0:
        if Present.Windowed:
            if Present.SwapEffect == D3DSWAPEFFECT_COPY:
                Present.SwapEffect = D3DSWAPEFFECT_COPY_VSYNC

                doReset = True
        else:
            if Present.FullScreen_PresentationInterval == D3DPRESENT_INTERVAL_IMMEDIATE:
                Present.FullScreen_PresentationInterval =
                D3DPRESENT_INTERVAL_ONE

                doReset = True
    else:
        if Present.Windowed:
            if Present.SwapEffect == D3DSWAPEFFECT_COPY_VSYNC:
                Present.SwapEffect = D3DSWAPEFFECT_COPY

                doReset = True
        else:
            if Present.FullScreen_PresentationInterval == D3DPRESENT_INTERVAL_ONE:
                Present.FullScreen_PresentationInterval =
                D3DPRESENT_INTERVAL_IMMEDIATE

                doReset = True

    # Change present flags if needed
    if doReset:
        D3D8DeviceReleaseVideoMemory()

        hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

        if SUCCEEDED(hr):
            D3D8DeviceRestoreVideoMemory()

    # Do the flip

    #
    # Got to get the top level raster as this is the only one with a
    # texture surface
    topRaster = RwRasterGetParent(raster)

    topRasterExt = RASTEREXTFROMRASTER(topRaster)

    if topRasterExt.swapChain:
        hr = IDirect3DSwapChain8_Present
        (topRasterExt.swapChain, None, None, None, None)
    else:
        hr = IDirect3DDevice8_Present
        (_RwD3DDevice, None, None, UNUSED_D3D8, UNUSED_D3D8)

    # Check for lost devices
    if hr == D3DERR_DEVICELOST:
        hr = IDirect3DDevice8_TestCooperativeLevel(_RwD3DDevice)

        if hr == D3DERR_DEVICENOTRESET:
            # #if defined(RWDEBUG)
            RwDebugSendMessage(rwDEBUGMESSAGE, "_rwD3D8RasterShowRaster", "DEVICE LOST")
            # #endif

            D3D8DeviceReleaseVideoMemory()

            hr = DXCHECK(IDirect3DDevice8_Reset(_RwD3DDevice, Present))

            if SUCCEEDED(hr):
                D3D8DeviceRestoreVideoMemory()

    RWRETURN(SUCCEEDED(hr))

#
# _rwDeviceGetHandle
#
# On entry   :
# On exit    : Device block handle

RwDevice *
_rwDeviceGetHandle(void)
    rwD3D8DriverDevice = [  # initializer list, now a list
        1.0, /* default gamma correction */,
        D3D8System,
        MINZBUFFERVALUE, MAXZBUFFERVALUE, /* near and far Z buffer limits */,

        _rwD3D8RWSetRenderState, /* RwRenderStateSetFunction */,
        _rwD3D8RWGetRenderState, /* RwRenderStateGetFunction */,

        _rwD3D8Im2DRenderLine, /* RwIm2DRenderLineFunction */,
        _rwD3D8Im2DRenderTriangle, /* RwIm2DRenderTriangleFunction */,
        _rwD3D8Im2DRenderPrimitive, /* RwIm2DRenderPrimitiveFunction */,
        _rwD3D8Im2DRenderIndexedPrimitive, /* RwIm2DRenderIndexedPrimitiveFunction */,

        None, None, None, None /* These get set up when the 3D Immediate mode module is setup */,
        ]

    RWFUNCTION(RWSTRING("_rwDeviceGetHandle"))

    RWRETURN(rwD3D8DriverDevice)

#
# \ingroup rwengined3d8
# \ref RwD3D8DeviceSupportsDXTTexture is used to query the
# D3D8 device as to whether D3D8 compressed textures can be loaded as
# RenderWare textures. If this function returns TRUE,
# \ref RwD3D8DDSTextureRead will load compressed DDS files
# into RenderWare textures.
#
# Note that this function must be called after \ref RwEngineStart.
#
# \return Returns TRUE if compressed textures can be loaded as RenderWare
# textures or FALSE otherwise.
#
# \see RwD3D8DDSTextureRead
# \see RwEngineStart
#
RwBool
def RwD3D8DeviceSupportsDXTTexture():
    supported = False

    RWAPIFUNCTION(RWSTRING("RwD3D8DeviceSupportsDXTTexture"))

    if SUCCEEDED (IDirect3D8_CheckDeviceFormat (_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8AdapterInformation.mode.Format, 0, D3DRTYPE_TEXTURE, D3DFMT_DXT1)) or SUCCEEDED(IDirect3D8_CheckDeviceFormat (_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8AdapterInformation.mode.Format, 0, D3DRTYPE_TEXTURE, D3DFMT_DXT2)) or SUCCEEDED(IDirect3D8_CheckDeviceFormat (_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8AdapterInformation.mode.Format, 0, D3DRTYPE_TEXTURE, D3DFMT_DXT3)) or SUCCEEDED(IDirect3D8_CheckDeviceFormat (_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8AdapterInformation.mode.Format, 0, D3DRTYPE_TEXTURE, D3DFMT_DXT4)) or SUCCEEDED(IDirect3D8_CheckDeviceFormat (_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, _RwD3D8AdapterInformation.mode.Format, 0, D3DRTYPE_TEXTURE, D3DFMT_DXT5)):
        supported = True

    RWRETURN(supported)

#
# \ingroup rwengined3d8
# \ref RwD3D8SetStencilClear sets the value to store in each
# stencil-buffer entry.
#
# \ref rwCAMERACLEARSTENCIL can be OR'd into the camera clear flags to
# clear the stencil buffer.
#
# \param stencilClear This parameter can be in the range from 0 through
# (2 to the power \e n) - 1, where \e n is the bit depth of the stencil buffer.
#
# \see RwD3D8GetStencilClear
# \see RwCameraClear
# \see RwCameraClearMode
void
def RwD3D8SetStencilClear(stencilClear):
    RWAPIFUNCTION(RWSTRING("RwD3D8SetStencilClear"))

    StencilClearValue = stencilClear

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8GetStencilClear returns the current value that will be stored in
# each stencil-buffer entry when it is cleared.
#
# \returns Stencil clear value, in the range 0 through (2 to the power \e n) - 1,
# where \e n is the bit depth of the stencil buffer.
#
# \see RwD3D8SetStencilClear
# \see RwCameraClear
RwUInt32
def RwD3D8GetStencilClear():
    RWAPIFUNCTION(RWSTRING("RwD3D8GetStencilClear"))

    RWRETURN(StencilClearValue)

#
# \ingroup rwengined3d8
# \ref RwD3D8GetCurrentD3DDevice is used to determine which (if any)
# Direct3D8 device is being used for 3D rendering of the current scene.
#
# It is expected that, once cast to a LPDIRECT3DDEVICE8 pointer, the
# device returned by this function can be used to call D3D8 functions from
# outside of RenderWare. This should be done with caution however as
# RenderWare maintains an internal cache that will not be updated by
# external D3D8 calls. In fact, the cache is made invalid when
# \ref RwD3D8GetCurrentD3DDevice is called. Because of this, if the device
# is required, it is recommended that it is obtained immediately after
# \ref RwEngineStart is called since this does not invalidate the cache.
#
# \note This function does \e not increment any reference counts.
#
# \return Returns a pointer to the Direct3D8 device used for rendering or NULL
# if there is a error.
#
void *
def RwD3D8GetCurrentD3DDevice():
    RWAPIFUNCTION(RWSTRING("RwD3D8GetCurrentD3DDevice"))

    D3D8ClearCache()

    RWRETURN(_RwD3DDevice)

#
# \ingroup rwengined3d8
# \ref RwD3D8GetCurrentD3DRenderTarget is used to determine which (if
# any) LPDIRECT3DSURFACE8 is being used as the target for 3D rendering of the
# current scene.
#
# It is expected that, once cast to a LPDIRECT3DSURFACE8 pointer, the
# surface returned by this function can be used as a parameter to D3D
# functions from outside of RenderWare, giving greater flexibility to the
# programmer at the expense of portability. This should be done with caution
# however as RenderWare maintains an internal cache that will not be updated
# by external D3D8 calls.
#
# \note Calling this method will increase the internal reference count on the
# IDirect3DSurface8 interface. Failure to call IUnknown::Release when finished
# using this IDirect3DSurface8 interface results in a memory leak.
#
# \return Returns a pointer to the render target surface used for rendering or NULL
# if there is a error.
#
void *
def RwD3D8GetCurrentD3DRenderTarget():
    surface = None

    RWAPIFUNCTION(RWSTRING("RwD3D8GetCurrentD3DRenderTarget"))

    DXCHECK(IDirect3DDevice8_GetRenderTarget(_RwD3DDevice, surface))

    RWRETURN(surface)

#
# \ingroup rwengined3d8
# \ref RwD3D8SetVertexShader is used to set the vertex shader used to process
# vertices in RWD3D8.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::SetVertexShader since RenderWare can optimize
# performance using it's internal cache. See \ref d3d8cache.
#
# \param handle Handle to the vertex shader to be set. This handle is returned from
# IDirect3DDevice8::CreateVertexShader or an FVF code.
#
# \return TRUE if the vertex shader was set, FALSE otherwise
#
# \see RwD3D8CreateVertexShader
# \see RwD3D8DeleteVertexShader
# \see RwD3D8SetVertexShaderConstant
#
RwBool
def RwD3D8SetVertexShader(handle):
    RWAPIFUNCTION(RWSTRING("RwD3D8SetVertexShader"))

    if LastVertexShaderUsed != handle:
        hr: "HRESULT" = None

        hr = DXCHECK(IDirect3DDevice8_SetVertexShader (_RwD3DDevice, handle))

        if FAILED(hr):
            LastVertexShaderUsed = 0xffffffff

            RWRETURN(False)
        else:
            LastVertexShaderUsed = handle

    RWRETURN(True)

#
# \ingroup rwengined3d8
# \ref RwD3D8SetPixelShader is used to set the pixel shader used to process
# pixels in RWD3D8.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8:SetPixelShader since RenderWare can optimize
# performance using it's internal cache. See \ref d3d8cache.
#
# \param handle Handle to the pixel shader to be set. This handle is
# returned from IDirect3DDevice8::CreatePixelShader or is NULL (zero) if the
# legacy pipeline is to be used.
#
# \return TRUE if the pixel shader was set, FALSE otherwise.
#
# \see RwD3D8CreatePixelShader
# \see RwD3D8DeletePixelShader
# \see RwD3D8SetPixelShaderConstant
#
RwBool
def RwD3D8SetPixelShader(handle):
    RWAPIFUNCTION(RWSTRING("RwD3D8SetPixelShader"))

    if LastPixelShaderUsed != handle:
        hr: "HRESULT" = None

        hr = DXCHECK(IDirect3DDevice8_SetPixelShader (_RwD3DDevice, handle))

        if FAILED(hr):
            LastPixelShaderUsed = 0xffffffff

            RWRETURN(False)
        else:
            LastPixelShaderUsed = handle

    RWRETURN(True)

#
# \ingroup rwengined3d8
# \ref RwD3D8SetStreamSource binds a vertex buffer to a device data stream.
#
# This function creates an association between vertex data and a data
# stream that feeds RWD3D8 primitive processing functions.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::SetStreamSource since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
#
# \param streamNumber The stream number to set.
# \param streamData Void pointer to the LPDIRECT3DVERTEXBUFFER8 vertex
# buffer to be used as the source to the stream.
# \param stride The size of the vertex formats in the vertex buffer.
#
# \return TRUE if the stream source was set, FALSE otherwise.
#
# \see RwD3D8DynamicVertexBufferCreate
# \see RwD3D8DynamicVertexBufferDestroy
#
RwBool
def RwD3D8SetStreamSource(streamNumber, streamData, stride):
    RWAPIFUNCTION(RWSTRING("RwD3D8SetStreamSource"))

    if (LastVertexBufferUsed != streamData) or (LastVertexBufferStride != stride):
        const HRESULT status =
        IDirect3DDevice8_SetStreamSource(_RwD3DDevice, streamNumber, streamData, stride)
        hr = DXCHECK(status)

        LastVertexBufferUsed = streamData
        LastVertexBufferStride = stride

        # #if defined( RWMETRICS )
        _rwD3D8MetricsGet().numVBSwitches += 1
        # #endif

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# \ingroup rwengined3d8
# \ref RwD3D8SetIndices sets the current index array to an index buffer.
# The single set of indices is used to index all streams of vertex buffers.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::SetIndices since RenderWare can optimize
# performance using it's internal cache. See \ref d3d8cache.
#
# \param indexData Void pointer to the LPDIRECT3DINDEXBUFFER8,
# representing the index data to be set.
# \param baseVertexIndex Base value for vertex indices. This value is
# added to all indices prior to referencing vertex data, defining a starting
# position in the vertex streams.
#
# \return TRUE if the index buffer was set, FALSE otherwise.
#
# \see RwD3D8IndexBufferCreate
#
RwBool
def RwD3D8SetIndices(indexData, baseVertexIndex):
    RWAPIFUNCTION(RWSTRING("RwD3D8SetIndices"))

    if (LastIndexBufferUsed != indexData) or (LastBaseIndex != baseVertexIndex):
        const HRESULT status =
        IDirect3DDevice8_SetIndices(_RwD3DDevice, indexData, baseVertexIndex)
        hr = DXCHECK(status)

        LastIndexBufferUsed = indexData
        LastBaseIndex = baseVertexIndex

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# \ingroup rwengined3d8
# \ref RwD3D8DrawIndexedPrimitiveUP renders the specified geometric
# primitive, based on indexing into an array of vertices with data specified
# by a user memory pointer.
#
# This function is intended for use in applications that are unable to
# store their vertex data in vertex buffers. This method supports only a
# single vertex stream. The effect of this call is to use the provided
# vertex data pointer and stride for vertex stream zero.
#
# It is advised that you batch primitives when calling this function to
# maximize efficiency. Also it should be noted that the user memory pointer
# functions are slower than those that use a D3D8 vertex buffer.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::DrawIndexedPrimitiveUP since RenderWare
# can optimize performance using it's internal cache. See \ref d3d8cache.
# Note that the D3D8 API function differs from that in RWD3D8 in that the
# former requires the number of \e primitives as an argument whereas the
# latter requires the number of \e indices.
#
# \param primitiveType Member of the D3DPRIMITIVETYPE enumerated type,
# describing the type of primitive to render.
# \param minIndex Minimum vertex index, relative to zero (the start of
# \e indexData), for vertices used during this call.
# \param numVertices Number of vertices used during this call; starting
# from \e minIndex.
# \param numIndices Number of indices used during this calls.
# \param indexData User memory pointer to the index data.
# \param vertexStreamZeroData User memory pointer to the vertex data.
# \param vertexStreamZeroStride The size of each vertex, in \e bytes.
#
# \return TRUE if the primitives were rendered, FALSE otherwise.
#
# \see RwD3D8DrawPrimitiveUP
# \see RwD3D8DrawIndexedPrimitive
# \see RwD3D8DrawPrimitive
# \see RwD3D8SetVertexShader
# \see RwD3D8SetPixelShader
#
RwBool
def RwD3D8DrawIndexedPrimitiveUP(primitiveType, minIndex, numVertices, numIndices, indexData, vertexStreamZeroData, vertexStreamZeroStride):
    hr: "HRESULT" = None
    type = primitiveType
    numPrimitives: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DrawIndexedPrimitiveUP"))

    RwD3D8SetStreamSource(0, None, 0)
    RwD3D8SetIndices(None, 0)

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

        case _:
            RWASSERT(False)
        numPrimitives = 0
        break

    _rwD3D8RenderStateFlushCache()

    RWASSERT(numPrimitives <= _RwD3D8DeviceCaps.MaxPrimitiveCount)


    hr = DXCHECK(IDirect3DDevice8_DrawIndexedPrimitiveUP(_RwD3DDevice, type, minIndex, numVertices, numPrimitives, indexData, D3DFMT_INDEX16, vertexStreamZeroData, vertexStreamZeroStride))

    # #if defined( RWMETRICS )
    if SUCCEEDED(hr):
        match primitiveType:
            case D3DPT_TRIANGLELIST:
                case D3DPT_TRIANGLESTRIP:
                    case D3DPT_TRIANGLEFAN:
                        RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
            break
    # #endif /* defined( RWMETRICS ) */

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8DrawPrimitiveUP renders the specified non-indexed geometric
# primitive with data specified by a user memory pointer.
#
# This function is intended for use in applications that are unable to
# store their vertex data in vertex buffers. This method supports only
# a single vertex stream. The effect of this call is to use the provided
# vertex data pointer and stride for vertex stream zero.
#
# It is advised that you batch primitives when calling this function to
# maximize efficiency. Also it should be noted that the user memory pointer
# functions are slower than those that use a D3D8 vertex buffer.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::DrawPrimitiveUP since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
# Note that the D3D8 API function differs from that in RWD3D8 in that the
# former requires the number of \e primitives as an argument whereas the
# latter requires the number of \e vertices.
#
# \param primitiveType Member of the D3DPRIMITIVETYPE enumerated type,
# describing the type of primitive to render.
# \param numVertices Number of vertices used during this call.
# \param vertexStreamZeroData User memory pointer to the vertex data.
# \param vertexStreamZeroStride The size of each vertex, in \e bytes.
#
# \return TRUE if the primitives were rendered, FALSE otherwise.
#
# \see RwD3D8DrawIndexedPrimitiveUP
# \see RwD3D8DrawIndexedPrimitive
# \see RwD3D8DrawPrimitive
# \see RwD3D8SetVertexShader
# \see RwD3D8SetPixelShader
#
RwBool
def RwD3D8DrawPrimitiveUP(primitiveType, numVertices, vertexStreamZeroData, vertexStreamZeroStride):
    hr: "HRESULT" = None
    type = primitiveType
    numPrimitives: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DrawPrimitiveUP"))

    RwD3D8SetStreamSource(0, None, 0)
    RwD3D8SetIndices(None, 0)

    match primitiveType:
        case D3DPT_LINELIST:
            RWASSERT(numVertices > 1)
            numPrimitives = numVertices / 2
            break

        case D3DPT_LINESTRIP:
            RWASSERT(numVertices > 1)
            numPrimitives = numVertices - 1
            break

        case D3DPT_TRIANGLELIST:
            RWASSERT(numVertices > 2)
            numPrimitives = numVertices / 3
            break

        case D3DPT_TRIANGLESTRIP:
            RWASSERT(numVertices > 2)
            numPrimitives = numVertices - 2
            break

        case D3DPT_TRIANGLEFAN:
            RWASSERT(numVertices > 2)
            numPrimitives = numVertices - 2
            break

        case _:
            RWASSERT(False)
        numPrimitives = 0
        break

    _rwD3D8RenderStateFlushCache()

    hr = DXCHECK(IDirect3DDevice8_DrawPrimitiveUP(_RwD3DDevice, type, numPrimitives, vertexStreamZeroData, vertexStreamZeroStride))

    # #if defined( RWMETRICS )
    if SUCCEEDED(hr):
        match primitiveType:
            case D3DPT_TRIANGLELIST:
                case D3DPT_TRIANGLESTRIP:
                    case D3DPT_TRIANGLEFAN:
                        RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
            break
    # #endif /* defined( RWMETRICS ) */

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8DrawIndexedPrimitive renders the specified geometric primitive,
# based on indexing into an array of vertices.
#
# This function draws indexed primitives from the current set of data
# input streams.
#
# It is advised that you batch primitives when calling this function to
# maximize efficiency.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::DrawIndexedPrimitive since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
# Note that the D3D8 API function differs from that in RWD3D8 in that the
# former requires the number of \e primitives as an argument whereas the
# latter requires the number of \e indices.
#
# \param primitiveType Member of the D3DPRIMITIVETYPE enumerated type,
# describing the type of primitive to render.
# \param minIndex Minimum vertex index, relative to \e baseVertexIndex, for
# vertices used during this call. (\e baseVertexIndex is defined in
# \ref RwD3D8SetIndices.)
# \param numVertices The number of vertices used during this call starting
# from \e baseVertexIndex + \e minIndex.
# \param startIndex Location in the index array to start reading indices.
# \param numIndices Number of indices used during this call.
#
# \return TRUE if the primitives were rendered, FALSE otherwise.
#
# \see RwD3D8DrawPrimitive
# \see RwD3D8DrawPrimitiveUP
# \see RwD3D8DrawIndexedPrimitiveUP
# \see RwD3D8SetVertexShader
# \see RwD3D8SetPixelShader
# \see RwD3D8SetStreamSource
# \see RwD3D8SetIndices
#
RwBool
def RwD3D8DrawIndexedPrimitive(primitiveType, minIndex, numVertices, startIndex, numIndices):
    hr: "HRESULT" = None
    type = primitiveType
    numPrimitives: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DrawIndexedPrimitive"))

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

        case _:
            RWASSERT(False)
        numPrimitives = 0
        break

    _rwD3D8RenderStateFlushCache()

    RWASSERT(numPrimitives <= _RwD3D8DeviceCaps.MaxPrimitiveCount)


    hr = DXCHECK(IDirect3DDevice8_DrawIndexedPrimitive(_RwD3DDevice, type, minIndex, numVertices, startIndex, numPrimitives))

    # #if defined( RWMETRICS )
    if SUCCEEDED(hr):
        match primitiveType:
            case D3DPT_TRIANGLELIST:
                case D3DPT_TRIANGLESTRIP:
                    case D3DPT_TRIANGLEFAN:
                        RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
            break
    # #endif /* defined( RWMETRICS ) */

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8DrawPrimitive renders a sequence of non-indexed, geometric
# primitives of the specified type from the current set of data input
# streams.
#
# It is advised that you batch primitives when calling this function to
# maximize efficiency.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::DrawPrimitive since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
# Note that the D3D8 API function differs from that in RWD3D8 in that the
# former requires the number of \e primitives as an argument whereas the
# latter requires the number of \e vertices.
#
# \param primitiveType Member of the D3DPRIMITIVETYPE enumerated type,
# describing the type of primitive to render.
# \param startVertex Index of the first vertex to load. Beginning at
# \e startVertex the correct number of vertices will be read out of the
# current vertex buffer.
# \param numVertices The number of vertices used during this call starting
# from \e startVertex.
#
# \return TRUE if the primitives were rendered, FALSE otherwise.
#
# \see RwD3D8DrawIndexedPrimitive
# \see RwD3D8DrawPrimitiveUP
# \see RwD3D8DrawIndexedPrimitiveUP
# \see RwD3D8SetVertexShader
# \see RwD3D8SetPixelShader
# \see RwD3D8SetStreamSource
# \see RwD3D8SetIndices
#
RwBool
def RwD3D8DrawPrimitive(primitiveType, startVertex, numVertices):
    hr: "HRESULT" = None
    type = primitiveType
    numPrimitives: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DrawPrimitive"))

    match primitiveType:
        case D3DPT_POINTLIST:
            RWASSERT(numVertices >= 1)
            numPrimitives = numVertices
            break

        case D3DPT_LINELIST:
            RWASSERT(numVertices > 1)
            numPrimitives = numVertices / 2
            break

        case D3DPT_LINESTRIP:
            RWASSERT(numVertices > 1)
            numPrimitives = numVertices - 1
            break

        case D3DPT_TRIANGLELIST:
            RWASSERT(numVertices > 2)
            numPrimitives = numVertices / 3
            break

        case D3DPT_TRIANGLESTRIP:
            RWASSERT(numVertices > 2)
            numPrimitives = numVertices - 2
            break

        case D3DPT_TRIANGLEFAN:
            RWASSERT(numVertices > 2)
            numPrimitives = numVertices - 2
            break

        case _:
            RWASSERT(False)
        numPrimitives = 0
        break

    _rwD3D8RenderStateFlushCache()

    hr = DXCHECK(IDirect3DDevice8_DrawPrimitive(_RwD3DDevice, type, startVertex, numPrimitives))

    # #if defined( RWMETRICS )
    if SUCCEEDED(hr):
        match primitiveType:
            case D3DPT_TRIANGLELIST:
                case D3DPT_TRIANGLESTRIP:
                    case D3DPT_TRIANGLEFAN:
                        RWSRCGLOBAL(metrics).numProcTriangles += numPrimitives
            break
    # #endif /* defined( RWMETRICS ) */

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8SetTransform sets a transformation-related state. These states refer
# to the view, projection, texture, and world matrices in D3D8. See the D3D8 API
# documentation from Microsoft for more details.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::SetTransform since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
#
# \param state State variable that is being modified, a member of the
# D3DTRANSFORMSTATETYPE enumerated type.
# \param matrix Void pointer to a D3DMATRIX structure that modifies the
# current transformation.
#
# \return TRUE if the matrix was set, FALSE otherwise.
#
# \see RwD3D8SetTransformWorld
# \see RwD3D8GetTransform
# \see RwD3D8SetRenderState
#
RwBool
def RwD3D8SetTransform(state, matrix):
    hr: "HRESULT" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8SetTransform"))

    if matrix:
        if LastMatrixUsed[state] and D3D8MemEqual(LastMatrixUsed[state], matrix, len(D3DMATRIX)):
            RWRETURN(True)
        else:
            if not LastMatrixUsed[state]:
                LastMatrixUsed[state] =
                RwFreeListAlloc(MatrixFreeList, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)

            hr = DXCHECK(IDirect3DDevice8_SetTransform(_RwD3DDevice, state, matrix))

            memcpy(LastMatrixUsed[state], matrix, len(D3DMATRIX))

            if state == D3DTS_WORLD:
                LastWorldMatrixUsedIdentity = False
    else:
        if LastMatrixUsed[state] and D3D8MemEqual(LastMatrixUsed[state], (const RwUInt32 *) IdentityMatrix, len(D3DMATRIX)):
            RWRETURN(True)
        else:
            if not LastMatrixUsed[state]:
                LastMatrixUsed[state] =
                RwFreeListAlloc(MatrixFreeList, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)

            hr = DXCHECK(IDirect3DDevice8_SetTransform(_RwD3DDevice, state, IdentityMatrix))

            memcpy(LastMatrixUsed[state], IdentityMatrix, len(D3DMATRIX))

            if state == D3DTS_WORLD:
                LastWorldMatrixUsedIdentity = True

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8GetTransform retrieves a matrix describing a transformation
# state.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::GetTransform since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
#
# \param state State variable that is being requested, a member of the
# D3DTRANSFORMSTATETYPE enumerated type.
# \param matrix Void pointer to a D3DMATRIX structure, describing the
# returned transformation state.
#
# \see RwD3D8SetTransform
# \see RwD3D8SetTransformWorld
# \see RwD3D8SetRenderState
#
void
def RwD3D8GetTransform(state, matrix):
    RWAPIFUNCTION(RWSTRING("RwD3D8GetTransform"))
    RWASSERT(matrix != None)

    if matrix:
        if LastMatrixUsed[state]:
            memcpy(matrix, LastMatrixUsed[state], len(D3DMATRIX))
        else:
            memcpy(matrix, IdentityMatrix, len(D3DMATRIX))

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8SetTransformWorld sets the object-to-world transformation
# matrix.
#
# This function internally converts the RenderWare \ref RwMatrix to the
# equivalent D3D8 D3DMATRIX structure, and sets this as the current
# world transformation matrix.
#
# \param matrix Pointer to a \ref RwMatrix structure that modifies the
# object-to-world transformation.
#
# \return TRUE if the matrix was set, FALSE otherwise.
#
# \see RwD3D8SetTransformWorld
# \see RwD3D8GetTransform
# \see RwD3D8SetRenderState
#
RwBool
def RwD3D8SetTransformWorld(matrix):
    static D3DMATRIX d3dMatrix =
    D3DMatrixInitMacro(0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0)

    RWAPIFUNCTION(RWSTRING("RwD3D8SetTransformWorld"))

    if matrix and not rwMatrixTestFlags(matrix, rwMATRIXINTERNALIDENTITY):
        d3dMatrix.m[0][0] = matrix.right.x
        d3dMatrix.m[0][1] = matrix.right.y
        d3dMatrix.m[0][2] = matrix.right.z

        d3dMatrix.m[1][0] = matrix.up.x
        d3dMatrix.m[1][1] = matrix.up.y
        d3dMatrix.m[1][2] = matrix.up.z

        d3dMatrix.m[2][0] = matrix.at.x
        d3dMatrix.m[2][1] = matrix.at.y
        d3dMatrix.m[2][2] = matrix.at.z

        d3dMatrix.m[3][0] = matrix.pos.x
        d3dMatrix.m[3][1] = matrix.pos.y
        d3dMatrix.m[3][2] = matrix.pos.z

        RWASSERT(LastMatrixUsed[D3DTS_WORLD] != None)

        if LastWorldMatrixUsedIdentity or not D3D8MemEqual(LastMatrixUsed[D3DTS_WORLD], (const RwUInt32 *) d3dMatrix, len(D3DMATRIX)):
            hr: "HRESULT" = None

            hr = DXCHECK(IDirect3DDevice8_SetTransform (_RwD3DDevice, D3DTS_WORLD, d3dMatrix))

            memcpy(LastMatrixUsed[D3DTS_WORLD], d3dMatrix, len(D3DMATRIX))

            LastWorldMatrixUsedIdentity = False

            RWRETURN(SUCCEEDED(hr))
    else:
        if not LastWorldMatrixUsedIdentity:
            hr: "HRESULT" = None

            RWASSERT(LastMatrixUsed[D3DTS_WORLD] != None)

            hr = DXCHECK(IDirect3DDevice8_SetTransform (_RwD3DDevice, D3DTS_WORLD, IdentityMatrix))

            memcpy(LastMatrixUsed[D3DTS_WORLD], IdentityMatrix, len(D3DMATRIX))

            LastWorldMatrixUsedIdentity = True

            RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# \ingroup rwengined3d8
# \ref RwD3D8SetMaterial sets the material properties to be used in
# subsequent rendering operations.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::SetMaterial since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
#
# \param material Void pointer to a D3DMATERIAL8 structure, describing
# the material properties to set.
#
# \return TRUE if the material was set, FALSE otherwise.
#
RwBool
def RwD3D8SetMaterial(material):
    RWAPIFUNCTION(RWSTRING("RwD3D8SetMaterial"))

    if not D3D8MemEqual ((const RwUInt32 *) LastMaterial, material, len(D3DMATERIAL8)):
        hr: "HRESULT" = None

        hr =
        DXCHECK(IDirect3DDevice8_SetMaterial(_RwD3DDevice, material))

        memcpy(LastMaterial, material, len(D3DMATERIAL8))

        # #if defined( RWMETRICS )
        _rwD3D8MetricsGet().numMaterialChanges += 1
        # #endif

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# \ingroup rwengined3d8
# \ref RwD3D8SetSurfaceProperties sets the surface properties to be used in
# subsequent rendering operations.
#
# This function internally converts the RenderWare \ref RwSurfaceProperties
# to the equivalent D3D8 D3DMATERIAL8 structure, and sets this as the current
# material for subsequent rendering operations.
#
# \param color Surface base vertex color.
# \param surfaceProps Pointer to a \ref RwSurfaceProperties structure
# with the surface properties to be set.
# \param modulate TRUE if the surface properties needs to be modulated
# with the base vertex \e color.
#
# \return TRUE if the surface properties were set, FALSE otherwise.
#
RwBool
def RwD3D8SetSurfaceProperties(color, surfaceProps, modulate):
    material = [  # initializer list, now a list
        ,
        ,
        ,
        ,
        0.0 /* Power */,
        ]

    RWAPIFUNCTION(RWSTRING("RwD3D8SetSurfaceProperties"))

    if modulate and *(color) != 0xffffffff:
        diffScale: "RwReal" = None
        ambScale: "RwReal" = None

        diffScale = surfaceProps.diffuse * COLORSCALAR

        material.Diffuse.r = color.red * diffScale
        material.Diffuse.g = color.green * diffScale
        material.Diffuse.b = color.blue * diffScale
        material.Diffuse.a = color.alpha * COLORSCALAR

        ambScale = surfaceProps.ambient * COLORSCALAR

        material.Ambient.r =
        color.red * ambScale * AmbientSaturated.red
        material.Ambient.g =
        color.green * ambScale * AmbientSaturated.green
        material.Ambient.b =
        color.blue * ambScale * AmbientSaturated.blue
        material.Ambient.a = color.alpha * COLORSCALAR
    else:
        material.Diffuse.b = material.Diffuse.g =
        material.Diffuse.r = surfaceProps.diffuse

        material.Diffuse.a = 1.

        if surfaceProps.ambient != 1.:
            material.Ambient.r =
            surfaceProps.ambient * AmbientSaturated.red
            material.Ambient.g =
            surfaceProps.ambient * AmbientSaturated.green
            material.Ambient.b =
            surfaceProps.ambient * AmbientSaturated.blue
        else:
            material.Ambient.r = AmbientSaturated.red
            material.Ambient.g = AmbientSaturated.green
            material.Ambient.b = AmbientSaturated.blue

        material.Ambient.a = 1.

    if FLOATASINT(LastMaterial.Diffuse.r) != FLOATASINT(material.Diffuse.r) or FLOATASINT(LastMaterial.Diffuse.g) != FLOATASINT(material.Diffuse.g) or FLOATASINT(LastMaterial.Diffuse.b) != FLOATASINT(material.Diffuse.b) or FLOATASINT(LastMaterial.Diffuse.a) != FLOATASINT(material.Diffuse.a) or FLOATASINT(LastMaterial.Ambient.r) != FLOATASINT(material.Ambient.r) or FLOATASINT(LastMaterial.Ambient.g) != FLOATASINT(material.Ambient.g) or FLOATASINT(LastMaterial.Ambient.b) != FLOATASINT(material.Ambient.b) or FLOATASINT(LastMaterial.Ambient.a) != FLOATASINT(material.Ambient.a):
        hr: "HRESULT" = None

        hr = DXCHECK(IDirect3DDevice8_SetMaterial (_RwD3DDevice, material))

        memcpy(LastMaterial, material, len(D3DMATERIAL8))

        # #if defined( RWMETRICS )
        _rwD3D8MetricsGet().numMaterialChanges += 1
        # #endif

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# _rwD3D8CheckValidZBufferFormat
#
# On entry   : Check if the z-buffer format is valid
# : Parameter
# On exit    : TRUE on success

RwBool
_rwD3D8CheckValidZBufferFormat(RwInt32 format)
    hr: "HRESULT" = None
    adapterFormat = _RwD3D8AdapterInformation.mode.Format

    RWFUNCTION(RWSTRING("_rwD3D8CheckValidZBufferFormat"))

    hr = IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, adapterFormat, D3DUSAGE_DEPTHSTENCIL, D3DRTYPE_SURFACE, format)
    if SUCCEEDED(hr):

        hr = IDirect3D8_CheckDepthStencilMatch(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, adapterFormat, adapterFormat, format)

    RWRETURN(SUCCEEDED(hr))

#
# _rwD3D8CheckValidTextureFormat
#
# On entry   : Check if the texture format is valid
# : Parameter
# On exit    : TRUE on success

RwBool
_rwD3D8CheckValidTextureFormat(RwInt32 format)
    adapterFormat = _RwD3D8AdapterInformation.mode.Format
    hr: "HRESULT" = None

    RWFUNCTION(RWSTRING("_rwD3D8CheckValidTextureFormat"))

    hr = IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, adapterFormat, 0, D3DRTYPE_TEXTURE, format)
    RWRETURN(SUCCEEDED(hr))

#
# _rwD3D8CheckValidCameraTextureFormat
#
# On entry   : Check if the rendertarget format is valid
# : Parameter
# On exit    : TRUE on success

RwBool
_rwD3D8CheckValidCameraTextureFormat(RwInt32 format)
    hr: "HRESULT" = None
    adapterFormat = _RwD3D8AdapterInformation.mode.Format

    RWFUNCTION(RWSTRING("_rwD3D8CheckValidCameraTextureFormat"))

    hr = IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, adapterFormat, D3DUSAGE_RENDERTARGET, D3DRTYPE_TEXTURE, format)

    if SUCCEEDED(hr):
        hr = IDirect3D8_CheckDepthStencilMatch(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, adapterFormat, format, Present.AutoDepthStencilFormat)

    RWRETURN(SUCCEEDED(hr))

#
# _rwD3D8CheckValidCubeTextureFormat
#
# On entry   : Check if the texture format is valid
# : Parameter
# On exit    : TRUE on success

RwBool
_rwD3D8CheckValidCubeTextureFormat(RwInt32 format)
    adapterFormat = _RwD3D8AdapterInformation.mode.Format
    hr: "HRESULT" = None

    RWFUNCTION(RWSTRING("_rwD3D8CheckValidCubeTextureFormat"))

    hr = IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, adapterFormat, 0, D3DRTYPE_CUBETEXTURE, format)
    RWRETURN(SUCCEEDED(hr))

#
# _rwD3D8CheckValidCameraCubeTextureFormat
#
# On entry   : Check if the rendertarget format is valid
# : Parameter
# On exit    : TRUE on success

RwBool
_rwD3D8CheckValidCameraCubeTextureFormat(RwInt32 format)
    hr: "HRESULT" = None
    adapterFormat = _RwD3D8AdapterInformation.mode.Format

    RWFUNCTION(RWSTRING("_rwD3D8CheckValidCameraCubeTextureFormat"))

    hr = IDirect3D8_CheckDeviceFormat(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, adapterFormat, D3DUSAGE_RENDERTARGET, D3DRTYPE_CUBETEXTURE, format)

    if SUCCEEDED(hr):
        hr = IDirect3D8_CheckDepthStencilMatch(_RwDirect3DObject, _RwD3DAdapterIndex, _RwD3DAdapterType, adapterFormat, format, Present.AutoDepthStencilFormat)

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8SetLight assigns a set of lighting properties in the requested
# lights array index.
#
# It is advised for efficiency purposes for applications using a large number
# of lights in an array, that the whole array of lights is sent to D3D8 with
# those individual lights required enabled, rather than sending individual
# lights.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::SetLight since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
#
# \param index Zero-based index of the set of lighting properties to assign.
# If a set of lighting properties exists at this index, it is overwritten
# by the new properties specified.
# \param light Void pointer to a D3DLIGHT8 structure, containing the
# lighting-parameters to set.
#
# \return TRUE if the light was set, FALSE otherwise.
#
# \see RwD3D8GetLight
# \see RwD3D8EnableLight
#
RwBool
def RwD3D8SetLight(index, light):
    d3dLight = light
    doSet = True

    RWAPIFUNCTION(RWSTRING("RwD3D8SetLight"))

    if index >= MaxNumLights:
        n: "RwInt32" = None

        n = MaxNumLights

        MaxNumLights = index + 1
        if LightsCache != None:
            LightsCache = RwRealloc(LightsCache, MaxNumLights * len(RxD3D8Light), rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
        else:
            LightsCache = RwMalloc(MaxNumLights * len(RxD3D8Light), rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

        while True:  # was: for(; n < MaxNumLights; n++)  TODO(snake): figure out what this loop does
            LightsCache[n].enabled = False
    else:
        if _rwD3D8LightsEqual(d3dLight, &(LightsCache[index].light)):
            doSet = False

    if doSet:
        hr: "HRESULT" = None

        hr = DXCHECK(IDirect3DDevice8_SetLight (_RwD3DDevice, index, d3dLight))

        memcpy(&(LightsCache[index].light), d3dLight, len(D3DLIGHT8))

        # #if defined( RWMETRICS )
        _rwD3D8MetricsGet().numLightsChanged += 1
        # #endif

        RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# _rwD3D8ForceLight
#
# On entry   : Set a light without doing any comparasion
#
# On exit    : TRUE on success
RwBool
_rwD3D8ForceLight(RwInt32 index, const void *light)
    d3dLight = light
    hr: "HRESULT" = None

    RWFUNCTION(RWSTRING("_rwD3D8ForceLight"))

    if index >= MaxNumLights:
        n: "RwInt32" = None

        n = MaxNumLights

        MaxNumLights = index + 1

        if LightsCache != None:
            LightsCache = RwRealloc(LightsCache, MaxNumLights * len(RxD3D8Light), rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)
        else:
            LightsCache = RwMalloc(MaxNumLights * len(RxD3D8Light), rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT | rwMEMHINTFLAG_RESIZABLE)

        while True:  # was: for(; n < MaxNumLights; n++)  TODO(snake): figure out what this loop does
            LightsCache[n].enabled = False

    hr = DXCHECK(IDirect3DDevice8_SetLight (_RwD3DDevice, index, d3dLight))

    memcpy(&(LightsCache[index].light), d3dLight, len(D3DLIGHT8))

    # #if defined( RWMETRICS )
    _rwD3D8MetricsGet().numLightsChanged += 1
    # #endif

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8GetLight retrieves a set of lighting properties for the requested
# lights array index.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::GetLight since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
#
# \param index Zero-based index of the set of lighting properties to retrieve.
# \param light Void pointer to a D3DLIGHT8 structure that is filled with the
# retrieved lighting-parameter set.
#
# \see RwD3D8SetLight
# \see RwD3D8EnableLight
#
void
def RwD3D8GetLight(index, light):
    RWAPIFUNCTION(RWSTRING("RwD3D8GetLight"))

    if index < MaxNumLights:
        memcpy(light, &(LightsCache[index].light), len(D3DLIGHT8))
    else:
        memset(light, 0, len(D3DLIGHT8))

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8EnableLight enables or disables a set of lighting parameters.
#
# It is preferred that this utility function is used rather than the D3D8
# API function IDirect3DDevice8::EnableLight since RenderWare can
# optimize performance using it's internal cache. See \ref d3d8cache.
#
# \param index Zero-based index of the set of lighting properties that are
# the target of this function.
# \param enable Value that indicates if the set of lighting parameters are
# being enabled or disabled. Set this parameter to TRUE to enable lighting
# with the parameters at the specified index, or FALSE to disable it.
#
# \return TRUE if the function succeeds, FALSE otherwise.
#
# \see RwD3D8SetLight
# \see RwD3D8GetLight
#
RwBool
def RwD3D8EnableLight(index, enable):
    RWAPIFUNCTION(RWSTRING("RwD3D8EnableLight"))

    if index < MaxNumLights:
        if LightsCache[index].enabled != enable:
            hr: "HRESULT" = None

            hr = DXCHECK(IDirect3DDevice8_LightEnable (_RwD3DDevice, index, enable))

            LightsCache[index].enabled = enable

            RWRETURN(SUCCEEDED(hr))

    RWRETURN(True)

#
# _rwD3D8LightsEqual
#
# Purpose:   compares two lights
#
RwBool
_rwD3D8LightsEqual(const D3DLIGHT8 * light0, const D3DLIGHT8 * light1)
    RWFUNCTION(RWSTRING("_rwD3D8LightsEqual"))

    if light0.Type != light1.Type:
        RWRETURN(False)
    elif FLOATASINT(light0.Diffuse.r) != FLOATASINT(light1.Diffuse.r) or FLOATASINT(light0.Diffuse.g) != FLOATASINT(light1.Diffuse.g) or FLOATASINT(light0.Diffuse.b) != FLOATASINT(light1.Diffuse.b):
        RWRETURN(False)
    else:
        match light0.Type:
            case D3DLIGHT_DIRECTIONAL:
                if FLOATASINT(light0.Direction.x) != FLOATASINT(light1.Direction.x) or FLOATASINT(light0.Direction.y) != FLOATASINT(light1.Direction.y) or FLOATASINT(light0.Direction.z) != FLOATASINT(light1.Direction.z):
                    RWRETURN(False)
            break

            case D3DLIGHT_POINT:
                if FLOATASINT(light0.Position.x) != FLOATASINT(light1.Position.x) or FLOATASINT(light0.Position.y) != FLOATASINT(light1.Position.y) or FLOATASINT(light0.Position.z) != FLOATASINT(light1.Position.z):
                    RWRETURN(False)
            elif FLOATASINT(light0.Range) != FLOATASINT(light1.Range):
                RWRETURN(False)
            break

            case D3DLIGHT_SPOT:
                if FLOATASINT(light0.Position.x) != FLOATASINT(light1.Position.x) or FLOATASINT(light0.Position.y) != FLOATASINT(light1.Position.y) or FLOATASINT(light0.Position.z) != FLOATASINT(light1.Position.z):
                    RWRETURN(False)
            elif FLOATASINT(light0.Direction.x) != FLOATASINT(light1.Direction.x) or FLOATASINT(light0.Direction.y) != FLOATASINT(light1.Direction.y) or FLOATASINT(light0.Direction.z) != FLOATASINT(light1.Direction.z):
                RWRETURN(False)
            elif FLOATASINT(light0.Range) != FLOATASINT(light1.Range):
                RWRETURN(False)
            elif FLOATASINT(light0.Theta) != FLOATASINT(light1.Theta):
                RWRETURN(False)
            elif FLOATASINT(light0.Phi) != FLOATASINT(light1.Phi):
                RWRETURN(False)

            break

            case D3DLIGHT_FORCE_DWORD:
                break


    RWRETURN(True)

#
# _rwD3D8FindSimilarLight
#
# Purpose:   return the index of a similar light, 0xffffffff on failure
#
RwUInt32
_rwD3D8FindSimilarLight(const void *light)
    index: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwD3D8FindSimilarLight"))

    for index in range(0, MaxNumLights):
        if _rwD3D8LightsEqual(light, &(LightsCache[index].light)):
            break

    RWRETURN(index < MaxNumLights ? index : 0xffffffff)

#
# \ingroup rwengined3d8
# \ref RwD3D8DynamicVertexBufferCreate creates a vertex buffer of a specified
# size with each vertex of the format indicated.
#
# If an "unused" buffer already exists, of the same size and using the same vertex
# format, then this will be used in preference to constructing a new vertex buffer.
#
# Otherwise, a new vertex buffer is created. If the host video card driver
# supports hardware TnL then it will created in video memory, otherwise in system
# memory.
#
# While RWD3D8 maintains it's internal cache, vertex buffers will function at
# optimum performance.
#
# \param fvf Combination of D3D8 flexible vertex format flags describing the
# vertex format used to construct this vertex buffer.
# \param size Size of the buffer in \e bytes. This must be large enough to store
# at least one vertex of the format requested.
# \param vertexBuffer Void pointer to the LPDIRECT3DVERTEXBUFFER8 that is to be
# the vertex buffer.
#
# \return TRUE if the vertex buffer was successfully created, FALSE otherwise.
#
# \see RwD3D8DynamicVertexBufferDestroy
#
RwBool
def RwD3D8DynamicVertexBufferCreate(fvf, size, vertexBuffer):
    currentVertexBuffer: "RxD3D8DynamicVertexBuffer" = None
    freeVertexBuffer = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DynamicVertexBufferCreate"))

    currentVertexBuffer = DynamicVertexBufferList
    while currentVertexBuffer:
        next = currentVertexBuffer.next

        if not currentVertexBuffer.used:
            if currentVertexBuffer.fvf == fvf and currentVertexBuffer.size == size:
                break
            elif freeVertexBuffer == None or freeVertexBuffer.size < currentVertexBuffer.size:
                freeVertexBuffer = currentVertexBuffer

        currentVertexBuffer = next

    if currentVertexBuffer:
        currentVertexBuffer.used = True

        *vertexBuffer = currentVertexBuffer.vertexBuffer

        currentVertexBuffer.variableAddress =
        vertexBuffer
    else:
        d3dPool: "D3DPOOL" = None

        # Destroy a free vertex buffer to make room for the new one
        if freeVertexBuffer:
            IDirect3DVertexBuffer8_Release(freeVertexBuffer.vertexBuffer)
            freeVertexBuffer.vertexBuffer = None

            currentVertexBuffer = freeVertexBuffer

            # #if defined(RWDEBUG)
            NumDynamicVertexBuffer -= 1
            # #endif /* defined(RWDEBUG) */
        else:
            # Create a new item
            currentVertexBuffer = (RxD3D8DynamicVertexBuffer *)
            RwFreeListAlloc(DynamicVertexBufferFreeList, rwID_DRIVERMODULE | rwMEMHINTDUR_GLOBAL)

            # Add it to the beginnig of the list
            currentVertexBuffer.next = DynamicVertexBufferList

            DynamicVertexBufferList = currentVertexBuffer

        if _RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT:
            d3dPool = D3DPOOL_DEFAULT
        else:
            d3dPool = D3DPOOL_SYSTEMMEM

        if D3D_OK != DXCHECK(IDirect3DDevice8_CreateVertexBuffer (_RwD3DDevice, size, D3DUSAGE_WRITEONLY | D3DUSAGE_DYNAMIC, fvf, d3dPool, (vertexBuffer))):
            RWRETURN(False)

        # Fill item info
        currentVertexBuffer.fvf = fvf
        currentVertexBuffer.size = size
        currentVertexBuffer.used = True
        currentVertexBuffer.vertexBuffer =
        ((LPDIRECT3DVERTEXBUFFER8) *vertexBuffer)
        currentVertexBuffer.variableAddress =
        (vertexBuffer)

        # #if defined(RWDEBUG)
        NumDynamicVertexBuffer += 1
        # #endif /* defined(RWDEBUG) */

    RWRETURN(True)

#
# \ingroup rwengined3d8
# \ref RwD3D8DynamicVertexBufferDestroy destroys a previously created vertex buffer.
#
# To be precise, the vertex buffer is not deallocated from memory, but is instead
# declared to be "unused", and may therefore be reused by a future call to
# \ref RwD3D8DynamicVertexBufferCreate should the size and vertex formats requested
# coincide.
#
# \param vertexBuffer Void pointer to the vertex buffer to destroy.
#
# \see RwD3D8DynamicVertexBufferCreate
#
void
def RwD3D8DynamicVertexBufferDestroy(vertexBuffer):
    currentVertexBuffer: "RxD3D8DynamicVertexBuffer" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DynamicVertexBufferDestroy"))

    currentVertexBuffer = DynamicVertexBufferList
    while currentVertexBuffer:
        next = currentVertexBuffer.next

        if currentVertexBuffer.vertexBuffer == (vertexBuffer):
            break

        currentVertexBuffer = next

    if currentVertexBuffer:
        currentVertexBuffer.used = False

        currentVertexBuffer.variableAddress = None

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8IndexBufferCreate creates a 16-bit index buffer that is write-only and managed
# by D3D8.
#
# Index buffers created using this function are \e not managed by RWD3D8, unlike dynamic vertex
# buffers.
#
# \param numIndices Number of indices to create in the buffer.
# \param indexBuffer Void pointer to the LPDIRECT3DINDEXBUFFER8 structure that is
# to be the index buffer.
#
# \return TRUE if the index buffer was successfully created, FALSE otherwise.
#
# \see RwD3D8DynamicVertexBufferCreate
# \see RwD3D8DynamicVertexBufferDestroy
#
RwBool
def RwD3D8IndexBufferCreate(numIndices, indexBuffer):
    hr = D3D_OK

    RWAPIFUNCTION(RWSTRING("RwD3D8IndexBufferCreate"))
    RWASSERT(indexBuffer)

    hr = DXCHECK(IDirect3DDevice8_CreateIndexBuffer(_RwD3DDevice, numIndices * len(RwUInt16), D3DUSAGE_WRITEONLY, D3DFMT_INDEX16, D3DPOOL_MANAGED, indexBuffer))

    RWRETURN(SUCCEEDED(hr))

RwBool
_rwD3D8IndexBuffer32bitsCreate(RwUInt32 numIndices, void **indexBuffer)
    hr: "HRESULT" = None

    RWFUNCTION(RWSTRING("_rwD3D8IndexBuffer32bitsCreate"))
    RWASSERT(indexBuffer)

    hr = DXCHECK(IDirect3DDevice8_CreateIndexBuffer(_RwD3DDevice, numIndices * len(RwUInt32), D3DUSAGE_WRITEONLY, D3DFMT_INDEX32, D3DPOOL_MANAGED, indexBuffer))

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8CreateVertexShader creates a vertex shader and if created
# successfully sets that shader as the current shader.
#
# A vertex shader is defined by two token arrays that specify the
# declaration and function of the shader. The token arrays are composed
# of single or multiple DWORD tokens terminated by a special 0xFFFFFFFF
# token value.
#
# The shader declaration defines the static external interface of the
# shader, including binding of stream data to vertex register inputs
# and values loaded into the shader constant memory. The shader function
# defines the operation of the shader as an array of instructions that
# are executed in order for each vertex processed during the time the
# shader is bound to a device. Shaders created without a function array
# apply the fixed function vertex processing when that shader is current.
#
# \param declaration Pointer to the vertex shader declaration token
# array. This parameter defines the inputs to the shader, including how
# the vertex elements within the input data streams are used by the shader.
# \param function Pointer to the vertex shader function token array.
# This parameter defines the operations to apply to each vertex. If this
# parameter is set to NULL, a shader is created for the fixed-function
# pipeline and the parameter declaration indicated by \e declaration is
# made current and available to be set in a subsequent call to
# \ref RwD3D8SetVertexShader as long as a handle pointer is provided.
# \param handle Pointer to the returned vertex shader handle. This value
# cannot be set as NULL.
# \param usage Usage controls for the vertex shader. The following flag
# can be set:
# \li D3DUSAGE_SOFTWAREPROCESSING - Set to indicate that the vertex shader
# is to be used with software vertex processing. The
# D3DUSAGE_SOFTWAREPROCESSING flag must be set for vertex shaders used
# when the D3DRS_SOFTWAREVERTEXPROCESSING member of the D3DRENDERSTATETYPE
# enumerated type is TRUE, and removed for vertex shaders used when
# D3DRS_SOFTWAREVERTEXPROCESSING is FALSE.
#
# \return TRUE if the vertex shader was created successfully, FALSE otherwise.
#
# \see RwD3D8DeleteVertexShader
# \see RwD3D8SetVertexShader
# \see RwD3D8SetVertexShaderConstant
#
RwBool
def RwD3D8CreateVertexShader(declaration, function, handle, usage):
    hr = D3D_OK

    RWAPIFUNCTION(RWSTRING("RwD3D8CreateVertexShader"))

    hr = DXCHECK(IDirect3DDevice8_CreateVertexShader(_RwD3DDevice, declaration, function, handle, usage))

    if SUCCEEDED(hr):
        newVertexShader: "_rxD3D8VertexShader" = None

        # Force to reset any vertex shader again
        LastVertexShaderUsed = 0xffffffff

        # Add it to the list
        if VertexShaderFreeList == None:
            VertexShaderFreeList = RwFreeListCreate(len(_rxD3D8VertexShader), 50, 4, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT); /* ~1024 Bytes */

        newVertexShader =
        RwFreeListAlloc(VertexShaderFreeList, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)

        newVertexShader.declaration = declaration
        newVertexShader.function = function
        newVertexShader.handle = handle
        newVertexShader.usage = usage
        newVertexShader.next = VertexShaderList

        VertexShaderList = newVertexShader

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8DeleteVertexShader deletes the vertex shader referred to by
# the specified handle and frees up the associated resources.
#
# \param handle Vertex shader handle, identifying the vertex shader
# to be deleted.
#
# \see RwD3D8CreateVertexShader
# \see RwD3D8SetVertexShader
# \see RwD3D8SetVertexShaderConstant
#
void
def RwD3D8DeleteVertexShader(handle):
    previous: "_rxD3D8VertexShader" = None
    current: "_rxD3D8VertexShader" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DeleteVertexShader"))

    DXCHECK(IDirect3DDevice8_DeleteVertexShader(_RwD3DDevice, handle))

    # remove it from the list
    previous = None
    current = VertexShaderList
    while current != None:
        if current.handle != None and *(current.handle) == handle:
            break

        previous = current
        current = current.next

    if current != None:
        if current == VertexShaderList:
            VertexShaderList = VertexShaderList.next
        else:
            RWASSERT(previous != None)

            previous.next = current.next

        RwFreeListFree(VertexShaderFreeList, current)

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8SetVertexShaderConstant sets values in the vertex constant array.
#
# This is the method used to load the constant registers of the vertex shader
# assembler. When loading transformation matrices, the application should
# transpose them row/column and load them into consecutive constant registers.
#
# \param registerAddress Register address at which to start loading data into
# the vertex constant array.
# \param constantData Pointer to the data block holding the values to load
# into the vertex constant array. The size of the data block is
# (ConstantCount * 4 * sizeof(float)) bytes.
# \param constantCount Number of constants to load into the vertex constant
# array. Each constant is comprised of four floating-point values.
#
# \return TRUE if the vertex shader constant was set, FALSE otherwise.
#
# \see RwD3D8CreateVertexShader
# \see RwD3D8DeleteVertexShader
# \see RwD3D8SetVertexShader
#
RwBool
def RwD3D8SetVertexShaderConstant(registerAddress, constantData, constantCount):
    hr = D3D_OK

    RWAPIFUNCTION(RWSTRING("RwD3D8SetVertexShaderConstant"))

    hr = DXCHECK(IDirect3DDevice8_SetVertexShaderConstant(_RwD3DDevice, registerAddress, constantData, constantCount))

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8CreatePixelShader creates a pixel shader.
#
# \param function Pointer to the pixel shader function token array,
# specifying the blending operations. This value cannot be NULL.
# \param handle Pointer to the returned pixel shader handle.
#
# \return TRUE if the pixel shader was created successfully, FALSE otherwise.
#
# \see RwD3D8DeletePixelShader
# \see RwD3D8SetPixelShader
# \see RwD3D8SetPixelShaderConstant
#
RwBool
def RwD3D8CreatePixelShader(function, handle):
    hr = D3D_OK

    RWAPIFUNCTION(RWSTRING("RwD3D8CreatePixelShader"))

    hr = DXCHECK(IDirect3DDevice8_CreatePixelShader(_RwD3DDevice, function, handle))

    if SUCCEEDED(hr):
        newPixelShader: "_rxD3D8PixelShader" = None

        # Add it to the list
        if PixelShaderFreeList == None:
            PixelShaderFreeList = RwFreeListCreate(len(_rxD3D8PixelShader), 40, 4, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT); /* ~512 Bytes */

        newPixelShader =
        RwFreeListAlloc(PixelShaderFreeList, rwID_DRIVERMODULE | rwMEMHINTDUR_EVENT)

        newPixelShader.function = function
        newPixelShader.handle = handle
        newPixelShader.next = PixelShaderList

        PixelShaderList = newPixelShader

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8DeletePixelShader deletes the pixel shader referred
# to by the specified handle.
#
# \param handle Pixel shader handle, identifying the pixel shader
# to be deleted.
#
# \see RwD3D8CreatePixelShader
# \see RwD3D8SetPixelShader
# \see RwD3D8SetPixelShaderConstant
#
void
def RwD3D8DeletePixelShader(handle):
    previous: "_rxD3D8PixelShader" = None
    current: "_rxD3D8PixelShader" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DeletePixelShader"))

    DXCHECK(IDirect3DDevice8_DeletePixelShader(_RwD3DDevice, handle))

    # remove it from the list
    previous = None
    current = PixelShaderList
    while current != None:
        if current.handle != None and *(current.handle) == handle:
            break

        previous = current
        current = current.next

    if current != None:
        if current == PixelShaderList:
            PixelShaderList = PixelShaderList.next
        else:
            RWASSERT(previous != None)

            previous.next = current.next

        RwFreeListFree(PixelShaderFreeList, current)

    RWRETURNVOID()

#
# \ingroup rwengined3d8
# \ref RwD3D8SetPixelShaderConstant sets the values in the pixel constant
# array.
#
# This is the method used to load the constant registers of the pixel
# shader assembler.
#
# \param registerAddress Register address at which to start loading data into
# the pixel constant array.
# \param constantData Pointer to the data block holding the values to load
# into the pixel constant array. The size of the data block is
# (ConstantCount * 4 * sizeof(float)) bytes.
# \param constantCount Number of constants to load into the pixel constant
# array. Each constant is comprised of four floating-point values.
#
# \return TRUE if the pixel shader constant was set, FALSE otherwise.
#
# \see RwD3D8CreatePixelShader
# \see RwD3D8DeletePixelShader
# \see RwD3D8SetPixelShader
#
RwBool
def RwD3D8SetPixelShaderConstant(registerAddress, constantData, constantCount):
    hr = D3D_OK

    RWAPIFUNCTION(RWSTRING("RwD3D8SetPixelShaderConstant"))

    hr = DXCHECK(IDirect3DDevice8_SetPixelShaderConstant(_RwD3DDevice, registerAddress, constantData, constantCount))

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8GetCaps return a const void pointer to a D3DCAPS8
# structure for the current active device.
#
# Use this function in preference to obtaining the current D3D8
# device since it will maintain RWD3D8's internal cache.
#
# The capabilities of the video card associated with the D3D8
# device can be queried through the pointer to the structure returned
# from this function. See the D3D8 API documentation for more
# information.
#
# \return Void pointer to the D3DCAPS8 structure containing the
# relevant capability information.
#
# \see RwD3D8GetCurrentD3DDevice
#
const void *
def RwD3D8GetCaps():
    RWAPIFUNCTION(RWSTRING("RwD3D8GetCaps"))

    RWRETURN(_RwD3D8DeviceCaps)

#
# \ingroup rwcamerad3d8
# \ref RwD3D8CameraIsSphereFullyInsideFrustum can be used to determine
# whether a sphere lies entirely within a camera's frustum.
#
# This function is similar to \ref RwCameraFrustumTestSphere but is faster
# since it will only test whether the sphere is \e fully inside the frustum.
#
# \param camera Pointer to the camera with the frustum to be tested against.
# \param sphere Pointer to the sphere that is to be tested.
#
# \return Returns TRUE if the sphere is fully inside the frustum, FALSE
# otherwise.
#
# \see RwCameraFrustumTestSphere
#
RwBool
def RwD3D8CameraIsSphereFullyInsideFrustum(camera, sphere):
    Camera = camera
    Sphere = sphere
    frustumPlane: "RwFrustumPlane" = None
    numPlanes: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8CameraIsSphereFullyInsideFrustum"))
    RWASSERT(camera)
    RWASSERTISTYPE(camera, rwCAMERA)
    RWASSERT(sphere)

    # Is it really visible
    frustumPlane = Camera.frustumPlanes
    numPlanes = 6
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        dot: "RwReal" = None

        dot = RwV3dDotProductMacro(Sphere.center, frustumPlane.plane.normal)

        dot -= frustumPlane.plane.distance

        if dot > (-Sphere.radius):
            # Crosses the boundary, so not fully inside
            RWRETURN(False)

        # Next plane
        frustumPlane += 1
    while numPlanes -= 1:

        # Inside all the planes
        RWRETURN(True)

#
# \ingroup rwcamerad3d8
# \ref RwD3D8CameraIsBBoxFullyInsideFrustum can be used to determine
# whether a bounding box lies entirely within a camera's frustum.
#
# \param camera Pointer to the camera with the frustum to be tested against.
# \param boundingBox Pointer to the bounding box that is to be tested.
#
# \return Returns TRUE if the bounding box is fully inside the frustum, FALSE
# otherwise.
#
# \see RwD3D8CameraIsSphereFullyInsideFrustum
#
RwBool
def RwD3D8CameraIsBBoxFullyInsideFrustum(camera, boundingBox):
    Camera = camera
    frustumPlane: "RwFrustumPlane" = None
    numPlanes: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8CameraIsBBoxFullyInsideFrustum"))
    RWASSERT(camera)
    RWASSERTISTYPE(camera, rwCAMERA)
    RWASSERT(boundingBox)

    frustumPlane = Camera.frustumPlanes
    numPlanes = 6
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        vCorner: "RwV3d" = None
        distance: "RwReal" = None

        # Check against plane
        vCorner.x =
        (boundingBox)[1 - frustumPlane.closestX].x
        vCorner.y =
        (boundingBox)[1 - frustumPlane.closestY].y
        vCorner.z =
        (boundingBox)[1 - frustumPlane.closestZ].z

        distance =
        RwV3dDotProduct(vCorner, frustumPlane.plane.normal)

        # We only need to detect a boundary case.
        if distance > frustumPlane.plane.distance:
            # Crosses the boundary, so not fully inside
            RWRETURN(False)

            break

        # Next plane
        frustumPlane += 1
    while numPlanes -= 1:

        # Inside all the planes
        RWRETURN(True)

#
# \ingroup rwengined3d8
# \ref RwD3D8DynamicVertexBufferLock locks an available section of an internally
# managed dynamic vertex buffer ready for use by an application. The vertex format size
# and number of vertices required defines the size of the section in the vertex buffer.
# Pointers to the vertex buffer and the start of the vertex data are returned through
# \e vertexBufferOut and \e vertexDataOut, respectively. The base index of the vertex
# data block in the vertex buffer is also returned in \e baseIndexOut.
#
# \warning It is advisable \e not to use any D3D8 functions on \e vertexBufferOut since this
# will interfere with the internal management of the vertex buffers resulting in
# undefined behavior from RWD3D8.
#
# \note The vertex buffer manager running on these internally defined vertex buffers
# is different from that which manages user-created vertex buffers with
# \ref RwD3D8DynamicVertexBufferCreate and \ref RwD3D8DynamicVertexBufferDestroy.
#
# \param vertexSize Size of the vertex format to use in the vertex buffer, in bytes.
# \param numVertex Number of vertices of the desired format to use in the vertex buffer.
# \param vertexBufferOut Void pointer to the locked vertex buffer.
# \param vertexDataOut Void pointer to the available vertex data block.
# \param baseIndexOut Base index to the available vertex data block.
#
# \return TRUE upon successfully locking a vertex buffer, FALSE otherwise.
#
# \see RwD3D8DynamicVertexBufferCreate
# \see RwD3D8DynamicVertexBufferDestroy
# \see RwD3D8DynamicVertexBufferUnlock
#
RwBool
def RwD3D8DynamicVertexBufferLock(vertexSize, numVertex, vertexBufferOut, vertexDataOut, baseIndexOut):
    size: "RwUInt32" = None
    offsetAligned: "RwUInt32" = None
    nextOffsetAligned: "RwUInt32" = None
    hr: "HRESULT" = None

    RWAPIFUNCTION(RWSTRING("RwD3D8DynamicVertexBufferLock"))
    RWASSERT(vertexBufferOut)
    RWASSERT(vertexDataOut)
    RWASSERT(baseIndexOut)

    size = numVertex * vertexSize

    if _RwD3D8DeviceCaps.DevCaps & D3DDEVCAPS_HWTRANSFORMANDLIGHT:
        offsetAligned =
        ((OffSetDynamicVertexBufferManager[CurrentDynamicVertexBufferManager] + (vertexSize - 1)) / vertexSize) *
        vertexSize

        nextOffsetAligned = (offsetAligned + size)

        if nextOffsetAligned > SizeDynamicVertexBufferManager[CurrentDynamicVertexBufferManager]:
            n: "RwUInt32" = None

            # Find if there is a VB with empty space
            for n in range(0, MAX_DYNAMIC_VERTEX_BUFFER_MANAGER):
                if n != CurrentDynamicVertexBufferManager:
                    offsetAligned =
                    ((OffSetDynamicVertexBufferManager[n] + (vertexSize - 1)) / vertexSize) * vertexSize

                    nextOffsetAligned = (offsetAligned + size)

                    if nextOffsetAligned <= SizeDynamicVertexBufferManager[n]:
                        CurrentDynamicVertexBufferManager = n
                        break

            if n >= MAX_DYNAMIC_VERTEX_BUFFER_MANAGER:
                CurrentDynamicVertexBufferManager += 1

                if CurrentDynamicVertexBufferManager >= MAX_DYNAMIC_VERTEX_BUFFER_MANAGER:
                    CurrentDynamicVertexBufferManager = 0

                offsetAligned = 0

                nextOffsetAligned = size
    else:
        offsetAligned = 0

        nextOffsetAligned = size

    # Check if we need a greater vb
    if size > SizeDynamicVertexBufferManager[CurrentDynamicVertexBufferManager]:
        RwD3D8DynamicVertexBufferDestroy(DynamicVertexBufferManager[CurrentDynamicVertexBufferManager])

        SizeDynamicVertexBufferManager[CurrentDynamicVertexBufferManager] = size

        RwD3D8DynamicVertexBufferCreate(0, size, (void **) &(DynamicVertexBufferManager[CurrentDynamicVertexBufferManager]))

    if offsetAligned == 0:
        hr = IDirect3DVertexBuffer8_Lock(DynamicVertexBufferManager[CurrentDynamicVertexBufferManager], 0, size, vertexDataOut, D3DLOCK_DISCARD | D3DLOCK_NOSYSLOCK)

        OffSetDynamicVertexBufferManager[CurrentDynamicVertexBufferManager] = size

        *baseIndexOut = 0
    else:
        hr = IDirect3DVertexBuffer8_Lock(DynamicVertexBufferManager[CurrentDynamicVertexBufferManager], offsetAligned, size, vertexDataOut, D3DLOCK_NOOVERWRITE | D3DLOCK_NOSYSLOCK)

        OffSetDynamicVertexBufferManager[CurrentDynamicVertexBufferManager] = nextOffsetAligned

        *baseIndexOut = offsetAligned / vertexSize

    *vertexBufferOut =
    DynamicVertexBufferManager[CurrentDynamicVertexBufferManager]

    RWRETURN(SUCCEEDED(hr))

#
# \ingroup rwengined3d8
# \ref RwD3D8DynamicVertexBufferUnlock unlocks a previously locked internally
# managed vertex buffer that was provided through \ref RwD3D8DynamicVertexBufferLock.
#
# \note The vertex buffer manager running on these internally defined vertex buffers
# is different from that which manages user-created vertex buffers with
# \ref RwD3D8DynamicVertexBufferCreate and \ref RwD3D8DynamicVertexBufferDestroy.
#
# \param vertexBufferIn Void pointer to the vertex buffer to unlock.
#
# \return TRUE upon successfully unlocking the vertex buffer, FALSE otherwise.
#
# \see RwD3D8DynamicVertexBufferCreate
# \see RwD3D8DynamicVertexBufferDestroy
# \see RwD3D8DynamicVertexBufferLock
#
RwBool
def RwD3D8DynamicVertexBufferUnlock(vertexBufferIn):
    RWAPIFUNCTION(RWSTRING("RwD3D8DynamicVertexBufferUnlock"))

    RWRETURN(SUCCEEDED (IDirect3DVertexBuffer8_Unlock (vertexBufferIn)))

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))

#
# _rwIntelMMXsupported
#
# return TRUE if the CPU supports MMX instructions
RwBool
_rwIntelMMXsupported(void)
    RWFUNCTION(RWSTRING("_rwIntelMMXsupported"))

    RWRETURN(_rwD3D8CPUSupportsMMX)

#
# _rwIntelSSEsupported
#
# return TRUE if the CPU supports SSE instructions
RwBool
_rwIntelSSEsupported(void)
    RWFUNCTION(RWSTRING("_rwIntelSSEsupported"))

    RWRETURN(_rwD3D8CPUSupportsSSE)

#
# _rwIntelSSE2supported
#
# return TRUE if the CPU supports SSE2 instructions
RwBool
_rwIntelSSE2supported(void)
    RWFUNCTION(RWSTRING("_rwIntelSSE2supported"))

    RWRETURN(_rwD3D8CPUSupportsSSE2)

#
# _rwAMD3DNowSupported
#
# return TRUE if the CPU supports 3DNow instructions
RwBool
_rwAMD3DNowSupported(void)
    RWFUNCTION(RWSTRING("_rwAMD3DNowSupported"))

    RWRETURN(_rwD3D8CPUSupports3DNow)

# #endif /* (defined(RWDEBUG) || defined(RWSUPPRESSINLINE)) */
