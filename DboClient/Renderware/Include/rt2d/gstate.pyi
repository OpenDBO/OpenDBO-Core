# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2d/gstate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rt2d/gstate.h` (237 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : gstate.h                                                      *
# *
# Purpose :                                                               *
# *

# #ifndef GSTATE_H  (preprocessor? i barely know her)
GSTATE_H = True

#
# Includes

#
# Defines
MAXVINDEX = (VERTEXCACHESIZE/4 * 6)

RT2DPS2MAXVERT = 64
RT2DMAXCOLOR = 64
RT2DMAXCTM = 32

RT2DPS2STRCACHEMAX = 16

RT2DSTRBUFFER = 1024

RT2DPS2COLSCALE = ((RwReal) 128.1 / (RwReal) 255.0)


RT2D_STREAM_UNKNOWN = 0
RT2D_STREAM_FONT = 1
RT2D_STREAM_FONT_BEGIN = 2
RT2D_STREAM_FONT_END = 3
RT2D_STREAM_PATH = 4
RT2D_STREAM_PATH_BEGIN = 5
RT2D_STREAM_PATH_END = 6
RT2D_STREAM_PATH_MOVETO = 7
RT2D_STREAM_PATH_LINETO = 8
RT2D_STREAM_PATH_CURVETO = 9


_rt2dMarkerEncode = lambda _code, _ver, _marker: None
((_code) = (((_ver) << 24) | ((_marker))))

_rt2dMarkerDecode = lambda _code, _ver, _marker: None
MACRO_START \
{ \
(_ver) = (((_code) & 0xFF000000) >> 24); \
(_marker) = ((_code) & 0x00FFFFFF); \
\
MACRO_STOP

#
# Global Types
# #if (defined(SKY2_DRVMODEL_H))
Rt2dUnion128 = union _Rt2dUnion128
class _Rt2dUnion128:
    self.float32 = [None] * 4  # was RwReal[4]
    self.int32 = [None] * 4  # was RwInt32[4]
    self.int128: "RwUInt128" = None
# #endif /* (defined(SKY2_DRVMODEL_H)) */

Rt2dStrBuffer = struct Rt2dStrBuffer
@dataclass  # was a struct
class Rt2dStrBuffer:
    self.space: "RwInt32" = None
    self.str: "Rt2dFontChar" = None
    self.buffer = [None] * RT2DSTRBUFFER  # was Rt2dFontChar[RT2DSTRBUFFER]

# String cache for string.
# typedef struct Rt2dPS2StrCache RWALIGN(Rt2dPS2StrCache, rwMATRIXALIGNMENT)

Rt2dGlobalVars = struct Rt2dGlobalVars
@dataclass  # was a struct
class Rt2dGlobalVars:
    self.topo = [None] * VERTEXCACHESIZE  # was RwImVertexIndex[VERTEXCACHESIZE]
    self.fonttopo = [None] * MAXVINDEX  # was RwImVertexIndex[MAXVINDEX]

    self.brushFreeList: "RwFreeList" = None
    self.brushVertexCache: "RwIm3DVertex" = None

    self.fontFreeList: "RwFreeList" = None
    self.fontPath: "RwChar" = None
    self.fontPathSize: "RwUInt32" = None
    self.fontDictNodeFreeList: "RwFreeList" = None
    self.fontDictionary: "_rt2dFontDictionaryNode" = None
    self.fontTexDictionary: "RwTexDictionary" = None
    self.currFontTexDictionary: "RwTexDictionary" = None

    self.pathFreeList: "RwFreeList" = None
    self.scratch: "Rt2dPath" = None

    self.objectFreeList: "RwFreeList" = None

    self.fillFreeList: "RwFreeList" = None

    self.triVertFreeList: "RwFreeList" = None
    self.triPolyFreeList: "RwFreeList" = None
    self.triVertIndex: "_rt2dTriIndex" = None

    self.metricMtx: "RwMatrix" = None
    self.ctm = [None] * RT2DMAXCTM  # was RwMatrix[RT2DMAXCTM]
    self.mtos: "RwInt32" = None

    self.vw: "RwV2d" = None
    self.vp: "RwV2d" = None

    RwMatrix CTM2d, iCTM2d
    self.CTM: "RwMatrix" = None
    self.CTMValid: "RwBool" = None
    self.TransformFlags: "RwUInt32" = None

    self.layerDepth: "RwReal" = None
    self.tolerance: "RwReal" = None
    self.sqTolerance: "RwReal" = None
    self.sqToleranceValid: "RwBool" = None
    self.flatDepth: "RwInt32" = None

    self.extensionOffset: "RwInt32" = None

    self.deviceX: "RwReal" = None
    self.deviceY: "RwReal" = None
    self.deviceW: "RwReal" = None
    self.deviceH: "RwReal" = None

    self.pixelSpace: "RwBool" = None

    self.viewCamera: "RwCamera" = None

    # Pipeline Stuff.

    self.brush: "Rt2dBrush" = None
    self.font: "Rt2dFont" = None
    self.path: "Rt2dPath" = None
    self.str: "Rt2dFontChar" = None

    self.pnode0: "rt2dPathNode" = None
    self.pnode1: "rt2dPathNode" = None

    self.pathInset: "RwReal" = None
    self.oobaseu: "RwReal" = None
    self.fontbaseu: "RwReal" = None

    self.bbox: "Rt2dBBox" = None
    self.delta: "RwV2d" = None

    RwInt32 numVerts, numBatches

    self.cameraBeginUpdate: "RwCameraBeginUpdateFunc" = None
    self.cameraEndUpdate: "RwCameraEndUpdateFunc" = None

    self.RxClPS2FillPos: "RxClusterDefinition" = None
    self.RxClPS2FillNrm: "RxClusterDefinition" = None

    self.RxClPS2FontUV1: "RxClusterDefinition" = None
    self.RxClPS2FontUV2: "RxClusterDefinition" = None

    self.RxClPS2StrokePos: "RxClusterDefinition" = None
    self.RxClPS2StrokeNrm: "RxClusterDefinition" = None

    RxPipeline *default_pipe, *use_pipe

    RxPipeline *default_stroke_pipe, *use_stroke_pipe
    RxPipeline *default_font_pipe, *use_font_pipe
    RxPipeline *default_fill_pipe, *use_fill_pipe
    RxPipeline *default_sgfont_pipe, *use_sgfont_pipe

    RwInt32 fill_batch_sz, font_batch_sz, stroke_batch_sz,
    sgfont_batch_sz

    self.strBuffer: "Rt2dStrBuffer" = None

    self.fontBatch: "Rt2dFont" = None

    Rt2dFontCallBackRead
    fontReadFunc

    self.colorCache = [None] * RT2DMAXCOLOR  # was RwRGBA[RT2DMAXCOLOR]
    self.triIdxCache: "RwUInt32" = None
    self.triIdxCacheSize: "RwUInt32" = None

    # String funcs for unicode operations
    self.filename = [None] * 80  # was RwChar[80]
    self.uCharIndex: "RwInt32" = None
    self.uCharIndexSize: "RwInt32" = None

Rt2dInstanceData = struct Rt2dInstanceData
@dataclass  # was a struct
class Rt2dInstanceData:
    self.matrix: "RwMatrix" = None
    self.vertexData: "RwIm3DVertex" = None
    self.indexData: "RwImVertexIndex" = None
    self.vertexCount: "RwUInt32" = None
    self.indexCount: "RwUInt32" = None
    self.vertexStride: "RwUInt32" = None
    self.indexStride: "RwUInt32" = None

    self.primType: "RwPrimitiveType" = None
    self.flag: "RwUInt32" = None

Rt2dInstanceObject = struct Rt2dInstanceObject
@dataclass  # was a struct
class Rt2dInstanceObject:
    self.brush: "Rt2dBrush" = None
    self.path: "Rt2dPath" = None
    self.font: "Rt2dFont" = None
    self.string: "RwChar" = None
    self.ctm: "RwMatrix" = None
    self.primType: "RwPrimitiveType" = None
    self.flag: "RwUInt32" = None

Rt2dGlobals: "Rt2dGlobalVars" = None

#
# Function prototypes

def _rt2dCTMGetInverse() -> "RwMatrix": ...
def _rt2dCTMGetWinding() -> "RwBool": ...
def _rt2dGetTolerance() -> "RwReal": ...

# init
def _rt2dGstateOpen() -> "RwBool": ...
def _rt2dGstateClose() -> None: ...

# #endif /* GSTATE_H */
