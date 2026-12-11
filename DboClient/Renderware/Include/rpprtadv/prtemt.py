# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/prtemt.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/prtemt.c` (772 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     prtemt.c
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

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rpptank  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI

from rpprtadv import *  # noqa: F403 (it is fine)

from prtemt import *  # noqa: F403 (it is fine)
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

#
# \ingroup prtadvprtemitter
# \ref RpPrtAdvPrtEmtUpdateCB is the update callback for the sub-emitter
# particle property.
#
# This callback updates the sub-emitter properties in a particle.
#
# This callback should be added to a particle class if the particle contains
# the particle's sub-emitter property.
#
# The callback must be placed so that it is called before the standard update
# callback.
#
# \param emt           Pointer to the parent \ref RpPrtStdEmitter.
# \param prtBatch      Pointer to the \ref RpPrtStdParticleBatch to be updated.
# \param data          Void pointer to private data for the update callback. This
# callback expects the data to be a pointer to a \ref RwReal representing
# the delta time elapsed.
#
# \return Pointer to the \ref RpPrtStdParticleBatch if successful, NULL otherwise.
#
# \see RpPrtStdAtomicUpdate
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
RpPrtStdParticleBatch *
def RpPrtAdvPrtEmtUpdateCB(emt, prtBatch, data):
    RwReal currTime, emitTime

    atomic: "RpAtomic" = None
    RwV3d v1, v2
    i: "RwInt32" = None
    numPrtIn: "RwInt32" = None
    numPrtOut: "RwInt32" = None

    frame: "RwFrame" = None
    RwMatrix mtx, atmMtx, *ltm

    subEmt = None
    emtStd: "RpPrtStdEmitterStandard" = None

    mainEmtVelOffset: "RwInt32" = None
    mainEmtPrtEmtOffset: "RwInt32" = None
    mainEmtPrtStdOffset: "RwInt32" = None

    emtStd2: "RpPrtStdEmitterStandard" = None
    emtPTank: "RpPrtStdEmitterPTank" = None
    emtPrtEmt = None

    RwChar *prtIn,
    *prtOut
    prtStd: "RpPrtStdParticleStandard" = None
    prtVel: "RwV3d" = None
    prtAdvIn: "RpPrtAdvPrtEmitter" = None

    pTankPosIn: "RwChar" = None

    prtSize: "RwInt32" = None
    pTankPosStride = 0

    RWAPIFUNCTION(RWSTRING("RpPrtAdvPrtEmtUpdateCB"))

    RWASSERT(emt)
    RWASSERT(prtBatch)

    atomic = emt.atomic

    # Get the emitter's properties
    _rpPrtAdvEmitterGetPropOffset(emt)

    emtPTank = None

    RWASSERT(rpPrtAdvGlobals.offsetEmtStd >= 0)

    emtStd = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtStd))

    if rpPrtAdvGlobals.offsetEmtPTank >= 0:
        emtPTank = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPTank))

    if rpPrtAdvGlobals.offsetEmtPrtEmitter >= 0:
        emtPrtEmt = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtEmitter))

        if emtPrtEmt.emitter == None:
            emtPrtEmt.emitter = emt.next

        subEmt = emtPrtEmt.emitter

        RWASSERT(subEmt)

    if subEmt.emtClass.propTab != rpPrtAdvGlobals.emtPropTab2:
        rpPrtAdvGlobals.offsetEmtStd2 =
        RpPrtStdPropTabGetPropOffset(subEmt.emtClass. propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)

        rpPrtAdvGlobals.emtPropTab2 = subEmt.emtClass.propTab

    emtStd2 = (RPPRTADVPROP(subEmt, rpPrtAdvGlobals.offsetEmtStd2))

    mainEmtVelOffset = rpPrtAdvGlobals.offsetPrtVel
    mainEmtPrtEmtOffset = rpPrtAdvGlobals.offsetPrtEmitter
    mainEmtPrtStdOffset = rpPrtAdvGlobals.offsetPrtStd

    if emtPTank:
        # Position.
        i = 0
        if emtPTank.dataFlags & rpPTANKDFLAGPOSITION:
            pTankPosIn = emtPTank.dataInPtrs[i]
            pTankPosStride = emtPTank.dataStride[i]

            RWASSERT(pTankPosIn)

            i += 1
        else:
            pTankPosIn = None

        # Particles update loop.
        prtSize = emt.prtClass.objSize
        prtIn = (prtBatch) + prtBatch.offset
        prtOut = prtIn

        # Main update loop.
        numPrtIn = prtBatch.numPrt
        numPrtOut = 0

        # Replace the atomic's frame.
        frame = RpAtomicGetFrame(atomic)
        atmMtx = *RwFrameGetMatrix(frame)

        while numPrtIn -= 1 > 0:
            if (prtIn).currTime < (prtIn).endTime:
                prtStd = (RpPrtStdParticleStandard *)
                RPPRTADVPROP(prtIn, mainEmtPrtStdOffset)

                prtAdvIn = (RpPrtAdvPrtEmitter *)
                RPPRTADVPROP(prtIn, mainEmtPrtEmtOffset)

                # Do we emit this emitter ?
                if prtStd.currTime > prtAdvIn.emtEmitTime:
                    subEmt = emtPrtEmt.emitter
                    RWASSERT(subEmt)

                    prtVel = (RwV3d *)
                    RPPRTADVPROP(prtIn, mainEmtVelOffset)

                    RwV3dNormalize(mtx.at, prtVel)

                    v1.x = (RwReal) 0.0
                    v1.y = (RwReal) 0.0
                    v1.z = (RwReal) 0.0

                    v2.x = RwFabs(mtx.at.x)
                    v2.y = RwFabs(mtx.at.y)
                    v2.z = RwFabs(mtx.at.z)

                    if v2.x <= v2.y:
                        if v2.x <= v2.z:
                            v1.x = (RwReal) 1.0
                        else:
                            v1.z = (RwReal) 1.0
                    else:
                        if v2.y <= v2.z:
                            v1.y = (RwReal) 1.0
                        else:
                            v1.z = (RwReal) 1.0

                    RwV3dCrossProduct(mtx.right, v1, mtx.at)
                    RwV3dCrossProduct(mtx.up, mtx.at, mtx.right)

                    mtx.pos = *pTankPosIn

                    RwFrameTransform(frame, mtx, rwCOMBINEREPLACE)

                    # Emit from the emitter.

                    emtStd2.ltm = RwFrameGetLTM(frame)

                    currTime = emtStd2.currTime
                    emitTime = emtStd2.emtEmitTime

                    emtStd2.currTime = prtStd.currTime
                    emtStd2.emtEmitTime = prtStd.currTime

                    # Set to emit
                    subEmt.flag |= rpPRTSTDEMITTERFLAGEMIT
                    subEmt.flag |= rpPRTSTDEMITTERFLAGNOBUFFERSWAP
                    subEmt.flag &= ~rpPRTSTDEMITTERFLAGUPDATEPARTICLE

                    _rpPrtStdEmitterUpdate(atomic, subEmt,data)

                    # And Clear it
                    subEmt.flag &= ~rpPRTSTDEMITTERFLAGEMIT
                    subEmt.flag &= ~rpPRTSTDEMITTERFLAGNOBUFFERSWAP
                    subEmt.flag |= rpPRTSTDEMITTERFLAGUPDATEPARTICLE

                    emtStd2.currTime = currTime
                    emtStd2.emtEmitTime = emitTime

                    # Update the next emission time
                    prtAdvIn.emtEmitTime += prtAdvIn.emtEmitTimeGap

                prtOut += prtSize

            prtIn += prtSize
            pTankPosIn += pTankPosStride

        # Restore the atomic's frame
        RwFrameTransform(frame, atmMtx, rwCOMBINEREPLACE)

        RwFrameUpdateObjects(frame)

        ltm = RwFrameGetLTM(frame)

        _rpPrtStdEmitterGetPropOffset(emt)



    RWRETURN(prtBatch)


#
#
#
#

#
# \ingroup prtadvprtemitter
# \ref RpPrtAdvEmtPrtEmtEmitCB is the emit callback for the sub-emitter
# emitter properties.
#
# This callback emits new particles using the current emitter. The particle
# class must contain the sub-emitter property.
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
def RpPrtAdvEmtPrtEmtEmitCB(__RWUNUSED__, emt, __RWUNUSED__):
    rr: "RwReal" = None
    RwInt32 ir, numPrtOut

    emtStd: "RpPrtStdEmitterStandard" = None
    emtPrtEmt = None

    prtIn: "RwChar" = None

    prtStd: "RpPrtStdParticleStandard" = None
    prtAdv: "RpPrtAdvPrtEmitter" = None

    prtBatch: "RpPrtStdParticleBatch" = None

    prtSize: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPrtEmtEmitCB"))

    RWASSERT(emt)

    # Get the emitter's properties
    _rpPrtAdvEmitterGetPropOffset(emt)

    RWASSERT(rpPrtAdvGlobals.offsetEmtStd >= 0)

    emtStd = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtStd))

    if rpPrtAdvGlobals.offsetEmtPrtEmitter >= 0:
        emtPrtEmt = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtEmitter))

    # Random seed
    ir = emtStd.seed

    # Particles update loop. Assume the last batch is the most recent so
    # would contain the newly emitted prts
    prtBatch = emt.activeBatch

    if prtBatch != None and -1 != prtBatch.newPrt:

        prtSize = emt.prtClass.objSize

        # Set up the particle emission data for new emitted particles
        if prtBatch.newPrt >= 0:
            numPrtOut = prtBatch.numPrt - prtBatch.newPrt

            # Start of prts in the batch
            prtIn = (prtBatch) + prtBatch.offset

            # Start of newly emitted prts
            prtIn += (prtBatch.newPrt * prtSize)

            while numPrtOut -= 1 > 0:
                # Set up the data for this particle emitter
                prtStd = (RpPrtStdParticleStandard *)
                RPPRTADVPROP(prtIn, rpPrtAdvGlobals.offsetPrtStd)

                prtAdv = (RpPrtAdvPrtEmitter *)
                RPPRTADVPROP(prtIn, rpPrtAdvGlobals.offsetPrtEmitter)
                RWASSERT(prtAdv)

                PRTSTD_SRAND(ir)
                rr = PRTSTD_RSRAND(ir)
                prtAdv.emtEmitTime = prtStd.currTime +
                emtPrtEmt.time + (rr * emtPrtEmt.timeBias)

                PRTSTD_SRAND(ir)
                rr = PRTSTD_RSRAND(ir)
                prtAdv.emtEmitTimeGap =
                emtPrtEmt.timeGap + (rr * emtPrtEmt.timeGapBias)

                prtIn += prtSize


            # Update the seed.
            emtStd.seed = ir

    RWRETURN(emt)

#
#
#
#

#
# \ingroup prtadvprtemitter
# \ref RpPrtAdvEmtPrtEmtCloneCB is the clone callback for the sub-emitter
# emitter properties.
#
# This callback clones the sub emitter property of the emitter. The sub emitter is
# not copied and is set NULL for the destination emitter. This is because it maybe
# unsafe to use the sub-emitter in the source emitter.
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
# \return Pointer to the destination \ref RpPrtStdEmitter if successful, NULL otherwise.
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
def RpPrtAdvEmtPrtEmtCloneCB(__RWUNUSED__, emt, data):
    RwInt32 srcOffset, dstOffset

    dstEmt: "RpPrtStdEmitter" = None
    emtPrtEmt = None, *dstEmtPrtEmt


    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPrtEmtCloneCB"))

    RWASSERT(emt)

    dstEmt = data

    srcOffset =
    RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTEMITTER)

    dstOffset =
    RpPrtStdPropTabGetPropOffset(dstEmt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTEMITTER)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrtEmt = (RPPRTADVPROP(emt, srcOffset))

        dstEmtPrtEmt = (RPPRTADVPROP(dstEmt, dstOffset))

        memcpy(dstEmtPrtEmt, emtPrtEmt, len(RpPrtAdvEmtPrtEmt))

        # Need to set the sub emitter to NULL because it is
        # unsafe to use for the clone emitter
        dstEmtPrtEmt.emitter = None

    RWRETURN(dstEmt)

#
#
#
#

#
# \ingroup prtadvprtemitter
# \ref RpPrtAdvEmtPrtEmtStreamGetSizeCB is the callback used to
# determine the size, in bytes, of the binary representation of a sub-emitter
# emitter. This value is used in the binary chunk header to indicate the size of the chunk.
#
# This callback should be added to a emitter class if the emitter contains
# the sub-emitter property.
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
# \see RpPrtAdvEmtPrtEmtStreamReadCB
# \see RpPrtAdvEmtPrtEmtStreamWriteCB
RpPrtStdEmitter *
def RpPrtAdvEmtPrtEmtStreamGetSizeCB(__RWUNUSED__, emt, data):
    RwInt32 offset,totalSize

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPrtEmtStreamGetSizeCB"))

    RWASSERT(emt)
    RWASSERT(data)

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTEMITTER)


    totalSize = 0
    if offset > 0:
        totalSize += 4*len(RwReal)

    *data = totalSize

    RWRETURN(emt)

#
#
#
#

#
# \ingroup prtadvprtemitter
# \ref RpPrtAdvEmtPrtEmtStreamReadCB is the stream in callback for
# the sub-emitter particle property.
#
# This function streams in an emitter containing the sub-emitter property.
#
# This callback should be added to an emitter class if the emitter contains
# the sub-emitter emitter property.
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
# \see RpPrtAdvEmtPrtEmtStreamGetSizeCB
# \see RpPrtAdvEmtPrtEmtStreamWriteCB
RpPrtStdEmitter *
def RpPrtAdvEmtPrtEmtStreamReadCB(__RWUNUSED__, emt, data):
    offset: "RwInt32" = None
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None
    emtPrtEmt: "RpPrtAdvEmtPrtEmt" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPrtEmtStreamReadCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTEMITTER)

    if offset >= 0:
        emtPrtEmt = (RPPRTADVPROP(emt, offset))

        RwStreamReadReal(stream,emtPrtEmt.time,len(RwReal))
        RwStreamReadReal(stream,emtPrtEmt.timeBias,len(RwReal))
        RwStreamReadReal(stream,emtPrtEmt.timeGap,len(RwReal))
        RwStreamReadReal(stream,emtPrtEmt.timeGapBias,len(RwReal))

    RWRETURN(emt)


#
#
#
#

#
# \ingroup prtadvprtemitter
# \ref RpPrtAdvEmtPrtEmtStreamWriteCB is the stream out callback for
# the sub-emitter particle property.
#
# This function streams out an emitter containing the sub-emitter property.
#
# This callback should be added to an emitter class if the emitter contains
# the sub-emitter emitter property.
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
# \see RpPrtAdvEmtPrtEmtStreamGetSizeCB
# \see RpPrtAdvEmtPrtEmtStreamReadCB
RpPrtStdEmitter *
def RpPrtAdvEmtPrtEmtStreamWriteCB(__RWUNUSED__, emt, data):
    offset: "RwInt32" = None
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None
    emtPrtEmt: "RpPrtAdvEmtPrtEmt" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPrtEmtStreamWriteCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTEMITTER)

    if offset >= 0:
        emtPrtEmt = (RPPRTADVPROP(emt, offset))

        RwStreamWriteReal(stream,emtPrtEmt.time,len(RwReal))
        RwStreamWriteReal(stream,emtPrtEmt.timeBias,len(RwReal))
        RwStreamWriteReal(stream,emtPrtEmt.timeGap,len(RwReal))
        RwStreamWriteReal(stream,emtPrtEmt.timeGapBias,len(RwReal))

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
