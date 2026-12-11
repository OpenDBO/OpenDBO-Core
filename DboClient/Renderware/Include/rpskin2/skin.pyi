# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpskin2/skin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpskin2/skin.h` (217 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _SKIN_H  (preprocessor? i barely know her)
_SKIN_H = True

# ===========================================================================
# --- Include files ---------------------------------------------------------*
# ===========================================================================
from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)

from rpplugin import *  # noqa: F403 (it is fine)
from rpdbgerr import *  # noqa: F403 (it is fine)

from rphanim import *  # noqa: F403 (it is fine)
from rpskin import *  # noqa: F403 (it is fine)

# #if (defined(SKY2_DRVMODEL_H))
from sky2.skinsky import *  # noqa: F403 (it is fine)
# #elif (defined(XBOX_DRVMODEL_H))
from xbox.skinxbox import *  # noqa: F403 (it is fine)
# #elif (defined(GCN_DRVMODEL_H))
from gcn.skingcn import *  # noqa: F403 (it is fine)
# #elif (defined(NULLGCN_DRVMODEL_H))
from gcn.skingcn import *  # noqa: F403 (it is fine)
# #elif (defined(D3D8_DRVMODEL_H))
from d3d8.skind3d8 import *  # noqa: F403 (it is fine)
# #elif (defined(D3D9_DRVMODEL_H))
from d3d9.skind3d9 import *  # noqa: F403 (it is fine)
# #elif (defined(OPENGL_DRVMODEL_H))
from opengl.skinopengl import *  # noqa: F403 (it is fine)
# #elif (defined(SOFTRAS_DRVMODEL_H))
from softras.skinsoftras import *  # noqa: F403 (it is fine)
# #elif (defined (NULL_DRVMODEL_H)    || \
defined (NULLSKY_DRVMODEL_H) or \
defined (NULLXBOX_DRVMODEL_H))
from null.skinnull import *  # noqa: F403 (it is fine)
# #else
from generic.skingeneric import *  # noqa: F403 (it is fine)
# #endif

# ===========================================================================
# --- Private Types ---------------------------------------------------------*
# ===========================================================================
class SkinPipeline(IntEnum):
    rpNASKINPIPELINE = 0
    rpSKINPIPELINESKINGENERIC = 0x01
    rpSKINPIPELINESKINMATFX = 0x02
    rpSKINPIPELINESKINTOON = 0x04
    rpSKINPIPELINEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
SkinPipeline = enum SkinPipeline

SkinUnaligned = void

SkinPlatformData = struct SkinPlatformData
# #if defined(SKIN_ATOMIC_PLATFORM_DATA)
SkinAtomicPlatformData = struct SkinAtomicPlatformData
# #endif /* defined(SKIN_ATOMIC_PLATFORM_DATA) */
SkinGlobalPlatform = struct SkinGlobalPlatform

SkinSplitData = struct SkinSplitData
@dataclass  # was a struct
class SkinSplitData:
    self.boneLimit: "RwUInt32" = None
    self.numMeshes: "RwUInt32" = None
    self.numRLE: "RwUInt32" = None
    self.matrixRemapIndices: "RwUInt8" = None
    self.meshRLECount: "RwUInt8" = None
    self.meshRLE: "RwUInt8" = None

SkinBoneData = struct SkinBoneData
@dataclass  # was a struct
class SkinBoneData:
    self.numBones: "RwUInt32" = None
    self.numUsedBones: "RwUInt32" = None
    self.usedBoneList: "RwUInt8" = None
    self.invBoneToSkinMat: "RwMatrix" = None

SkinVertexMaps = struct SkinVertexMaps
@dataclass  # was a struct
class SkinVertexMaps:
    self.maxWeights: "RwUInt32" = None
    self.matrixIndices: "RwUInt32" = None
    self.matrixWeights: "RwMatrixWeights" = None

@dataclass  # was a struct
class RpSkin:
    self.boneData: "SkinBoneData" = None
    self.vertexMaps: "SkinVertexMaps" = None
    self.platformData: "SkinPlatformData" = None
    self.skinSplitData: "SkinSplitData" = None
    self.unaligned: "SkinUnaligned" = None

SkinAtomicData = struct SkinAtomicData
@dataclass  # was a struct
class SkinAtomicData:
    self.hierarchy: "RpHAnimHierarchy" = None
    # #if defined(SKIN_ATOMIC_PLATFORM_DATA)
    self.platformData: "SkinAtomicPlatformData" = None
    # #endif /* defined(SKIN_ATOMIC_PLATFORM_DATA) */

SkinMatrixCache = struct SkinMatrixCache
@dataclass  # was a struct
class SkinMatrixCache:
    self.aligned: "RwMatrix" = None
    self.unaligned: "SkinUnaligned" = None

SkinGlobals = struct SkinGlobals
@dataclass  # was a struct
class SkinGlobals:
    # Offsets.
    self.engineOffset: "RwInt32" = None
    self.atomicOffset: "RwInt32" = None
    self.geometryOffset: "RwInt32" = None

    # Matrix Cache.
    self.matrixCache: "SkinMatrixCache" = None
    self.numMatrices: "RwUInt32" = None

    # Plugin data.
    self.freeList: "RwFreeList" = None
    self.module: "RwModuleInfo" = None

    # Platform global data.
    self.platform: "SkinGlobalPlatform" = None

    # Skin split data
    self.skinSplitData: "SkinSplitData" = None

# ===========================================================================
# --- Private Global Variables ----------------------------------------------*
# ===========================================================================
_rpSkinGlobals: "SkinGlobals" = None

# ===========================================================================
# --- Private Defines -------------------------------------------------------*
# ===========================================================================
RPSKINENGINEGETDATA = lambda engineInstance: None
((_rpSkinLinkCallBack *) \ ((engineInstance) + \ _rpSkinGlobals.engineOffset))

RPSKINENGINEGETCONSTDATA = lambda engineInstance: None
((const _rpSkinLinkCallBack *) \ ((engineInstance) + \ _rpSkinGlobals.engineOffset))

RPSKINATOMICGETDATA = lambda atomicInstance: None
((SkinAtomicData *) \ ((atomicInstance) + \ _rpSkinGlobals.atomicOffset))

RPSKINATOMICGETCONSTDATA = lambda atomicInstance: None
((const SkinAtomicData *) \ ((atomicInstance) + \ _rpSkinGlobals.atomicOffset))

RPSKINGEOMETRYGETDATA = lambda geometryInstance: None
((RpSkin **) \ ((geometryInstance) + \ _rpSkinGlobals.geometryOffset))

RPSKINGEOMETRYGETCONSTDATA = lambda geometryInstance: None
((const RpSkin * const *) \ ((geometryInstance) + \ _rpSkinGlobals.geometryOffset))

# ===========================================================================
# --- Private Functions -----------------------------------------------------*
# ===========================================================================

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    RwBool: "extern" = None
    _rpSkinPipelinesCreate(RwUInt32 pipes)

    RwBool: "extern" = None
    _rpSkinPipelinesDestroy(void)

    extern RpAtomic *
    _rpSkinPipelinesAttach( RpAtomic *atomic, RpSkinType type )

    extern RwMatrix *
    _rpSkinGetAlignedMatrixCache(void)

    # Native Serialization Functions
    RwInt32: "extern" = None
    _rpSkinGeometryNativeSize(const RpGeometry *geometry)

    extern RwStream *
    _rpSkinGeometryNativeWrite(RwStream *stream, const RpGeometry *geometry)

    extern RwStream *
    _rpSkinGeometryNativeRead(RwStream *stream, RpGeometry *geometry)

    # #ifdef SKIN_ATOMIC_PLATFORM_STREAM_SIZE
    RwInt32: "extern" = None
    _rpSkinAtomicNativeSize(const RpAtomic *atomic)
    # #endif /* SKIN_ATOMIC_PLATFORM_STREAM_SIZE */

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* (defined(_SKIN_H)) */
