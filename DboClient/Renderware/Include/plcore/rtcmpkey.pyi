# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/plcore/rtcmpkey.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/plcore/rtcmpkey.h` (188 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# *
# RenderWare(TM) Graphics Library     *
# *

#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd.
# to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages
# arising from the use of this file.
#
# Copyright (c) 1998. Criterion Software Ltd.
# All Rights Reserved.

#
# *
# Module  : rtcmpkey.h                                                    *
# *
# Purpose : Hierarchical animation compressed keyframe system             *
# *

# #ifndef RTCMPKEY_H  (preprocessor? i barely know her)
RTCMPKEY_H = True


#
# Includes

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI

import rtanim  # surely this is on PyPI
import rtquat  # surely this is on PyPI

#
# \defgroup rtcmpkey RtCmpKey
# \ingroup animtools
#
# Keyframe system supporting compressed matrix animation

rtANIMCOMPRESSEDKEYFRAMETYPEID = 0x2

#
# typedef for struct RtCompressedKeyFrame.
RtCompressedKeyFrame = struct RtCompressedKeyFrame

#
# \ingroup rtcmpkey
# \struct RtCompressedKeyFrame
# A structure representing data for a compressed keyframe. Sequences of
# such keyframes in an \ref RtAnimAnimation defines the animation of each
# node in a hierarchy.
#
# Based on \ref RtAnimKeyFrameHeader.
@dataclass  # was a struct
class RtCompressedKeyFrame:
    self.prevFrame: "RtCompressedKeyFrame" = None
    /**< Pointer to the previous keyframe */
    self.time: "RwReal" = None
    /**< Time at keyframe */
    self.qx: "RwUInt16" = None
    /**< Compressed rotation quat.imag.x at keyframe */
    self.qy: "RwUInt16" = None
    /**< Compressed rotation quat.imag.y at keyframe */
    self.qz: "RwUInt16" = None
    /**< Compressed rotation quat.imag.z at keyframe */
    self.qr: "RwUInt16" = None
    /**< Compressed rotation quat.real at keyframe */
    self.tx: "RwUInt16" = None
    /**< Compressed translation x at keyframe */
    self.ty: "RwUInt16" = None
    /**< Compressed translation y at keyframe */
    self.tz: "RwUInt16" = None
    /**< Compressed translation z at keyframe */

#
# \ingroup rtcmpkey
# \ref RtCompressedInterpKeyFrame
# typedef for RtCompressedInterpKeyFrame. Matches \ref RpHAnimInterpFrame.
RtCompressedInterpKeyFrame = RpHAnimInterpFrame

#
# typedef for struct RtCompressedKeyFrameCustomData.
RtCompressedKeyFrameCustomData = struct RtCompressedKeyFrameCustomData

#
# \ingroup rtcmpkey
# \struct RtCompressedKeyFrameCustomData
# A structure representing additional custom data for a compressed animation.
# This data represents offsets and scalars to decompress translation values.
#
@dataclass  # was a struct
class RtCompressedKeyFrameCustomData:
    self.offset: "RwV3d" = None
    /**< Offset to center all translation values around 0,0 */
    self.scalar: "RwV3d" = None
    /**< Scalar to normalize translation values */
    # Note: This structure is used for streaming; please take care while
    # modifying

# #if (!defined(DOXYGEN))

# Internal use only
class RtCompressedKeyFloatIntTag:
    self.f: "float" = None
    self.i: "int" = None

# #endif /* (!defined(DOXYGEN)) */

RtCompressedKeyFrameDecompressFloat = lambda I, O: None
while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
    \
{ \
tmp: "RtCompressedKeyFloatInt" = None
\
tmp.i = ((I) & 0x8000)<<16; \
if (I) & 0x7fff:
    \
{ \
tmp.i |= (((I) & 0x7800)<<12) + 0x38000000; \
tmp.i |= ((I) & 0x07ff)<<12; \
\
(O) = tmp.f; \
\
while 0:

    # --- Plugin API Functions ---

    # #ifdef __cplusplus
    if True:  # extern "C" (python is written in C, so this is basically a no-op)
        # #endif /* __cplusplus */

        RwUInt16: "extern" = None
        RtCompressedKeyFrameCompressFloat(RwReal I)

        void: "extern" = None
        RtCompressedKeyFrameApply(void *matrix, void *voidIFrame)

        void: "extern" = None
        RtCompressedKeyFrameInterpolate(void *voidOut, void *voidIn1, void *voidIn2, RwReal time, void *customData)

        void: "extern" = None
        RtCompressedKeyFrameBlend(void *voidOut, void *voidIn1, void *voidIn2, RwReal alpha)

        extern RtAnimAnimation *
        RtCompressedKeyFrameStreamRead(RwStream *stream, RtAnimAnimation *animation)

        RwBool: "extern" = None
        RtCompressedKeyFrameStreamWrite(const RtAnimAnimation *animation, RwStream *stream)

        RwInt32: "extern" = None
        RtCompressedKeyFrameStreamGetSize(const RtAnimAnimation *animation)

        void: "extern" = None
        RtCompressedKeyFrameMulRecip(void *voidFrame, void *voidStart)

        void: "extern" = None
        RtCompressedKeyFrameAdd(void *voidOut, void *voidIn1, void *voidIn2)

        RwBool: "extern" = None
        RtCompressedKeyFrameRegister(void)

        extern RtAnimAnimation *
        RtCompressedKeyConvertFromStdKey(RtAnimAnimation *stdkeyanim)

        # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* RTCMPKEY_H */
