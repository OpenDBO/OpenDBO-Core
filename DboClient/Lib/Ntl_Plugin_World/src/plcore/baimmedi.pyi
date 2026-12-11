# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/plcore/baimmedi.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/plcore/baimmedi.h` (606 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# Module  : baimmedi.h                                                    *
# *
# Purpose : 2D immediate mode interface                                   *
# *

# #ifndef RWIMMEDI_H  (preprocessor? i barely know her)
RWIMMEDI_H = True

#
# Includes

from batypes import *  # noqa: F403 (it is fine)
from drvmodel import *  # noqa: F403 (it is fine)

# RWPUBLIC

#
# Defines


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Immediate mode interface V2.0
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwRenderState represents the global state variables that control
# rendering. These may be set and queried using the
# \ref RwRenderStateSet and \ref RwRenderStateGet functions respectively.
#
# Refer to the \ref rwrenderstateoverview for an overview of this system.
#
# \note The texture render states (raster, address & filter modes) would
# normally just be used when rendering in immediate mode and should be
# specificied completely every time a texture is used. Retained mode
# pipelines will frequently set theses states internally, usually based on
# \ref RwTexture objects.
# #endif /* RWADOXYGENEXTERNAL */
class RwRenderState(IntEnum):
    rwRENDERSTATENARENDERSTATE = 0

    rwRENDERSTATETEXTURERASTER = auto()
    # <Raster used for texturing (normally used in immediate mode).
    # The value is a pointer to an \ref RwRaster.
    # Default: NULL.
    rwRENDERSTATETEXTUREADDRESS = auto()
    # <\ref RwTextureAddressMode: wrap, clamp, mirror or border.
    # Default: rwTEXTUREADDRESSWRAP.
    rwRENDERSTATETEXTUREADDRESSU = auto()
    # <\ref RwTextureAddressMode in u only.
    # Default: rwTEXTUREADDRESSWRAP.
    rwRENDERSTATETEXTUREADDRESSV = auto()
    # <\ref RwTextureAddressMode in v only.
    # Default: rwTEXTUREADDRESSWRAP.
    rwRENDERSTATETEXTUREPERSPECTIVE = auto()
    # <Perspective correction on/off (always enabled on many platforms).
    rwRENDERSTATEZTESTENABLE = auto()
    # <Z-buffer test on/off.
    # Default: TRUE.
    rwRENDERSTATESHADEMODE = auto()
    # <\ref RwShadeMode: flat or gouraud shading.
    # Default: rwSHADEMODEGOURAUD.
    rwRENDERSTATEZWRITEENABLE = auto()
    # <Z-buffer write on/off.
    # Default: TRUE.
    rwRENDERSTATETEXTUREFILTER = auto()
    # <\ref RwTextureFilterMode: point sample, bilinear, trilinear, etc.
    # Default: rwFILTERLINEAR.
    rwRENDERSTATESRCBLEND = auto()
    # <\ref RwBlendFunction used to modulate the source pixel color
    # when blending to the frame buffer.
    # Default: rwBLENDSRCALPHA.
    rwRENDERSTATEDESTBLEND = auto()
    # <\ref RwBlendFunction used to modulate the destination pixel
    # color in the frame buffer when blending. The resulting pixel
    # color is given by the formula
    # (SRCBLEND * srcColor + DESTBLEND * destColor) for each RGB
    # component. For a particular platform, not all combinations
    # of blend function are allowed (see platform specific
    # restrictions).
    # Default: rwBLENDINVSRCALPHA.
    rwRENDERSTATEVERTEXALPHAENABLE = auto()
    # <Alpha blending on/off (always enabled on some platforms).
    # This is normally used in immediate mode to enable alpha blending
    # when vertex colors or texture rasters have transparency. Retained
    # mode pipelines will usually set this state based on material colors
    # and textures.
    # Default: FALSE.
    rwRENDERSTATEBORDERCOLOR = auto()
    # <Border color for \ref RwTextureAddressMode
    # \ref rwTEXTUREADDRESSBORDER. The value should be a packed
    # RwUInt32 in a platform specific format. The macro
    # RWRGBALONG(r, g, b, a) may be used to construct this using
    # 8-bit color components.
    # Default: RWRGBALONG(0, 0, 0, 0).
    rwRENDERSTATEFOGENABLE = auto()
    # <Fogging on/off (all polygons will be fogged).
    # Default: FALSE.
    rwRENDERSTATEFOGCOLOR = auto()
    # <Color used for fogging. The value should be a packed RwUInt32
    # in a platform specific format. The macro RWRGBALONG(r, g, b, a)
    # may be used to construct this using 8-bit color components.
    # Default: RWRGBALONG(0, 0, 0, 0).
    rwRENDERSTATEFOGTYPE = auto()
    # <\ref RwFogType, the type of fogging to use.
    # Default: rwFOGTYPELINEAR.
    rwRENDERSTATEFOGDENSITY = auto()
    # <Fog density for \ref RwFogType of
    # \ref rwFOGTYPEEXPONENTIAL or \ref rwFOGTYPEEXPONENTIAL2.
    # The value should be a pointer to an RwReal in the
    # range 0 to 1.
    # Default: 1.
    rwRENDERSTATECULLMODE = 20
    # <\ref RwCullMode, for selecting front/back face culling, or
    # no culling.
    # Default: rwCULLMODECULLBACK.
    rwRENDERSTATESTENCILENABLE = auto()
    # <Stenciling on/off.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: FALSE.
    rwRENDERSTATESTENCILFAIL = auto()
    # <\ref RwStencilOperation used when the stencil test passes.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: rwSTENCILOPERATIONKEEP.
    rwRENDERSTATESTENCILZFAIL = auto()
    # <\ref RwStencilOperation used when the stencil test passes and
    # the depth test (z-test) fails.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: rwSTENCILOPERATIONKEEP.
    rwRENDERSTATESTENCILPASS = auto()
    # <\ref RwStencilOperation used when both the stencil and the depth
    # (z) tests pass.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: rwSTENCILOPERATIONKEEP.
    rwRENDERSTATESTENCILFUNCTION = auto()
    # <\ref RwStencilFunction for the stencil test.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: rwSTENCILFUNCTIONALWAYS.
    rwRENDERSTATESTENCILFUNCTIONREF = auto()
    # <Integer reference value for the stencil test.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: 0.
    rwRENDERSTATESTENCILFUNCTIONMASK = auto()
    # <Mask applied to the reference value and each stencil buffer
    # entry to determine the significant bits for the stencil test.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: 0xffffffff.
    rwRENDERSTATESTENCILFUNCTIONWRITEMASK = auto()
    # <Write mask applied to values written into the stencil buffer.
    # <i> Supported on Xbox, D3D8, D3D9, and OpenGL only. </i>
    # Default: 0xffffffff.
    rwRENDERSTATEALPHATESTFUNCTION = auto()
    # <\ref RwAlphaTestFunction for the alpha test. When a pixel fails,
    # neither the frame buffer nor the Z-buffer are updated.
    # Default: rwALPHATESTFUNCTIONGREATER (GameCube, Xbox, D3D8, D3D9
    # and OpenGL). The default PS2 behaviour is to always update the
    # frame buffer and update the Z-buffer only if a greater than or
    # equal test passes.
    rwRENDERSTATEALPHATESTFUNCTIONREF = auto()
    # <Integer reference value for the alpha test.
    # <i> Range is 0 to 255, mapped to the platform's actual range </i>
    # Default: 128 (PS2) 0 (GameCube, Xbox, D3D8, D3D9 and OpenGL).

    rwRENDERSTATEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwRenderState = enum RwRenderState

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwShadeMode represents the available shading modes that may be
# set using the \ref RwRenderState \ref rwRENDERSTATESHADEMODE.
# #endif /* RWADOXYGENEXTERNAL */
class RwShadeMode(IntEnum):
    rwSHADEMODENASHADEMODE = 0
    rwSHADEMODEFLAT = auto()
    /**<Flat shading */ = auto()
    rwSHADEMODEGOURAUD = auto()
    /**<Gouraud shading */ = auto()
    rwSHADEMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwShadeMode = enum RwShadeMode

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwTextureFilterMode represents the texture filtering modes that may
# be set using the \ref RwRenderState \ref rwRENDERSTATETEXTUREFILTER in
# immediate mode, or \ref RwTextureSetFilterMode in retained mode.
# #endif /* RWADOXYGENEXTERNAL */
class RwTextureFilterMode(IntEnum):
    rwFILTERNAFILTERMODE = 0
    rwFILTERNEAREST = auto()
    /**<Point sampled */ = auto()
    rwFILTERLINEAR = auto()
    /**<Bilinear */ = auto()
    rwFILTERMIPNEAREST = auto()
    /**<Point sampled per pixel mip map */ = auto()
    rwFILTERMIPLINEAR = auto()
    /**<Bilinear per pixel mipmap */ = auto()
    rwFILTERLINEARMIPNEAREST = auto()
    /**<MipMap interp point sampled */ = auto()
    rwFILTERLINEARMIPLINEAR = auto()
    /**<Trilinear */ = auto()
    rwTEXTUREFILTERMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwTextureFilterMode = enum RwTextureFilterMode

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwFogType represents the fog modes available when setting the
# \ref RwRenderState \ref rwRENDERSTATEFOGTYPE. Note that a particular
# platform may not support all of these modes (see platform specific
# restrictions).
# #endif /* RWADOXYGENEXTERNAL */
class RwFogType(IntEnum):
    rwFOGTYPENAFOGTYPE = 0
    rwFOGTYPELINEAR = auto()
    /**<Linear fog */ = auto()
    rwFOGTYPEEXPONENTIAL = auto()
    /**<Exponential fog */ = auto()
    rwFOGTYPEEXPONENTIAL2 = auto()
    /**<Exponential^2 fog */ = auto()
    rwFOGTYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwFogType = enum RwFogType

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwBlendFunction represents the options available when changing the
# \ref RwRenderState setting for \ref rwRENDERSTATESRCBLEND and
# \ref rwRENDERSTATEDESTBLEND. The values are factors used to modulate
# either the source or destination pixel color when blending to
# the frame buffer. Note the some  combinations are not allowed on
# certain platforms (see platform specific restrictions).
#
# In the following list, the factors applied to each color component are
# listed explicitly. A subscript s refers to a source value while a subscript
# d refers to a destination value. Note that blending in the alpha channel is
# only applicable when the frame buffer actually contains alpha, and that
# the precise operation is platform specific. For instance, the
# source alpha value might simply be written to the alpha channel with
# no blending.
# #endif /* RWADOXYGENEXTERNAL */
class RwBlendFunction(IntEnum):
    rwBLENDNABLEND = 0
    rwBLENDZERO = auto()
    /**<(0 = auto()
    0 = auto()
    0 = auto()
    0   ) */ = auto()
    rwBLENDONE = auto()
    /**<(1 = auto()
    1 = auto()
    1 = auto()
    1   ) */ = auto()
    rwBLENDSRCCOLOR = auto()
    /**<(Rs = auto()
    Gs = auto()
    Bs = auto()
    As  ) */ = auto()
    rwBLENDINVSRCCOLOR = auto()
    /**<(1-Rs = auto()
    1-Gs = auto()
    1-Bs = auto()
    1-As) */ = auto()
    rwBLENDSRCALPHA = auto()
    /**<(As = auto()
    As = auto()
    As = auto()
    As  ) */ = auto()
    rwBLENDINVSRCALPHA = auto()
    /**<(1-As = auto()
    1-As = auto()
    1-As = auto()
    1-As) */ = auto()
    rwBLENDDESTALPHA = auto()
    /**<(Ad = auto()
    Ad = auto()
    Ad = auto()
    Ad  ) */ = auto()
    rwBLENDINVDESTALPHA = auto()
    /**<(1-Ad = auto()
    1-Ad = auto()
    1-Ad = auto()
    1-Ad) */ = auto()
    rwBLENDDESTCOLOR = auto()
    /**<(Rd = auto()
    Gd = auto()
    Bd = auto()
    Ad  ) */ = auto()
    rwBLENDINVDESTCOLOR = auto()
    /**<(1-Rd = auto()
    1-Gd = auto()
    1-Bd = auto()
    1-Ad) */ = auto()
    rwBLENDSRCALPHASAT = auto()
    /**<(f = auto()
    f = auto()
    f = auto()
    1   )  f = min (As
    1-Ad) */ = auto()
    rwBLENDFUNCTIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwBlendFunction = enum RwBlendFunction

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwTextureAddressMode represents the addressing modes available
# when mapping textures to polygons using UV texture coordinates.
# This may be set in immediate mode via the \ref RwRenderState
# \ref rwRENDERSTATETEXTUREADDRESS, or via \ref RwTextureSetAddressing
# for an \ref RwTexture object.
# #endif /* RWADOXYGENEXTERNAL */
class RwTextureAddressMode(IntEnum):
    rwTEXTUREADDRESSNATEXTUREADDRESS = 0
    rwTEXTUREADDRESSWRAP = auto()
    /**<UV wraps (tiles) */ = auto()
    rwTEXTUREADDRESSMIRROR = auto()
    /**<Alternate UV is flipped */ = auto()
    rwTEXTUREADDRESSCLAMP = auto()
    /**<UV is clamped to 0-1 */ = auto()
    rwTEXTUREADDRESSBORDER = auto()
    /**<Border color takes effect outside of 0-1 */ = auto()
    rwTEXTUREADDRESSMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwTextureAddressMode = enum RwTextureAddressMode
# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwStencilOperation represents the stencil operations that may be
# performed depending on the results of stencil/z-buffer tests.
# The operation may be set for the various tests
# via the \ref RwRenderState settings \ref rwRENDERSTATESTENCILFAIL,
# \ref rwRENDERSTATESTENCILZFAIL and \ref rwRENDERSTATESTENCILPASS.
# #endif /* RWADOXYGENEXTERNAL */
class RwStencilOperation(IntEnum):
    rwSTENCILOPERATIONNASTENCILOPERATION = 0

    rwSTENCILOPERATIONKEEP = auto()
    # <Do not update the entry in the stencil buffer
    rwSTENCILOPERATIONZERO = auto()
    # <Set the stencil-buffer entry to 0
    rwSTENCILOPERATIONREPLACE = auto()
    # <Replace the stencil-buffer entry with reference value
    rwSTENCILOPERATIONINCRSAT = auto()
    # <Increment the stencil-buffer entry, clamping to the
    # maximum value
    rwSTENCILOPERATIONDECRSAT = auto()
    # <Decrement the stencil-buffer entry, clamping to zero
    rwSTENCILOPERATIONINVERT = auto()
    # <Invert the bits in the stencil-buffer entry
    rwSTENCILOPERATIONINCR = auto()
    # <Increment the stencil-buffer entry, wrapping to zero if
    # the new value exceeds the maximum value
    rwSTENCILOPERATIONDECR = auto()
    # <Decrement the stencil-buffer entry, wrapping to the maximum
    # value if the new value is less than zero

    rwSTENCILOPERATIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwStencilOperation = enum RwStencilOperation

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwStencilFunction represents the comparison functions available for
# a stencil test. The function may be selected via the
# \ref RwRenderState setting \ref rwRENDERSTATESTENCILFUNCTION.
# #endif /* RWADOXYGENEXTERNAL */
class RwStencilFunction(IntEnum):
    rwSTENCILFUNCTIONNASTENCILFUNCTION = 0

    rwSTENCILFUNCTIONNEVER = auto()
    # <Always fail the test
    rwSTENCILFUNCTIONLESS = auto()
    # <Accept the new pixel if its value is less than the value of
    # the current pixel
    rwSTENCILFUNCTIONEQUAL = auto()
    # <Accept the new pixel if its value equals the value of the
    # current pixel
    rwSTENCILFUNCTIONLESSEQUAL = auto()
    # <Accept the new pixel if its value is less than or equal to
    # the value of the current pixel
    rwSTENCILFUNCTIONGREATER = auto()
    # <Accept the new pixel if its value is greater than the value
    # of the current pixel
    rwSTENCILFUNCTIONNOTEQUAL = auto()
    # <Accept the new pixel if its value does not equal the value of
    # the current pixel
    rwSTENCILFUNCTIONGREATEREQUAL = auto()
    # <Accept the new pixel if its value is greater than or equal
    # to the value of the current pixel
    rwSTENCILFUNCTIONALWAYS = auto()
    # <Always pass the test

    rwSTENCILFUNCTIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwStencilFunction = enum RwStencilFunction

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwAlphaTestFunction represents the comparison functions available for
# an alpha test. The function may be selected via the
# \ref RwRenderState setting \ref rwRENDERSTATEALPHATESTFUNCTION.
# #endif /* RWADOXYGENEXTERNAL */
class RwAlphaTestFunction(IntEnum):
    rwALPHATESTFUNCTIONNAALPHATESTFUNCTION = 0

    rwALPHATESTFUNCTIONNEVER = auto()
    # <Always fail the test
    rwALPHATESTFUNCTIONLESS = auto()
    # <Accept the new pixel if its alpha value is less than the value of
    # the reference value
    rwALPHATESTFUNCTIONEQUAL = auto()
    # <Accept the new pixel if its alpha value equals the value of the
    # reference value
    rwALPHATESTFUNCTIONLESSEQUAL = auto()
    # <Accept the new pixel if its alpha value is less than or equal to
    # the value of the reference value
    rwALPHATESTFUNCTIONGREATER = auto()
    # <Accept the new pixel if its alpha value is greater than the value
    # of the reference value
    rwALPHATESTFUNCTIONNOTEQUAL = auto()
    # <Accept the new pixel if its alpha value does not equal the value of
    # the reference value
    rwALPHATESTFUNCTIONGREATEREQUAL = auto()
    # <Accept the new pixel if its alpha value is greater than or equal
    # to the value of the reference value
    rwALPHATESTFUNCTIONALWAYS = auto()
    # <Always pass the test

    rwALPHATESTFUNCTIONFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwAlphaTestFunction = enum RwAlphaTestFunction

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup rwrenderstate
# RwCullMode represents the options available for culling polygons
# during rendering. The cull mode may be set via the \ref RwRenderState
# setting \ref rwRENDERSTATECULLMODE.
# #endif /* RWADOXYGENEXTERNAL */
class RwCullMode(IntEnum):
    rwCULLMODENACULLMODE = 0

    rwCULLMODECULLNONE = auto()
    # <Both front and back-facing triangles are drawn.
    rwCULLMODECULLBACK = auto()
    # <Only front-facing triangles are drawn
    rwCULLMODECULLFRONT = auto()
    # <Only back-facing triangles are drawn

    rwCULLMODEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwCullMode = enum RwCullMode

# #ifndef RWADOXYGENEXTERNAL
#
# \ingroup immediatemodedatatypes
# RwPrimitiveType
# This type represents the different types of indexed
# line and indexed triangle primitives that are available when rendering 2D
# and 3D immediate mode objects (see API functions \ref RwIm2DRenderIndexedPrimitive,
# \ref RwIm2DRenderPrimitive, \ref RwIm3DRenderIndexedPrimitive and \ref RwIm3DRenderPrimitive).
# Indices are into a vertex list and must be defined in a counter-clockwise order
# (as seen from the camera) to be visible.
# #endif /* RWADOXYGENEXTERNAL */
class RwPrimitiveType(IntEnum):
    rwPRIMTYPENAPRIMTYPE = 0
    /**<Invalid primative type */ = auto()
    rwPRIMTYPELINELIST = 1
    /**<Unconnected line segments = auto()
    each line is specified by = auto()
    * both its start and end index = auto()
    independently of other lines = auto()
    * (for example = auto()
    3 segments specified as 0-1 = auto()
    2-3 = auto()
    4-5) */ = auto()
    rwPRIMTYPEPOLYLINE = 2
    /**<Connected line segments = auto()
    each line's start index = auto()
    * (except the first) is specified by the index of the end of = auto()
    * the previous segment (for example = auto()
    3 segments specified as = auto()
    * 0-1 = auto()
    1-2 = auto()
    2-3) */ = auto()
    rwPRIMTYPETRILIST = 3
    /**<Unconnected triangles: each triangle is specified by = auto()
    * three indices = auto()
    independently of other triangles (for example = auto()
    * 3 triangles specified as 0-1-2 = auto()
    3-4-5 = auto()
    6-7-8) */ = auto()
    rwPRIMTYPETRISTRIP = 4
    /**<Connected triangles sharing an edge with = auto()
    at most = auto()
    one = auto()
    * other forming a series (for example = auto()
    3 triangles specified = auto()
    * as 0-2-1 = auto()
    1-2-3- = auto()
    2-4-3) */ = auto()
    rwPRIMTYPETRIFAN = 5
    /**<Connected triangles sharing an edge with = auto()
    at most = auto()
    * two others forming a fan (for example = auto()
    3 triangles specified = auto()
    * as 0-2-1 = auto()
    0-3-2 = auto()
    0-4-3) */ = auto()
    rwPRIMTYPEPOINTLIST = 6
    /**<Points 1 = auto()
    2 = auto()
    3 = auto()
    etc. This is not = auto()
    * supported by the default RenderWare = auto()
    * immediate or retained-mode pipelines = auto()
    * (except on PlayStation 2) = auto()
    it is intended = auto()
    * for use by user-created pipelines */ = auto()
    rwPRIMITIVETYPEFORCEENUMSIZEINT = RWFORCEENUMSIZEINT
RwPrimitiveType = enum RwPrimitiveType




# RWPUBLICEND

#
# Global Types

# RWPUBLIC

RwIm2DGetNearScreenZMacro = lambda : None
(RWSRCGLOBAL(dOpenDevice).zBufferNear)

RwIm2DGetFarScreenZMacro = lambda : None
(RWSRCGLOBAL(dOpenDevice).zBufferFar)


RwRenderStateGetMacro = lambda _state, _value: None
(RWSRCGLOBAL(dOpenDevice).fpRenderStateGet(_state, _value))

RwRenderStateSetMacro = lambda _state, _value: None
(RWSRCGLOBAL(dOpenDevice).fpRenderStateSet(_state, _value))


RwIm2DRenderLineMacro = lambda _vertices, _numVertices, _vert1, _vert2: None
(RWSRCGLOBAL(dOpenDevice).fpIm2DRenderLine(_vertices, \ _numVertices, \ _vert1, _vert2))

RwIm2DRenderTriangleMacro = lambda _vertices, _numVertices, _vert1, _vert2, _vert3: None
(RWSRCGLOBAL(dOpenDevice).fpIm2DRenderTriangle(_vertices, \ _numVertices, \ _vert1, _vert2, _vert3))

RwIm2DRenderPrimitiveMacro = lambda _primType, _vertices, _numVertices: None
(RWSRCGLOBAL(dOpenDevice).fpIm2DRenderPrimitive(_primType, _vertices, _numVertices))

RwIm2DRenderIndexedPrimitiveMacro = lambda _primType, _vertices, _numVertices, _indices, _numIndices: None
(RWSRCGLOBAL(dOpenDevice).fpIm2DRenderIndexedPrimitive(_primType, \ _vertices, _numVertices, \ _indices, _numIndices))


#
# Function prototypes

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif                          /* __cplusplus */


    # #if (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) ))


    RwIm2DGetNearScreenZ = lambda : None
    def RwIm2DGetNearScreenZMacro():

        RwIm2DGetFarScreenZ = lambda : None
        def RwIm2DGetFarScreenZMacro():


            RwRenderStateGet = lambda _state, _value: None
            def RwRenderStateGetMacro(_state, _value):

                RwRenderStateSet = lambda _state, _value: None
                def RwRenderStateSetMacro(_state, _value):


                    RwIm2DRenderLine = lambda _vertices, _numVertices, _vert1, _vert2: None
                    def RwIm2DRenderLineMacro(_vertices, _numVertices, _vert1, _vert2):

                        RwIm2DRenderTriangle = lambda _vertices, _numVertices, _vert1, _vert2, _vert3: None
                        def RwIm2DRenderTriangleMacro(_vertices, _numVertices, _vert1, _vert2, _vert3):

                            RwIm2DRenderPrimitive = lambda _primType, _vertices, _numVertices: None
                            def RwIm2DRenderPrimitiveMacro(_primType, _vertices, _numVertices):

                                RwIm2DRenderIndexedPrimitive = lambda _primType, _vertices, _numVertices, _indices, _numIndices: None
                                def RwIm2DRenderIndexedPrimitiveMacro(_primType, _vertices, _numVertices, _indices, _numIndices):

                                    # #else /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */

                                    # Expose Z buffer range
                                    extern RwReal RwIm2DGetNearScreenZ(void)
    extern RwReal RwIm2DGetFarScreenZ(void)

    extern RwBool RwRenderStateGet(RwRenderState state, void *value)
    extern RwBool RwRenderStateSet(RwRenderState state, void *value)

    extern RwBool RwIm2DRenderLine(RwIm2DVertex *vertices, RwInt32 numVertices, RwInt32 vert1, RwInt32 vert2)
    extern RwBool RwIm2DRenderTriangle(RwIm2DVertex *vertices, RwInt32 numVertices, RwInt32 vert1, RwInt32 vert2, RwInt32 vert3 )
    extern RwBool RwIm2DRenderPrimitive(RwPrimitiveType primType, RwIm2DVertex *vertices, RwInt32 numVertices)
    extern RwBool RwIm2DRenderIndexedPrimitive(RwPrimitiveType primType, RwIm2DVertex *vertices, RwInt32 numVertices, RwImVertexIndex *indices, RwInt32 numIndices)

    # #endif /* (! ( defined(RWDEBUG) || defined(RWSUPPRESSINLINE) )) */


    # #ifdef    __cplusplus
# #endif                          /* __cplusplus */

# RWPUBLICEND

# #endif /* RWIMMEDI_H */
