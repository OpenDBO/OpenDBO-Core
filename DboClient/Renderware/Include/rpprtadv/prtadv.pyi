# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/prtadv.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/prtadv.h` (970 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     prtadv.h
#
# Abstract : Basic Particle Engine in RenderWare
#
#
#
# This file is a product of Criterion Software Ltd.
#
# This file is provided as is with no warranties of any kind and is
# provided without any obligation on Criterion Software Ltd. or
# Canon Inc. to assist in its use or modification.
#
# Criterion Software Ltd. will not, under any
# circumstances, be liable for any lost revenue or other damages arising
# from the use of this file.
#
# Copyright (c) 1998 Criterion Software Ltd.
# All Rights Reserved.
#
# RenderWare is a trademark of Canon Inc.
#

# #ifndef PRTADV_HDR  (preprocessor? i barely know her)
PRTADV_HDR = True

# RWPUBLIC

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpprtstd import *  # noqa: F403 (it is fine)

from rpprtadv.rpe import *  # noqa: F403 (it is fine)

#
#
# doxygen defgroups
#

#
# \defgroup rpprtadv RpPrtAdv
# \ingroup fxpack
#
# Advanced Particle Animation Plugin for RenderWare Graphics.


#
# \defgroup rpprtadvmanage RpPrtAdv Tools and Management
# \ingroup rpprtadv


#
# \defgroup prtadvcircle Circular and Cylindrical Shaped Emitters
# \ingroup rpprtadv


#
# \defgroup prtadvsphere Spherical Shaped Emitters
# \ingroup rpprtadv


#
# \defgroup prtadvpointlist Point List Based Emitters
# \ingroup rpprtadv


#
# \defgroup prtadvmultiprop Multi-Property Animations
# \ingroup rpprtadv


#
# \defgroup prtadvprtemitter Particle-Emitter Animations
# \ingroup rpprtadv


#
# \defgroup prtadvtexstep Stepped Texture Coordinate Animations (non-interpolated)
# \ingroup rpprtadv


#
#
#
#


#
#
#
#

RPPRTADVPROPERTYCODE = lambda _code: ((0x01 << 24) | (_code))

rpPRTADVPROPERTYCODEEMITTERPRTCHAIN = RPPRTADVPROPERTYCODE(0)
rpPRTADVPROPERTYCODEEMITTERPRTEMITTER = RPPRTADVPROPERTYCODE(1)
rpPRTADVPROPERTYCODEEMITTERPRTMULTICOLOR = RPPRTADVPROPERTYCODE(2)
rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDS = RPPRTADVPROPERTYCODE(3)
rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDSSTEP = RPPRTADVPROPERTYCODE(4)
rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE = RPPRTADVPROPERTYCODE(5)
rpPRTADVPROPERTYCODEEMITTERPOINTLIST = RPPRTADVPROPERTYCODE(6)
rpPRTADVPROPERTYCODEEMITTERCIRCLE = RPPRTADVPROPERTYCODE(7)
rpPRTADVPROPERTYCODEEMITTERSPHERE = RPPRTADVPROPERTYCODE(8)

rpPRTADVPROPERTYCODEPARTICLECHAIN = RPPRTADVPROPERTYCODE(0)
rpPRTADVPROPERTYCODEPARTICLEEMITTER = RPPRTADVPROPERTYCODE(1)
rpPRTADVPROPERTYCODEPARTICLEMULTICOLOR = RPPRTADVPROPERTYCODE(2)
rpPRTADVPROPERTYCODEPARTICLEMULTITEXCOORDS = RPPRTADVPROPERTYCODE(3)
rpPRTADVPROPERTYCODEPARTICLEMULTITEXCOORDSSTEP = RPPRTADVPROPERTYCODE(4)
rpPRTADVPROPERTYCODEPARTICLEMULTISIZE = RPPRTADVPROPERTYCODE(5)

# Emitter type Flags
rpPRTADVEMITTERPROPERTYCOUNT = (rpPRTSTDEMITTERPROPERTYCOUNT + 8)
# Standard properties                                    0x000000FF

# stackable properties                                   0x0000FF00

rpPRTADVEMITTERDATAFLAGPRTEMITTER = 0x00000100
rpPRTADVEMITTERDATAFLAGMULTICOLOR = 0x00000200
rpPRTADVEMITTERDATAFLAGMULTITEXCOORDS = 0x00000400
rpPRTADVEMITTERDATAFLAGMULTITEXCOORDSSTEP = 0x00000800
rpPRTADVEMITTERDATAFLAGMULTISIZE = 0x00001000
#
# #define rpPRTADVEMITTERDATAFLAGx                          0x00002000
# #define rpPRTADVEMITTERDATAFLAGx                          0x00004000
# #define rpPRTADVEMITTERDATAFLAGx                          0x00008000
# Emitter Type                                           0x00FF0000


rpPRTADVEMITTERDATAFLAGPOINTLIST = 0x00010000
rpPRTADVEMITTERDATAFLAGCIRCLE = 0x00020000
rpPRTADVEMITTERDATAFLAGSPHERE = 0x00030000

#
# #define rpPRTADVEMITTERDATAFLAGx                          0x00030000
# #define rpPRTADVEMITTERDATAFLAGx                          0x00040000
# #define rpPRTADVEMITTERDATAFLAGx                          0x00050000
# #define rpPRTADVEMITTERDATAFLAGx                          0x00060000
# #define rpPRTADVEMITTERDATAFLAGx                          0x00070000
# #define rpPRTADVEMITTERDATAFLAGx                          0x00090000
# #define rpPRTADVEMITTERDATAFLAGx                          0x000a0000
# #define rpPRTADVEMITTERDATAFLAGx                          0x000b0000
# #define rpPRTADVEMITTERDATAFLAGx                          0x000c0000
# #define rpPRTADVEMITTERDATAFLAGx                          0x000d0000
# #define rpPRTADVEMITTERDATAFLAGx                          0x000e0000


# Particle type Flags

rpPRTADVPARTICLEPROPERTYCOUNT = (rpPRTSTDPARTICLEPROPERTYCOUNT + 5)
# Standard properties                                    0x000000FF

# stackable properties                                   0x0000FF00

rpPRTADVPARTICLEDATAFLAGPRTEMITTER = 0x00000100
rpPRTADVPARTICLEDATAFLAGMULTICOLOR = 0x00000200
rpPRTADVPARTICLEDATAFLAGMULTITEXCOORDS = 0x00000400
rpPRTADVPARTICLEDATAFLAGMULTITEXCOORDSSTEP = 0x00000800
rpPRTADVPARTICLEDATAFLAGMULTISIZE = 0x00001000
#
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00000400
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00000800
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00001000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00002000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00004000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00008000

# Particle Type                                           0x00FF0000

#
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00010000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00020000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00030000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00040000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00050000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00060000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00070000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x00090000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x000a0000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x000b0000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x000c0000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x000d0000
# #define rpPRTADVPARTICLEDATAFLAGx                          0x000e0000

#
#
#
#

RPPRTADVPROPERTYSIZEPARTICLEMULTICOLOR = lambda _numFrame: None
(len(RpPrtAdvPrtMultiColor) + \ ((_numFrame) * len(RwReal)) + \ ((_numFrame) * len(RwRGBAReal) * 2))

RPPRTADVPROPERTYSIZEPARTICLEMULTITEXCOORDS = lambda _numFrame: None
(len(RpPrtAdvPrtMultiTexCoords) + \ ((_numFrame) * len(RwReal)) + \ ((_numFrame) * len(RwTexCoords) * 4))

RPPRTADVPROPERTYSIZEPARTICLEMULTITEXSTEP = lambda _numFrame: None
(len(RpPrtAdvPrtTexStep) + \ ((_numFrame) * len(RwReal)) + \ ((_numFrame) * len(RwTexCoords) * 2))

RPPRTADVPROPERTYSIZEPARTICLEMULTISIZE = lambda _numFrame: None
(len(RpPrtAdvPrtMultiSize) + \ ((_numFrame) * len(RwReal)) + \ ((_numFrame) * len(RwV2d) * 2))

#
#
#
#


# typedef RpPrtStdEmitter *
(*RpPrtAdvParticleEmitterCallBack)
(RpAtomic *atomic, RpPrtStdEmitter *emt, void *prt, void *data)


#
#
#
#

# #if (!defined(DOXYGEN))
RpPrtAdvEmitterPrtChain = struct RpPrtAdvEmitterPrtChain

#
# \ingroup rpprtadv
# \struct RpPrtAdvEmitterPrtChain
#
# Might be dropped
@dataclass  # was a struct
class RpPrtAdvEmitterPrtChain:
    self.numPrtChain: "RwInt32" = None
    /**<stuff */
    self.numPrtChainBias: "RwInt32" = None
    /**<stuff */
# #endif

RpPrtAdvPrtEmitterEmitter = RpPrtAdvEmtPrtEmt

RpPrtAdvEmtPrtEmt = struct RpPrtAdvEmtPrtEmt

#
# \ingroup prtadvprtemitter
# \struct RpPrtAdvEmtPrtEmt
#
# Properties for the PrtEmitter emitter type, that allow each particle to
# control a sub-emitter.
@dataclass  # was a struct
class RpPrtAdvEmtPrtEmt:
    self.time: "RwReal" = None
    /**<Time before first
    * emission of the
    * sub-emitter.*/
    self.timeBias: "RwReal" = None
    /**<Time bias.*/
    self.timeGap: "RwReal" = None
    /**<Time gap between each
    * emission of the
    * sub-emitter.*/
    self.timeGapBias: "RwReal" = None
    /**<Time gap bias.*/
    self.emitter: "RpPrtStdEmitter" = None
    /**<Pointer to the
    * sub-emitter.*/


RpPrtAdvEmitterPrtColorItem = RpPrtAdvEmtPrtColorItem

RpPrtAdvEmtPrtColorItem = struct RpPrtAdvEmtPrtColorItem

#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvEmtPrtColorItem
#
# Used to store each color keyframe when using the MultiColors particles.
@dataclass  # was a struct
class RpPrtAdvEmtPrtColorItem:
    self.time: "RwReal" = None
    /**<Time.*/
    self.timeBias: "RwReal" = None
    /**<Time bias.*/
    self.midCol: "RwRGBAReal" = None
    /**<Color.*/
    self.midColBias: "RwRGBAReal" = None
    /**<Color bias.*/

RpPrtAdvPrtMultiColorEmitter = RpPrtAdvEmtPrtMultiColor

RpPrtAdvEmtPrtMultiColor = struct RpPrtAdvEmtPrtMultiColor

#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvEmtPrtMultiColor
#
# Properties for the MultiColor emitter type, that allow particles' colors to
# be interpolated through several colors.
#
@dataclass  # was a struct
class RpPrtAdvEmtPrtMultiColor:
    self.numCol: "RwUInt32" = None
    /**<Number of steps.*/
    self.list: "RpPrtAdvEmtPrtColorItem" = None
    /**<Pointer to the
    * \ref RpPrtAdvEmtPrtColorItem
    * describing the different step
    * of the color animation.*/

    self.offsetTime: "RwUInt32" = None
    /**< Internal usage */
    self.offsetStartCol: "RwUInt32" = None
    /**< Internal usage */
    self.offsetDeltaCol: "RwUInt32" = None
    /**< Internal usage */

RpPrtAdvEmitterPrtTexCoordsItem = RpPrtAdvEmtPrtTexCoordsItem

RpPrtAdvEmtPrtTexCoordsItem = struct RpPrtAdvEmtPrtTexCoordsItem

#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvEmtPrtTexCoordsItem
#
# Used to store each Texture Coordinates keyframe when using the MultiTexCoords
# particles.
@dataclass  # was a struct
class RpPrtAdvEmtPrtTexCoordsItem:
    self.time: "RwReal" = None
    /**<Time.*/
    self.timeBias: "RwReal" = None
    /**<Time bias.*/
    self.midUV0: "RwTexCoords" = None
    /**<Top-Left UV set.*/
    self.midUV0Bias: "RwTexCoords" = None
    /**<Top-Left UV set bias.*/
    self.midUV1: "RwTexCoords" = None
    /**<Bottom-Right UV set.*/
    self.midUV1Bias: "RwTexCoords" = None
    /**<Bottom-Right UV set
    * bias.*/

RpPrtAdvPrtMultiTexCoordsEmitter = RpPrtAdvEmtPrtMultiTexCoords

RpPrtAdvEmtPrtMultiTexCoords = struct RpPrtAdvEmtPrtMultiTexCoords

#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvEmtPrtMultiTexCoords
#
# Properties for the MultiTexCoords emitter type, that allow particles' texture
# coordinates to be interpolated through several texture coordinates.
@dataclass  # was a struct
class RpPrtAdvEmtPrtMultiTexCoords:
    self.numTex: "RwUInt32" = None
    /**<Number of steps.*/
    self.list: "RpPrtAdvEmtPrtTexCoordsItem" = None
    /**<Pointer to the
    * \ref RpPrtAdvEmtPrtTexCoordsItem
    * describing the different step
    * of the texture coordinates
    * animation.*/

    self.offsetTime: "RwUInt32" = None
    /**< Internal usage */
    self.offsetStartUV0: "RwUInt32" = None
    /**< Internal usage */
    self.offsetDeltaUV0: "RwUInt32" = None
    /**< Internal usage */
    self.offsetStartUV1: "RwUInt32" = None
    /**< Internal usage */
    self.offsetDeltaUV1: "RwUInt32" = None
    /**< Internal usage */

RpPrtAdvEmitterPrtSizeItem = RpPrtAdvEmtPrtSizeItem

RpPrtAdvEmtPrtSizeItem = struct RpPrtAdvEmtPrtSizeItem

#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvEmtPrtSizeItem
#
# Used to store each size keyframe when using the MultiSize particles.
@dataclass  # was a struct
class RpPrtAdvEmtPrtSizeItem:
    self.time: "RwReal" = None
    /**<Time.*/
    self.timeBias: "RwReal" = None
    /**<Time bias.*/
    self.midSize: "RwV2d" = None
    /**<Size.*/
    self.midSizeBias: "RwV2d" = None
    /**<Size bias.*/

RpPrtAdvPrtMultiSizeEmitter = RpPrtAdvEmtPrtMultiSize

RpPrtAdvEmtPrtMultiSize = struct RpPrtAdvEmtPrtMultiSize

#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvEmtPrtMultiSize
#
# Properties for the MultiSize emitter type, that allow particles' size to be
# interpolated through several sizes.
@dataclass  # was a struct
class RpPrtAdvEmtPrtMultiSize:
    self.numSize: "RwUInt32" = None
    /**<Number of steps.*/
    self.list: "RpPrtAdvEmtPrtSizeItem" = None
    /**<Pointer to the
    * \ref RpPrtAdvEmtPrtSizeItem
    * describing the different
    * step of the size
    * animation.*/

    self.offsetTime: "RwUInt32" = None
    /**< Internal usage */
    self.offsetStartSize: "RwUInt32" = None
    /**< Internal usage */
    self.offsetDeltaSize: "RwUInt32" = None
    /**< Internal usage */

RpPrtAdvPointListEmitter = RpPrtAdvEmtPointList

RpPrtAdvEmtPointList = struct RpPrtAdvEmtPointList

#
# \ingroup prtadvpointlist
# \struct RpPrtAdvEmtPointList
#
# Properties for the PointList emitter type, that allow to use a list of point
# (and an optional direction) to vary the particle's position
# (and optionally it's initial velocity).
@dataclass  # was a struct
class RpPrtAdvEmtPointList:
    self.numPoint: "RwUInt32" = None
    /**<Number of points
    * in the list.*/
    self.lastPoint: "RwUInt32" = None
    /**<Index of the
    * last point used to
    * emit particles.*/
    self.useDirection: "RwBool" = None
    /**<Use or not the
    * direction list to
    * generate the initial
    * velocity of the
    * particles.*/
    self.random: "RwBool" = None
    /**<Set if the points
    * are to be used
    * randomly.*/
    self.pointList: "RwV3d" = None
    /**<Pointer to the
    * list of point.*/
    self.directionList: "RwV3d" = None
    /**<Pointer to the
    * list of directions.*/

RpPrtAdvCircleEmitter = RpPrtAdvEmtCircle

RpPrtAdvEmtCircle = struct RpPrtAdvEmtCircle

#
# \ingroup prtadvcircle
# \struct RpPrtAdvEmtCircle
#
# Properties for the circular emitter type, that allow to use a circular, disc or
# cylindrical shaped emitter.
@dataclass  # was a struct
class RpPrtAdvEmtCircle:
    self.radius: "RwReal" = None
    /**<Radius.*/
    self.radiusGap: "RwReal" = None
    /**<Width of the
    * disc.*/
    self.height: "RwReal" = None
    /**<Height of the
    * shape.*/

    self.useCircleEmission: "RwBool" = None
    /**<Set to generate
    * the particle
    * initial velocity
    * using it's
    * position on the
    * shape.*/
    self.dirRotation: "RwReal" = None
    /**<Rotate the
    * initial velocity
    * around the circle
    * (used when
    * \ref useCircleEmission
    * is set to True).*/

RpPrtAdvSphereEmitter = RpPrtAdvEmtSphere

RpPrtAdvEmtSphere = struct RpPrtAdvEmtSphere

#
# \ingroup prtadvsphere
# \struct RpPrtAdvEmtSphere
#
# Properties for the spherical emitter type, that allow to use a spherical shaped emitter.
@dataclass  # was a struct
class RpPrtAdvEmtSphere:
    self.radius: "RwReal" = None
    /**<Radius.*/
    self.radiusGap: "RwReal" = None
    /**<Width of the sphere.*/

    self.useSphereEmission: "RwBool" = None
    /**<Set to set the
    * particle initial
    * velocity using
    * it's position on
    * the shape.*/

RpPrtAdvParamPointList = struct RpPrtAdvParamPointList

#
# \ingroup rpprtadvmanage
# \struct RpPrtAdvParamPointList
#
# Contains the parameters needed to create a PointList emitter class.
#
@dataclass  # was a struct
class RpPrtAdvParamPointList:
    self.numPoint: "RwUInt32" = None
    /**<Number of point in
    * the list.*/
    self.haveDirection: "RwBool" = None
    /**<Set if you want a
    * direction list to
    * be created.*/

RpPrtAdvMultiPropParams = struct RpPrtAdvMultiPropParams

#
# \ingroup rpprtadvmanage
# \struct RpPrtAdvMultiPropParams
#
# Contains the parameters needed to create a multi-Colors/Size/Texture class.
@dataclass  # was a struct
class RpPrtAdvMultiPropParams:
    self.numFrames: "RwUInt32" = None
    /**<Desired number of
    * elements.*/

RpPrtAdvParamBlock = struct RpPrtAdvParamBlock

#
# \ingroup rpprtadvmanage
# \struct RpPrtAdvParamBlock
#
# Parametre block passed to the Emitter and the Particle class creation.
@dataclass  # was a struct
class RpPrtAdvParamBlock:
    self.pointList: "RpPrtAdvParamPointList" = None
    /**<PointList Parameters.*/

    self.colorFrames: "RpPrtAdvMultiPropParams" = None
    /**<MultiColor Parameters.*/

    self.sizeFrames: "RpPrtAdvMultiPropParams" = None
    /**<MultiSize Parameters.*/

    self.texFrames: "RpPrtAdvMultiPropParams" = None
    /**<MultiTexture Parameters.*/




#
#
#
#

RpPrtAdvParticleEmitter = RpPrtAdvPrtEmitter

RpPrtAdvPrtEmitter = struct RpPrtAdvPrtEmitter

#
# \ingroup prtadvprtemitter
# \struct RpPrtAdvPrtEmitter
#
# Properties for the PrtEmitter particle type, that allow each particle to
# control a sub-emitter.
@dataclass  # was a struct
class RpPrtAdvPrtEmitter:
    self.emtEmitTime: "RwReal" = None
    /**<Time before
    * next emission of
    * the sub-emitter.*/
    self.emtEmitTimeGap: "RwReal" = None
    /**<Time gap between
    * each emission of
    * the sub-emitter.*/

# #if (!defined(DOXYGEN))

RpPrtAdvParticleChain = struct RpPrtAdvParticleChain

#
# \ingroup rpprtadv
# \struct RpPrtAdvParticleChain
#
# Might be dropped
@dataclass  # was a struct
class RpPrtAdvParticleChain:
    self.numPrtChain: "RwInt32" = None
    /**<stuff */
    self.jitter: "RwV3d" = None
    /**<stuff */
    self.pos: "RwV3d" = None
    /**<stuff */
# #endif

RpPrtAdvParticleMultiColor = RpPrtAdvPrtMultiColor

RpPrtAdvPrtMultiColor = struct RpPrtAdvPrtMultiColor


#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvPrtMultiColor
#
# Properties for the MultiColor particle type, that allow particle's colors to
# be interpolated through several colors.
# These properties are generated by the MultiColor emitter.
@dataclass  # was a struct
class RpPrtAdvPrtMultiColor:
    self.currIndex: "RwUInt32" = None
    /**<Current position in the animation.*/

RpPrtAdvParticleMultiTexCoords = RpPrtAdvPrtMultiTexCoords

RpPrtAdvPrtMultiTexCoords = struct RpPrtAdvPrtMultiTexCoords

#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvPrtMultiTexCoords
#
# Properties for the MultiTexCoords particle type, that allow particle's
# texture coordinates to be interpolated through several texture coordinates.
# These properties are generated by the MultiTexCoords emitter.
@dataclass  # was a struct
class RpPrtAdvPrtMultiTexCoords:
    self.currIndex: "RwUInt32" = None
    /**<Current position in the animation.*/

RpPrtAdvParticleMultiTexCoordsStep = RpPrtAdvPrtTexStep

RpPrtAdvPrtTexStep = struct RpPrtAdvPrtTexStep

#
# \ingroup prtadvtexstep
# \struct RpPrtAdvPrtTexStep
#
# Properties for the MultiTexCoordsStep particle type, that allow particle's
# texture coordinates to be set one by one.
# These properties are generated by the MultiTexCoordsStep emitter.
@dataclass  # was a struct
class RpPrtAdvPrtTexStep:
    self.currIndex: "RwUInt32" = None
    /**<Current position in the animation.*/

RpPrtAdvParticleMultiSize = RpPrtAdvPrtMultiSize

RpPrtAdvPrtMultiSize = struct RpPrtAdvPrtMultiSize

#
# \ingroup prtadvmultiprop
# \struct RpPrtAdvPrtMultiSize
#
# Properties for the MultiSize particle type, that allow particle's sizes to be
# interpolated through several sizes.
# These properties are generated by the MultiSize emitter.
@dataclass  # was a struct
class RpPrtAdvPrtMultiSize:
    self.currIndex: "RwUInt32" = None
    /**<Current position in the animation.*/

#
#
#
#


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif         /* __cplusplus */

    # 

    RwBool: "extern" = None
    RpPrtAdvPluginAttach( void )


    # 
    extern RpPrtStdEmitterClass *
    RpPrtAdvEClassStdCreate( RwInt32 dataFlag, RpPrtAdvParamBlock *paramBlock)

    RwInt32: "extern" = None
    RpPrtAdvEClassStdCreateID( RwInt32 dataFlag )

    extern RpPrtStdParticleClass *
    RpPrtAdvPClassStdCreate( RwInt32 dataFlag, RpPrtAdvParamBlock *paramBlock )

    RwInt32: "extern" = None
    RpPrtAdvPClassStdCreateID( RwInt32 dataFlag )

    extern RpPrtStdEmitterClass *
    RpPrtAdvEClassStdSetupCB(RpPrtStdEmitterClass *eClass)

    extern RpPrtStdParticleClass *
    RpPrtAdvPClassStdSetupCB(RpPrtStdParticleClass *pClass)

    # 

    extern RpPrtStdEmitter *
    RpPrtAdvEmitterChainEmitCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdParticleBatch *
    RpPrtAdvParticleChainUpdateCB(RpPrtStdEmitter *emt, RpPrtStdParticleBatch *prtBatch, void *data)

    # 
    RpPrtAdvPrtEmitterUpdateCB = RpPrtAdvPrtEmtUpdateCB
    RpPrtAdvPrtEmitterEmitterEmitCB = RpPrtAdvEmtPrtEmtEmitCB
    RpPrtAdvPrtEmitterEmitterCloneCB = RpPrtAdvEmtPrtEmtCloneCB
    RpPrtAdvPrtEmitterEmitterStreamGetSizeCB = RpPrtAdvEmtPrtEmtStreamGetSizeCB
    RpPrtAdvPrtEmitterEmitterStreamReadCB = RpPrtAdvEmtPrtEmtStreamReadCB
    RpPrtAdvPrtEmitterEmitterStreamWriteCB = RpPrtAdvEmtPrtEmtStreamWriteCB

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPrtEmtEmitCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdParticleBatch *
    RpPrtAdvPrtEmtUpdateCB(RpPrtStdEmitter *emt, RpPrtStdParticleBatch *prtBatch, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPrtEmtCloneCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPrtEmtStreamGetSizeCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPrtEmtStreamReadCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPrtEmtStreamWriteCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    # 
    RpPrtAdvMultiPropParticleUpdateCB = RpPrtAdvPrtMultiPropUpdateCB
    RpPrtAdvMultiPropEmitterEmitCB = RpPrtAdvEmtMultiPropEmitCB
    RpPrtAdvMultiPropEmitterCloneCB = RpPrtAdvEmtMultiPropCloneCB
    RpPrtAdvMultiPropEmitterStreamGetSizeCB = RpPrtAdvEmtMultiPropStreamGetSizeCB
    RpPrtAdvMultiPropEmitterStreamReadCB = RpPrtAdvEmtMultiPropStreamReadCB
    RpPrtAdvMultiPropEmitterStreamWriteCB = RpPrtAdvEmtMultiPropStreamWriteCB
    RpPrtAdvMultiPropEmitterCreateCB = RpPrtAdvEmtMultiPropCreateCB

    extern RpPrtStdEmitter *
    RpPrtAdvEmtMultiPropEmitCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdParticleBatch *
    RpPrtAdvPrtMultiPropUpdateCB(RpPrtStdEmitter *emt, RpPrtStdParticleBatch *prtBatch, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtMultiPropCloneCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtMultiPropStreamGetSizeCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtMultiPropStreamReadCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtMultiPropStreamWriteCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtMultiPropCreateCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data __RWUNUSED__)

    # 
    RpPrtAdvTexStepParticleUpdateCB = RpPrtAdvPrtTexStepUpdateCB
    RpPrtAdvTexStepEmitterEmitCB = RpPrtAdvEmtTexStepEmitCB
    RpPrtAdvTexStepEmitterCloneCB = RpPrtAdvEmtTexStepCloneCB
    RpPrtAdvTexStepEmitterStreamGetSizeCB = RpPrtAdvEmtTexStepStreamGetSizeCB
    RpPrtAdvTexStepEmitterStreamReadCB = RpPrtAdvEmtTexStepStreamReadCB
    RpPrtAdvTexStepEmitterStreamWriteCB = RpPrtAdvEmtTexStepStreamWriteCB
    RpPrtAdvTexStepEmitterCreateCB = RpPrtAdvEmtTexStepCreateCB


    extern RpPrtStdEmitter *
    RpPrtAdvEmtTexStepEmitCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdParticleBatch *
    RpPrtAdvPrtTexStepUpdateCB(RpPrtStdEmitter *emt, RpPrtStdParticleBatch *prtBatch, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtTexStepCloneCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtTexStepStreamGetSizeCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtTexStepStreamReadCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtTexStepStreamWriteCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtTexStepCreateCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data __RWUNUSED__)

    # 
    RpPrtAdvPointListEmitterEmitCB = RpPrtAdvEmtPtListEmitCB
    RpPrtAdvPointListEmitterCloneCB = RpPrtAdvEmtPtListCloneCB
    RpPrtAdvPointListEmitterStreamGetSizeCB = RpPrtAdvEmtPtListStreamGetSizeCB
    RpPrtAdvPointListEmitterStreamReadCB = RpPrtAdvEmtPtListStreamReadCB
    RpPrtAdvPointListEmitterStreamWriteCB = RpPrtAdvEmtPtListStreamWriteCB
    RpPrtAdvPointListEmitterCreateCB = RpPrtAdvEmtPtListCreateCB

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPtListEmitCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPtListCloneCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPtListStreamGetSizeCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPtListStreamReadCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPtListStreamWriteCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtPtListCreateCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data __RWUNUSED__)

    # 
    RpPrtAdvCircleEmitterEmitCB = RpPrtAdvEmtCircleEmitCB
    RpPrtAdvCircleEmitterCloneCB = RpPrtAdvEmtCircleCloneCB
    RpPrtAdvCircleEmitterStreamGetSizeCB = RpPrtAdvEmtCircleStreamGetSizeCB
    RpPrtAdvCircleEmitterStreamReadCB = RpPrtAdvEmtCircleStreamReadCB
    RpPrtAdvCircleEmitterStreamWriteCB = RpPrtAdvEmtCircleStreamWriteCB

    extern RpPrtStdEmitter *
    RpPrtAdvEmtCircleEmitCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtCircleCloneCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtCircleStreamGetSizeCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtCircleStreamReadCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtCircleStreamWriteCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    # 
    RpPrtAdvSphereEmitterEmitCB = RpPrtAdvEmtSphereEmitCB
    RpPrtAdvSphereEmitterCloneCB = RpPrtAdvEmtSphereCloneCB
    RpPrtAdvSphereEmitterStreamGetSizeCB = RpPrtAdvEmtSphereStreamGetSizeCB
    RpPrtAdvSphereEmitterStreamReadCB = RpPrtAdvEmtSphereStreamReadCB
    RpPrtAdvSphereEmitterStreamWriteCB = RpPrtAdvEmtSphereStreamWriteCB

    extern RpPrtStdEmitter *
    RpPrtAdvEmtSphereEmitCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtSphereCloneCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtSphereStreamGetSizeCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtSphereStreamReadCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    extern RpPrtStdEmitter *
    RpPrtAdvEmtSphereStreamWriteCB(RpAtomic * atomic __RWUNUSED__, RpPrtStdEmitter *emt, void * data)

    # 

    # #ifdef    __cplusplus
# #endif         /* __cplusplus */


# RWPUBLICEND


# #endif /* PRTADV_HDR */
