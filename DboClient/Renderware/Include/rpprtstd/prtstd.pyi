# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/prtstd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/prtstd.h` (1198 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     rpprtstd.h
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

# #ifndef PRTSTD_HDR  (preprocessor? i barely know her)
PRTSTD_HDR = True

# RWPUBLIC

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)
from rpptank import *  # noqa: F403 (it is fine)

from rpprtstd.rpe import *  # noqa: F403 (it is fine)



#
#
#
#

#
# \defgroup rpprtstd RpPrtStd
# \ingroup particles
#
# Particle Animation Plugin for RenderWare Graphics.

#
# Current version stamp
rpPRTSTDVERSIONSTAMP = 3

#
# Random Number Generation Macros
PRTSTD_SRAND_MAX = 0xFFFFFFFF
PRTSTD_SRAND_IMAX = ((RwReal) 1.0 / PRTSTD_SRAND_MAX)

PRTSTD_SRAND = lambda _seed: ((_seed) = ((_seed) * 196314165 + 907633515))

# Real rand -1.0 .. + 1.0
PRTSTD_RSRAND = lambda _seed: ((((_seed) * PRTSTD_SRAND_IMAX) *
(RwReal) 2.0) - (RwReal) 1.0)



PRTSTD_2RSRAND2 = lambda _seed: ((((_seed) * PRTSTD_SRAND_IMAX) *
(RwReal)1.0))

#
# \ingroup rpprtstd
# \ref RpPrtStdParticleFlags, this type represents the different properties of
# a particle.
class RpPrtStdParticleFlags(IntEnum):
    rpPRTSTDPARTICLEFLAGEMITTER = 0x00000001
    /**<Particle is an emitter. */ = auto()

    rpPRTSTDPARTICLEFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpPrtStdParticleFlags = enum RpPrtStdParticleFlags

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterFlags, this type represents the different properties of
# an emitter.
class RpPrtStdEmitterFlags(IntEnum):
    rpPRTSTDEMITTERFLAGALIVE = 0x00000001
    /**< The emitter is alive and should not be removed */ = auto()
    rpPRTSTDEMITTERFLAGACTIVE = 0x00000002
    /**< This indicates the emitter is active or idle */ = auto()
    rpPRTSTDEMITTERFLAGPTANK = 0x00000004
    /**< The emitter uses the \ref rpptank */ = auto()
    rpPRTSTDEMITTERFLAGEMIT = 0x00000008
    /**< This indicates the emitter can emit new particles */ = auto()
    rpPRTSTDEMITTERFLAGUPDATE = 0x00000010
    /**< This indicates if the emitter is to be updated. */ = auto()
    rpPRTSTDEMITTERFLAGUPDATEPARTICLE = 0x00000020
    /**< This indicated if the emitter's particles are updated. */ = auto()
    rpPRTSTDEMITTERFLAGRENDER = 0x00000040
    /**< This indicates if the emitter is rendered. */ = auto()
    rpPRTSTDEMITTERFLAGRENDERPARTICLE = 0x00000080
    /**< This indicates if the emitter's particles are rendered. */ = auto()
    rpPRTSTDEMITTERFLAGNOBUFFERSWAP = 0x00000100
    /**< Internal usage */ = auto()
    rpPRTSTDEMITTERFLAGSTREAMREAD = 0x00000200
    /**< Internal usage */ = auto()
    rpPRTSTDEMITTERFLAGFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpPrtStdEmitterFlags = enum RpPrtStdEmitterFlags

#
#
#
#

rpPRTSTDPARTICLECALLBACKMAX = 7

#
# \ingroup rpprtstd
# \ref RpPrtStdParticleCallBackCode, this type represents the different callbacks for
# processing a \ref RpPrtStdParticleBatch. These callbacks will be called at various point for
# processing the particle's custom data.
class RpPrtStdParticleCallBackCode(IntEnum):
    rpPRTSTDPARTICLECALLBACKUPDATE = 0
    /**< Particle update callback */ = auto()
    rpPRTSTDPARTICLECALLBACKRENDER = auto()
    /**< Particle render callback */ = auto()
    rpPRTSTDPARTICLECALLBACKCREATE = auto()
    /**< Particle create callback */ = auto()
    rpPRTSTDPARTICLECALLBACKDESTROY = auto()
    /**< Particle destroy callback */ = auto()
    rpPRTSTDPARTICLECALLBACKFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpPrtStdParticleCallBackCode = enum RpPrtStdParticleCallBackCode

rpPRTSTDEMITTERCALLBACKMAX = 11

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterCallBackCode, this type represents the different callbacks for
# processing a \ref RpPrtStdEmitter. These callbacks will be called at various point for
# processing the emitter's custom data.
class RpPrtStdEmitterCallBackCode(IntEnum):
    rpPRTSTDEMITTERCALLBACKEMIT = 0
    /**< Emitter particle emission callback */ = auto()
    rpPRTSTDEMITTERCALLBACKBEGINUPDATE = auto()
    /**< Emitter begin update call back */ = auto()
    rpPRTSTDEMITTERCALLBACKENDUPDATE = auto()
    /**< Emitter end update callback */ = auto()
    rpPRTSTDEMITTERCALLBACKBEGINRENDER = auto()
    /**< Emitter begin render callback */ = auto()
    rpPRTSTDEMITTERCALLBACKENDRENDER = auto()
    /**< Emitter end render callback */ = auto()
    rpPRTSTDEMITTERCALLBACKCREATE = auto()
    /**< Emitter create callback */ = auto()
    rpPRTSTDEMITTERCALLBACKDESTROY = auto()
    /**< Emitter destroy callback */ = auto()
    rpPRTSTDEMITTERCALLBACKSTREAMREAD = auto()
    /**< Emitter stream input callback */ = auto()
    rpPRTSTDEMITTERCALLBACKSTREAMWRITE = auto()
    /**< Emitter stream output callback */ = auto()
    rpPRTSTDEMITTERCALLBACKSTREAMGETSIZE = auto()
    /**< Emitter stream get size callback */ = auto()
    rpPRTSTDEMITTERCALLBACKCLONE = auto()
    /**< Emitter clone  callback */ = auto()
    rpPRTSTDEMITTERCALLBACKFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpPrtStdEmitterCallBackCode = enum RpPrtStdEmitterCallBackCode

RpPrtStdPropertyCode = RwInt32

#
#
#
#

# typedef struct RpPrtStdEmitter RWALIGN(RpPrtStdEmitter, rwMATRIXALIGNMENT)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterCallBack
# \ref RpPrtStdEmitterCallBack represents the function called for processing
# a \ref RpPrtStdEmitter. There can several types of the functions, each performing a
# specific task defined by \ref RpPrtStdEmitterCallBackCode.
#
# \param atomic        A pointer to the emitter's parent atomic.
# \param emt           A pointer to the emitter.
# \param data          A pointer to user data.
#
# \return A pointer to the emitter on success. NULL otherwise.
# typedef RpPrtStdEmitter *
(*RpPrtStdEmitterCallBack)
(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

# typedef struct RpPrtStdParticleBatch RWALIGN(RpPrtStdParticleBatch, rwMATRIXALIGNMENT)
#
# \ingroup rpprtstd
# \ref RpPrtStdParticleCallBack represents the function called for processing
# a \ref RpPrtStdParticleBatch. There can be several types of the functions, each
# performing a specific task defined by \ref RpPrtStdParticleCallBackCode.
#
# \param emt           A pointer to the particle batch's parent emitter.
# \param prtBatch      A pointer to the particle batch.
# \param data          A pointer to user data.
#
# \return A pointer to the particle batch on success. NULL otherwise.
# typedef RpPrtStdParticleBatch *
(*RpPrtStdParticleCallBack)
(RpPrtStdEmitter *emt, RpPrtStdParticleBatch *prtBatch, void *data)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterCallBackArray represents a set of callback functions for
# processing a \ref RpPrtStdEmitter. All the functions are of the type \ref
# RpPrtStdEmitterCallBack.
#
# \see RpPrtStdEmitterCallBackCode
# typedef RpPrtStdEmitterCallBack
RpPrtStdEmitterCallBackArray[rpPRTSTDEMITTERCALLBACKMAX]

#
# \ingroup rpprtstd
# \ref RpPrtStdParticleCallBackArray represents a set of callback functions for
# processing a \ref RpPrtStdParticleBatch. All the functions are of the type \ref
# RpPrtStdParticleCallBack.
#
# \see RpPrtStdParticleCallBackCode
# typedef RpPrtStdParticleCallBack
RpPrtStdParticleCallBackArray[rpPRTSTDPARTICLECALLBACKMAX]


#
#
#
#

RpPrtStdPropertyTable = struct RpPrtStdPropertyTable

# typedef RpPrtStdPropertyTable *
(*_rpPrtStdPropTabCallBack)
(RpPrtStdPropertyTable *propTab)

RpPrtStdEmitterClass = struct RpPrtStdEmitterClass
#
# \ingroup rpprtstd
# \ref RpPrtStdEClassSetupCallBack represents the function called for setting up an
# emitter class's set of callback function. The callback function is called
# after an emitter class is streamed in.
#
# \param eClass        A pointer to an emitter class.
#
# \return A pointer to the emitter class on success. NULL otherwise.
# typedef RpPrtStdEmitterClass *
(*RpPrtStdEClassSetupCallBack)
(RpPrtStdEmitterClass *eClass)

RpPrtStdParticleClass = struct RpPrtStdParticleClass
#
# \ingroup rpprtstd
# \ref RpPrtStdPClassSetupCallBack represents the function called for setting up an
# emitter class's set of callback function. The callback function is called
# after an emitter class is streamed in.
#
# \param pClass        A pointer to a particle class.
#
# \return A pointer to the particle class on success. NULL otherwise.
# typedef RpPrtStdParticleClass *
(*RpPrtStdPClassSetupCallBack)
(RpPrtStdParticleClass *pClass)

#
#
#
#

#
# \ingroup rpprtstd
# \struct RpPrtStdPropertyTable
# A structure representing properties's data present in an emitter or
# particle.
# An emitter, or particle, are treated as a single block of memory. The
# property table is used to describe the data presents in the memory block.
# It stores the property's id, offset entry from the start of the memory
# block and size in bytes.
@dataclass  # was a struct
class RpPrtStdPropertyTable:
    self.propPtr: "RwUInt32" = None
    /**< Internal usage */
    self.next: "RpPrtStdPropertyTable" = None
    /**< Internal usage */

    self.id: "RwInt32" = None
    /**< Property table's id */
    self.refCount: "RwInt32" = None
    /**< Reference count. Internal usage */

    self.numProp: "RwInt32" = None
    /**< Number of properties in the table */
    self.maxProp: "RwInt32" = None
    /**< Internal usage */
    self.propID: "RwInt32" = None
    /**< Array of properties's id */
    self.propOffset: "RwInt32" = None
    /**< Array of properties's offset */
    self.propSize: "RwInt32" = None
    /**< Array of properties's size */
    self.propSizeUA: "RwInt32" = None
    /**< Internal usage */

#
# \ingroup rpprtstd
# \struct RpPrtStdEmitterClass
# A structure representing the collection of data and callbacks for an emitter. An emitter
# class is used to create emitters that share the same properties and callback functions.
# Once created, an emitter class cannot be altered. An emitter class should also not be
# destroyed if emitters of the class are still in use.
@dataclass  # was a struct
class RpPrtStdEmitterClass:
    self.next: "RpPrtStdEmitterClass" = None
    /**< Internal usage */

    self.id: "RwInt32" = None
    /**< Emitter class's id */
    self.refCount: "RwInt32" = None
    /**< Reference count. Internal usage */

    self.objSize: "RwInt32" = None
    /**< Size of the emitter */
    self.propTab: "RpPrtStdPropertyTable" = None
    /**< Reference to a table of emitter properties */

    self.numCallback: "RwInt32" = None
    /**< Number of callback arrays */
    self.callback: "RpPrtStdEmitterCallBackArray" = None
    /**< Array of emitter callback functions */

#
# \ingroup rpprtstd
# \struct RpPrtStdParticleClass
# A structure representing the collection of data and callbacks for a particle. A particle
# class is used to create particle that share the same properties and callback functions.
# Once created, a particle class cannot be altered. A particle class should also not be
# destroyed if particles of the class are still in use.
@dataclass  # was a struct
class RpPrtStdParticleClass:
    self.next: "RpPrtStdParticleClass" = None
    /**< Internal usage */

    self.id: "RwInt32" = None
    /**< Particle class's id */
    self.refCount: "RwInt32" = None
    /**< Reference count. Internal usage */

    self.objSize: "RwInt32" = None
    /**< Size of a particle */
    self.propTab: "RpPrtStdPropertyTable" = None
    /**< Reference to a table of particle properties */

    self.numCallback: "RwInt32" = None
    /**< Number of callback sets */
    self.callback: "RpPrtStdParticleCallBackArray" = None
    /**< Array of particle batch callback functions */


#
#
#
#

#
# \ingroup rpprtstd
# \struct RpPrtStdParticleBatch
# A structure repsenting a group of particles. For efficient, particles are stored
# in batches rather than individually. All live particles are stored at the head
# of batch with no gaps of dead particles. A counter is used to record the number of
# live particles in the batch. Once a batch has 0 live particles, it will removed
# from the emitter's active particle list to the inactive list.
# The first particle of the batch is given by an offset from the start of the
# particle batch.
@dataclass  # was a struct
class RpPrtStdParticleBatch:
    self.next: "RpPrtStdParticleBatch" = None
    /**< Pointer to the next particle batch */

    self.prtClass: "RpPrtStdParticleClass" = None
    /**< Pointer to the particle's class */

    self.numPrt: "RwInt32" = None
    /**< Number of particles in the batch */
    self.maxPrt: "RwInt32" = None
    /**< Maxium number of particles in batch */
    self.newPrt: "RwInt32" = None
    /**< Start of newly emitted particles in the batch */

    self.offset: "RwInt32" = None
    /**< Offset to the first particle, from the start of the
    * particle batch */

#
# \ingroup rpprtstd
# \struct RpPrtStdEmitter
# A structure repsenting the mandatory data set for any emitter. Each emitter contains information of
# itself and its particles, via the emitter class and particle class respectively. It also contains the
# list of particles, in batches, it had emitted.
# Optional data are stored immediately after the mandatory set. The contents of the optional data are
# described in the emitter class's property table. The offset from the property table are from the start
# of the emitter.
#
# The type of particles emitted are given by the particle class. Each emitter may have only emitter class
# and particle class and these should not be changed during the lifetime of the emitter and its particles.
# The emitter maintains two lists of particle batches, an acitive list, contain still active particles,
# and an inactive list. The maximum number of particles in each batch is given by the prtBatchMaxPrt field.
@dataclass  # was a struct
class RpPrtStdEmitter:
    self.next: "RpPrtStdEmitter" = None
    /**< Pointer to the next emitter */

    self.flag: "RwUInt32" = None
    /**< Emitter's property flag */

    self.atomic: "RpAtomic" = None
    /**< Pointer to emitter's parent atomic */

    self.emtClass: "RpPrtStdEmitterClass" = None
    /**< Pointer the emitter's class */

    self.prtActive: "RwInt32" = None
    /**< Number of particles emitted */
    self.prtBatchMaxPrt: "RwInt32" = None
    /**< Maximum number of particles per batch */
    self.prtClass: "RpPrtStdParticleClass" = None
    /**< Pointer to the particle's class */

    RpPrtStdParticleBatch *inactiveBatch, /**< Circular linked list of inactive particle batches */
    *activeBatch
    /**< Circular linked list of active particle batches */

    self.boundingSphere: "RwReal" = None
    /**< Emitter's bounding sphere. */



#
#
#
#

rpPRTSTDPROPERTYCODEEMITTER = 0
rpPRTSTDPROPERTYCODEEMITTERSTANDARD = 1
rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR = 2
rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS = 3
rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE = 4
rpPRTSTDPROPERTYCODEEMITTERPRTSIZE = 5
rpPRTSTDPROPERTYCODEEMITTERPTANK = 6
rpPRTSTDPROPERTYCODEEMITTERPRTVELOCITY = 7
rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX = 8

rpPRTSTDEMITTERPROPERTYCOUNT = 9

rpPRTSTDEMITTERDATAFLAGSTANDARD = 0x00000001
rpPRTSTDEMITTERDATAFLAGPRTCOLOR = 0x00000002
rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS = 0x00000004
rpPRTSTDEMITTERDATAFLAGPRT2DROTATE = 0x00000008
rpPRTSTDEMITTERDATAFLAGPRTSIZE = 0x00000010
rpPRTSTDEMITTERDATAFLAGPTANK = 0x00000020
rpPRTSTDEMITTERDATAFLAGPRTMATRIX = 0x00000040


RpPrtStdEmitterStandard = struct RpPrtStdEmitterStandard

#
# \ingroup rpprtstd
# \struct RpPrtStdEmitterStandard
# A structure represent the set of properties for a basic emitter. The structure is stored as
# a single optional data in the emitter property table.
#
# The basic emitter uses a 'time' variable to control particle emissions. A large time gap between
# emission can give pulse effects where as a small time gap produces a streaming effects. Particles
# can be emitted from a single point, line, area or a volume.
#
# Particles emitted from an emitter are of the same type. An emitter cannot emit different types of
# particles. Once an emitter has reached its maximum number of particles, no further particles are
# emitted until some of the existing particles have died.
#
# Most properties have a bias value to vary the property's value. This uses the seed field
# to give a degreee of randomness.
@dataclass  # was a struct
class RpPrtStdEmitterStandard:
    self.seed: "RwInt32" = None
    /**< Seed for random number generator */

    self.maxPrt: "RwInt32" = None
    /**< Maximum number of active particles */

    RwReal currTime, /**< Current timestamp for emitter */
    prevTime
    /**< Previous timestamp for emitter */
    self.force: "RwV3d" = None
    /**< External force applied to particles */

    RwV3d emtPos, /**< Emitter position */
    emtSize
    /**< Emitter size. This is the volume where particles
    * are emitted */
    RwReal emtEmitGap, /**< Time gap between emission */
    emtEmitGapBias, /**< Time gap bias */
    emtPrevEmitTime, /**< Previous particle emission time */
    emtEmitTime
    /**< Next particle emission time */
    RwInt32 emtPrtEmit, /**< Number of particle emit per emission */
    emtPrtEmitBias
    /**< Particle emission bias */

    RwReal prtInitVel, /**< Particle's initial speed */
    prtInitVelBias
    /**< Particle's initial speed bias */
    RwReal prtLife, /**< Particle's duration */
    prtLifeBias
    /**< Particle's duration bias */

    RwV3d prtInitDir, /**< Particle's initial direction */
    prtInitDirBias
    /**< particle's initial direction bias */

    self.prtSize: "RwV2d" = None
    /**< Particle's size. This is ignored if each
    * particle has its own size. */

    self.prtColor: "RwRGBA" = None
    /**< Particle's color. This is ignored if each
    * particle has its own colors. */

    self.prtDelta2DRotate: "RwReal" = None
    /**< Particle's 2D rotation in radians.
    * This is ignored if each particle has its own
    * rotation. */

    self.prtUV = [None] * 4  # was RwTexCoords[4]
    /**< Particle's texture coordindates */
    self.texture: "RwTexture" = None
    /**< Particle's texture */

    self.ltm: "RwMatrix" = None
    /**< LTM to transform particle coordinates from local space
    * to world space */

RpPrtStdEmitterPrtColor = struct RpPrtStdEmitterPrtColor
#
# \ingroup rpprtstd
# \struct RpPrtStdEmitterPrtColor
# An optional structure to represent the change in color of a particle from birth to death.
# The particles will start with the prtStartCol and ends with endPrtColor. The particle's
# life is used to interpolate the colors.
#
# If this structure is not present, then the particles will have a constant color.
@dataclass  # was a struct
class RpPrtStdEmitterPrtColor:
    RwRGBAReal prtStartCol, /**< Particle start color */
    prtStartColBias
    /**< Particle start color bias */
    RwRGBAReal prtEndCol, /**< Particle end color */
    prtEndColBias
    /**< Particle end color bias */

RpPrtStdEmitterPrtTexCoords = struct RpPrtStdEmitterPrtTexCoords

#
# \ingroup rpprtstd
# \struct RpPrtStdEmitterPrtTexCoords
# An optional structure to represent the change in texcoords of a particle from birth to death.
# The particles will start with prtStartUV0 and prtStartUV1 and ends with endPrtEndUV0 and endPrtEndUV1.
# The particle's life is used to interpolate the texcoords.
#
# A particle can have two texcoords representing the top left and bottom right respectively. By varying
# the texcoords can give an animated texture effect on a particle.
#
# If this structure is not present, then the particles will have a constant texcoords.
@dataclass  # was a struct
class RpPrtStdEmitterPrtTexCoords:
    RwTexCoords prtStartUV0, /**< Particle start top left texcoords */
    prtStartUV0Bias
    /**< Particle start top left texcoords bias */
    RwTexCoords prtEndUV0, /**< Particle end top left texcoords */
    prtEndUV0Bias
    /**< Particle end top left texcoords bias */
    RwTexCoords prtStartUV1, /**< Particle start bottom right texcoords */
    prtStartUV1Bias
    /**< Particle start botton right texcoords bias */
    RwTexCoords prtEndUV1, /**< Particle end bottom right texcoords */
    prtEndUV1Bias
    /**< Particle end bottom right texcoords bias */

RpPrtStdEmitterPrtSize = struct RpPrtStdEmitterPrtSize

#
# \ingroup rpprtstd
# \struct RpPrtStdEmitterPrtSize
# An optional structure to represent the change in size of a particle from birth to death.
# The particles will start with prtStartSize and ends with prtEndSize. The particle's life
# is used to interpolate the size.
#
# If this structure is not present, then the particles will have a constant size.
@dataclass  # was a struct
class RpPrtStdEmitterPrtSize:
    RwV2d prtStartSize, /**< Particle start size */
    prtStartSizeBias
    /**< Particle start size bias */
    RwV2d prtEndSize, /**< Particle end size */
    prtEndSizeBias
    /**< Particle end size bias */


#
# \ingroup rpprtstd
# A set of flag settings for use in the \ref RpPrtStdEmitterPrtMatrix flag
class RpPrtStdEmitterPrtMatrixFlags(IntEnum):
    rpPRTSTDEMITTERPRTMTXFLAGSCNSMTX = 0x00000001
    /**< Apply the prtCnsMtx matrix to = auto()
    * each particle if set */ = auto()
    RPPRTSTDEMITTERPRTMTXFLAGSFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpPrtStdEmitterPrtMatrixFlags = enum RpPrtStdEmitterPrtMatrixFlags

# typedef struct RpPrtStdEmitterPrtMatrix RWALIGN(RpPrtStdEmitterPrtMatrix, rwMATRIXALIGNMENT)

#
# \ingroup rpprtstd
# \struct RpPrtStdEmitterPrtMatrix
#
# An optional structure to construct a matrix for each particle during emissions. A particle
# can be represented as a single matrix. This gives the particles an orientation rather than
# just a simple position.
#
# This allows transformation to be applied to the particles, such as rotation. If
# \ref rpPRTSTDEMITTERPRTMTXFLAGSCNSMTX is set in the flag, then the prtCnsMatrix is applied to each
# particle during particle update.
#
# If this structure is not present, then it assumes the  particles will have just a position
# property.
@dataclass  # was a struct
class RpPrtStdEmitterPrtMatrix:
    self.prtCnsMtx: "RwMatrix" = None
    /**< Transformation matrix to be applied to each particle */

    RwV3d prtPosMtxAt, /**< Particle initial look at vector */
    prtPosMtxAtBias
    /**< Particle initial look at vector bias */
    RwV3d prtPosMtxUp, /**< Particle initial up vector. */
    prtPosMtxUpBias
    /**< Particle initial up vector bias */

    self.flags: "RwInt32" = None
    /**< Particle matrix flag. See \ref RpPrtStdEmitterPrtMatrixFlags */

RpPrtStdEmitterPrt2DRotate = struct RpPrtStdEmitterPrt2DRotate

#
# \ingroup rpprtstd
# \struct RpPrtStdEmitterPrt2DRotate
# An optional structure to represent the 2D rotation of a particle from birth to death.
# The particles will start with being rotated by prtStart2DRotate and ends with being rotated by prtEnd2DRotate.
# The rotation is specified in radians. The starting rotation must be between -PI and PI.
# Multiple revolutions can be obtained by specifying an end rotation > the start rotation + 2 PI.
#
# The particle's life is used to interpolate the size.
#
# If this structure is not present, then the particles will either have a global rotation or no rotation.
@dataclass  # was a struct
class RpPrtStdEmitterPrt2DRotate:
    RwReal prtStart2DRotate, /**< Particle start 2D rotate */
    prtStart2DRotateBias
    /**< Particle start 2D rotate bias */
    RwReal prtEnd2DRotate, /**< Particle end 2D rotate */
    prtEnd2DRotateBias
    /**< Particle end 2D rotate bias */

#
#
#
#



class RpPrtStdPTankPropertyCode(IntEnum):
    rpPRTSTDPTANKPROPPARTICLESMAX = 0
    rpPRTSTDPTANKPROPDATAFLAGS = auto()
    rpPRTSTDPTANKPROPPLATFORMFLAGS = auto()
    rpPRTSTDPTANKPROPPTANK = auto()
    rpPRTSTDPTANKPROPFORCEENUMSIZEINT = RWFORCEENUMSIZEINT

RpPrtStdPTankPropertyCode = enum RpPrtStdPTankPropertyCode

RpPrtStdEmitterPTank = struct RpPrtStdEmitterPTank

#
# \ingroup rpprtstd
# \struct RpPrtStdEmitterPTank
#
# A structure for storing the data required to create a RpPTank for use
# with the emitter. The structure allows the user to create a RpPTank
# manually.
@dataclass  # was a struct
class RpPrtStdEmitterPTank:
    RwUInt32 dataFlags, /**< Data flag used in RpPTank creation. See
    * \ref RpPTankAtomicCreate */
    platFlags, /**< Platform flag used in RpPTank creation. See
    * \ref RpPTankAtomicCreate */
    numPrt, /**< An integer representing the current number of active
    * particles */
    maxPrt, /**< An integer representing the maxiumum number of particles
    * stored in the RpPTank */
    updateFlags, /**< A flag representing the properties to be updated by
    * the particle emiiter during update. A user may select to
    * update some properties manually by unsetting the relevant
    * bits in the flag.
    * The flag settings are the same as \ref RpPTankDataFlags */
    emitFlags
    /**< A flag representing the properties to be initialized
    * by the particle emitter during particles emission. A user
    * may select to initialize some properties manually by
    * unsetting the relevant bits in the flag.
    * The flag settings are the same as \ref RpPTankDataFlags */
    self.pTank: "RpAtomic" = None
    /**< Pointer to the RpPTank \ref RpAtomic. */
    RwChar **dataInPtrs, /**< An array of pointers pointing to the particle's property
    * buffers in RpPTank. This array points to the input values to
    * be updated. The pointers must be incremented after each
    * particle is processed.
    * The size of the array is dependant on the number of particle
    * properties. The order of the properties is constant.
    * \see RpPTankDataLockFlags. */
    **dataOutPtrs
    /**< An array of pointers pointing to the particle's property
    * buffers in RpPTank. This array points to where updated values
    * are to be written. This can be in the input buffer or a
    * seperate output buffer. Dead particles are removed by being
    * overwritten by live particles. So the pointers should only
    * be incremented for each live particle updated.
    * The size of the array is dependant on the number of particle
    * properties. The order of the properties is constant.
    * \see RpPTankDataLockFlags. */
    self.dataStride: "RwInt32" = None
    /**< An array of \ref RwInt32 to store the stride of the
    * particle properties in the RpPTank. This is the value the
    * data pointers need to be incremented to the next particle.
    * The size of the array is dependant on the number of particle
    * properties. The order of the stride is constant.
    * \see RpPTankDataLockFlags. */
    self.strSrcBlend: "RwUInt32" = None
    /**< This is used to set the source blend mode for the RpPTank
    * \ref RpAtomic when it is created for the first time.
    * \see RpPTankAtomicSetBlendModes. */
    self.strDstBlend: "RwUInt32" = None
    /**< This is used to set the destination blend mode for the RpPTank
    * \ref RpAtomic when it is created for the first time.
    * \see RpPTankAtomicSetBlendModes. */
    self.strVtxABlend: "RwBool" = None
    /**< This is used to enable vertex alpha blending for the
    * RpTank \ref RpAtomic when it is created for the first time.
    * \see RpPTankAtomicSetVertexAlpha. */

#
#
#
#

rpPRTSTDPROPERTYCODEPARTICLESTANDARD = 0
rpPRTSTDPROPERTYCODEPARTICLEPOSITION = 1
rpPRTSTDPROPERTYCODEPARTICLECOLOR = 2
rpPRTSTDPROPERTYCODEPARTICLETEXCOORDS = 3
rpPRTSTDPROPERTYCODEPARTICLE2DROTATE = 4
rpPRTSTDPROPERTYCODEPARTICLESIZE = 5
rpPRTSTDPROPERTYCODEPARTICLEVELOCITY = 6
rpPRTSTDPROPERTYCODEPARTICLEMATRIX = 7

rpPRTSTDPARTICLEPROPERTYCOUNT = 8

rpPRTSTDPARTICLEDATAFLAGSTANDARD = 0x00000001
rpPRTSTDPARTICLEDATAFLAGPOSITION = 0x00000002
rpPRTSTDPARTICLEDATAFLAGCOLOR = 0x00000004
rpPRTSTDPARTICLEDATAFLAGTEXCOORDS = 0x00000008
rpPRTSTDPARTICLEDATAFLAG2DROTATE = 0x00000010
rpPRTSTDPARTICLEDATAFLAGSIZE = 0x00000020
rpPRTSTDPARTICLEDATAFLAGVELOCITY = 0x00000040
rpPRTSTDPARTICLEDATAFLAGMATRIX = 0x00000080


#
# \ingroup rpprtstd
# \struct RpPrtStdParticleStandard
# A structure represent the set of properties for a basic particle. This structure is mandatory
# for all particles.
# The structure contain the life duration of the particle. The particle will be removed when the current
# time is greater than the end time. The particle timer always starts at zero.
#
# The inverted end time is for interpolating optional particle properties.
RpPrtStdParticleStandard = struct RpPrtStdParticleStandard
@dataclass  # was a struct
class RpPrtStdParticleStandard:
    self.flag: "RwInt32" = None
    /**< Particle's property flag */
    RwReal currTime, /**< Particle's curr time */
    endTime, /**< Particle's end time */
    invEndTime
    /**< Particle's inv end for interpolation */


RpPrtStdParticleColor = struct RpPrtStdParticleColor

#
# \ingroup rpprtstd
# \struct RpPrtStdParticleColor
# A structure representing the change in a particle's color during its life time. The structure is optional
# and should not be used if particles have a constant color.
@dataclass  # was a struct
class RpPrtStdParticleColor:
    RwRGBAReal startCol, /**< Particle's end size bias */
    deltaCol
    /**< Particle's color rate of change */

RpPrtStdParticleTexCoords = struct RpPrtStdParticleTexCoords

#
# \ingroup rpprtstd
# \struct RpPrtStdParticleTexCoords
# A structure representing the change in a particle's texcoords during its life time. The structure is optional
# and should not be used if particles have a constant texcoords.
@dataclass  # was a struct
class RpPrtStdParticleTexCoords:
    RwTexCoords startUV0, /**< Particle's starting top left texcoords */
    startUV1
    /**< Particle's starting bottom right texcoords */
    RwTexCoords deltaUV0, /**< Particle's top left texcoords rate of change */
    deltaUV1
    /**< Particle's bottom right texcoords rate of change */

RpPrtStdParticleSize = struct RpPrtStdParticleSize

#
# \ingroup rpprtstd
# \struct RpPrtStdParticleSize
# A structure representing the change in a particle's size during its life time. The structure is optional
# and should not be used if particles have a constant size.
@dataclass  # was a struct
class RpPrtStdParticleSize:
    RwV2d startSize, /**< Particle's starting size */
    deltaSize
    /**< Particle's size rate of change */
    RwV2d currSize, /**< Particle's current size. Internal use only */
    invCurrSize
    /**< Particle's inverse current size. Internal use only */

RpPrtStdParticle2DRotate = struct RpPrtStdParticle2DRotate

#
# \ingroup rpprtstd
# \struct RpPrtStdParticle2DRotate
# A structure representing the changed in the 2D rotation of a particle during its life time. The structure is optional
# and should not be used if particles does not rotate or uses a matrix.
@dataclass  # was a struct
class RpPrtStdParticle2DRotate:
    RwReal start2DRotate, /**< Particle's starting 2D rotation */
    delta2DRotate
    /**< Particle's 2D rotation rate of change */


#
#
#
#

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif         /* __cplusplus */

    # 

    RwInt32: "extern" = None
    _rpPrtStdStreamGetVersion( void )

    RwBool: "extern" = None
    _rpPrtStdSetPropTabPostReadCBack(_rpPrtStdPropTabCallBack pTabCB)

    RwBool: "extern" = None
    _rpPrtStdGetPropTabPostReadCBack(_rpPrtStdPropTabCallBack *pTabCB)

    RwBool: "extern" = None
    _rpPrtStdSetPropTabDtorCBack(_rpPrtStdPropTabCallBack pTabCB)

    RwBool: "extern" = None
    _rpPrtStdGetPropTabDtorCBack(_rpPrtStdPropTabCallBack *pTabCB)

    extern RpPrtStdEmitter *
    _rpPrtStdEmitterCopy(RpPrtStdEmitter *dstEmt, RpPrtStdEmitter *emt)

    # 

    RwBool: "extern" = None
    RpPrtStdPluginAttach( void )

    # 

    RwBool: "extern" = None
    RpAtomicIsParticleEmitter(RpAtomic *atomic)

    extern RpAtomic *
    RpPrtStdAtomicCreate(RpPrtStdEmitterClass *eClass, void *data)

    extern RpAtomic *
    RpPrtStdAtomicUpdate(RpAtomic *atomic, void *data)

    extern RpAtomic *
    RpPrtStdAtomicSetEmitter(RpAtomic *atomic, RpPrtStdEmitter *emt)

    extern RpPrtStdEmitter *
    RpPrtStdAtomicGetEmitter(RpAtomic *atomic)

    extern RpAtomic *
    RpPrtStdAtomicForAllEmitter(RpAtomic *atomic, RpPrtStdEmitterCallBack callback, void *data)

    extern RpAtomic *
    RpPrtStdAtomicAddEmitter(RpAtomic *, RpPrtStdEmitter *emt)


    # 


    extern RpPrtStdEmitter *
    RpPrtStdEmitterCreate(RpPrtStdEmitterClass *eClass, void * data)

    RwBool: "extern" = None
    RpPrtStdEmitterDestroy(RpPrtStdEmitter *emt)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterClone(RpPrtStdEmitter *emt)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterForAllParticleBatch(RpPrtStdEmitter *emt, RpPrtStdParticleCallBack callback, void * data)


    extern RpPrtStdEmitter *
    RpPrtStdEmitterAddEmitter(RpPrtStdEmitter *emtHead, RpPrtStdEmitter *emt)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterLinkPTank(RpPrtStdEmitter *emt,RpAtomic *ptank)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterCreatePTank(RpPrtStdEmitter *emt)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterDestroyParticleBatch(RpPrtStdEmitter *emt)

    extern RpPrtStdParticleBatch *
    RpPrtStdEmitterNewParticleBatch(RpPrtStdEmitter *emt)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterAddParticleBatch(RpPrtStdEmitter *emt, RpPrtStdParticleBatch *prtBatch)


    extern RpPrtStdEmitter *
    RpPrtStdEmitterSetPClass(RpPrtStdEmitter *emt, RpPrtStdParticleClass *pClass, RwInt32 maxPrt)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterGetPClass(RpPrtStdEmitter *emt, RpPrtStdParticleClass **pClass, RwInt32 *maxPrt)


    # 

    extern RpPrtStdParticleBatch *
    RpPrtStdParticleBatchCreate(RpPrtStdParticleClass *pClass, RwInt32 maxPrt)

    RwBool: "extern" = None
    RpPrtStdParticleBatchDestroy(RpPrtStdParticleBatch *prtBatch)

    extern RpPrtStdParticleBatch *
    RpPrtStdParticleBatchAddBatch(RpPrtStdParticleBatch *prtBatchHead, RpPrtStdParticleBatch *prtBatch)

    # 

    extern RpPrtStdPropertyTable *
    RpPrtStdPropTabCreate(RwInt32 numProp, RwInt32 *propID, RwInt32 *propStride)

    RwBool: "extern" = None
    RpPrtStdPropTabDestroy(RpPrtStdPropertyTable *propTab)

    extern RpPrtStdPropertyTable *
    RpPrtStdPropTabAppend(RpPrtStdPropertyTable *propTab, RwInt32 numProp, RwInt32 *propID, RwInt32 *propStride)

    extern RpPrtStdPropertyTable *
    RpPrtStdPropTabGetProperties(RpPrtStdPropertyTable *propTab, RwInt32 *numProp, RwInt32 **propID, RwInt32 **propOffset, RwInt32 **propSize)

    RwInt32: "extern" = None
    RpPrtStdPropTabGetPropOffset(RpPrtStdPropertyTable *propTab, RwInt32 propID)

    RwInt32: "extern" = None
    RpPrtStdPropTabGetPropIndex(RpPrtStdPropertyTable *propTab, RwInt32 propID)


    extern RpPrtStdPropertyTable *
    RpPrtStdPropTabGet(RwInt32 id)

    extern RpPrtStdPropertyTable *
    RpPrtStdPropTabGetByProperties(RwInt32 numProp, RwInt32 *propID, RwInt32 *propStride)

    extern RpPrtStdPropertyTable *
    RpPrtStdPropTabStreamRead(RwStream *stream)

    extern RpPrtStdPropertyTable *
    RpPrtStdPropTabStreamWrite(RpPrtStdPropertyTable *eClass, RwStream *stream)

    RwInt32: "extern" = None
    RpPrtStdPropTabStreamGetSize(RpPrtStdPropertyTable *eClass)
    # 

    RwBool: "extern" = None
    RpPrtStdEClassDestroy(RpPrtStdEmitterClass *eClass)

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassCreate( void )

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassSetCallBack(RpPrtStdEmitterClass *eClass, RwInt32 numCallback, RpPrtStdEmitterCallBackArray *emtCB)

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassGetCallBack(RpPrtStdEmitterClass *eClass, RwInt32 *numCallback, RpPrtStdEmitterCallBackArray **emtCB)

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassSetPropTab(RpPrtStdEmitterClass *eClass, RpPrtStdPropertyTable *propTab)

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassGetPropTab(RpPrtStdEmitterClass *eClass, RpPrtStdPropertyTable **propTab)


    extern RpPrtStdEmitterClass *
    RpPrtStdEClassGet(RwInt32 id)

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassGetByPropTab(RpPrtStdPropertyTable *propTab)

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassStreamRead(RwStream *stream)

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassStreamWrite(RpPrtStdEmitterClass *eClass, RwStream *stream)

    RwInt32: "extern" = None
    RpPrtStdEClassStreamGetSize(RpPrtStdEmitterClass *eClass)

    # 

    extern RpPrtStdParticleClass *
    RpPrtStdPClassCreate( void )

    RwBool: "extern" = None
    RpPrtStdPClassDestroy(RpPrtStdParticleClass *pClass)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassSetCallBack(RpPrtStdParticleClass *pClass, RwInt32 numCallback, RpPrtStdParticleCallBackArray *prtCB)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassGetCallBack(RpPrtStdParticleClass *pClass, RwInt32 *numCallback, RpPrtStdParticleCallBackArray **prtCB)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassSetPropTab(RpPrtStdParticleClass *pClass, RpPrtStdPropertyTable *propTab)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassGetPropTab(RpPrtStdParticleClass *pClass, RpPrtStdPropertyTable **propTab)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassGet(RwInt32 id)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassGetByPropTab(RpPrtStdPropertyTable *propTab)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassStreamRead(RwStream *stream)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassStreamWrite(RpPrtStdParticleClass *pClass, RwStream *stream)

    RwInt32: "extern" = None
    RpPrtStdPClassStreamGetSize(RpPrtStdParticleClass *pClass)

    # 

    RwBool: "extern" = None
    RpPrtStdSetEClassSetupCallBack(RpPrtStdEClassSetupCallBack emtCB)

    RwBool: "extern" = None
    RpPrtStdGetEClassSetupCallBack(RpPrtStdEClassSetupCallBack *emtCB)

    RwBool: "extern" = None
    RpPrtStdSetPClassSetupCallBack(RpPrtStdPClassSetupCallBack prtCB)

    RwBool: "extern" = None
    RpPrtStdGetPClassSetupCallBack(RpPrtStdPClassSetupCallBack *prtCB)

    # 


    extern RwStream *
    RpPrtStdGlobalDataStreamRead(RwStream *stream)

    extern RwStream *
    RpPrtStdGlobalDataStreamWrite(RwStream *stream)

    RwInt32: "extern" = None
    RpPrtStdGlobalDataStreamGetSize( void )

    void: "extern" = None
    RpPrtStdGlobalDataSetStreamEmbedded( RwBool embedded )

    RwBool: "extern" = None
    RpPrtStdGlobalDataGetStreamEmbedded( void )

    # 

    extern RpPrtStdEmitter *
    RpPrtStdEmitterDefaultCB(RpAtomic * atomic, RpPrtStdEmitter *prtEmt, void * data)


    extern RpPrtStdParticleBatch *
    RpPrtStdParticleDefaultCB(RpPrtStdEmitter * prtEmt, RpPrtStdParticleBatch *prtBatch, void * data)

    # 

    extern RpPrtStdParticleBatch *
    RpPrtStdParticleStdUpdateCB(RpPrtStdEmitter *emt, RpPrtStdParticleBatch *prtBatch, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdEmitCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdCloneCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdCreateCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdDestroyCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdBeginUpdateCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdEndUpdateCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdRenderCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdStreamReadCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdStreamWriteCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)

    extern RpPrtStdEmitter *
    RpPrtStdEmitterStdStreamGetSizeCB(RpAtomic *atomic, RpPrtStdEmitter *emt, void *data)



    extern RpPrtStdEmitterClass *
    RpPrtStdEClassStdCreate( RwInt32 dataFlag )

    RwInt32: "extern" = None
    RpPrtStdEClassStdCreateID( RwInt32 dataFlag )

    extern RpPrtStdParticleClass *
    RpPrtStdPClassStdCreate( RwInt32 dataFlag )

    RwInt32: "extern" = None
    RpPrtStdPClassStdCreateID( RwInt32 dataFlag )

    extern RpPrtStdEmitterClass *
    RpPrtStdEClassStdSetupCB(RpPrtStdEmitterClass *eClass)

    extern RpPrtStdParticleClass *
    RpPrtStdPClassStdSetupCB(RpPrtStdParticleClass *pClass)


    # #ifdef    __cplusplus
# #endif         /* __cplusplus */

# RWPUBLICEND

# #endif /* PRTSTD_HDR */
