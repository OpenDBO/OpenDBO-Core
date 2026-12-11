# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2renderstate.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/pipe/p2/p2renderstate.h` (99 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# RenderStateVectors in custom pipelines
#
# Copyright (c) Criterion Software Limited
#
# *
# Module  :   p2renderstate.h                                             *
# *
# Purpose :   See p2renderstate.c                                         *
# *

# #ifndef P2RENDERSTATE_H  (preprocessor? i barely know her)
P2RENDERSTATE_H = True

from bacolor import *  # noqa: F403 (it is fine)
from baraster.h_.__For_RwRaster__. import *  # noqa: F403 (it is fine)
from baimmedi.h_.__For_renderstates__. import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)

#
# Global Types

# RWPUBLIC

#
# \ingroup rwcoregeneric
# RxRenderStateFlag
# Flags used in the \ref RxRenderStateVector structure
class RxRenderStateFlag(IntEnum):
    rxRENDERSTATEFLAG_TEXTUREPERSPECTIVE = 0x00000001
    /**<Perspective texturing is to be enabled */ = auto()
    rxRENDERSTATEFLAG_ZTESTENABLE = 0x00000002
    /**<Z-Buffer testing is to be performed */ = auto()
    rxRENDERSTATEFLAG_ZWRITEENABLE = 0x00000004
    /**<Z-Buffer writing is to be enabled */ = auto()
    rxRENDERSTATEFLAG_VERTEXALPHAENABLE = 0x00000008
    /**<Vertex alpha is to be enabled */ = auto()
    rxRENDERSTATEFLAG_FOGENABLE = 0x00000010
    /**<Fog is to be enabled */ = auto()
    rxRENDERSTATEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RxRenderStateFlag = enum RxRenderStateFlag

RxRenderStateVector = struct RxRenderStateVector
#
# \ingroup rwcoregeneric
# \struct RxRenderStateVector
# Structure describing a render-state vector,
# used by the RxClRenderState cluster
@dataclass  # was a struct
class RxRenderStateVector:
    self.Flags: "RwUInt32" = None
    /**< A load of the boolean renderstate options */
    self.ShadeMode: "RwShadeMode" = None
    /**< Flat or Gouraud currently */
    self.SrcBlend: "RwBlendFunction" = None
    /**< Src alpha, 1-src alpha, etc */
    self.DestBlend: "RwBlendFunction" = None
    /**< Dest alpha, 1-dest alpha, etc */
    self.TextureRaster: "RwRaster" = None
    /**< texture raster */
    self.AddressModeU: "RwTextureAddressMode" = None
    /**< U addressing mode - WRAP, MIRROR, CLAMP, BORDER */
    self.AddressModeV: "RwTextureAddressMode" = None
    /**< V addressing mode - WRAP, MIRROR, CLAMP, BORDER */
    self.FilterMode: "RwTextureFilterMode" = None
    /**< filtering mode - combos of NEAREST LINEAR MIP */
    self.BorderColor: "RwRGBA" = None
    /**< Border color for texturing address mode border */
    self.FogType: "RwFogType" = None
    /**< Select the type of fogging to use */
    self.FogColor: "RwRGBA" = None
    /**< Color used for fogging */

# #if (!defined(RxRenderStateVectorAssign))
RxRenderStateVectorAssign = lambda _target, _source: None
( *(_target) = *(_source) )
# #endif /* (!defined(RxRenderStateVectorAssign)) */


# RWPUBLICEND

#
# Global Prototypes

# RWPUBLIC

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RxRenderStateVector *RxRenderStateVectorSetDefaultRenderStateVector(RxRenderStateVector *rsvp)
    extern const RxRenderStateVector *RxRenderStateVectorGetDefaultRenderStateVector(void)
    extern RxRenderStateVector *RxRenderStateVectorCreate(RwBool current)
    extern void RxRenderStateVectorDestroy(RxRenderStateVector *rsvp)
    extern RxRenderStateVector *RxRenderStateVectorLoadDriverState(RxRenderStateVector *rsvp)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# RWPUBLICEND

# #endif /* RWPIP2_H */
