# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/standard.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/standard.c` (2968 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     stdgen.c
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

import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI

from rpprtstd import *  # noqa: F403 (it is fine)

from eclass import *  # noqa: F403 (it is fine)
from emitter import *  # noqa: F403 (it is fine)
from prop import *  # noqa: F403 (it is fine)
from pclass import *  # noqa: F403 (it is fine)
from prtstdvars import *  # noqa: F403 (it is fine)
from pptank import *  # noqa: F403 (it is fine)

from standard import *  # noqa: F403 (it is fine)

# #if (defined(SKY2_DRVMODEL_H) && !defined(NOASM))  (preprocessor? i barely know her)

from stdsky2 import *  # noqa: F403 (it is fine)

# #endif /* (defined(SKY2_DRVMODEL_H) && !defined(NOASM)) */

#
#
#
#

#
# \ingroup rpprtstd
# \ref RpPrtStdParticleStdUpdateCB is the update callback for the standard
# particle property.
#
# This callback updates all the standard particle properties in a particle.
#
# This callback should be added to a particle class if the particle contains
# any of the standard particle properties.
#
# \param emt           Pointer to the parent emitter.
# \param prtBatch      Pointer to the particle batch to be updated.
# \param data          Pointer to private data for the update callback. This
# callback expects the data to be a pointer to a \ref RwReal representing the delta
# time elapsed.
#
# \return pointer to the particle batch if sucessful, NULL otherwise.
#
# \see RpPrtStdAtomicUpdate
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEmitterStdCloneCB
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
RpPrtStdParticleBatch *
def RpPrtStdParticleStdUpdateCB(emt, prtBatch, data):

    emtPTank: "RpPrtStdEmitterPTank" = None

    emtPrtCol: "RpPrtStdEmitterPrtColor" = None
    emtPrtTex: "RpPrtStdEmitterPrtTexCoords" = None
    emtStd: "RpPrtStdEmitterStandard" = None
    emtPrtMtx: "RpPrtStdEmitterPrtMatrix" = None
    emtPrtSze: "RpPrtStdEmitterPrtSize" = None
    emtPrt2DRot: "RpPrtStdEmitterPrt2DRotate" = None

    prtColIn: "RpPrtStdParticleColor" = None
    prtTexIn: "RpPrtStdParticleTexCoords" = None
    prtSzeIn: "RpPrtStdParticleSize" = None
    prt2DRotIn: "RpPrtStdParticle2DRotate" = None

    pTankColIn = None
    pTankColOut = None
    pTankPosIn = None
    pTankPosOut = None
    pTankTexIn = None
    pTankTexOut = None
    pTankSzeIn = None
    pTankSzeOut = None
    pTank2DRotIn = None
    pTank2DRotOut = None
    prtIn: "RwChar" = None
    prtOut: "RwChar" = None

    i: "RwInt32" = None
    numPrtIn: "RwInt32" = None
    numPrtOut: "RwInt32" = None
    pTankColStride = 0
    pTankPosStride = 0
    pTankTexStride = 0
    pTankSzeStride = 0
    pTank2DRotStride = 0
    prtStride: "RwInt32" = None

    RwReal alphaT, deltaT, radi, dist
    RwV3d emtPos, tmpPos

    prtPosIn: "RwV3d" = None
    prtVelIn: "RwV3d" = None
    prtMtxIn = None
    prtMtxCns = None
    RwV3d mtxPos, prtScale

    RWAPIFUNCTION(RWSTRING("RpPrtStdParticleStdUpdateCB"))

    RWASSERT(emt)
    RWASSERT(prtBatch)
    RWASSERT(data)

    deltaT = *data
    radi = (RwReal) 0.0

    # Get the emitter's properties

    emtPTank = None

    RWASSERT(rpPrtStdGlobals.offsetEmtStd >= 0)
    emtStd = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtStd))

    if rpPrtStdGlobals.offsetEmtPrtCol >= 0:
        emtPrtCol = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrtCol))

    if rpPrtStdGlobals.offsetEmtPrtTex >= 0:
        emtPrtTex = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrtTex))

    if rpPrtStdGlobals.offsetEmtPrt2DRot >= 0:
        emtPrt2DRot = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrt2DRot))

    if rpPrtStdGlobals.offsetEmtPrtMtx >= 0:
        emtPrtMtx = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrtMtx))

        # Use the constant matrix
        if emtPrtMtx.flags:
            prtMtxCns = emtPrtMtx.prtCnsMtx

    if rpPrtStdGlobals.offsetEmtPrtSize >= 0:
        emtPrtSze = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrtSize))

    if rpPrtStdGlobals.offsetEmtPTank >= 0:
        emtPTank = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPTank))

    if emtPTank:
        # Position.
        i = 0

        pTankPosIn = None
        pTankPosOut = None
        pTankPosStride = 0
        if emtPTank.dataFlags & rpPTANKDFLAGPOSITION:
            pTankPosIn = emtPTank.dataInPtrs[i]
            pTankPosOut = emtPTank.dataOutPtrs[i]

            if emtPTank.updateFlags & rpPTANKDFLAGPOSITION:
                pTankPosStride = emtPTank.dataStride[i]

            RWASSERT(pTankPosIn)
            RWASSERT(pTankPosOut)

            i += 1

        # Color.
        pTankColIn = None
        pTankColOut = None
        pTankColStride = 0
        if emtPTank.dataFlags & rpPTANKDFLAGCOLOR:
            pTankColIn = emtPTank.dataInPtrs[i]
            pTankColOut = emtPTank.dataOutPtrs[i]

            if emtPTank.updateFlags & rpPTANKDFLAGCOLOR:
                pTankColStride = emtPTank.dataStride[i]

            RWASSERT(pTankColIn)
            RWASSERT(pTankColOut)

            i += 1

        # Size.
        pTankSzeIn = None
        pTankSzeOut = None
        pTankSzeStride = 0
        if emtPTank.dataFlags & rpPTANKDFLAGSIZE:
            pTankSzeIn = emtPTank.dataInPtrs[i]
            pTankSzeOut = emtPTank.dataOutPtrs[i]

            if emtPTank.updateFlags & rpPTANKDFLAGSIZE:
                pTankSzeStride = emtPTank.dataStride[i]

            RWASSERT(pTankSzeIn)
            RWASSERT(pTankSzeOut)

            i += 1

        # Matrix.
        if emtPTank.dataFlags & rpPTANKDFLAGMATRIX:
            pTankPosIn = emtPTank.dataInPtrs[i]
            pTankPosOut = emtPTank.dataOutPtrs[i]

            if emtPTank.updateFlags & rpPTANKDFLAGMATRIX:
                pTankPosStride = emtPTank.dataStride[i]

            i += 1

        # 2D Rotate.
        pTank2DRotIn = None
        pTank2DRotOut = None
        pTank2DRotStride = 0
        if emtPTank.dataFlags & rpPTANKDFLAG2DROTATE:
            pTank2DRotIn = emtPTank.dataInPtrs[i]
            pTank2DRotOut = emtPTank.dataOutPtrs[i]

            if emtPTank.updateFlags & rpPTANKDFLAG2DROTATE:
                pTank2DRotStride = emtPTank.dataStride[i]

            i += 1

        # Texcoord.
        pTankTexIn = None
        pTankTexOut = None
        pTankTexStride = 0
        if emtPTank.dataFlags & rpPTANKDFLAGVTX2TEXCOORDS:
            pTankTexIn = emtPTank.dataInPtrs[i]
            pTankTexOut = emtPTank.dataOutPtrs[i]

            if emtPTank.updateFlags & rpPTANKDFLAGVTX2TEXCOORDS:
                pTankTexStride = emtPTank.dataStride[i]

            RWASSERT(pTankTexIn)
            RWASSERT(pTankTexOut)

            i += 1

    # Particles update loop.
    prtStride = emt.prtClass.objSize
    prtIn = (prtBatch) + prtBatch.offset
    prtOut = prtIn

    if emtStd.ltm:
        emtPos = emtStd.ltm.pos
    else:
        emtPos.x = (RwReal) 0.0
        emtPos.y = (RwReal) 0.0
        emtPos.z = (RwReal) 0.0

    numPrtIn = prtBatch.numPrt
    numPrtOut = 0

    while numPrtIn -= 1 > 0:
        # Is this particle dead ?
        if (prtIn).currTime < (prtIn).endTime:
            # time
            (prtIn).currTime =
            (prtIn).currTime + deltaT
            alphaT = (prtIn).currTime *
            (prtIn).invEndTime

            alphaT = (alphaT > (RwReal) 1.0) ? (RwReal) 1.0 : alphaT

            prtVelIn = RPPRTSTDPROP(prtIn, rpPrtStdGlobals.offsetPrtVel)
            prtColIn = (RPPRTSTDPROP(prtIn, rpPrtStdGlobals.offsetPrtCol))
            prtTexIn = (RPPRTSTDPROP(prtIn, rpPrtStdGlobals.offsetPrtTex))
            prtMtxIn = RPPRTSTDPROP(prtIn, rpPrtStdGlobals.offsetPrtMtx)
            prtSzeIn = RPPRTSTDPROP(prtIn, rpPrtStdGlobals.offsetPrtSize)
            prt2DRotIn = RPPRTSTDPROP(prtIn, rpPrtStdGlobals.offsetPrt2DRot)

            if rpPrtStdGlobals.offsetPrtVel >= 0:
                # velocity v = u + at
                prtVelIn.x += (deltaT * emtStd.force.x)
                prtVelIn.y += (deltaT * emtStd.force.y)
                prtVelIn.z += (deltaT * emtStd.force.z)

            # Update the position
            if rpPrtStdGlobals.offsetPrtPos >= 0:
                prtPosIn = RPPRTSTDPROP(prtIn, rpPrtStdGlobals.offsetPrtPos)

                # position s = ut
                prtPosIn.x += (deltaT * prtVelIn.x)
                prtPosIn.y += (deltaT * prtVelIn.y)
                prtPosIn.z += (deltaT * prtVelIn.z)

            if rpPrtStdGlobals.offsetPrtSize >= 0:
                prtScale.x = prtSzeIn.currSize.x
                prtScale.y = prtSzeIn.currSize.y
                prtScale.z = (RwReal) 1.0

                prtSzeIn.currSize.x = prtSzeIn.startSize.x + (alphaT * prtSzeIn.deltaSize.x)
                prtSzeIn.currSize.y = prtSzeIn.startSize.y + (alphaT * prtSzeIn.deltaSize.y)

            # Copy over some data
            if prtIn != prtOut:
                memcpy(prtOut, prtIn, prtStride)

            # Update the pTank
            if emtPTank:
                # position.
                if emtPTank.dataFlags & emtPTank.updateFlags & rpPTANKDFLAGPOSITION:
                    if rpPrtStdGlobals.offsetPrtVel >= 0:
                        # position s = ut
                        (pTankPosOut).x = (pTankPosIn).x + (deltaT * prtVelIn.x)
                        (pTankPosOut).y = (pTankPosIn).y + (deltaT * prtVelIn.y)
                        (pTankPosOut).z = (pTankPosIn).z + (deltaT * prtVelIn.z)
                        # #if (defined(SKY2_DRVMODEL_H) && defined(SKY_USE_STOP_FLAG) )
                        (pTankPosOut).w = 0.0
                        # #endif
                        RwV3dSub(tmpPos, pTankPosOut, emtPos)

                        dist = RwV3dDotProduct(tmpPos, tmpPos)

                        radi = (radi > dist) ? radi : dist

                    pTankPosOut += pTankPosStride

                # Matrix
                if emtPTank.dataFlags & emtPTank.updateFlags & rpPTANKDFLAGMATRIX:
                    if rpPrtStdGlobals.offsetPrtSize >= 0:
                        if prtScale.x != (RwReal) 0.0:
                            prtScale.x = prtSzeIn.currSize.x / prtScale.x
                        else:
                            prtScale.x = (RwReal) 1.0

                        if prtScale.y != (RwReal) 0.0:
                            prtScale.y = prtSzeIn.currSize.y / prtScale.y
                        else:
                            prtScale.y = (RwReal) 1.0

                        prtScale.z = (RwReal) 1.0

                    if (rpPrtStdGlobals.offsetPrtMtx >= 0) or (prtMtxCns != None):
                        # Save the position
                        mtxPos = (pTankPosIn).pos

                        # Reset the position to be the original before applying the
                        # transformation.

                        (pTankPosIn).pos.x = (RwReal) 0.0
                        (pTankPosIn).pos.y = (RwReal) 0.0
                        (pTankPosIn).pos.z = (RwReal) 0.0

                        # Scale the matrix
                        if rpPrtStdGlobals.offsetPrtSize >= 0:
                            RwV3dScale((RwMatrixGetRight(pTankPosIn)), (RwMatrixGetRight(pTankPosIn)), prtScale.x)

                            RwV3dScale((RwMatrixGetUp(pTankPosIn)), (RwMatrixGetUp(pTankPosIn)), prtScale.y)

                        # Update the ptank mtx
                        if rpPrtStdGlobals.offsetPrtMtx >= 0:
                            result: "RwMatrix" = None

                            RwMatrixMultiply(result, pTankPosIn, prtMtxIn)

                            RwMatrixCopy(pTankPosOut,result)
                        else:
                            result: "RwMatrix" = None

                            RwMatrixMultiply(result, pTankPosIn, prtMtxCns)

                            RwMatrixCopy(pTankPosOut,result)

                        # Update the position
                        (pTankPosOut).pos.x += mtxPos.x + (deltaT * prtVelIn.x)
                        (pTankPosOut).pos.y += mtxPos.y + (deltaT * prtVelIn.y)
                        (pTankPosOut).pos.z += mtxPos.z + (deltaT * prtVelIn.z)
                    else:
                        # Copy the matrix
                        if pTankPosOut != pTankPosIn:
                            (pTankPosOut).at = (pTankPosIn).at
                            (pTankPosOut).up = (pTankPosIn).up
                            (pTankPosOut).right = (pTankPosIn).right
                            (pTankPosOut).flags = (pTankPosIn).flags

                        # Save the position
                        mtxPos = (pTankPosIn).pos

                        # Scale the matrix
                        if rpPrtStdGlobals.offsetPrtSize >= 0:
                            RwV3dScale((RwMatrixGetRight(pTankPosIn)), (RwMatrixGetRight(pTankPosIn)), prtScale.x)

                            RwV3dScale((RwMatrixGetUp(pTankPosIn)), (RwMatrixGetUp(pTankPosIn)), prtScale.y)

                        # Update the position
                        (pTankPosOut).pos.x += mtxPos.x + (deltaT * prtVelIn.x)
                        (pTankPosOut).pos.y += mtxPos.y + (deltaT * prtVelIn.y)
                        (pTankPosOut).pos.z += mtxPos.z + (deltaT * prtVelIn.z)

                    RwV3dSub(tmpPos, &(pTankPosOut).pos, emtPos)

                    dist = RwV3dDotProduct(tmpPos, tmpPos)

                    radi = (radi > dist) ? radi : dist

                    pTankPosOut += pTankPosStride

                # size
                if emtPTank.dataFlags & emtPTank.updateFlags & rpPTANKDFLAGSIZE:
                    if rpPrtStdGlobals.offsetPrtSize >= 0:
                        (pTankSzeOut).x = prtSzeIn.startSize.x + (alphaT * prtSzeIn.deltaSize.x)
                        (pTankSzeOut).y = prtSzeIn.startSize.y + (alphaT * prtSzeIn.deltaSize.y)
                    elif pTankSzeOut != pTankSzeIn:
                        *(pTankSzeOut) = *(pTankSzeIn)

                    pTankSzeOut += pTankSzeStride

                # color
                if emtPTank.dataFlags & emtPTank.updateFlags & rpPTANKDFLAGCOLOR:
                    if rpPrtStdGlobals.offsetPrtCol >= 0:
                        (pTankColOut).red =
                        RwInt32FromRealMacro(prtColIn.startCol.red + (alphaT * prtColIn.deltaCol.red))
                        (pTankColOut).green =
                        RwInt32FromRealMacro(prtColIn.startCol.green + (alphaT * prtColIn.deltaCol.green))
                        (pTankColOut).blue =
                        RwInt32FromRealMacro(prtColIn.startCol.blue + (alphaT * prtColIn.deltaCol.blue))
                        (pTankColOut).alpha =
                        RwInt32FromRealMacro(prtColIn.startCol.alpha + (alphaT * prtColIn.deltaCol.alpha))
                    elif pTankColOut != pTankColIn:
                        *(pTankColOut) = *(pTankColIn)

                    pTankColOut += pTankColStride

                # uv
                if emtPTank.dataFlags & emtPTank.updateFlags & rpPTANKDFLAGVTX2TEXCOORDS:
                    if rpPrtStdGlobals.offsetPrtTex >= 0:
                        (pTankTexOut)[0].u =
                        prtTexIn.startUV0.u + (alphaT * prtTexIn.deltaUV0.u)
                        (pTankTexOut)[0].v =
                        prtTexIn.startUV0.v + (alphaT * prtTexIn.deltaUV0.v)

                        (pTankTexOut)[1].u =
                        prtTexIn.startUV1.u + (alphaT * prtTexIn.deltaUV1.u)
                        (pTankTexOut)[1].v =
                        prtTexIn.startUV1.v + (alphaT * prtTexIn.deltaUV1.v)
                    elif pTankTexOut != pTankTexIn:
                        (pTankTexOut)[0] = (pTankTexIn)[0]
                        (pTankTexOut)[1] = (pTankTexIn)[1]

                    pTankTexOut += pTankTexStride

                # 2D Rotate
                if emtPTank.dataFlags & emtPTank.updateFlags & rpPTANKDFLAG2DROTATE:
                    if rpPrtStdGlobals.offsetPrt2DRot >= 0:
                        (*pTank2DRotOut) =
                        prt2DRotIn.start2DRotate + (alphaT * prt2DRotIn.delta2DRotate)
                    elif pTank2DRotOut != pTank2DRotIn:
                        *(pTank2DRotOut) = *(pTank2DRotIn)

                    pTank2DRotOut += pTank2DRotStride


            prtOut += prtStride

            numPrtOut += 1

        # Next input prt
        prtIn += prtStride

        pTankPosIn += pTankPosStride
        pTankColIn += pTankColStride
        pTankTexIn += pTankTexStride
        pTankSzeIn += pTankSzeStride
        pTank2DRotIn += pTank2DRotStride

    # Update the prt count in the batch
    prtBatch.numPrt = numPrtOut

    # Position.
    if emtPTank:
        emtPTank.numPrt += numPrtOut

        i = 0
        if emtPTank.dataFlags & rpPTANKDFLAGPOSITION:
            emtPTank.dataInPtrs[i] = pTankPosIn
            emtPTank.dataOutPtrs[i] = pTankPosOut
            i += 1

        # Color.
        if emtPTank.dataFlags & rpPTANKDFLAGCOLOR:
            emtPTank.dataInPtrs[i] = pTankColIn
            emtPTank.dataOutPtrs[i] = pTankColOut
            i += 1

        # Size.
        if emtPTank.dataFlags & rpPTANKDFLAGSIZE:
            emtPTank.dataInPtrs[i] = pTankSzeIn
            emtPTank.dataOutPtrs[i] = pTankSzeOut
            i += 1

        # Matrix.
        if emtPTank.dataFlags & rpPTANKDFLAGMATRIX:
            emtPTank.dataInPtrs[i] = pTankPosIn
            emtPTank.dataOutPtrs[i] = pTankPosOut
            i += 1

        # 2D Rotate.
        if emtPTank.dataFlags & rpPTANKDFLAG2DROTATE:
            emtPTank.dataInPtrs[i] = pTank2DRotIn
            emtPTank.dataOutPtrs[i] = pTank2DRotOut
            i += 1

        # Texcoord.
        if emtPTank.dataFlags & rpPTANKDFLAGVTX2TEXCOORDS:
            emtPTank.dataInPtrs[i] = pTankTexIn
            emtPTank.dataOutPtrs[i] = pTankTexOut
            i += 1

    # Emitter's bounding sphere
    if radi > emt.boundingSphere:
        emt.boundingSphere = radi

    RWRETURN(prtBatch)

#
#
#
#

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdEmitCB is the emit callback for the standard
# emitter property.
#
# This callback emits new particles using the current emitter. The particle
# class must contain the standard particle properties.
#
# This callback should be added to an emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic        Pointer to the parent atomic.
# \param emt           Pointer to the emitter.
# \param data          Pointer to private data for the emit callback. This
# callback expects the data to be a pointer to a \ref RwReal representing the delta
# time elapsed.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdAtomicUpdate
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEmitterStdCloneCB
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate

RpPrtStdEmitter *
def RpPrtStdEmitterStdEmitCB(__RWUNUSED__, emt, __RWUNUSED__):
    ltm: "RwMatrix" = None
    RwV3d v, v2, *vptr
    rr: "RwReal" = None
    RwInt32 ir, numPrt, i, prtStride

    result: "RpPrtStdEmitter" = None
    prtBatch: "RpPrtStdParticleBatch" = None

    pTankPosOut = None
    pTankColOut = None
    pTankTexOut = None
    pTankSzeOut = None
    pTank2DRotOut = None

    pTankPosStride = 0
    pTankColStride = 0
    pTankTexStride = 0
    pTankSzeStride = 0
    pTank2DRotStride = 0

    emtStd: "RpPrtStdEmitterStandard" = None
    emtPTank: "RpPrtStdEmitterPTank" = None
    emtPrtCol = None
    emtPrtTex = None
    emtPrtMtx = None
    emtPrtSze = None
    emtPrt2DRot = None

    prt: "RwChar" = None
    prtStd: "RpPrtStdParticleStandard" = None
    prtCol: "RpPrtStdParticleColor" = None
    prtTex: "RpPrtStdParticleTexCoords" = None
    prtMtx: "RwMatrix" = None
    prtSze: "RpPrtStdParticleSize" = None
    prt2DRot: "RpPrtStdParticle2DRotate" = None

    RwV3d *prtPos, *prtVel, pos, size
    uv = [None] * 2  # was RwTexCoords[2]
    color: "RwRGBAReal" = None
    rot: "RwReal" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdEmitCB"))

    RWASSERT(emt)

    result = None

    emtPTank = None

    RWASSERT(rpPrtStdGlobals.offsetEmtStd >= 0)
    emtStd = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtStd))

    if rpPrtStdGlobals.offsetEmtPrtCol >= 0:
        emtPrtCol = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrtCol))

    if rpPrtStdGlobals.offsetEmtPrtTex >= 0:
        emtPrtTex = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrtTex))

    if rpPrtStdGlobals.offsetEmtPTank >= 0:
        emtPTank = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPTank))

    if rpPrtStdGlobals.offsetEmtPrtMtx >= 0:
        emtPrtMtx = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrtMtx))

    if rpPrtStdGlobals.offsetEmtPrtSize >= 0:
        emtPrtSze = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrtSize))

    if rpPrtStdGlobals.offsetEmtPrt2DRot >= 0:
        emtPrt2DRot = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPrt2DRot))

    # Check if we are to emit particles.
    if emtStd.currTime >= emtStd.emtEmitTime:
        shift: "RwInt32" = None

        # Get the emitter props.

        # Number of particles to be emitted.
        ir = emtStd.seed
        PRTSTD_SRAND(ir)
        rr = PRTSTD_RSRAND(ir)

        shift = RwInt32FromRealMacro(rr * (emtStd.emtPrtEmitBias))
        numPrt = emtStd.emtPrtEmit + shift
        prtBatch = None

        if emtPTank:
            # Clamp to maximum possible particles.
            if (emt.prtActive + numPrt) > emtPTank.maxPrt:
                numPrt = emtPTank.maxPrt - emt.prtActive

        if (numPrt > 0) and ( None != emt.activeBatch ):
            # We got an active batch, let's try to fill it
            if emt.activeBatch.numPrt + numPrt <= emt.activeBatch.maxPrt:
                # We Got a winner here, so let's use it
                prtBatch = emt.activeBatch

            # Should do something clever in the other case but just
            # let be simple for now

        if (numPrt > 0) and ( None == prtBatch ):
            # Grab a new particle for the new particles.
            prtBatch = RpPrtStdEmitterNewParticleBatch(emt)

            # First new prt is 0
            if prtBatch != None:
                prtBatch.newPrt = 0
                prtBatch.numPrt = 0

                # Clamp to the max the batch can hold.
                if numPrt > prtBatch.maxPrt:
                    numPrt = prtBatch.maxPrt

        if numPrt <= 0:
            RWRETURN(emt)

        if prtBatch != None:
            if emtPTank:
                # Position.
                i = 0
                pTankPosOut = None
                pTankPosStride = 0
                if emtPTank.dataFlags & rpPTANKDFLAGPOSITION:
                    pTankPosOut = emtPTank.dataOutPtrs[i]
                    pTankPosStride = emtPTank.dataStride[i]

                    i += 1

                # Color.
                pTankColOut = None
                pTankColStride = 0
                if emtPTank.dataFlags & rpPTANKDFLAGCOLOR:
                    pTankColOut = emtPTank.dataOutPtrs[i]
                    pTankColStride = emtPTank.dataStride[i]

                    RWASSERT(pTankColOut)

                    i += 1

                # Size.
                pTankSzeOut = None
                pTankSzeStride = 0
                if emtPTank.dataFlags & rpPTANKDFLAGSIZE:
                    pTankSzeOut = emtPTank.dataOutPtrs[i]
                    pTankSzeStride = emtPTank.dataStride[i]

                    RWASSERT(pTankSzeOut)

                    i += 1

                # Matrix.
                if emtPTank.dataFlags & rpPTANKDFLAGMATRIX:
                    pTankPosOut = emtPTank.dataOutPtrs[i]
                    pTankPosStride = emtPTank.dataStride[i]

                    RWASSERT(pTankPosOut)

                    i += 1

                # 2D Rotate.
                pTank2DRotOut = None
                pTank2DRotStride = 0
                if emtPTank.dataFlags & rpPTANKDFLAG2DROTATE:
                    pTank2DRotOut = emtPTank.dataOutPtrs[i]
                    pTank2DRotStride = emtPTank.dataStride[i]

                    RWASSERT(pTank2DRotOut)

                    i += 1

                # Texcoord.
                pTankTexOut = None
                pTankTexStride = 0
                if emtPTank.dataFlags & rpPTANKDFLAGVTX2TEXCOORDS:
                    pTankTexOut = emtPTank.dataOutPtrs[i]
                    pTankTexStride = emtPTank.dataStride[i]

                    RWASSERT(pTankTexOut)

                    i += 1

            ltm = emtStd.ltm

            # Main process loop.
            prtStride = emt.prtClass.objSize
            prt = (prtBatch) + prtBatch.offset + prtBatch.numPrt * prtStride

            for i in range(0, numPrt):
                prtStd = prt

                # Life
                prtStd.currTime = (RwReal) 0.0
                PRTSTD_SRAND(ir)
                rr = PRTSTD_RSRAND(ir)
                prtStd.endTime = emtStd.prtLife + (rr * emtStd.prtLifeBias)
                prtStd.invEndTime = (RwReal) 1.0 / prtStd.endTime

                # Initial velocity & pos.
                if rpPrtStdGlobals.offsetPrtVel >= 0:
                    prtVel = RPPRTSTDPROP(prt, rpPrtStdGlobals.offsetPrtVel)

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.x = emtStd.prtInitDir.x + (rr * emtStd.prtInitDirBias.x)
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.y = emtStd.prtInitDir.y + (rr * emtStd.prtInitDirBias.y)
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.z = emtStd.prtInitDir.z + (rr * emtStd.prtInitDirBias.z)

                    RwV3dNormalize(v, v)

                    # Transform the vec to world space.
                    if ltm:
                        RwV3dTransformVector(v, v, ltm)

                    # Scale to initial velocity.
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    RwV3dScale(prtVel, v, (emtStd.prtInitVel + (rr * emtStd.prtInitVelBias)))

                    # Initial pos.
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.x = emtStd.emtPos.x + (rr * emtStd.emtSize.x)
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.y = emtStd.emtPos.y + (rr * emtStd.emtSize.y)
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    v.z = emtStd.emtPos.z + (rr * emtStd.emtSize.z)

                    # Transform to world space.
                    if ltm:
                        RwV3dTransformPoint(pos, v, ltm)

                if rpPrtStdGlobals.offsetPrtPos >= 0:
                    prtPos = RPPRTSTDPROP(prt, rpPrtStdGlobals.offsetPrtPos)

                    prtPos.x = pos.x
                    prtPos.y = pos.y
                    prtPos.z = pos.z

                if rpPrtStdGlobals.offsetPrtMtx >= 0:
                    prtMtx = RPPRTSTDPROP(prt, rpPrtStdGlobals.offsetPrtMtx)

                    RwMatrixSetIdentity(prtMtx)

                # Initial size
                if rpPrtStdGlobals.offsetEmtPrtSize >= 0:
                    # Start size.
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    size.x = emtPrtSze.prtStartSize.x + (rr * emtPrtSze.prtStartSizeBias.x)

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    size.y = emtPrtSze.prtStartSize.y + (rr * emtPrtSze.prtStartSizeBias.y)

                    if rpPrtStdGlobals.offsetPrtSize >= 0:
                        prtSze = RPPRTSTDPROP(prt, rpPrtStdGlobals.offsetPrtSize)

                        # Start size.
                        prtSze.startSize.x = size.x
                        prtSze.startSize.y = size.y

                        # Curr size
                        prtSze.currSize.x = size.x
                        prtSze.currSize.y = size.y

                        # Delta size.
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtSze.deltaSize.x = (emtPrtSze.prtEndSize.x + (rr * emtPrtSze.prtEndSizeBias.x)) - prtSze.startSize.x

                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtSze.deltaSize.y = (emtPrtSze.prtEndSize.y + (rr * emtPrtSze.prtEndSizeBias.y)) - prtSze.startSize.y
                else:
                    size.x = emtStd.prtSize.x
                    size.y = emtStd.prtSize.y

                # Initial colors.
                if rpPrtStdGlobals.offsetEmtPrtCol >= 0:
                    # Start color.
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    color.red = emtPrtCol.prtStartCol.red + (rr * emtPrtCol.prtStartColBias.red)

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    color.green = emtPrtCol.prtStartCol.green + (rr * emtPrtCol.prtStartColBias.green)

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    color.blue = emtPrtCol.prtStartCol.blue + (rr * emtPrtCol.prtStartColBias.blue)

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    color.alpha = emtPrtCol.prtStartCol.alpha + (rr * emtPrtCol.prtStartColBias.alpha)

                    if rpPrtStdGlobals.offsetPrtCol >= 0:
                        prtCol = (RPPRTSTDPROP(prt, rpPrtStdGlobals.offsetPrtCol))

                        # Start color.
                        prtCol.startCol.red = color.red
                        prtCol.startCol.green = color.green
                        prtCol.startCol.blue = color.blue
                        prtCol.startCol.alpha = color.alpha

                        # Delta color.
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtCol.deltaCol.red = emtPrtCol.prtEndCol.red +
                        (rr * emtPrtCol.prtEndColBias.red) - prtCol.startCol.red

                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtCol.deltaCol.green =emtPrtCol.prtEndCol.green +
                        (rr * emtPrtCol.prtEndColBias.green) - prtCol.startCol.green

                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtCol.deltaCol.blue = emtPrtCol.prtEndCol.blue +
                        (rr * emtPrtCol.prtEndColBias.blue) - prtCol.startCol.blue

                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtCol.deltaCol.alpha = emtPrtCol.prtEndCol.alpha +
                        (rr * emtPrtCol.prtEndColBias.alpha) - prtCol.startCol.alpha

                # Initial 2D Rotate
                rot = 0.0
                if rpPrtStdGlobals.offsetEmtPrt2DRot >= 0:
                    # Start 2D Rotate.
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    rot = emtPrt2DRot.prtStart2DRotate + (rr * emtPrt2DRot.prtStart2DRotateBias)

                    # Clamped to -ve +ve PI
                    if (rot > rwPI) or (rot < -rwPI):
                        # Quick assumption, rot can never be > 2PI & < -2PI
                        if rot > rwPI:
                            rot -= ((RwReal) 2.0 * rwPI)

                        if rot < -rwPI:
                            rot += ((RwReal) 2.0 * rwPI)

                    if rpPrtStdGlobals.offsetPrt2DRot >= 0:
                        prt2DRot = (RpPrtStdParticle2DRotate *)
                        RPPRTSTDPROP(prt, rpPrtStdGlobals.offsetPrt2DRot)

                        # Start 2D Rotate.
                        prt2DRot.start2DRotate = rot

                        # Delta 2D Rotate.
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prt2DRot.delta2DRotate = (emtPrt2DRot.prtEnd2DRotate + (rr * emtPrt2DRot.prtEnd2DRotateBias)) - prt2DRot.start2DRotate

                # Initial texcoord.
                if rpPrtStdGlobals.offsetEmtPrtTex >= 0:
                    # Start UV.
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    uv[0].u = emtPrtTex.prtStartUV0.u + (rr * emtPrtTex.prtStartUV0Bias.u)
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    uv[0].v = emtPrtTex.prtStartUV0.v + (rr * emtPrtTex.prtStartUV0Bias.v)

                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    uv[1].u = emtPrtTex.prtStartUV1.u + (rr * emtPrtTex.prtStartUV1Bias.u)
                    PRTSTD_SRAND(ir)
                    rr = PRTSTD_RSRAND(ir)
                    uv[1].v = emtPrtTex.prtStartUV1.v + (rr * emtPrtTex.prtStartUV1Bias.v)

                    # Start UV.
                    if rpPrtStdGlobals.offsetPrtTex >= 0:
                        prtTex = (RPPRTSTDPROP(prt, rpPrtStdGlobals.offsetPrtTex))

                        prtTex.startUV0.u = uv[0].u
                        prtTex.startUV0.v = uv[0].v
                        prtTex.startUV1.u = uv[1].u
                        prtTex.startUV1.v = uv[1].v

                        # Delta UV.
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtTex.deltaUV0.u = emtPrtTex.prtEndUV0.u +
                        (rr * emtPrtTex.prtEndUV0Bias.u) - prtTex.startUV0.u

                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtTex.deltaUV0.v = emtPrtTex.prtEndUV0.v +
                        (rr * emtPrtTex.prtEndUV0Bias.v) - prtTex.startUV0.v

                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtTex.deltaUV1.u = emtPrtTex.prtEndUV1.u +
                        (rr * emtPrtTex.prtEndUV1Bias.u) - prtTex.startUV1.u

                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        prtTex.deltaUV1.v = emtPrtTex.prtEndUV1.v +
                        (rr * emtPrtTex.prtEndUV1Bias.v) - prtTex.startUV1.v

                # PTank
                if emtPTank:
                    # Initial pos.
                    if emtPTank.dataFlags & emtPTank.emitFlags & rpPTANKDFLAGPOSITION:
                        (pTankPosOut).x = pos.x
                        (pTankPosOut).y = pos.y
                        (pTankPosOut).z = pos.z
                        # #if (defined(SKY2_DRVMODEL_H) && defined(SKY_USE_STOP_FLAG) )
                        (pTankPosOut).w = 0.0
                        # #endif
                        pTankPosOut += pTankPosStride

                    if emtPTank.dataFlags & emtPTank.emitFlags & rpPTANKDFLAGMATRIX:
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        v.x = emtPrtMtx.prtPosMtxAt.x + (rr * emtPrtMtx.prtPosMtxAtBias.x)
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        v.y = emtPrtMtx.prtPosMtxAt.y + (rr * emtPrtMtx.prtPosMtxAtBias.y)
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        v.z = emtPrtMtx.prtPosMtxAt.z + (rr * emtPrtMtx.prtPosMtxAtBias.z)

                        RwV3dNormalize(v, v)

                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        v2.x = emtPrtMtx.prtPosMtxUp.x + (rr * emtPrtMtx.prtPosMtxUpBias.x)
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        v2.y = emtPrtMtx.prtPosMtxUp.y + (rr * emtPrtMtx.prtPosMtxUpBias.y)
                        PRTSTD_SRAND(ir)
                        rr = PRTSTD_RSRAND(ir)
                        v2.z = emtPrtMtx.prtPosMtxUp.z + (rr * emtPrtMtx.prtPosMtxUpBias.z)

                        RwV3dNormalize(v2, v2)

                        vptr = RwMatrixGetAt(pTankPosOut)
                        *vptr = v

                        vptr = RwMatrixGetRight(pTankPosOut)
                        RwV3dCrossProduct(vptr, v, v2)
                        v2 = *vptr

                        vptr = RwMatrixGetUp(pTankPosOut)
                        RwV3dCrossProduct(vptr, v2, v)

                        # Scale the matrix
                        RwV3dScale((RwMatrixGetRight(pTankPosOut)), (RwMatrixGetRight(pTankPosOut)), size.x)

                        RwV3dScale((RwMatrixGetUp(pTankPosOut)), (RwMatrixGetUp(pTankPosOut)), size.y)

                        (pTankPosOut).pos.x = pos.x
                        (pTankPosOut).pos.y = pos.y
                        (pTankPosOut).pos.z = pos.z

                        pTankPosOut += pTankPosStride

                    # Initial size.
                    if emtPTank.dataFlags & emtPTank.emitFlags & rpPTANKDFLAGSIZE:
                        (pTankSzeOut).x = size.x
                        (pTankSzeOut).y = size.y

                        pTankSzeOut += pTankSzeStride

                    # Initial colors.
                    if emtPTank.dataFlags & emtPTank.emitFlags & rpPTANKDFLAGCOLOR:
                        (pTankColOut).red = RwInt32FromRealMacro(color.red)
                        (pTankColOut).green = RwInt32FromRealMacro(color.green)
                        (pTankColOut).blue = RwInt32FromRealMacro(color.blue)
                        (pTankColOut).alpha = RwInt32FromRealMacro(color.alpha)

                        pTankColOut += pTankColStride

                    # Initial texcoord.
                    if emtPTank.dataFlags & emtPTank.emitFlags & rpPTANKDFLAGVTX2TEXCOORDS:
                        (pTankTexOut)[0].u = uv[0].u
                        (pTankTexOut)[0].v = uv[0].v

                        (pTankTexOut)[1].u = uv[1].u
                        (pTankTexOut)[1].v = uv[1].v

                        pTankTexOut += pTankTexStride

                    # Initial 2D rotate.
                    if emtPTank.dataFlags & emtPTank.emitFlags & rpPTANKDFLAG2DROTATE:
                        (*pTank2DRotOut) = rot

                        pTank2DRotOut += pTank2DRotStride

                prt += prtStride

            if emtPTank:
                emtPTank.numPrt += numPrt

                # Position.
                i = 0
                if emtPTank.dataFlags & rpPTANKDFLAGPOSITION:
                    emtPTank.dataOutPtrs[i] = pTankPosOut
                    i += 1

                # Color.
                if emtPTank.dataFlags & rpPTANKDFLAGCOLOR:
                    emtPTank.dataOutPtrs[i] = pTankColOut
                    i += 1

                # Size.
                if emtPTank.dataFlags & rpPTANKDFLAGSIZE:
                    emtPTank.dataOutPtrs[i] = pTankSzeOut
                    i += 1

                # Matrix.
                if emtPTank.dataFlags & rpPTANKDFLAGMATRIX:
                    emtPTank.dataOutPtrs[i] = pTankPosOut

                    i += 1

                # 2D Rotate.
                if emtPTank.dataFlags & rpPTANKDFLAG2DROTATE:
                    emtPTank.dataOutPtrs[i] = pTank2DRotOut

                    i += 1

                # Texcoord.
                if emtPTank.dataFlags & rpPTANKDFLAGVTX2TEXCOORDS:
                    emtPTank.dataOutPtrs[i] = pTankTexOut

                    i += 1

            # Set the number of active part count.
            prtBatch.newPrt = prtBatch.numPrt
            prtBatch.numPrt += numPrt

            # Update the emitter active count.
            emt.prtActive += numPrt

            # Update the seed.
            emtStd.seed = ir

            result = emt
    else:
        result = emt

    RWRETURN(result)

#
#
#
#

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdCreateCB is the create callback for the standard
# emitter property.
#
# This callback setups the standard emitter properties of an emitter.
#
# This callback should be added to an emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic        Pointer to the parent atomic.
# \param emt           Pointer to the emitter.
# \param data          Pointer to private data for the emit callback. Not used.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdCloneCB
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
# \see RpPrtStdParticleStdUpdateCB
RpPrtStdEmitter *
def RpPrtStdEmitterStdCreateCB(__RWUNUSED__, emt, __RWUNUSED__):
    offset: "RwInt32" = None
    emtStd: "RpPrtStdEmitterStandard" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdCreateCB"))

    RWASSERT(emt)

    offset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)

    if offset >= 0:
        emtStd = (RPPRTSTDPROP(emt, offset))

        emt.flag |= (rpPRTSTDEMITTERFLAGALIVE | rpPRTSTDEMITTERFLAGACTIVE | rpPRTSTDEMITTERFLAGPTANK | rpPRTSTDEMITTERFLAGUPDATE | rpPRTSTDEMITTERFLAGUPDATEPARTICLE | rpPRTSTDEMITTERFLAGEMIT | rpPRTSTDEMITTERFLAGRENDER)

        emtStd.seed = 1

        emtStd.maxPrt = 0

        emtStd.prtSize.x = (RwReal) 1.0
        emtStd.prtSize.y = (RwReal) 1.0

        emtStd.prtColor.red = (RwInt8) 255
        emtStd.prtColor.green = (RwInt8) 255
        emtStd.prtColor.blue = (RwInt8) 255
        emtStd.prtColor.alpha = (RwInt8) 255

        emtStd.prtUV[0].u = (RwReal) 0.0
        emtStd.prtUV[0].v = (RwReal) 0.0

        emtStd.prtUV[1].u = (RwReal) 1.0
        emtStd.prtUV[1].v = (RwReal) 1.0

        emtStd.prtUV[2].u = (RwReal) 0.0
        emtStd.prtUV[2].v = (RwReal) 0.0

        emtStd.prtUV[3].u = (RwReal) 0.0
        emtStd.prtUV[3].v = (RwReal) 0.0

        emtStd.prtDelta2DRotate = (RwReal) 0.0

        emtStd.texture = None


    RWRETURN(emt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdDestroyCB is the destroy callback for the standard
# emitter property.
#
# This callback destroy the standard emitter properties of an emitter.
#
# This callback should be added to an emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic        Pointer to the parent atomic.
# \param emt           Pointer to the emitter.
# \param data          Pointer to private data for the emit callback. Not used.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEmitterStdCloneCB
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
# \see RpPrtStdParticleStdUpdateCB
RpPrtStdEmitter *
def RpPrtStdEmitterStdDestroyCB(__RWUNUSED__, emt, __RWUNUSED__):
    offset: "RwInt32" = None
    emtStd: "RpPrtStdEmitterStandard" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdDestroyCB"))

    RWASSERT(emt)

    offset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)

    if offset >= 0:
        emtStd = (RPPRTSTDPROP(emt, offset))

        if (0 != (emt.flag & rpPRTSTDEMITTERFLAGSTREAMREAD)) and (None!= emtStd.texture):
            RwTextureDestroy(emtStd.texture)



    RWRETURN(emt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdCloneCB is the clone callback for the standard
# emitter property.
#
# This callback clones the standard emitter properties of an emitter.
#
# This callback should be added to an emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic        Pointer to the parent atomic.
# \param emt           Pointer to the source emitter.
# \param data          Pointer to the destination emitter.
#
# \return pointer to the destination emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
# \see RpPrtStdParticleStdUpdateCB
RpPrtStdEmitter *
def RpPrtStdEmitterStdCloneCB(__RWUNUSED__, emt, data):
    RwInt32 srcOffset, dstOffset
    newEmt: "RpPrtStdEmitter" = None
    RpPrtStdEmitterStandard * emtStd, * newEmtStd
    RpPrtStdEmitterPrtColor * emtPrtCol, * newEmtPrtCol
    RpPrtStdEmitterPrtTexCoords * emtPrtTex, * newEmtPrtTex
    RpPrtStdEmitterPrtMatrix * emtPrtMtx, * newEmtPrtMtx
    RpPrtStdEmitterPrtSize * emtPrtSze, * newEmtPrtSze
    RpPrtStdEmitterPrt2DRotate * emtPrt2DRot, * newEmtPrt2DRot
    RpPrtStdEmitterPTank * emtPTank, *newEmtPTank

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdCloneCB"))

    RWASSERT(emt)
    RWASSERT(data)

    newEmt = data

    srcOffset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab,rpPRTSTDPROPERTYCODEEMITTERSTANDARD)
    dstOffset = RpPrtStdPropTabGetPropOffset(newEmt.emtClass.propTab,rpPRTSTDPROPERTYCODEEMITTERSTANDARD)

    if (srcOffset >= 0) and (dstOffset):
        emtStd = (RPPRTSTDPROP(emt, srcOffset))

        newEmtStd = (RPPRTSTDPROP(newEmt, dstOffset))

        memcpy(newEmtStd, emtStd, len(RpPrtStdEmitterStandard))

        # Up the ref count on the texture.
        if emtStd.texture != None:
            RwTextureAddRef(emtStd.texture)

    srcOffset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR)
    dstOffset = RpPrtStdPropTabGetPropOffset(newEmt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrtCol = (RPPRTSTDPROP(emt, srcOffset))

        newEmtPrtCol = (RPPRTSTDPROP(newEmt, dstOffset))

        memcpy(newEmtPrtCol, emtPrtCol, len(RpPrtStdEmitterPrtColor))

    srcOffset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS)
    dstOffset = RpPrtStdPropTabGetPropOffset(newEmt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrtTex = (RPPRTSTDPROP(emt, srcOffset))

        newEmtPrtTex = (RPPRTSTDPROP(newEmt, dstOffset))

        memcpy(newEmtPrtTex, emtPrtTex, len(RpPrtStdEmitterPrtTexCoords))

    srcOffset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX)
    dstOffset = RpPrtStdPropTabGetPropOffset(newEmt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrtMtx = (RPPRTSTDPROP(emt, srcOffset))

        newEmtPrtMtx = (RPPRTSTDPROP(newEmt, dstOffset))

        memcpy(newEmtPrtMtx, emtPrtMtx, len(RpPrtStdEmitterPrtMatrix))

    srcOffset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTSIZE)
    dstOffset = RpPrtStdPropTabGetPropOffset(newEmt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTSIZE)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrtSze = (RPPRTSTDPROP(emt, srcOffset))

        newEmtPrtSze = (RPPRTSTDPROP(newEmt, dstOffset))

        memcpy(newEmtPrtSze, emtPrtSze, len(RpPrtStdEmitterPrtSize))

    srcOffset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE)
    dstOffset = RpPrtStdPropTabGetPropOffset(newEmt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrt2DRot = (RPPRTSTDPROP(emt, srcOffset))

        newEmtPrt2DRot = (RPPRTSTDPROP(newEmt, dstOffset))

        memcpy(newEmtPrt2DRot, emtPrt2DRot, len(RpPrtStdEmitterPrt2DRotate))

    srcOffset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)
    dstOffset = RpPrtStdPropTabGetPropOffset(newEmt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPTank = (RPPRTSTDPROP(emt, srcOffset))

        newEmtPTank = (RPPRTSTDPROP(newEmt, dstOffset))

        _rpPrtStdPTankClone(newEmtPTank, emtPTank)

    RWRETURN(newEmt)

#
#
#
#

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdBeginUpdateCB is the begin update callback for
# the standard emitter property.
#
# This callback updates the standard emitter properties of an emitter.
#
# This callback should be added to an emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic        Pointer to the parent atomic.
# \param emt           Pointer to the emitter.
# \param data          Pointer to private data for the emit callback. Not used.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdAtomicUpdate
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdCloneCB
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
RpPrtStdEmitter *
def RpPrtStdEmitterStdBeginUpdateCB(atomic, emt, data):
    RwReal deltaT, rotate
    frame: "RwFrame" = None
    emtStd: "RpPrtStdEmitterStandard" = None
    emtPTank: "RpPrtStdEmitterPTank" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdBeginUpdateCB"))

    RWASSERT(atomic)
    RWASSERT(emt)
    RWASSERT(data)

    RWASSERT(rpPrtStdGlobals.offsetEmtStd >= 0)

    emtStd = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtStd))

    frame = RpAtomicGetFrame(atomic)
    emtStd.ltm = RwFrameGetLTM(frame)

    deltaT = *data
    emtStd.currTime += deltaT

    if rpPrtStdGlobals.offsetEmtPTank >= 0:
        emtPTank = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPTank))

        if (emtPTank.updateFlags & rpPTANKDFLAGCNS2DROTATE) and (emtPTank.pTank != None):
            rotate = RpPTankAtomicGetConstantRotate(emtPTank.pTank)

            rotate += deltaT * emtStd.prtDelta2DRotate

            if rotate > rwPI:
                rotate -= ((RwReal) 2.0 * rwPI)
            elif rotate < -rwPI:
                rotate += ((RwReal) 2.0 * rwPI)

            RpPTankAtomicSetConstantRotate(emtPTank.pTank, rotate)

    RWRETURN(emt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdEndUpdateCB is the end update callback for
# the standard emitter property.
#
# This callback completes the updates for the standard emitter properties
# of an emitter.
#
# This callback should be added to an emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic        Pointer to the parent atomic.
# \param emt           Pointer to the emitter.
# \param data          Pointer to private data for the emit callback. Not used.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdAtomicUpdate
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEmitterStdCloneCB
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdRenderCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
RpPrtStdEmitter *
def RpPrtStdEmitterStdEndUpdateCB(__RWUNUSED__, emt, __RWUNUSED__):
    emtStd: "RpPrtStdEmitterStandard" = None
    rr: "RwReal" = None
    ir: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdEndUpdateCB"))

    RWASSERT(emt)

    RWASSERT(rpPrtStdGlobals.offsetEmtStd >= 0)

    emtStd = (RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtStd))

    # Update the time for the next emission.
    if emtStd.currTime >= emtStd.emtEmitTime:
        emtStd.emtPrevEmitTime = emtStd.currTime

        ir = emtStd.seed
        PRTSTD_SRAND(ir)
        rr = PRTSTD_RSRAND(ir)
        emtStd.emtEmitTime = emtStd.currTime + emtStd.emtEmitGap + (rr * emtStd.emtEmitGapBias)

        emtStd.seed = ir

    RWRETURN(emt)

#
#
#
#

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdRenderCB is the render callback for
# the standard emitter property.
#
# This callbacks renders the particles emitted by the emitter.
#
# This callback should be added to an emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic        Pointer to the parent atomic.
# \param emt           Pointer to the emitter.
# \param data          Pointer to private data for the emit callback. Not used.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEmitterStdBeginUpdateCB
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdCloneCB
# \see RpPrtStdEmitterStdCreateCB
# \see RpPrtStdEmitterStdDestroyCB
# \see RpPrtStdEmitterStdEmitCB
# \see RpPrtStdEmitterStdEndUpdateCB
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassStdCreate
RpPrtStdEmitter *
def RpPrtStdEmitterStdRenderCB(__RWUNUSED__, emt, __RWUNUSED__):
    result: "RpPrtStdEmitter" = None
    offset: "RwInt32" = None
    emtPTank: "RpPrtStdEmitterPTank" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdRenderCB"))

    RWASSERT(emt)

    result = emt
    if emt.prtActive > 0:
        offset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)

        if offset >= 0:
            emtPTank = (RPPRTSTDPROP(emt, offset))

            RWASSERT(emtPTank.pTank != None)

            # Render the particles stored in the pTank.
            if (emtPTank.numPrt > 0) and (RpAtomicRender(emtPTank.pTank) == None):
                result = None
        else:
            result = None

    RWRETURN(result)

#
#
#
#

RpPrtStdPropertyTable *
_rpPrtStdEmitterStdPropTabCreate( void )
    propTab: "RpPrtStdPropertyTable" = None
    prop = [None] * 2  # was RwInt32[2]

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterStdPropTabCreate"))

    propTab = None

    prop[0] = rpPRTSTDPROPERTYCODEEMITTERSTANDARD
    prop[1] = len(RpPrtStdEmitterStandard)

    propTab = RpPrtStdPropTabCreate(1, prop, prop[1])

    RWRETURN(propTab)

RpPrtStdPropertyTable *
_rpPrtStdParticleStdPropTabCreate( void )
    propTab: "RpPrtStdPropertyTable" = None
    prop = [None] * 2  # was RwInt32[2]

    RWFUNCTION(RWSTRING("_rpPrtStdParticleStdPropTabCreate"))

    propTab = None

    prop[0] = rpPRTSTDPROPERTYCODEPARTICLESTANDARD
    prop[1] = len(RpPrtStdParticleStandard)

    propTab = RpPrtStdPropTabCreate(1, prop, prop[1])

    RWRETURN(propTab)

#
#
#
#
#
# \ingroup rpprtstd
# \ref RpPrtStdPClassStdCreateID is a utility function to create
# an particle class ID.
#
# The dataFlag is used to create a unique ID.
#
# Note that the ID range [0x00000000] to [0x00FFFFFF] is used internally, using
# an idea in this range may result in crash and unpredictable behaviors.
#
# \verbatim
# rpPRTSTDPARTICLEDATAFLAGSTANDARD
# rpPRTSTDPARTICLEDATAFLAGCOLOR
# rpPRTSTDPARTICLEDATAFLAGTEXCOORDS
# rpPRTSTDPARTICLEDATAFLAGSIZE
# rpPRTSTDPARTICLEDATAFLAGVELOCITY
# rpPRTSTDPARTICLEDATAFLAGMATRIX
# \endverbatim
#
# \param dataFlag      A bitfield representing the standard properties to
# be added to the particle class.
#
# \return The generated unique ID.
#
# \see RpPrtStdEClassCreate
# \see RpPrtStdPClassCreate
RwInt32
def RpPrtStdPClassStdCreateID(dataFlag):
    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassStdCreateID"))

    RWRETURN(dataFlag)

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassStdCreate is a utility function to create
# a particle class containing a set of standard properties and callbacks.
#
# The dataFlag is used to set the properties in the particle class. Not all
# properties are necessary and some are optional.
#
# This function creates a particle class containing standard properties only.
# Particles with custom properties should use \ref RpPrtStdPClassCreate.
#
# A property table is created internally for this class. This property table
# will be destroyed with the particle class when it is destroyed. The user
# does not need to destroy the property table explicitly.
#
# The possible settings for the data flags are, where each setting represent
# a property to be present.
#
# \verbatim
# rpPRTSTDPARTICLEDATAFLAGSTANDARD
# rpPRTSTDPARTICLEDATAFLAGCOLOR
# rpPRTSTDPARTICLEDATAFLAGTEXCOORDS
# rpPRTSTDPARTICLEDATAFLAGSIZE
# rpPRTSTDPARTICLEDATAFLAGVELOCITY
# rpPRTSTDPARTICLEDATAFLAGMATRIX
# \endverbatim
#
# \param dataFlag      A bitfield representing the standard properties to
# be added to the emitter class.
#
# \return pointer to the particle class if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassCreate
# \see RpPrtStdPClassCreate
RpPrtStdParticleClass *
def RpPrtStdPClassStdCreate(dataFlag):
    pClass: "RpPrtStdParticleClass" = None
    propTab: "RpPrtStdPropertyTable" = None
    RwInt32 size, i, id,
    prop[2 * rpPRTSTDPARTICLEPROPERTYCOUNT]

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassStdCreate"))

    id = RpPrtStdPClassStdCreateID(dataFlag)

    pClass = RpPrtStdPClassGet(id)
    if None != pClass:
        pClass.refCount += 1

        RWRETURN(pClass)

    pClass = RpPrtStdPClassCreate()

    if pClass:
        i = 0
        size = 0

        prop[i] = rpPRTSTDPROPERTYCODEPARTICLESTANDARD
        prop[rpPRTSTDPARTICLEPROPERTYCOUNT + i] = len(RpPrtStdParticleStandard)
        i += 1
        size += len(RpPrtStdParticleStandard)

        if dataFlag & rpPRTSTDPARTICLEDATAFLAGVELOCITY:
            prop[i] = rpPRTSTDPROPERTYCODEPARTICLEVELOCITY
            prop[rpPRTSTDPARTICLEPROPERTYCOUNT + i] = len(RwV3d)
            i += 1
            size += len(RwV3d)

        if dataFlag & rpPRTSTDPARTICLEDATAFLAGPOSITION:
            prop[i] = rpPRTSTDPROPERTYCODEPARTICLEPOSITION
            prop[rpPRTSTDPARTICLEPROPERTYCOUNT + i] = len(RwV3d)
            i += 1
            size += len(RwV3d)

        if dataFlag & rpPRTSTDPARTICLEDATAFLAGCOLOR:
            prop[i] = rpPRTSTDPROPERTYCODEPARTICLECOLOR
            prop[rpPRTSTDPARTICLEPROPERTYCOUNT + i] = len(RpPrtStdParticleColor)
            i += 1
            size += len(RpPrtStdParticleColor)

        if dataFlag & rpPRTSTDPARTICLEDATAFLAGTEXCOORDS:
            prop[i] = rpPRTSTDPROPERTYCODEPARTICLETEXCOORDS
            prop[rpPRTSTDPARTICLEPROPERTYCOUNT + i] = len(RpPrtStdParticleTexCoords)
            i += 1
            size += len(RpPrtStdParticleTexCoords)

        if dataFlag & rpPRTSTDPARTICLEDATAFLAGMATRIX:
            prop[i] = rpPRTSTDPROPERTYCODEPARTICLEMATRIX
            prop[rpPRTSTDPARTICLEPROPERTYCOUNT + i] = len(RwMatrix)
            i += 1
            size += len(RwMatrix)

        if dataFlag & rpPRTSTDPARTICLEDATAFLAGSIZE:
            prop[i] = rpPRTSTDPROPERTYCODEPARTICLESIZE
            prop[rpPRTSTDPARTICLEPROPERTYCOUNT + i] = len(RpPrtStdParticleSize)
            i += 1
            size += len(RpPrtStdParticleSize)

        if dataFlag & rpPRTSTDPARTICLEDATAFLAG2DROTATE:
            prop[i] = rpPRTSTDPROPERTYCODEPARTICLE2DROTATE
            prop[rpPRTSTDPARTICLEPROPERTYCOUNT + i] = len(RpPrtStdParticle2DRotate)
            i += 1
            size += len(RpPrtStdParticle2DRotate)

        RWASSERT(i > 0)
        RWASSERT(size > 0)

        propTab = RpPrtStdPropTabCreate(i, prop, prop[rpPRTSTDPARTICLEPROPERTYCOUNT])

        if propTab == None:
            RWRETURN(None)

        RpPrtStdPClassSetPropTab(pClass, propTab)

        pClass.id = id

        # Destroy the prop tab. The particle class now owns
        # the property table and will destroy it when it is
        # destroyed.
        RpPrtStdPropTabDestroy(propTab)

        # Set up the standard callbacks.
        # #if (defined(SKY2_DRVMODEL_H) && !defined(NOASM))
        RpPrtStdPClassStdSetupSkyCB(pClass)
        # #else
        RpPrtStdPClassStdSetupCB(pClass)
        # #endif /* (defined(SKY2_DRVMODEL_H) && !defined(NOASM)) */


    RWRETURN(pClass)

#
# \ingroup rpprtstd
# \ref RpPrtStdEClassStdCreateID is a utility function to create
# an emitter class ID.
#
# The dataFlag is used to create a unique ID.
#
# Note that the ID range [0x00000000] to [0x00FFFFFF] is used internally, using
# an idea in this range may result in crash and unpredictable behaviors.
#
# \verbatim
# rpPRTSTDEMITTERDATAFLAGSTANDARD
# rpPRTSTDEMITTERDATAFLAGPRTCOLOR
# rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS
# rpPRTSTDEMITTERDATAFLAGPRTSIZE
# rpPRTSTDEMITTERDATAFLAGPTANK
# rpPRTSTDEMITTERDATAFLAGPRTMATRIX
# \endverbatim
#
# \param dataFlag      A bitfield representing the standard properties to
# be added to the emitter class.
#
# \return The generated unique ID.
#
# \see RpPrtStdEClassCreate
# \see RpPrtStdPClassCreate
RwInt32
def RpPrtStdEClassStdCreateID(dataFlag):
    RWAPIFUNCTION(RWSTRING("RpPrtStdEClassStdCreateID"))

    RWRETURN(dataFlag)

#
# \ingroup rpprtstd
# \ref RpPrtStdEClassStdCreate is a utility function to create
# an emitter class containing a set of standard properties and callbacks.
#
# The dataFlag is used to set the properties in the emitter class. Not all
# properties are necessary and some are optional.
#
# This function creates an emitter class containing standard properties only.
# Emitters with custom properties should use \ref RpPrtStdEClassCreate.
#
# A property table is created internally for this class. This property table
# will be destroyed with the emitter class when it is destroyed. The user
# does not need to destroy the property table explicitly.
#
# The possible settings for the data flags are, where each setting represent
# a property to be present.
#
# \verbatim
# rpPRTSTDEMITTERDATAFLAGSTANDARD
# rpPRTSTDEMITTERDATAFLAGPRTCOLOR
# rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS
# rpPRTSTDEMITTERDATAFLAGPRTSIZE
# rpPRTSTDEMITTERDATAFLAGPTANK
# rpPRTSTDEMITTERDATAFLAGPRTMATRIX
# \endverbatim
#
# \param dataFlag      A bitfield representing the standard properties to
# be added to the emitter class.
#
# \return pointer to the emitter class if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassCreate
# \see RpPrtStdPClassCreate
RpPrtStdEmitterClass *
def RpPrtStdEClassStdCreate(dataFlag):
    eClass: "RpPrtStdEmitterClass" = None
    propTab: "RpPrtStdPropertyTable" = None
    RwInt32 size, i, id,
    prop[2 * rpPRTSTDEMITTERPROPERTYCOUNT]
    RWAPIFUNCTION(RWSTRING("RpPrtStdEClassStdCreate"))

    id = RpPrtStdEClassStdCreateID(dataFlag)

    eClass = RpPrtStdEClassGet(id)
    if None != eClass:
        eClass.refCount += 1

        RWRETURN(eClass)

    eClass = RpPrtStdEClassCreate()

    if eClass:
        i = 0
        size = 0

        prop[0] = rpPRTSTDPROPERTYCODEEMITTER
        prop[rpPRTSTDEMITTERPROPERTYCOUNT] = len(RpPrtStdEmitter)
        i += 1
        size += len(RpPrtStdEmitter)

        if dataFlag & rpPRTSTDEMITTERDATAFLAGSTANDARD:
            prop[i] = rpPRTSTDPROPERTYCODEEMITTERSTANDARD
            prop[rpPRTSTDEMITTERPROPERTYCOUNT + i] = len(RpPrtStdEmitterStandard)
            i += 1
            size += len(RpPrtStdEmitterStandard)

        if dataFlag & rpPRTSTDEMITTERDATAFLAGPRTCOLOR:
            prop[i] = rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR
            prop[rpPRTSTDEMITTERPROPERTYCOUNT + i] = len(RpPrtStdEmitterPrtColor)
            i += 1
            size += len(RpPrtStdEmitterPrtColor)

        if dataFlag & rpPRTSTDEMITTERDATAFLAGPRTTEXCOORDS:
            prop[i] = rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS
            prop[rpPRTSTDEMITTERPROPERTYCOUNT + i] = len(RpPrtStdEmitterPrtTexCoords)
            i += 1
            size += len(RpPrtStdEmitterPrtTexCoords)

        if dataFlag & rpPRTSTDEMITTERDATAFLAGPTANK:
            prop[i] = rpPRTSTDPROPERTYCODEEMITTERPTANK
            prop[rpPRTSTDEMITTERPROPERTYCOUNT + i] = len(RpPrtStdEmitterPTank)
            i += 1
            size += len(RpPrtStdEmitterPTank)

        if dataFlag & rpPRTSTDEMITTERDATAFLAGPRTMATRIX:
            prop[i] = rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX
            prop[rpPRTSTDEMITTERPROPERTYCOUNT + i] = len(RpPrtStdEmitterPrtMatrix)
            i += 1
            size += len(RpPrtStdEmitterPrtMatrix)

        if dataFlag & rpPRTSTDEMITTERDATAFLAGPRTSIZE:
            prop[i] = rpPRTSTDPROPERTYCODEEMITTERPRTSIZE
            prop[rpPRTSTDEMITTERPROPERTYCOUNT + i] = len(RpPrtStdEmitterPrtSize)
            i += 1
            size += len(RpPrtStdEmitterPrtSize)

        if dataFlag & rpPRTSTDEMITTERDATAFLAGPRT2DROTATE:
            prop[i] = rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE
            prop[rpPRTSTDEMITTERPROPERTYCOUNT + i] = len(RpPrtStdEmitterPrt2DRotate)
            i += 1
            size += len(RpPrtStdEmitterPrt2DRotate)

        RWASSERT(i > 0)
        RWASSERT(size > 0)

        propTab = RpPrtStdPropTabCreate(i, prop, prop[rpPRTSTDEMITTERPROPERTYCOUNT])

        if propTab == None:
            RWRETURN(None)

        RpPrtStdEClassSetPropTab(eClass, propTab)

        eClass.id = id

        # Destroy the prop tab. The particle class now owns
        # the property table and will destroy it when it is
        # destroyed.
        RpPrtStdPropTabDestroy(propTab)

        # Set up the standard callbacks.
        # #if (defined(SKY2_DRVMODEL_H) && !defined(NOASM))
        RpPrtStdEClassStdSetupSkyCB(eClass)
        # #else
        RpPrtStdEClassStdSetupCB(eClass)
        # #endif /* (defined(SKY2_DRVMODEL_H) && !defined(NOASM)) */


    RWRETURN(eClass)

#
#
#
#

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdStreamReadCB is the stream in callback for
# the standard particle property.
#
# This function streams in an emitter containing standard properties.
#
# This callback should be added to a emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic            A pointer to the emitter's parent atomic.
# \param emt               A pointer to the emitter to stream into.
# \param data              A pointer to the input stream.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdStreamGetSizeCB
# \see RpPrtStdEmitterStdStreamReadCB
# \see RpPrtStdEmitterStdStreamWriteCB
RpPrtStdEmitter *
def RpPrtStdEmitterStdStreamReadCB(__RWUNUSED__, emt, data):
    RwInt32 i, offset
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None

    emtStd: "RpPrtStdEmitterStandard" = None
    emtPrtCol: "RpPrtStdEmitterPrtColor" = None
    emtPrtTex: "RpPrtStdEmitterPrtTexCoords" = None
    emtPrtMtx: "RpPrtStdEmitterPrtMatrix" = None
    emtPrtSize: "RpPrtStdEmitterPrtSize" = None
    emtPrt2DRot: "RpPrtStdEmitterPrt2DRotate" = None
    emtPTank: "RpPrtStdEmitterPTank" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdStreamReadCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get the various properties

    # Read in the standard prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)

    if offset >= 0:
        emtStd = (RPPRTSTDPROP(emt, offset))

        # Random seed.
        RwStreamReadInt32(stream, emtStd.seed, len(RwInt32))

        # Max particles.
        RwStreamReadInt32(stream, emtStd.maxPrt, len(RwInt32))

        # External force
        RwStreamReadReal(stream, (RwReal *) emtStd.force, len(RwV3d))

        # Emitter's position and dimension
        RwStreamReadReal(stream, (RwReal *) emtStd.emtPos, len(RwV3d))
        RwStreamReadReal(stream, (RwReal *) emtStd.emtSize, len(RwV3d))

        # Emission gap
        RwStreamReadReal(stream, emtStd.emtEmitGap, len(RwReal))
        RwStreamReadReal(stream, emtStd.emtEmitGapBias, len(RwReal))

        # Particle mission rate
        RwStreamReadInt32(stream, emtStd.emtPrtEmit, len(RwInt32))
        RwStreamReadInt32(stream, emtStd.emtPrtEmitBias, len(RwInt32))

        # Particle initial speed
        RwStreamReadReal(stream, emtStd.prtInitVel, len(RwReal))
        RwStreamReadReal(stream, emtStd.prtInitVelBias, len(RwReal))

        # Particle life
        RwStreamReadReal(stream, emtStd.prtLife, len(RwReal))
        RwStreamReadReal(stream, emtStd.prtLifeBias, len(RwReal))

        # Particle emission direction
        RwStreamReadReal(stream, (RwReal *) emtStd.prtInitDir, len(RwV3d))
        RwStreamReadReal(stream, (RwReal *) emtStd.prtInitDirBias, len(RwV3d))

        # Particle constant size
        RwStreamReadReal(stream, (RwReal *) emtStd.prtSize, len(RwV3d))

        # Particle constant color
        RwStreamReadInt32(stream, i, len(RwInt32))
        RPPRTSTDINT32T0RGBA(emtStd.prtColor, i)

        # Particle constant tex coords
        for i in range(0, 4):
            RwStreamReadReal(stream, (RwReal *) emtStd.prtUV[i], len(RwTexCoords))

        # Particle texture
        RwStreamReadInt32(stream, i, len(RwInt32))
        if i > 0:
            if RwStreamFindChunk(stream, rwID_TEXTURE, None, None):
                emtStd.texture = RwTextureStreamRead(stream)
                RWASSERT(None != emtStd.texture)

        # Particle global rotation

        #
        # Version 3 was when 2D rotation was introduced. So we only read
        # the 2D rotation setting if the file is version 3 or newer.
        if rpPrtStdGlobals.ver >= 3:
            RwStreamReadReal(stream, (RwReal *) emtStd.prtDelta2DRotate, len(RwReal))


    # Particle color
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR)

    if offset >= 0:
        emtPrtCol = (RPPRTSTDPROP(emt, offset))

        # Start and end color
        RwStreamReadReal(stream, (RwReal *) emtPrtCol.prtStartCol, len(RwRGBAReal))
        RwStreamReadReal(stream, (RwReal *) emtPrtCol.prtStartColBias, len(RwRGBAReal))

        RwStreamReadReal(stream, (RwReal *) emtPrtCol.prtEndCol, len(RwRGBAReal))
        RwStreamReadReal(stream, (RwReal *) emtPrtCol.prtEndColBias, len(RwRGBAReal))

    # Particle texture coords
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS)

    if offset >= 0:
        emtPrtTex = (RPPRTSTDPROP(emt, offset))

        # Start and end tex coords
        RwStreamReadReal(stream, (RwReal *) emtPrtTex.prtStartUV0, len(RwTexCoords))
        RwStreamReadReal(stream, (RwReal *) emtPrtTex.prtStartUV0Bias, len(RwTexCoords))

        RwStreamReadReal(stream, (RwReal *) emtPrtTex.prtEndUV0, len(RwTexCoords))
        RwStreamReadReal(stream, (RwReal *) emtPrtTex.prtEndUV0Bias, len(RwTexCoords))

        # Start and end tex coords
        RwStreamReadReal(stream, (RwReal *) emtPrtTex.prtStartUV1, len(RwTexCoords))
        RwStreamReadReal(stream, (RwReal *) emtPrtTex.prtStartUV1Bias, len(RwTexCoords))

        RwStreamReadReal(stream, (RwReal *) emtPrtTex.prtEndUV1, len(RwTexCoords))
        RwStreamReadReal(stream, (RwReal *) emtPrtTex.prtEndUV1Bias, len(RwTexCoords))

    # Particle matrix
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX)

    if offset >= 0:
        emtPrtMtx = (RPPRTSTDPROP(emt, offset))

        RwStreamFindChunk(stream, rwID_MATRIX, None, None)

        # Constant transform
        RwMatrixStreamRead(stream, emtPrtMtx.prtCnsMtx)

        RwStreamReadReal(stream, (RwReal *) emtPrtMtx.prtPosMtxAt, len(RwV3d))
        RwStreamReadReal(stream, (RwReal *) emtPrtMtx.prtPosMtxAtBias, len(RwV3d))
        RwStreamReadReal(stream, (RwReal *) emtPrtMtx.prtPosMtxUp, len(RwV3d))
        RwStreamReadReal(stream, (RwReal *) emtPrtMtx.prtPosMtxUpBias, len(RwV3d))

        RwStreamReadInt32(stream, (RwInt32 *) emtPrtMtx.flags, len(RwInt32))

    # Particle size
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTSIZE)

    if offset >= 0:
        emtPrtSize = (RPPRTSTDPROP(emt, offset))

        RwStreamReadReal(stream, (RwReal *) emtPrtSize.prtStartSize, len(RwV2d))
        RwStreamReadReal(stream, (RwReal *) emtPrtSize.prtStartSizeBias, len(RwV2d))
        RwStreamReadReal(stream, (RwReal *) emtPrtSize.prtEndSize, len(RwV2d))
        RwStreamReadReal(stream, (RwReal *) emtPrtSize.prtEndSizeBias, len(RwV2d))

    # Particle 2D Rotate
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE)

    if offset >= 0:
        emtPrt2DRot = (RPPRTSTDPROP(emt, offset))

        RwStreamReadReal(stream, (RwReal *) emtPrt2DRot.prtStart2DRotate, len(RwReal))
        RwStreamReadReal(stream, (RwReal *) emtPrt2DRot.prtStart2DRotateBias, len(RwReal))
        RwStreamReadReal(stream, (RwReal *) emtPrt2DRot.prtEnd2DRotate, len(RwReal))
        RwStreamReadReal(stream, (RwReal *) emtPrt2DRot.prtEnd2DRotateBias, len(RwReal))

    # Emitter PTank
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)

    if offset >= 0:
        emtPTank = (RPPRTSTDPROP(emt, offset))

        _rpPrtStdPTankStreamRead(stream, emtPTank)


    RWRETURN(emt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdStreamWriteCB is the stream out callback for
# the standard particle property.
#
# This function streams out an emitter containing standard properties.
#
# This callback should be added to a emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic            A pointer to the emitter's parent atomic.
# \param emt               A pointer to the emitter.
# \param data              A pointer to output stream.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdStreamGetSizeCB
# \see RpPrtStdEmitterStdStreamReadCB
# \see RpPrtStdEmitterStdStreamWriteCB
RpPrtStdEmitter *
def RpPrtStdEmitterStdStreamWriteCB(__RWUNUSED__, emt, data):
    RwInt32 i, offset
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None

    emtStd: "RpPrtStdEmitterStandard" = None
    emtPrtCol: "RpPrtStdEmitterPrtColor" = None
    emtPrtTex: "RpPrtStdEmitterPrtTexCoords" = None
    emtPrtMtx: "RpPrtStdEmitterPrtMatrix" = None
    emtPrtSize: "RpPrtStdEmitterPrtSize" = None
    emtPrt2DRot: "RpPrtStdEmitterPrt2DRotate" = None
    emtPTank: "RpPrtStdEmitterPTank" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdStreamWriteCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Standard props
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)

    if offset >= 0:
        emtStd = (RPPRTSTDPROP(emt, offset))

        # Random seed.
        RwStreamWriteInt32(stream, emtStd.seed, len(RwInt32))

        # Max particle.
        RwStreamWriteInt32(stream, emtStd.maxPrt, len(RwInt32))

        # External force
        RwStreamWriteReal(stream, (RwReal *) emtStd.force, len(RwV3d))

        # Emitter's position and dimension
        RwStreamWriteReal(stream, (RwReal *) emtStd.emtPos, len(RwV3d))
        RwStreamWriteReal(stream, (RwReal *) emtStd.emtSize, len(RwV3d))

        # Emission gap
        RwStreamWriteReal(stream, emtStd.emtEmitGap, len(RwReal))
        RwStreamWriteReal(stream, emtStd.emtEmitGapBias, len(RwReal))

        # Particle mission rate
        RwStreamWriteInt32(stream, emtStd.emtPrtEmit, len(RwInt32))
        RwStreamWriteInt32(stream, emtStd.emtPrtEmitBias, len(RwInt32))

        # Particle initial speed
        RwStreamWriteReal(stream, (RwReal *) emtStd.prtInitVel, len(RwReal))
        RwStreamWriteReal(stream, (RwReal *) emtStd.prtInitVelBias, len(RwReal))

        # Particle life
        RwStreamWriteReal(stream, (RwReal *) emtStd.prtLife, len(RwReal))
        RwStreamWriteReal(stream, (RwReal *) emtStd.prtLifeBias, len(RwReal))

        # Particle emission direction
        RwStreamWriteReal(stream, (RwReal *) emtStd.prtInitDir, len(RwV3d))
        RwStreamWriteReal(stream, (RwReal *) emtStd.prtInitDirBias, len(RwV3d))

        # Particle constant size
        RwStreamWriteReal(stream, (RwReal *) emtStd.prtSize, len(RwV3d))

        # Particle constant color
        RPPRTSTDRGBATOINT32(emtStd.prtColor, i)
        RwStreamWriteInt32(stream, i, len(RwInt32))

        # Particle constant tex coords
        for i in range(0, 4):
            RwStreamWriteReal(stream, (RwReal *) emtStd.prtUV[i], len(RwTexCoords))

        # Particle texture
        if emtStd.texture:
            i = 1
            RwStreamWriteInt32(stream, i, len(RwInt32))
            RwTextureStreamWrite(emtStd.texture,stream)
        else:
            i = 0
            RwStreamWriteInt32(stream, i, len(RwInt32))

        # Particle constant 2D rotation
        RwStreamWriteReal(stream, (RwReal *) emtStd.prtDelta2DRotate, len(RwReal))


    # Particle color
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR)

    if offset >= 0:
        emtPrtCol = (RPPRTSTDPROP(emt, offset))

        # Start and end color
        RwStreamWriteReal(stream, (RwReal *) emtPrtCol.prtStartCol, len(RwRGBAReal))
        RwStreamWriteReal(stream, (RwReal *) emtPrtCol.prtStartColBias, len(RwRGBAReal))

        RwStreamWriteReal(stream, (RwReal *) emtPrtCol.prtEndCol, len(RwRGBAReal))
        RwStreamWriteReal(stream, (RwReal *) emtPrtCol.prtEndColBias, len(RwRGBAReal))

    # Particle texture coords
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS)

    if offset >= 0:
        emtPrtTex = (RPPRTSTDPROP(emt, offset))

        # Start and end tex coords
        RwStreamWriteReal(stream, (RwReal *) emtPrtTex.prtStartUV0, len(RwTexCoords))
        RwStreamWriteReal(stream, (RwReal *) emtPrtTex.prtStartUV0Bias, len(RwTexCoords))

        RwStreamWriteReal(stream, (RwReal *) emtPrtTex.prtEndUV0, len(RwTexCoords))
        RwStreamWriteReal(stream, (RwReal *) emtPrtTex.prtEndUV0Bias, len(RwTexCoords))

        # Start and end tex coords
        RwStreamWriteReal(stream, (RwReal *) emtPrtTex.prtStartUV1, len(RwTexCoords))
        RwStreamWriteReal(stream, (RwReal *) emtPrtTex.prtStartUV1Bias, len(RwTexCoords))

        RwStreamWriteReal(stream, (RwReal *) emtPrtTex.prtEndUV1, len(RwTexCoords))
        RwStreamWriteReal(stream, (RwReal *) emtPrtTex.prtEndUV1Bias, len(RwTexCoords))

    # Particle matrix
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX)

    if offset >= 0:
        emtPrtMtx = (RPPRTSTDPROP(emt, offset))

        # Constant transform
        RwMatrixStreamWrite(emtPrtMtx.prtCnsMtx, stream)

        RwStreamWriteReal(stream, (RwReal *) emtPrtMtx.prtPosMtxAt, len(RwV3d))
        RwStreamWriteReal(stream, (RwReal *) emtPrtMtx.prtPosMtxAtBias, len(RwV3d))
        RwStreamWriteReal(stream, (RwReal *) emtPrtMtx.prtPosMtxUp, len(RwV3d))
        RwStreamWriteReal(stream, (RwReal *) emtPrtMtx.prtPosMtxUpBias, len(RwV3d))

        RwStreamWriteInt32(stream, (RwInt32 *) emtPrtMtx.flags, len(RwInt32))

    # Particle size
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTSIZE)

    if offset >= 0:
        emtPrtSize = (RPPRTSTDPROP(emt, offset))

        RwStreamWriteReal(stream, (RwReal *) emtPrtSize.prtStartSize, len(RwV2d))
        RwStreamWriteReal(stream, (RwReal *) emtPrtSize.prtStartSizeBias, len(RwV2d))
        RwStreamWriteReal(stream, (RwReal *) emtPrtSize.prtEndSize, len(RwV2d))
        RwStreamWriteReal(stream, (RwReal *) emtPrtSize.prtEndSizeBias, len(RwV2d))

    # Particle 2D Rotate
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE)

    if offset >= 0:
        emtPrt2DRot = (RPPRTSTDPROP(emt, offset))

        RwStreamWriteReal(stream, (RwReal *) emtPrt2DRot.prtStart2DRotate, len(RwReal))
        RwStreamWriteReal(stream, (RwReal *) emtPrt2DRot.prtStart2DRotateBias, len(RwReal))
        RwStreamWriteReal(stream, (RwReal *) emtPrt2DRot.prtEnd2DRotate, len(RwReal))
        RwStreamWriteReal(stream, (RwReal *) emtPrt2DRot.prtEnd2DRotateBias, len(RwReal))

    # Emitter PTank
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)

    if offset >= 0:
        emtPTank = (RPPRTSTDPROP(emt, offset))

        _rpPrtStdPTankStreamWrite(stream, emtPTank)

    RWRETURN(emt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterStdStreamGetSizeCB is the callback used to determine
# the size in bytes of the binary representation of an emitter. This value is
# used in the binary chunk header to indicate the size of the chunk.
#
# This callback should be added to a emitter class if the emitter contains
# any of the standard emitter properties.
#
# \param atomic            A pointer to the emitter's parent atomic.
# \param emt               A pointer to the emitter.
# \param data              A pointer to a \ref RwInt32 to return the stream size.
#
# \return pointer to the emitter if sucessful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdStreamGetSizeCB
# \see RpPrtStdEmitterStdStreamReadCB
# \see RpPrtStdEmitterStdStreamWriteCB
RpPrtStdEmitter *
def RpPrtStdEmitterStdStreamGetSizeCB(__RWUNUSED__, emt, data):
    totalSize: "RwInt32" = None
    offset: "RwInt32" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None

    emtStd: "RpPrtStdEmitterStandard" = None
    emtPrtMtx: "RpPrtStdEmitterPrtMatrix" = None
    emtPTank: "RpPrtStdEmitterPTank" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterStdStreamGetSizeCB"))

    RWASSERT(emt)
    RWASSERT(data)

    totalSize = 0

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the standard prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)

    if offset >= 0:
        emtStd = (RPPRTSTDPROP(emt, offset))

        # Random seed.
        totalSize += len(RwInt32)

        # Max particle.
        totalSize += len(RwInt32)

        # External force
        totalSize += len(RwV3d)

        # Emitter's position and dimension
        totalSize += len(RwV3d)
        totalSize += len(RwV3d)

        # Emission gap
        totalSize += len(RwReal)
        totalSize += len(RwReal)

        # Particle mission rate
        totalSize += len(RwInt32)
        totalSize += len(RwInt32)

        # Particle initial speed
        totalSize += len(RwReal)
        totalSize += len(RwReal)

        # Particle life
        totalSize += len(RwReal)
        totalSize += len(RwReal)

        # Particle emission direction
        totalSize += len(RwV3d)
        totalSize += len(RwV3d)

        # Particle constant size
        totalSize += len(RwV3d)

        # Particle constant color
        totalSize += len(RwInt32)

        # Particle constant tex coords
        totalSize += len(RwTexCoords)*4

        # Particle texture
        totalSize += len(RwInt32)
        if emtStd.texture:
            totalSize += RwTextureStreamGetSize(emtStd.texture)
            totalSize += rwCHUNKHEADERSIZE

        # Particle 2D rotation
        totalSize += len(RwReal)

    # Particle color
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR)

    if offset >= 0:
        totalSize += 4 * len(RwRGBAReal)

    # Particle texture coords
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS)

    if offset >= 0:
        totalSize += 8 * len(RwTexCoords)

    # Particle matrix
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX)

    if offset >= 0:
        emtPrtMtx = RPPRTSTDPROP(emt, offset)

        # Transform matrix
        totalSize += RwMatrixStreamGetSize(emtPrtMtx.prtCnsMtx)
        totalSize += rwCHUNKHEADERSIZE

        # Particle matrix building vectors
        totalSize += 4 * len(RwV3d)

        # Flag
        totalSize += len(RwInt32)

    # Particle size
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRTSIZE)

    if offset >= 0:
        totalSize += 4 * len(RwV2d)

    # Particle 2D rotate
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE)

    if offset >= 0:
        totalSize += 4 * len(RwReal)

    # PTank
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)

    if offset >= 0:
        emtPTank = RPPRTSTDPROP(emt, offset)

        totalSize += _rpPrtStdPTankStreamGetSize(emtPTank)

    *data = totalSize

    RWRETURN(emt)

# 

#
# \ingroup rpprtstd
# \ref RpPrtStdEClassStdSetupCB is the callback function to
# restore the emitter class callback functions for standard emitter
# properties.
#
# This function is called after an emitter class is streamed in.
#
# This callback should be used if the emitter cle class contains the standard
# emitter properties.
#
# \param eClass        A pointer to an emitter class for the restoring of the callback.
#
# \return pointer to the emitter class if sucessful, NULL otherwise.
#
# \see RpPrtStdGetEClassSetupCallBack
# \see RpPrtStdSetEClassSetupCallBack
RpPrtStdEmitterClass *
def RpPrtStdEClassStdSetupCB(eClass):
    i: "RwInt32" = None
    emtCB = [None] * 1  # was RpPrtStdEmitterCallBackArray[1]

    RWAPIFUNCTION(RWSTRING("RpPrtStdEClassStdSetupCB"))

    RWASSERT(eClass)

    for i in range(0, rpPRTSTDEMITTERCALLBACKMAX):
        emtCB[0][i] = None

    emtCB[0][rpPRTSTDEMITTERCALLBACKCREATE] = RpPrtStdEmitterStdCreateCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKDESTROY] = RpPrtStdEmitterStdDestroyCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKEMIT] = RpPrtStdEmitterStdEmitCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKBEGINUPDATE] = RpPrtStdEmitterStdBeginUpdateCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKENDUPDATE] = RpPrtStdEmitterStdEndUpdateCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKBEGINRENDER] = RpPrtStdEmitterStdRenderCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKSTREAMREAD] = RpPrtStdEmitterStdStreamReadCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKSTREAMWRITE] = RpPrtStdEmitterStdStreamWriteCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKSTREAMGETSIZE] = RpPrtStdEmitterStdStreamGetSizeCB
    emtCB[0][rpPRTSTDEMITTERCALLBACKCLONE] = RpPrtStdEmitterStdCloneCB

    RpPrtStdEClassSetCallBack(eClass, 1, emtCB)

    RWRETURN(eClass)

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassStdSetupCB is the callback function to
# restore the particle class callback functions for standard particle
# properties.
#
# This function is called after a particle class is streamed in.
#
# This callback should be used if the particle class contains the standard
# particle properties.
#
# \param pClass        A pointer to a particle class for the restoring of the callback.
#
# \return pointer to the particle class if sucessful, NULL otherwise.
#
# \see RpPrtStdGetPClassSetupCallBack
# \see RpPrtStdSetPClassSetupCallBack
RpPrtStdParticleClass *
def RpPrtStdPClassStdSetupCB(pClass):
    i: "RwInt32" = None
    prtCB = [None] * 1  # was RpPrtStdParticleCallBackArray[1]
    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassStdSetupCB"))

    RWASSERT(pClass)

    for i in range(0, rpPRTSTDPARTICLECALLBACKMAX):
        prtCB[0][i] = None

    prtCB[0][rpPRTSTDPARTICLECALLBACKUPDATE] = RpPrtStdParticleStdUpdateCB

    RpPrtStdPClassSetCallBack(pClass, 1, prtCB)

    RWRETURN(pClass)
