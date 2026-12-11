# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/circle.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/circle.c` (684 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     circle.c
#
# Abstract : Circular emitter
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

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rpptank  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI

from rpprtstd import *  # noqa: F403 (it is fine)
from rpprtadv import *  # noqa: F403 (it is fine)

from circle import *  # noqa: F403 (it is fine)
from prtadvvars import *  # noqa: F403 (it is fine)

#
#
#
#


#
#
#
#


#
#
#
#

#
#
#
#

MATRIXSUPPORTx = True

#
#
#
#

#
# \ingroup prtadvcircle
# \ref RpPrtAdvEmtCircleEmitCB is the emit callback for the circular
# emitter property.
#
# This callback emits new particles using the current emitter. The particle
# class must contain the circular particle property.
#
# This callback should be added \e after the standard callback.
#
# All other properties of the particles should be handled by the previous
# emit callback in the list.
#
# \param atomic        Pointer to the parent \ref RpAtomic.
# \param emt           Pointer to the \ref RpPrtStdEmitter.
# \param data          Void pointer to private data for the emit callback. This
# callback expects the data to be a pointer to a
# \ref RwReal representing the delta time elapsed.
#
# \return Pointer to the \ref RpPrtStdEmitter if successful, NULL otherwise.
#
# \see RpPrtStdAtomicUpdate
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEClassStdCreate
# \see RpPrtAdvEClassStdCreate
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
# \see RpPrtAdvPClassStdCreate
RpPrtStdEmitter *
def RpPrtAdvEmtCircleEmitCB(__RWUNUSEDRELEASE__, emt, __RWUNUSEDRELEASE__):
    ltm: "RwMatrix" = None
    v: "RwV3d" = None
    # #ifdef MATRIXSUPPORT  (preprocessor? i barely know her)
    RwV3d *vptr,v2
    # #endif /* MATRIXSUPPORT */

    rr: "RwReal" = None
    RwInt32 ir, numPrt, i, prtStride

    result: "RpPrtStdEmitter" = None
    prtBatch: "RpPrtStdParticleBatch" = None

    pTankPosOut = None

    pTankPosStride = 0

    emtStd: "RpPrtStdEmitterStandard" = None
    emtPTank: "RpPrtStdEmitterPTank" = None
    emtCircle = None
    # #ifdef MATRIXSUPPORT
    RpPrtStdEmitterPrtMatrix *emtPrtMtx =
    None
    # #endif /* MATRIXSUPPORT */

    prt: "RwChar" = None
    prtStd: "RpPrtStdParticleStandard" = None
    # #ifdef MATRIXSUPPORT
    prtMtx: "RwMatrix" = None
    # #endif /* MATRIXSUPPORT */

    RwV3d *prtPos, *prtVel, pos

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtCircleEmitCB"))

    RWASSERT(atomic)
    RWASSERT(emt)
    RWASSERT(data)

    # Get the emitter's properties
    _rpPrtAdvEmitterGetPropOffset(emt)

    result = None

    emtPTank = None

    RWASSERT(rpPrtAdvGlobals.offsetEmtStd >= 0)
    emtStd = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtStd))

    if rpPrtAdvGlobals.offsetEmtPTank >= 0:
        emtPTank = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPTank))

    # #ifdef MATRIXSUPPORT
    if rpPrtAdvGlobals.offsetEmtPrtMtx >= 0:
        emtPrtMtx = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtMtx))
    # #endif /* MATRIXSUPPORT */

    if rpPrtAdvGlobals.offsetEmtCircle >= 0:
        emtCircle = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtCircle))

    # Check if we are to emit particles.
    prtBatch = emt.activeBatch

    # Get the emitter props.
    # Number of particles to be emitted.

    if prtBatch != None and -1 != prtBatch.newPrt:
        numPrt = prtBatch.numPrt - prtBatch.newPrt

        # Clamp to maximum possible particles.
        if emtPTank:
            # Position.
            i = 0
            pTankPosOut = None
            pTankPosStride = 0
            if emtPTank.dataFlags & rpPTANKDFLAGPOSITION:
                pTankPosStride = emtPTank.dataStride[i]
                pTankPosOut = emtPTank.dataOutPtrs[i] - numPrt*pTankPosStride

                i += 1


            # Matrix.
            if emtPTank.dataFlags & rpPTANKDFLAGMATRIX:
                pTankPosStride = emtPTank.dataStride[i]
                pTankPosOut = emtPTank.dataOutPtrs[i] - numPrt*pTankPosStride

                RWASSERT(pTankPosOut)

                i += 1


        ltm = emtStd.ltm
        ir = emtStd.seed

        # Main process loop.
        prtStride = emt.prtClass.objSize
        prt = (prtBatch) + prtBatch.offset
        + prtBatch.newPrt * prtStride

        for i in range(0, numPrt):
            prtStd = prt

            # Initial velocity & pos.
            if rpPrtAdvGlobals.offsetPrtVel >= 0:
                Angle: "RwReal" = None
                RwReal SinA,CosA
                RwReal SinB,CosB

                PRTSTD_SRAND(ir)
                Angle = PRTSTD_RSRAND(ir) * _RW_pi

                SinA = RwSin(Angle)
                CosA = RwCos(Angle)

                # Initial pos.
                PRTSTD_SRAND(ir)
                rr = PRTSTD_2RSRAND2(ir)+0.5
                v.x = SinA*(emtCircle.radius + rr*emtCircle.radiusGap)

                v.y = CosA*(emtCircle.radius + rr*emtCircle.radiusGap)

                PRTSTD_SRAND(ir)
                rr = PRTSTD_RSRAND(ir)
                v.z = emtCircle.height*rr

                # Transform to world space.
                if ltm:
                    RwV3dTransformPoint(pos, v, ltm)

                if True == emtCircle.useCircleEmission:
                    prtVel = RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtVel)

                    SinB = RwSin(emtCircle.dirRotation)
                    CosB = RwCos(emtCircle.dirRotation)


                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.x = SinB*SinA + rr*emtStd.prtInitDirBias.x

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.y = SinB*CosA + rr*emtStd.prtInitDirBias.y

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.z = CosB + rr*emtStd.prtInitDirBias.z

                    RwV3dNormalize(v, v)

                    # Transform the vec to world space.
                    if ltm:
                        RwV3dTransformVector(v, v, ltm)

                    # Scale to initial velocity.
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    RwV3dScale(prtVel, v, (emtStd.prtInitVel + (rr * emtStd.prtInitVelBias)))


            if rpPrtAdvGlobals.offsetPrtPos >= 0:
                prtPos = (RwV3d *)
                RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtPos)

                prtPos.x = pos.x
                prtPos.y = pos.y
                prtPos.z = pos.z

            # #ifdef MATRIXSUPPORT
            if rpPrtAdvGlobals.offsetPrtMtx >= 0:
                prtMtx = (RwMatrix *)
                RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtMtx)

                RwMatrixSetIdentity(prtMtx)
            # #endif /* MATRIXSUPPORT */



            # PTank
            if emtPTank:
                # Initial pos.
                if emtPTank.dataFlags & emtPTank.updateFlags & rpPTANKDFLAGPOSITION:
                    (pTankPosOut).x = pos.x
                    (pTankPosOut).y = pos.y
                    (pTankPosOut).z = pos.z
                    # #if (defined(SKY2_DRVMODEL_H) && defined(SKY_USE_STOP_FLAG))
                    (pTankPosOut).w = 0.0
                    # #endif

                    pTankPosOut += pTankPosStride

            prt += prtStride

        # Update the seed.
        emtStd.seed = ir

        result = emt



    RWRETURN(emt)

#
# \ingroup prtadvcircle
# \ref RpPrtAdvEmtCircleCloneCB is the clone callback for the circular
# emitter property.
#
# This callback clones the circular emitter property of the emitter.
#
# This callback should be added \e after the standard callback.
#
# All other properties of the particles should be handled by the previous
# emit callback in the list.
#
# \param atomic        Pointer to the parent \ref RpAtomic.
# \param emt           Pointer to the source \ref RpPrtStdEmitter.
# \param data          Pointer to the destination \ref RpPrtStdEmitter.
#
# \return Pointer to the destination \ref RpPrtStdEmitter if successful,
# NULL otherwise.
#
# \see RpPrtStdAtomicUpdate
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEClassStdCreate
# \see RpPrtAdvEClassStdCreate
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
# \see RpPrtAdvPClassStdCreate
RpPrtStdEmitter *
def RpPrtAdvEmtCircleCloneCB(__RWUNUSEDRELEASE__, emt, data):
    RwInt32 srcOffset, dstOffset

    dstEmt: "RpPrtStdEmitter" = None
    emtCircle = None, *dstEmtCircle

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtCircleCloneCB"))

    RWASSERT(atomic)
    RWASSERT(emt)
    RWASSERT(data)

    dstEmt = data

    srcOffset =
    RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERCIRCLE)

    dstOffset =
    RpPrtStdPropTabGetPropOffset(dstEmt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERCIRCLE)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtCircle = (RPPRTADVPROP(emt, srcOffset))

        dstEmtCircle = (RPPRTADVPROP(dstEmt, dstOffset))


        memcpy(dstEmtCircle, emtCircle, len(RpPrtAdvEmtCircle))

    RWRETURN(dstEmt)


#
#
#
#

#
# \ingroup prtadvcircle
# \ref RpPrtAdvEmtCircleStreamGetSizeCB is the callback used to determine
# the size, in bytes, of the binary representation of a circular emitter.
# This value is used in the binary chunk header to indicate the size of the chunk.
#
# This callback should be added to an emitter class if the emitter contains the
# circular emitter property.
#
# \param atomic            A pointer to the emitter's parent \ref RpAtomic.
# \param emt               A pointer to the \ref RpPrtStdEmitter.
# \param data              Void pointer to a \ref RwInt32 to return the stream
# size.
#
# \return Pointer to the \ref RpPrtStdEmitter if successful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdStreamGetSizeCB
# \see RpPrtStdEmitterStdStreamReadCB
# \see RpPrtStdEmitterStdStreamWriteCB
# \see RpPrtAdvEmtCircleStreamReadCB
# \see RpPrtAdvEmtCircleStreamWriteCB
RpPrtStdEmitter *
def RpPrtAdvEmtCircleStreamGetSizeCB(__RWUNUSED__, emt, data):
    RwInt32 offset,totalSize

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtCircleStreamGetSizeCB"))

    RWASSERT(emt)
    RWASSERT(data)

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERCIRCLE)


    totalSize = 0
    if offset >= 0:
        totalSize += len(RwReal)
        totalSize += len(RwReal)
        totalSize += len(RwReal)

        totalSize += len(RwInt32)

        totalSize += len(RwReal)

    *data = totalSize

    RWRETURN(emt)

#
#
#
#

#
# \ingroup prtadvcircle
# \ref RpPrtAdvEmtCircleStreamReadCB is the stream in callback for
# the circular particle property.
#
# This function streams in an emitter containing the circular property.
#
# This callback should be added to an emitter class if the emitter contains
# the circular emitter property.
#
# \param atomic            A pointer to the emitter's parent \ref RpAtomic.
# \param emt               A pointer to the \ref RpPrtStdEmitter to stream into.
# \param data              Void pointer to the input stream.
#
# \return Pointer to the \ref RpPrtStdEmitter if successful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdStreamGetSizeCB
# \see RpPrtStdEmitterStdStreamReadCB
# \see RpPrtStdEmitterStdStreamWriteCB
# \see RpPrtAdvEmtCircleStreamGetSizeCB
# \see RpPrtAdvEmtCircleStreamWriteCB
RpPrtStdEmitter *
def RpPrtAdvEmtCircleStreamReadCB(__RWUNUSED__, emt, data):
    offset: "RwInt32" = None
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None
    emtCircle: "RpPrtAdvEmtCircle" = None
    abool = 0

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtCircleStreamReadCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERCIRCLE)
    if offset >= 0:
        emtCircle = (RPPRTADVPROP(emt, offset))


        RwStreamReadReal(stream,emtCircle.radius,len(RwReal))
        RwStreamReadReal(stream,emtCircle.radiusGap,len(RwReal))
        RwStreamReadReal(stream,emtCircle.height,len(RwReal))

        RwStreamReadInt32(stream,abool,len(RwInt32))
        if 1 == abool:
            emtCircle.useCircleEmission = True
        else:
            emtCircle.useCircleEmission = False

        RwStreamReadReal(stream,emtCircle.dirRotation,len(RwReal))

    RWRETURN(emt)

#
#
#
#

#
# \ingroup prtadvcircle
# \ref RpPrtAdvEmtCircleStreamWriteCB is the stream out callback for
# the circular particle property.
#
# This function streams out an emitter containing the circular property.
#
# This callback should be added to an emitter class if the emitter contains
# the circular emitter property.
#
# \param atomic            A pointer to the emitter's parent \ref RpAtomic.
# \param emt               A pointer to the \ref RpPrtStdEmitter.
# \param data              Void pointer to output stream.
#
# \return Pointer to the \ref RpPrtStdEmitter if successful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdStreamGetSizeCB
# \see RpPrtStdEmitterStdStreamReadCB
# \see RpPrtStdEmitterStdStreamWriteCB
# \see RpPrtAdvEmtCircleStreamGetSizeCB
# \see RpPrtAdvEmtCircleStreamReadCB
RpPrtStdEmitter *
def RpPrtAdvEmtCircleStreamWriteCB(__RWUNUSED__, emt, data):
    offset: "RwInt32" = None
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None
    emtCircle: "RpPrtAdvEmtCircle" = None
    abool = 0

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtCircleStreamWriteCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERCIRCLE)



    if offset >= 0:
        emtCircle = (RPPRTADVPROP(emt, offset))


        RwStreamWriteReal(stream,emtCircle.radius,len(RwReal))
        RwStreamWriteReal(stream,emtCircle.radiusGap,len(RwReal))
        RwStreamWriteReal(stream,emtCircle.height,len(RwReal))

        if True == emtCircle.useCircleEmission:
            abool = 1
        RwStreamWriteInt32(stream,abool,len(RwInt32))

        RwStreamWriteReal(stream,emtCircle.dirRotation,len(RwReal))

    RWRETURN(emt)


#
#
#
#


#
#
#
#


#
#
#
#


#
#
#
#
