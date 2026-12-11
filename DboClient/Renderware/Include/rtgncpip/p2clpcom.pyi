# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rtgncpip/p2clpcom.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rtgncpip/p2clpcom.h` (241 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# module : p2clpcom.h                                                      *
# *
# purpose: see p2clpcom.c (ha!)                                            *
# *

# #ifndef P2CLPCOM_H  (preprocessor? i barely know her)
P2CLPCOM_H = True

#
# includes

from rwcore import *  # noqa: F403 (it is fine)

#
# global types

# typedef RwReal (*ClipEdgeFn)(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)

# Info used by clipper functions which it is efficient
# to set up once per node invocation
RwClipInfo = struct RwClipInfo
@dataclass  # was a struct
class RwClipInfo:
    RwReal zScale, zShift
    RwReal nearClip, farClip
    RwReal camWidth, camHeight
    RwReal camOffsetX, camOffsetY
    RwReal zBufferNear, zBufferFar

RxClipFuncs = struct RxClipFuncs
@dataclass  # was a struct
class RxClipFuncs:
    self.ZLOFunc: "ClipEdgeFn" = None
    self.ZHIFunc: "ClipEdgeFn" = None
    self.YLOFunc: "ClipEdgeFn" = None
    self.YHIFunc: "ClipEdgeFn" = None
    self.XLOFunc: "ClipEdgeFn" = None
    self.XHIFunc: "ClipEdgeFn" = None



#
# global defines

# Common clipper stuff
RWCALCINTERPZERO = lambda n,f: (((n)) / ((n)-(f)))
RWCALCINTERP = lambda v,n,f: (((v)-(n)) / ((f)-(n)))
RWCALCINTERPNOSUB = lambda n,f: (((n)) / ((f)-(n)))
RWGEOMCLIP = lambda i,n,f: ((((f)-(n)) * ((i)))+(n))
RWSHADCLIP = lambda i,n,f: ((((f)-(n)) * ((i)))+(n))

RwCameraVertexClipTex = lambda out, interp, near, far: None
(out).u = RWSHADCLIP((interp), (near).u, (far).u); \
(out).v = RWSHADCLIP((interp), (near).v, (far).v)


RWCLIPCODEPERSPX = lambda pos: None
(((pos).x < 0) ? \ rwXLOCLIP : (((pos).x > (pos).z) ? \ rwXHICLIP : 0))

RWCLIPCODEPERSPY = lambda pos: None
(((pos).y < 0) ? \ rwYLOCLIP : (((pos).y > (pos).z) ? \ rwYHICLIP : 0))

RWCLIPCODEPERSPZ = lambda pos: None
(((pos).z < _rwClipInfoGlobal.nearClip) ? \ rwZLOCLIP : (((pos).z > _rwClipInfoGlobal.farClip) ? \ rwZHICLIP : 0))

RWCLIPCODEPARX = lambda pos: None
(((pos).x < 0) ? \ rwXLOCLIP : (((pos).x > 1) ? \ rwXHICLIP : 0))

RWCLIPCODEPARY = lambda pos: None
(((pos).y < 0) ? \ rwYLOCLIP : (((pos).y > 1) ? \ rwYHICLIP : 0))

RWCLIPCODEPARZ = lambda pos: None
(((pos).z < _rwClipInfoGlobal.nearClip) ? \ rwZLOCLIP : (((pos).z > _rwClipInfoGlobal.farClip) ? \ rwZHICLIP : 0))

#
# globals (across program)

_rwClipInfoGlobal: "RwClipInfo" = None

#
# global prototypes

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # #if (0)
    extern void _rwClipPerspRxLine( RwInt32 vert1, RwInt32 vert2)
    extern void _rwClipParallelRxLine(RwInt32 vert1, RwInt32 vert2)
    # #endif /* (0) */
    extern RwInt32 _rwForAllEdgesWithRxInterpolant(RxCluster *CamVerts, RxCluster *DevVerts, RxCluster *RxInterpolants, RxVertexIndex *npClipBuffer, RwInt32 *npInIndex, RwInt32 *npOutIndex, RwInt32 clipCode, ClipEdgeFn clipit)

    extern RwInt32 _rwForAllEdgesWithoutRxInterpolant(RxCluster *CamVerts, RxCluster *DevVerts, RxCluster *RxInterpolants, RxVertexIndex *npClipBuffer, RwInt32 *npInIndex, RwInt32 *npOutIndex, RwInt32 clipCode, ClipEdgeFn clipit)
    extern RwInt32 _rwForAllEdges(RxCluster *CamVerts, RxCluster *DevVerts, RxCluster *RxInterpolants, RxVertexIndex *npClipBuffer, RwInt32 *npInIndex, RwInt32 *npOutIndex, RwInt32 clipCode, ClipEdgeFn clipit)
    extern RwInt32 _rwForOneEdge(RxCluster *CamVerts, RxCluster *DevVerts, RxVertexIndex *npClipBuffer, RwInt32 *npInIndex, RwInt32 *npOutIndex, RwInt32 clipCode, ClipEdgeFn clipit)
    RwReal: "extern" = None
    _rwGeneratePerspClippedVertexZLO(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGeneratePerspClippedVertexZHI(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGeneratePerspClippedVertexYLO(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGeneratePerspClippedVertexYHI(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGeneratePerspClippedVertexXLO(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGeneratePerspClippedVertexXHI(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGenerateParallelZLOClippedVertex(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGenerateParallelZHIClippedVertex(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGenerateParallelYLOClippedVertex(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGenerateParallelYHIClippedVertex(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGenerateParallelXLOClippedVertex(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)
    RwReal: "extern" = None
    _rwGenerateParallelXHIClippedVertex(RxCamSpace3DVertex *cvpClip, RxCamSpace3DVertex *cvpThis, RxCamSpace3DVertex *cvpNext, RxScrSpace2DVertex *dvpClip, RxScrSpace2DVertex *dvpThis, RxScrSpace2DVertex *dvpNext)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* P2CLPCOM_H */
