# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/d3d9/drvfns.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/d3d9/drvfns.h` (599 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : drvfns.h (xbox)                                               *
# *
# Purpose : Driver functionality                                          *
# *

# #ifndef DRVFNS_H  (preprocessor? i barely know her)
DRVFNS_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from batextur import *  # noqa: F403 (it is fine)
from d3d9dxttex import *  # noqa: F403 (it is fine)

# RWPUBLIC

RWD3D9_MAX_TEXTURE_STAGES = 8

RWD3D9_MAX_VERTEX_STREAMS = 2

RxD3D9VertexStream = struct RxD3D9VertexStream
#
# \ingroup worldextensionsd3d9
# \struct RxD3D9VertexStream
# This structure contains D3D9 resource specific components.
@dataclass  # was a struct
class RxD3D9VertexStream:
    self.vertexBuffer: "void" = None
    /**< Vertex buffer */
    self.offset: "RwUInt32" = None
    /**< Offset in bytes since the beginning
    of the Vertex buffer */
    self.stride: "RwUInt32" = None
    /**< Size of the components in bytes */
    self.geometryFlags: "RwUInt16" = None
    /**< Geometry locked flags */
    self.managed: "RwUInt8" = None
    /**< Created by the Vertex Buffer Manager */
    self.dynamicLock: "RwUInt8" = None
    /**< Using RwD3D9DynamicVertexBufferLock */

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */

    #
    # Function prototypes

    # 
    # API
    # 

    # Reports on whether D3D9 can render S3TC textures
    RwBool: "extern" = None
    RwD3D9DeviceSupportsDXTTexture(void)

    # Get handle to D3D9 device - useful for setting D3D9 renderstate
    extern void *
    RwD3D9GetCurrentD3DDevice(void)

    # Get maximun number of multisampling levels
    RwUInt32: "extern" = None
    RwD3D9EngineGetMaxMultiSamplingLevels(void)

    # Set number of multisampling levels
    void: "extern" = None
    RwD3D9EngineSetMultiSamplingLevels(RwUInt32 numLevels)

    # Set maximun full screen refresh rate
    void: "extern" = None
    RwD3D9EngineSetRefreshRate(RwUInt32 refreshRate)

    # Create the Direct3D device as multithread safe
    void: "extern" = None
    RwD3D9EngineSetMultiThreadSafe(RwBool enable)

    # Create the Direct3D device to use software vertex processing
    void: "extern" = None
    RwD3D9EngineSetSoftwareVertexProcessing(RwBool enable)

    #@{ Jaewon 20040917
    # Set the default modulation factor of texture color operations
    void: "extern" = None
    RwD3D9EngineSetTextureOpModulationFactor(RwInt32 factor)
    #@} Jaewon

    # Create the Direct3D device to support GDI dialog boxes on fullscreen
    void: "extern" = None
    RwD3D9EngineSetFullScreenDialogBoxMode(RwBool enable)

    # Get handle to D3D9 rendering surface - useful for advanced blit ops
    extern void *
    RwD3D9GetCurrentD3DRenderTarget(RwUInt32 index)

    RwBool: "extern" = None
    RwD3D9SetRenderTarget(RwUInt32 index, RwRaster *raster)

    # Change the video mode after RwEngineStart
    RwBool: "extern" = None
    RwD3D9ChangeVideoMode(RwInt32 modeIndex)

    # Change multisampling levels after RwEngineStart
    RwBool: "extern" = None
    RwD3D9ChangeMultiSamplingLevels(RwUInt32 numLevels)

    # Atach a window to a camera
    RwBool: "extern" = None
    RwD3D9CameraAttachWindow(void *camera, void *hwnd)

    # Immediate mode rendering
    void: "extern" = None
    RwD3D9SetStreamSource(RwUInt32 streamNumber, void *streamData, RwUInt32 offset, RwUInt32 stride)

    # Draw Primitive functions
    # #if (!defined(RWDEBUG) && !defined(RWSUPPRESSINLINE) && !defined(RWMETRICS))

    # #ifdef _D3D9_H_

    _RwD3DDevice: "LPDIRECT3DDEVICE9" = None

    _rwD3D9LastFVFUsed: "RwUInt32" = None
    _rwD3D9LastVertexDeclarationUsed: "void" = None
    _rwD3D9LastVertexShaderUsed: "void" = None
    _rwD3D9LastPixelShaderUsed: "void" = None
    _rwD3D9LastIndexBufferUsed: "void" = None

    # need to be call before any Draw Primitive
    void: "extern" = None
    _rwD3D9RenderStateFlushCache(void)

    _rwD3D9DrawIndexedPrimitiveUPMacro = (primitiveType,
    minIndex, \
    numVertices, \
    primitiveCount, \
    indexData, \
    vertexStreamZeroData, \
    vertexStreamZeroStride) \
    { \
    RwD3D9SetStreamSource(0, None, 0, 0); \
    RwD3D9SetIndices(None); \
    _rwD3D9RenderStateFlushCache(); \
    IDirect3DDevice9_DrawIndexedPrimitiveUP(_RwD3DDevice, \ primitiveType, \ minIndex, \ numVertices, \ primitiveCount, \ indexData, \ D3DFMT_INDEX16, \ vertexStreamZeroData, \ vertexStreamZeroStride);\

_rwD3D9DrawPrimitiveUPMacro = (primitiveType,
primitiveCount, \
vertexStreamZeroData, \
vertexStreamZeroStride) \
{ \
RwD3D9SetStreamSource(0, None, 0, 0); \
_rwD3D9RenderStateFlushCache(); \
IDirect3DDevice9_DrawPrimitiveUP(_RwD3DDevice, \ primitiveType, \ primitiveCount, \ vertexStreamZeroData, \ vertexStreamZeroStride); \

_rwD3D9DrawIndexedPrimitiveMacro = (primitiveType,
baseVertexIndex, \
minIndex, \
numVertices, \
startIndex, \
primitiveCount) \
{ \
_rwD3D9RenderStateFlushCache(); \
IDirect3DDevice9_DrawIndexedPrimitive(_RwD3DDevice, \ primitiveType, \ baseVertexIndex, \ minIndex, \ numVertices, \ startIndex, \ primitiveCount); \

_rwD3D9DrawPrimitiveMacro = (primitiveType,
startVertex, \
primitiveCount) \
{ \
_rwD3D9RenderStateFlushCache(); \
IDirect3DDevice9_DrawPrimitive(_RwD3DDevice, \ primitiveType, \ startVertex, \ primitiveCount); \


_rwD3D9SetVertexShaderConstantMacro = (registerAddress,
constantData, \
constantCount) \
{ \
IDirect3DDevice9_SetVertexShaderConstantF(_RwD3DDevice, \ registerAddress, \ (constantData), \ constantCount); \

_rwD3D9SetPixelShaderConstantMacro = (registerAddress,
constantData, \
constantCount) \
{ \
IDirect3DDevice9_SetPixelShaderConstantF(_RwD3DDevice, \ registerAddress, \ (constantData), \ constantCount); \

_rwD3D9SetFVFMacro = lambda _fvf: None
{ \
if _rwD3D9LastFVFUsed != (_fvf):
    \
{ \
_rwD3D9LastFVFUsed = _fvf
\
_rwD3D9LastVertexDeclarationUsed = (void *)0xffffffff; \
IDirect3DDevice9_SetFVF(_RwD3DDevice, _fvf); \
\


_rwD3D9SetVertexDeclarationMacro = lambda _vertexDeclaration: None
{ \
if _rwD3D9LastVertexDeclarationUsed != (_vertexDeclaration):
    \
{ \
_rwD3D9LastVertexDeclarationUsed = _vertexDeclaration
\
_rwD3D9LastFVFUsed = 0xffffffff
\
IDirect3DDevice9_SetVertexDeclaration(_RwD3DDevice, _vertexDeclaration); \
\

_rwD3D9SetVertexShaderMacro = lambda _shader: None
{ \
if _rwD3D9LastVertexShaderUsed != (_shader):
    \
{ \
_rwD3D9LastVertexShaderUsed = _shader
\
IDirect3DDevice9_SetVertexShader(_RwD3DDevice, _shader); \
\

_rwD3D9SetPixelShaderMacro = lambda _shader: None
{ \
if _rwD3D9LastPixelShaderUsed != (_shader):
    \
{ \
_rwD3D9LastPixelShaderUsed = _shader
\
IDirect3DDevice9_SetPixelShader(_RwD3DDevice, _shader); \
\

_rwD3D9SetIndicesMacro = lambda _indexBuffer: None
{ \
if _rwD3D9LastIndexBufferUsed != (_indexBuffer):
    \
{ \
_rwD3D9LastIndexBufferUsed = _indexBuffer
\
IDirect3DDevice9_SetIndices(_RwD3DDevice, _indexBuffer); \
\

# #endif  /* _D3D9_H_ */

# #endif  /* (!defined(RWDEBUG) && !defined(RWSUPPRESSINLINE) && !defined(RWMETRICS)) */

void: "extern" = None
_rwD3D9DrawIndexedPrimitiveUP(RwUInt32 primitiveType, RwUInt32 minIndex, RwUInt32 numVertices, RwUInt32 primitiveCount, const void *indexData, const void *vertexStreamZeroData, RwUInt32 VertexStreamZeroStride)

void: "extern" = None
_rwD3D9DrawPrimitiveUP(RwUInt32 primitiveType, RwUInt32 primitiveCount, const void *vertexStreamZeroData, RwUInt32 VertexStreamZeroStride)

void: "extern" = None
_rwD3D9DrawIndexedPrimitive(RwUInt32 primitiveType, RwInt32 baseVertexIndex, RwUInt32 minIndex, RwUInt32 numVertices, RwUInt32 startIndex, RwUInt32 primitiveCount)

void: "extern" = None
_rwD3D9DrawPrimitive(RwUInt32 primitiveType, RwUInt32 startVertex, RwUInt32 primitiveCount)

void: "extern" = None
_rwD3D9SetVertexShaderConstant(RwUInt32 registerAddress, const void *constantData, RwUInt32 constantCount)

void: "extern" = None
_rwD3D9SetPixelShaderConstant(RwUInt32 registerAddress, const void *constantData, RwUInt32 constantCount)

void: "extern" = None
_rwD3D9SetFVF(RwUInt32 fvf)

void: "extern" = None
_rwD3D9SetVertexDeclaration(void *vertexDeclaration)

void: "extern" = None
_rwD3D9SetVertexShader(void *shader)

void: "extern" = None
_rwD3D9SetPixelShader(void *shader)

void: "extern" = None
_rwD3D9SetIndices(void *indexBuffer)


# #ifdef _rwD3D9DrawIndexedPrimitiveUPMacro
RwD3D9DrawIndexedPrimitiveUP = _rwD3D9DrawIndexedPrimitiveUPMacro
# #else
RwD3D9DrawIndexedPrimitiveUP = _rwD3D9DrawIndexedPrimitiveUP
# #endif

# #ifdef _rwD3D9DrawPrimitiveUPMacro
RwD3D9DrawPrimitiveUP = _rwD3D9DrawPrimitiveUPMacro
# #else
RwD3D9DrawPrimitiveUP = _rwD3D9DrawPrimitiveUP
# #endif

# #ifdef _rwD3D9DrawIndexedPrimitiveMacro
RwD3D9DrawIndexedPrimitive = _rwD3D9DrawIndexedPrimitiveMacro
# #else
RwD3D9DrawIndexedPrimitive = _rwD3D9DrawIndexedPrimitive
# #endif

# #ifdef _rwD3D9DrawPrimitiveMacro
RwD3D9DrawPrimitive = _rwD3D9DrawPrimitiveMacro
# #else
RwD3D9DrawPrimitive = _rwD3D9DrawPrimitive
# #endif

# #ifdef _rwD3D9SetVertexShaderConstantMacro
RwD3D9SetVertexShaderConstant = _rwD3D9SetVertexShaderConstantMacro
# #else
RwD3D9SetVertexShaderConstant = _rwD3D9SetVertexShaderConstant
# #endif

# #ifdef _rwD3D9SetPixelShaderConstantMacro
RwD3D9SetPixelShaderConstant = _rwD3D9SetPixelShaderConstantMacro
# #else
RwD3D9SetPixelShaderConstant = _rwD3D9SetPixelShaderConstant
# #endif

# #ifdef _rwD3D9SetFVFMacro
RwD3D9SetFVF = _rwD3D9SetFVFMacro
# #else
RwD3D9SetFVF = _rwD3D9SetFVF
# #endif

# #ifdef _rwD3D9SetVertexDeclarationMacro
RwD3D9SetVertexDeclaration = _rwD3D9SetVertexDeclarationMacro
# #else
RwD3D9SetVertexDeclaration = _rwD3D9SetVertexDeclaration
# #endif

# #ifdef _rwD3D9SetVertexShaderMacro
RwD3D9SetVertexShader = _rwD3D9SetVertexShaderMacro
# #else
RwD3D9SetVertexShader = _rwD3D9SetVertexShader
# #endif

# #ifdef _rwD3D9SetPixelShaderMacro
RwD3D9SetPixelShader = _rwD3D9SetPixelShaderMacro
# #else
RwD3D9SetPixelShader = _rwD3D9SetPixelShader
# #endif

# #ifdef _rwD3D9SetIndicesMacro
RwD3D9SetIndices = _rwD3D9SetIndicesMacro
# #else
RwD3D9SetIndices = _rwD3D9SetIndices
# #endif


void: "extern" = None
def RwD3D9SetRenderState(state, value): ...

void: "extern" = None
def RwD3D9GetRenderState(state, value): ...

void: "extern" = None
def RwD3D9SetTextureStageState(stage, type, value): ...

void: "extern" = None
def RwD3D9GetTextureStageState(stage, type, value): ...

void: "extern" = None
def RwD3D9SetSamplerState(stage, type, value): ...

void: "extern" = None
def RwD3D9GetSamplerState(stage, type, value): ...


void: "extern" = None
_rwD3D9ForceRenderState(RwUInt32 state, RwUInt32 value)

void: "extern" = None
_rwD3D9ForceTextureStageState(RwUInt32 stage, RwUInt32 type, RwUInt32 value)

void: "extern" = None
_rwD3D9ForceSamplerState(RwUInt32 stage, RwUInt32 type, RwUInt32 value)


void: "extern" = None
def RwD3D9SetStencilClear(stencilClear): ...

RwUInt32: "extern" = None
def RwD3D9GetStencilClear(): ...


RwBool: "extern" = None
def RwD3D9SetTexture(texture, stage): ...

RwBool: "extern" = None
def RwD3D9SetTransform(state, matrix): ...

void: "extern" = None
def RwD3D9GetTransform(state, matrix): ...

RwBool: "extern" = None
def RwD3D9SetMaterial(material): ...

RwBool: "extern" = None
def RwD3D9SetClipPlane(index, plane): ...

#. 2006. 1. 11. Nonstopdj
#. return D3DPRESENT_PRAMETER -> backbufferformat -> rwRasterType
RwInt32: "extern" = None
def RwD3D9GetBackBufferFomat(): ...

#
# To convert between RwMatrix to D3DMATRIX when setting the
# world matrix
def RwD3D9SetTransformWorld(matrix) -> "RwBool": ...

#
# To convert between RpMaterial to D3DMATERIAL9
def RwD3D9SetSurfaceProperties(surfaceProps, color, flags) -> "RwBool": ...

#
# To set on that index the light from the descriptor
def RwD3D9SetLight(index, light) -> "RwBool": ...
def RwD3D9GetLight(index, light) -> None: ...

def RwD3D9EnableLight(index, enable) -> "RwBool": ...

#
# To get a pointer to an Index vertex buffer
# It's created as WRITEONLY, MANAGED and D3DFMT_INDEX16
def RwD3D9IndexBufferCreate(numIndices, indexBuffer) -> "RwBool": ...

# Vertex declaration
RwBool: "extern" = None
def RwD3D9CreateVertexDeclaration(elements, vertexdeclaration): ...

void: "extern" = None
def RwD3D9DeleteVertexDeclaration(vertexdeclaration): ...

#
# To create a vertex shader from the declaration, also the function
# for deleting it.
def RwD3D9CreateVertexShader(function, shader) -> "RwBool": ...

def RwD3D9DeleteVertexShader(shader) -> None: ...

#
# To create a pixel shader from the function, also the function
# for deleting it.
def RwD3D9CreatePixelShader(function, shader) -> "RwBool": ...

def RwD3D9DeletePixelShader(shader) -> None: ...

#
# Utility function for setting streams
void: "extern" = None
_rwD3D9SetStreams(const RxD3D9VertexStream *streams, RwBool useOffsets)

#
# Get a const pointer to the D3DCAPS9 struct, (you need to do the cast)
def RwD3D9GetCaps() -> None: ...

#
# Check if the sphere is fully inside of the frustum
def RwD3D9CameraIsSphereFullyInsideFrustum(camera, sphere) -> "RwBool": ...

#
# Check if the Bounding Box is fully inside of the frustum
def RwD3D9CameraIsBBoxFullyInsideFrustum(camera, boundingBox) -> "RwBool": ...

#
# Create native rasters
extern RwRaster *
def RwD3D9RasterCreate(width, height, d3dFormat, flags): ...

#
# Convert palettized texture to a non palettized one
void: "extern" = None
_rwD3D9RasterConvertToNonPalettized(RwRaster *raster)

#
# Cheking the CPU capabilities

# #if (defined(RWDEBUG) || defined(RWSUPPRESSINLINE))
def _rwIntelMMXsupported() -> "RwBool": ...
def _rwIntelSSEsupported() -> "RwBool": ...
def _rwIntelSSE2supported() -> "RwBool": ...
def _rwAMD3DNowSupported() -> "RwBool": ...

# #else
_rwD3D9CPUSupportsMMX: "RwBool" = None
_rwD3D9CPUSupportsSSE: "RwBool" = None
_rwD3D9CPUSupportsSSE2: "RwBool" = None
_rwD3D9CPUSupports3DNow: "RwBool" = None

_rwIntelMMXsupported = lambda : _rwD3D9CPUSupportsMMX
_rwIntelSSEsupported = lambda : _rwD3D9CPUSupportsSSE
_rwIntelSSE2supported = lambda : _rwD3D9CPUSupportsSSE2
_rwAMD3DNowSupported = lambda : _rwD3D9CPUSupports3DNow
# #endif

# Called from RwEngineInit to give the driver a chance to register plugins
def _rwDeviceRegisterPlugin() -> "RwBool": ...

#
# Set a release device callback that would be called after a device lost.
# Be careful to call the previous callback (if different than NULL),
# right at the beginning of you own callback.
# typedef void (*rwD3D9DeviceReleaseCallBack)(void)

void: "extern" = None
_rwD3D9DeviceSetReleaseCallback(rwD3D9DeviceReleaseCallBack callback)

rwD3D9DeviceReleaseCallBack: "extern" = None
_rwD3D9DeviceGetReleaseCallback(void)

#
# Set a restore device callback that would be called after a device has been reset.
# Be careful to call the previous callback (if different than NULL),
# right at the beginning of you own callback.
# typedef void (*rwD3D9DeviceRestoreCallBack)(void)

void: "extern" = None
_rwD3D9DeviceSetRestoreCallback(rwD3D9DeviceRestoreCallBack callback)

rwD3D9DeviceRestoreCallBack: "extern" = None
_rwD3D9DeviceGetRestoreCallback(void)

# #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* DRVFNS_H */
