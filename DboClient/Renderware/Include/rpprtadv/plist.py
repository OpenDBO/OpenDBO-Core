# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/plist.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/plist.c` (874 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     plist.c
#
# Abstract : Point List emitter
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

from plist import *  # noqa: F403 (it is fine)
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
# \ingroup prtadvpointlist
# \ref RpPrtAdvEmtPtListEmitCB is the emit callback for the point list
# emitter property.
#
# This callback emits new particles using the current emitter. The particle
# class must contain the point list particle properties.
#
# This callback should be added \e after the standard callback.
#
# All other properties of the particles should be handled by the previous emit
# callback in the list.
#
# \param atomic        Pointer to the parent \ref RpAtomic.
# \param emt           Pointer to the \ref RpPrtStdEmitter.
# \param data          Void pointer to private data for the emit callback. This
# callback expects the data to be a pointer to a
# RwReal representing the delta time elapsed.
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
def RpPrtAdvEmtPtListEmitCB(__RWUNUSEDRELEASE__, emt, __RWUNUSEDRELEASE__):
    ltm: "RwMatrix" = None
    v: "RwV3d" = None
    # #ifdef MATRIXSUPPORT  (preprocessor? i barely know her)
    RwV3d v2, *vptr
    # #endif /* MATRIXSUPPORT */

    rr: "RwReal" = None
    RwInt32 ir, numPrt, i, prtStride

    result: "RpPrtStdEmitter" = None
    prtBatch: "RpPrtStdParticleBatch" = None

    pTankPosOut = None

    pTankPosStride = 0

    emtStd: "RpPrtStdEmitterStandard" = None
    emtPTank: "RpPrtStdEmitterPTank" = None
    emtPTList: "RpPrtAdvEmtPointList" = None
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

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPtListEmitCB"))

    RWASSERT(atomic)
    RWASSERT(emt)
    RWASSERT(data)

    # Get the emitter's properties
    _rpPrtAdvEmitterGetPropOffset(emt)

    result = None

    emtPTank = None
    emtPTList = None

    RWASSERT(rpPrtAdvGlobals.offsetEmtStd >= 0)
    emtStd = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtStd))

    if rpPrtAdvGlobals.offsetEmtPTank >= 0:
        emtPTank = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPTank))

    # #ifdef MATRIXSUPPORT
    if rpPrtAdvGlobals.offsetEmtPrtMtx >= 0:
        emtPrtMtx = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtMtx))
    # #endif /* MATRIXSUPPORT */

    if rpPrtAdvGlobals.offsetEmtPtList >= 0:
        emtPTList = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPtList))
        RWASSERT(emtPTList.pointList)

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
                selectIdx: "RwInt32" = None
                # Select a Point
                PRTSTD_SRAND(ir)
                rr = PRTSTD_2RSRAND2(ir)+0.5

                if emtPTList.random:
                    selectIdx = RwInt32FromRealMacro(rr *emtPTList.numPoint)

                else:
                    selectIdx = emtPTList.lastPoint
                    emtPTList.lastPoint += 1
                    if emtPTList.lastPoint >= emtPTList.numPoint:
                        emtPTList.lastPoint = 0


                # Initial pos.
                PRTSTD_SRAND(ir)
                rr = PRTSTD_RSRAND(ir)
                v.x = emtPTList.pointList[selectIdx].x
                + (rr * emtStd.emtSize.x)

                PRTSTD_SRAND(ir)
                rr = PRTSTD_RSRAND(ir)
                v.y = emtPTList.pointList[selectIdx].y
                + (rr * emtStd.emtSize.y)

                PRTSTD_SRAND(ir)
                rr = PRTSTD_RSRAND(ir)
                v.z = emtPTList.pointList[selectIdx].z
                + (rr * emtStd.emtSize.z)

                # Transform to world space.
                if ltm:
                    RwV3dTransformPoint(pos, v, ltm)


                if True == emtPTList.useDirection:
                    prtVel = (RwV3d *)
                    RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtVel)

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.x = emtPTList.directionList[selectIdx].x
                    + (rr * emtStd.prtInitDirBias.x)
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.y = emtPTList.directionList[selectIdx].y
                    + (rr * emtStd.prtInitDirBias.y)
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.z = emtPTList.directionList[selectIdx].z
                    + (rr * emtStd.prtInitDirBias.z)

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
#
#
#

#
# \ingroup prtadvpointlist
# \ref RpPrtAdvEmtPtListCloneCB is the clone callback for the point list
# emitter property.
#
# This callback clones the point list property of the emitter.
#
# This callback should be added \e after the standard callback.
#
# All other properties of the particles should be handled by the previous emit
# callback in the list.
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
def RpPrtAdvEmtPtListCloneCB(__RWUNUSED__, emt, data):
    RwInt32 srcOffset, dstOffset

    dstEmt: "RpPrtStdEmitter" = None
    RpPrtAdvEmtPointList *emtPointList, *dstEmtPointList

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPtListCloneCB"))

    RWASSERT(emt)
    RWASSERT(data)

    dstEmt = data

    # Get size of the multi color prop.
    srcOffset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPOINTLIST)

    dstOffset = RpPrtStdPropTabGetPropOffset(dstEmt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPOINTLIST)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPointList = (RPPRTADVPROP(emt, srcOffset))

        dstEmtPointList = (RPPRTADVPROP(dstEmt, dstOffset))

        dstEmtPointList.numPoint = emtPointList.numPoint
        dstEmtPointList.useDirection = emtPointList.useDirection
        dstEmtPointList.random = emtPointList.random

        memcpy(dstEmtPointList.pointList, emtPointList.pointList, (dstEmtPointList.numPoint * len(RwV3d)))

        if True == emtPointList.useDirection:
            memcpy(dstEmtPointList.directionList, emtPointList.directionList, (dstEmtPointList.numPoint * len(RwV3d)))

    RWRETURN(dstEmt)

#
#
#
#

#
# \ingroup prtadvpointlist
# \ref RpPrtAdvEmtPtListStreamGetSizeCB is the callback used to
# determine the size, in bytes, of the binary representation of a point-list
# emitter. This value is used in the binary chunk header to indicate the size
# of the chunk.
#
# This callback should be added to an emitter class if the emitter contains
# the point list emitter property.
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
# \see RpPrtAdvEmtPtListStreamReadCB
# \see RpPrtAdvEmtPtListStreamWriteCB
RpPrtStdEmitter *
def RpPrtAdvEmtPtListStreamGetSizeCB(__RWUNUSED__, emt, data):
    RwInt32 offset,totalSize

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None
    emtPointList: "RpPrtAdvEmtPointList" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPtListStreamGetSizeCB"))

    RWASSERT(emt)
    RWASSERT(data)

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPOINTLIST)


    totalSize = 0
    if offset >= 0:
        emtPointList = (RPPRTADVPROP(emt, offset))

        totalSize += len(RwInt32)

        # Not Streamed
        # emtPointList->currentPoint;

        totalSize += len(RwInt32)

        totalSize += len(RwInt32)

        if emtPointList.pointList:
            totalSize += len(RwInt32)

            totalSize += len(RwV3d)*emtPointList.numPoint
        else:
            totalSize += len(RwInt32)

        if emtPointList.directionList:
            totalSize += len(RwInt32)

            totalSize += len(RwV3d)*emtPointList.numPoint
        else:
            totalSize += len(RwInt32)

    *data = totalSize

    RWRETURN(emt)

#
#
#
#

#
# \ingroup prtadvpointlist
# \ref RpPrtAdvEmtPtListStreamReadCB is the stream in callback for
# the point list particle property.
#
# This function streams in an emitter containing the point list property.
#
# This callback should be added to an emitter class if the emitter contains
# the point list emitter property.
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
# \see RpPrtAdvEmtPtListStreamGetSizeCB
# \see RpPrtAdvEmtPtListStreamWriteCB
RpPrtStdEmitter *
def RpPrtAdvEmtPtListStreamReadCB(__RWUNUSED__, emt, data):
    offset: "RwInt32" = None
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None
    emtPointList: "RpPrtAdvEmtPointList" = None
    abool = 0

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPtListStreamReadCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPOINTLIST)
    if offset >= 0:
        emtPointList = (RPPRTADVPROP(emt, offset))

        RwStreamReadInt32(stream, (RwInt32*)&emtPointList.numPoint, len(RwInt32))

        # Not Streamed
        # emtPointList->currentPoint;

        RwStreamReadInt32(stream,abool,len(RwInt32))
        if 1 == abool:
            emtPointList.useDirection = True
        else:
            emtPointList.useDirection = False

        RwStreamReadInt32(stream,abool,len(RwInt32))
        if 1 == abool:
            emtPointList.random = True
        else:
            emtPointList.random = False


        RwStreamReadInt32(stream,abool,len(RwInt32))
        if 1 == abool:
            RwStreamReadReal(stream, emtPointList.pointList, len(RwV3d)*emtPointList.numPoint)
        else:
            emtPointList.pointList = None

        RwStreamReadInt32(stream,abool,len(RwInt32))
        if 1 == abool:
            RwStreamReadReal(stream, emtPointList.directionList, len(RwV3d)*emtPointList.numPoint)
        else:
            emtPointList.directionList = None

    RWRETURN(emt)

#
#
#
#

#
# \ingroup prtadvpointlist
# \ref RpPrtAdvEmtPtListStreamWriteCB is the stream out callback for
# the point list particle property.
#
# This function streams out an emitter containing the point list property.
#
# This callback should be added to an emitter class if the emitter contains
# the point list emitter property.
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
# \see RpPrtAdvEmtPtListStreamGetSizeCB
# \see RpPrtAdvEmtPtListStreamReadCB
RpPrtStdEmitter *
def RpPrtAdvEmtPtListStreamWriteCB(__RWUNUSED__, emt, data):
    offset: "RwInt32" = None
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None
    emtPointList: "RpPrtAdvEmtPointList" = None
    abool = 0

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPtListStreamWriteCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPOINTLIST)

    if offset >= 0:
        emtPointList = (RPPRTADVPROP(emt, offset))

        RwStreamWriteInt32(stream, (RwInt32*)&emtPointList.numPoint, len(RwInt32))

        # Not Streamed
        # emtPointList->currentPoint;

        if True == emtPointList.useDirection:
            abool = 1
        RwStreamWriteInt32(stream,abool,len(RwInt32))

        if True == emtPointList.random:
            abool = 1
        else:
            abool = 0
        RwStreamWriteInt32(stream,abool,len(RwInt32))

        if emtPointList.pointList:
            abool = 1
            RwStreamWriteInt32(stream,abool,len(RwInt32))

            RwStreamWriteReal(stream, emtPointList.pointList, len(RwV3d)*emtPointList.numPoint)
        else:
            abool = 0
            RwStreamWriteInt32(stream,abool,len(RwInt32))

        if emtPointList.directionList:
            abool = 1
            RwStreamWriteInt32(stream,abool,len(RwInt32))

            RwStreamWriteReal(stream, emtPointList.directionList, len(RwV3d)*emtPointList.numPoint)
        else:
            abool = 0
            RwStreamWriteInt32(stream,abool,len(RwInt32))

    RWRETURN(emt)

#
#
#
#
#
# \ingroup prtadvpointlist
# \ref RpPrtAdvEmtPtListCreateCB is the create callback for the
# point list emitter property.
#
# This callback sets up the point list emitter properties of an emitter.
#
# This callback should be added to an emitter class if the emitter contains
# the point list emitter property.
#
# \param atomic        Pointer to the parent \ref RpAtomic.
# \param emt           Pointer to the \ref RpPrtStdEmitter.
# \param data          Void pointer to private data for the emit callback.
#
# \return Pointer to the \ref RpPrtStdEmitter if successful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
# \see RpPrtStdParticleStdUpdateCB
RpPrtStdEmitter *
def RpPrtAdvEmtPtListCreateCB(__RWUNUSED__, emt, __RWUNUSED__):
    RwInt32 offset,size
    emtPTList: "RpPrtAdvEmtPointList" = None
    propSize: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtPtListCreateCB"))

    offset = RpPrtStdPropTabGetPropOffset( emt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPOINTLIST)

    emtPTList = ((emt) + offset)

    offset = RpPrtStdPropTabGetPropIndex( emt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPOINTLIST)

    RpPrtStdPropTabGetProperties(emt.emtClass.propTab, None, None, None, propSize)

    size = propSize[offset]

    size -= len(RpPrtAdvEmtPointList)

    emtPTList.numPoint = size / (2 * len(RwV3d))
    emtPTList.pointList = ( emtPTList+ len(RpPrtAdvEmtPointList))
    emtPTList.directionList = ( emtPTList.pointList+ len(RwV3d)*emtPTList.numPoint)

    emtPTList.useDirection = False
    emtPTList.lastPoint = 0
    emtPTList.random = False

    RWRETURN(emt)


#
#
#
#


#
#
#
#
