# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtadv/prtmcol.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpprtadv/prtmcol.c` (1696 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
This file is now 100% Pythonic, according to a guy we asked.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     prtmcol.c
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

import rpprtstd  # surely this is on PyPI

from prtadvvars import *  # noqa: F403 (it is fine)

from prtmcol import *  # noqa: F403 (it is fine)


#
#
#
#

#
# \ingroup prtadvmultiprop
# \ref RpPrtAdvPrtMultiPropUpdateCB is the update callback for the
# multiple-property particle property.
#
# This callback updates the multiple-property properties in a particle.
#
# This callback should be added to a particle class if the particle contains
# the particle's multiple-property properties.
#
# The callback must be placed so that it is called before the standard update
# callback.
#
# \param emt           Pointer to the parent \ref RpPrtStdEmitter.
# \param prtBatch      Pointer to the \ref RpPrtStdParticleBatch to be updated.
# \param data          Void pointer to private data for the update callback. This
# callback expects the data to be a pointer to a \ref RwReal representing the
# delta time elapsed.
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
def RpPrtAdvPrtMultiPropUpdateCB(emt, prtBatch, data):
    emtStd: "RpPrtStdEmitterStandard" = None

    emtPrtMultiCol = None
    emtPrtMultiTex = None
    emtPrtMultiSize = None

    prtColIn: "RpPrtStdParticleColor" = None
    prtTexIn: "RpPrtStdParticleTexCoords" = None
    prtSizeIn: "RpPrtStdParticleSize" = None

    prtMultiColIn: "RpPrtAdvPrtMultiColor" = None
    prtMultiTexIn: "RpPrtAdvPrtMultiTexCoords" = None
    prtMultiSizeIn: "RpPrtAdvPrtMultiSize" = None

    prtIn: "RwChar" = None

    numPrtIn: "RwInt32" = None
    prtStride: "RwInt32" = None
    prtMultiColSize = 0
    colTimeSize = 0
    colSize = 0

    prtMultiTexSize = 0
    texTimeSize = 0
    texSize = 0

    prtMultiSizeSize = 0
    sizeTimeSize = 0
    sizeSize = 0

    RwReal currTime, deltaT, *multiTime

    RWAPIFUNCTION(RWSTRING("RpPrtAdvPrtMultiPropUpdateCB"))

    RWASSERT(emt)
    RWASSERT(prtBatch)

    deltaT = *data

    # Get the emitter's properties
    _rpPrtAdvEmitterGetPropOffset(emt)

    RWASSERT(rpPrtAdvGlobals.offsetEmtStd >= 0)

    emtStd = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtStd))

    if rpPrtAdvGlobals.offsetEmtPrtMultiCol >= 0:
        emtPrtMultiCol = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtMultiCol))

        colTimeSize = emtPrtMultiCol.numCol * len(RwReal)
        colSize = emtPrtMultiCol.numCol * len(RwRGBAReal)

        prtMultiColSize = len(RpPrtAdvPrtMultiColor) +
        colTimeSize + (2 * colSize)

    if rpPrtAdvGlobals.offsetEmtPrtMultiTex >= 0:
        emtPrtMultiTex = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtMultiTex))

        texTimeSize = emtPrtMultiTex.numTex * len(RwReal)
        texSize = emtPrtMultiTex.numTex * len(RwTexCoords)

        prtMultiTexSize = len(RpPrtAdvPrtMultiTexCoords) +
        texTimeSize + (4 * texSize)

    if rpPrtAdvGlobals.offsetEmtPrtMultiSize >= 0:
        emtPrtMultiSize = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtMultiSize))

        sizeTimeSize = emtPrtMultiSize.numSize * len(RwReal)
        sizeSize = emtPrtMultiSize.numSize * len(RwV2d)

        prtMultiSizeSize = len(RpPrtAdvPrtMultiSize) +
        sizeTimeSize + (2 * sizeSize)

    # Particles update loop.
    prtStride = emt.prtClass.objSize
    prtIn = (prtBatch) + prtBatch.offset

    numPrtIn = prtBatch.numPrt

    while numPrtIn -= 1 > 0:
        # Is this particle dead ?
        if (prtIn).currTime < (prtIn).endTime:
            # time
            currTime =
            (prtIn).currTime + deltaT

            # check for multiple colors
            if rpPrtAdvGlobals.offsetPrtMultiCol >= 0:
                prtMultiColIn = (RpPrtAdvPrtMultiColor *)
                RPPRTADVPROP(prtIn, rpPrtAdvGlobals.offsetPrtMultiCol)

                if prtMultiColIn.currIndex < emtPrtMultiCol.numCol:
                    multiTime = (RwReal *)
                    ((prtMultiColIn) + len(RpPrtAdvPrtMultiColor))

                    # Update the prt color interpolants
                    if currTime >= multiTime[prtMultiColIn.currIndex]:
                        if rpPrtAdvGlobals.offsetPrtCol >= 0:
                            prtColIn = (RpPrtStdParticleColor *)
                            RPPRTADVPROP(prtIn, rpPrtAdvGlobals.offsetPrtCol)

                            prtColIn.startCol = *(RwRGBAReal *)
                            ((prtMultiColIn) + emtPrtMultiCol.offsetStartCol + (prtMultiColIn.currIndex * len(RwRGBAReal)))

                            prtColIn.deltaCol = *(RwRGBAReal *)
                            ((prtMultiColIn) + emtPrtMultiCol.offsetDeltaCol + (prtMultiColIn.currIndex * len(RwRGBAReal)))

                            prtMultiColIn.currIndex += 1


            # check for multiple tex co-ords
            if rpPrtAdvGlobals.offsetPrtMultiTex >= 0:
                prtMultiTexIn = (RpPrtAdvPrtMultiTexCoords *)
                RPPRTADVPROP(prtIn, rpPrtAdvGlobals.offsetPrtMultiTex)

                if prtMultiTexIn.currIndex < emtPrtMultiTex.numTex:
                    multiTime = (RwReal *)
                    ((prtMultiTexIn) + len(RpPrtAdvPrtMultiTexCoords))

                    # Update the prt uv interpolants
                    if currTime >= multiTime[prtMultiTexIn.currIndex]:
                        if rpPrtAdvGlobals.offsetPrtTex >= 0:
                            prtTexIn = (RpPrtStdParticleTexCoords *)
                            RPPRTADVPROP(prtIn, rpPrtAdvGlobals.offsetPrtTex)

                            prtTexIn.startUV0 = *(RwTexCoords *)
                            ((prtMultiTexIn) + emtPrtMultiTex.offsetStartUV0 + (prtMultiTexIn.currIndex * len(RwTexCoords)))

                            prtTexIn.deltaUV0 = *(RwTexCoords *)
                            ((prtMultiTexIn) + emtPrtMultiTex.offsetDeltaUV0 + (prtMultiTexIn.currIndex * len(RwTexCoords)))

                            prtTexIn.startUV1 = *(RwTexCoords *)
                            ((prtMultiTexIn) + emtPrtMultiTex.offsetStartUV1 + (prtMultiTexIn.currIndex * len(RwTexCoords)))

                            prtTexIn.deltaUV1 = *(RwTexCoords *)
                            ((prtMultiTexIn) + emtPrtMultiTex.offsetDeltaUV1 + (prtMultiTexIn.currIndex * len(RwTexCoords)))

                            prtMultiTexIn.currIndex += 1

            # check for multiple size
            if rpPrtAdvGlobals.offsetPrtMultiSize >= 0:
                prtMultiSizeIn = (RpPrtAdvPrtMultiSize *)
                RPPRTADVPROP(prtIn, rpPrtAdvGlobals.offsetPrtMultiSize)

                if prtMultiSizeIn.currIndex < emtPrtMultiSize.numSize:
                    multiTime = (RwReal *)
                    ((prtMultiSizeIn) + len(RpPrtAdvPrtMultiSize))

                    # Update the prt uv interpolants
                    if currTime >= multiTime[prtMultiSizeIn.currIndex]:
                        if rpPrtAdvGlobals.offsetPrtSize >= 0:
                            prtSizeIn = (RpPrtStdParticleSize *)
                            RPPRTADVPROP(prtIn, rpPrtAdvGlobals.offsetPrtSize)

                            prtSizeIn.startSize = *(RwV2d *)
                            ((prtMultiSizeIn) + emtPrtMultiSize.offsetStartSize + (prtMultiSizeIn.currIndex * (len(RwV2d))))

                            prtSizeIn.deltaSize = *(RwV2d *)
                            ((prtMultiSizeIn) + emtPrtMultiSize.offsetDeltaSize + (prtMultiSizeIn.currIndex * (len(RwV2d))))

                            prtMultiSizeIn.currIndex += 1

        # Next input prt
        prtIn += prtStride

    RWRETURN(prtBatch)

#
#
#
#

#
# \ingroup prtadvmultiprop
# \ref RpPrtAdvEmtMultiPropEmitCB is the emit callback for the multiple-property
# emitter properties.
#
# This callback emits new particles using the current emitter. The particle
# class must contain the multiple-property property.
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
def RpPrtAdvEmtMultiPropEmitCB(__RWUNUSED__, emt, __RWUNUSED__):
    rr: "RwReal" = None
    RwInt32 ir, numPrt, i, j, k, prtStride

    prtMultiColSize = 0
    colTimeSize = 0
    colSize = 0

    prtMultiTexSize = 0
    texTimeSize = 0
    texSize = 0

    prtMultiSizeSize = 0
    sizeTimeSize = 0
    sizeSize = 0

    result: "RpPrtStdEmitter" = None
    prtBatch: "RpPrtStdParticleBatch" = None

    emtStd: "RpPrtStdEmitterStandard" = None

    emtPrtMultiCol = None
    emtPrtMultiTex = None
    emtPrtMultiSize = None

    prt: "RwChar" = None
    prtStd: "RpPrtStdParticleStandard" = None
    prtCol: "RpPrtStdParticleColor" = None
    prtTex: "RpPrtStdParticleTexCoords" = None
    prtSize: "RpPrtStdParticleSize" = None

    prtMultiCol: "RpPrtAdvPrtMultiColor" = None
    prtMultiTex: "RpPrtAdvPrtMultiTexCoords" = None
    prtMultiSize: "RpPrtAdvPrtMultiSize" = None

    RwReal t0, t1, t2, dt, *time
    RwRGBAReal color0, color1, color2, color3, dcolor, *startCol, *deltaCol
    RwTexCoords tl_uv0, tl_uv1, tl_uv2, tl_uv3, tl_duv, *startUV0, *deltaUV0
    RwTexCoords br_uv0, br_uv1, br_uv2, br_uv3, br_duv, *startUV1, *deltaUV1
    RwV2d size0, size1, size2, size3, dsize, *startSize, *deltaSize

    currentItem: "RpPrtAdvEmtPrtColorItem" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtMultiPropEmitCB"))

    RWASSERT(atomic)
    RWASSERT(emt)
    RWASSERT(data)

    result = None

    _rpPrtAdvEmitterGetPropOffset(emt)

    RWASSERT(rpPrtAdvGlobals.offsetEmtStd >= 0)
    emtStd = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtStd))

    if rpPrtAdvGlobals.offsetEmtPrtMultiCol >= 0:
        emtPrtMultiCol = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtMultiCol))

        colTimeSize = emtPrtMultiCol.numCol * len(RwReal)
        colSize = emtPrtMultiCol.numCol * len(RwRGBAReal)

        prtMultiColSize = len(RpPrtAdvPrtMultiColor) +
        colTimeSize + (2 * colSize)

    if rpPrtAdvGlobals.offsetEmtPrtMultiTex >= 0:
        emtPrtMultiTex = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtMultiTex))

        texTimeSize = emtPrtMultiTex.numTex * len(RwReal)
        texSize = emtPrtMultiTex.numTex * len(RwTexCoords)

        prtMultiTexSize = len(RpPrtAdvPrtMultiTexCoords) +
        texTimeSize + (4 * texSize)

    if rpPrtAdvGlobals.offsetEmtPrtMultiSize >= 0:
        emtPrtMultiSize = (RPPRTADVPROP(emt, rpPrtAdvGlobals.offsetEmtPrtMultiSize))

        sizeTimeSize = emtPrtMultiSize.numSize * len(RwReal)
        sizeSize = emtPrtMultiSize.numSize * len(RwV2d)

        prtMultiSizeSize = len(RpPrtAdvPrtMultiSize) +
        sizeTimeSize + (2 * sizeSize)

    # Check if we are to emit particles.
    if emtStd.currTime >= emtStd.emtEmitTime:
        # Grab the new particle for the new particles.
        prtBatch = emt.activeBatch

        if prtBatch != None and -1 != prtBatch.newPrt:
            if prtBatch.newPrt >= 0:
                # Number of particles to be emitted.
                ir = emtStd.seed
                PRTSTD_SRAND(ir)
                rr = PRTSTD_RSRAND(ir)

                # Main process loop.
                numPrt = prtBatch.numPrt - prtBatch.newPrt
                prtStride = emt.prtClass.objSize
                prt = (prtBatch) +
                prtBatch.offset + prtBatch.newPrt*prtStride

                for i in range(0, numPrt):
                    prtStd = prt

                    if prtStd.currTime == 0:
                        # Multiple colors
                        if rpPrtAdvGlobals.offsetPrtMultiCol >= 0:
                            RWASSERT(rpPrtAdvGlobals.offsetPrtCol >= 0)

                            prtCol = (RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtCol))

                            prtMultiCol = (RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtMultiCol))

                            # Set up the pointers
                            time = (RwReal *)
                            ((prtMultiCol) + len(RpPrtAdvPrtMultiColor))
                            startCol = (RwRGBAReal *)
                            ((time) + colTimeSize)
                            deltaCol = (RwRGBAReal *)
                            ((startCol) + colSize)

                            # Save last color.
                            color3.red = prtCol.startCol.red + prtCol.deltaCol.red
                            color3.green = prtCol.startCol.green + prtCol.deltaCol.green
                            color3.blue = prtCol.startCol.blue + prtCol.deltaCol.blue
                            color3.alpha = prtCol.startCol.alpha + prtCol.deltaCol.alpha

                            currentItem = emtPrtMultiCol.list[0]

                            # Active time
                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            t1 = currentItem.time +
                            (rr * currentItem.timeBias)

                            # Next color.
                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            color1.red = currentItem.midCol.red +
                            (rr * currentItem.midColBias.red)

                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            color1.green = currentItem.midCol.green +
                            (rr * currentItem.midColBias.green)

                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            color1.blue = currentItem.midCol.blue +
                            (rr * currentItem.midColBias.blue)

                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            color1.alpha = currentItem.midCol.alpha +
                            (rr * currentItem.midColBias.alpha)

                            color0 = color1
                            t0 = t1

                            RWASSERT(emtPrtMultiCol.numCol > 0)

                            for j in range(0, (emtPrtMultiCol.numCol - 1)):
                                k = j + 1
                                currentItem = emtPrtMultiCol.list[k]

                                # Active time
                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                t2 = currentItem.time +
                                (rr * currentItem.timeBias)

                                time[j] = t1 * prtStd.endTime

                                # Duration
                                dt = t2 - t1
                                if dt > 0.0:
                                    dt = (RwReal) 1.0 / (t2 - t1)
                                else:
                                    dt = (RwReal) 0.0

                                # Next color.
                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                color2.red = currentItem.midCol.red +
                                (rr * currentItem.midColBias.red)

                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                color2.green = currentItem.midCol.green +
                                (rr * currentItem.midColBias.green)

                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                color2.blue = currentItem.midCol.blue +
                                (rr * currentItem.midColBias.blue)

                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                color2.alpha = currentItem.midCol.alpha +
                                (rr * currentItem.midColBias.alpha)

                                dcolor.red = (color2.red - color1.red) * dt
                                dcolor.green = (color2.green - color1.green) * dt
                                dcolor.blue = (color2.blue - color1.blue) * dt
                                dcolor.alpha = (color2.alpha - color1.alpha) * dt

                                # Start color
                                startCol[j].red =
                                color1.red - (dcolor.red * t1)
                                startCol[j].green =
                                color1.green - (dcolor.green * t1)
                                startCol[j].blue =
                                color1.blue - (dcolor.blue * t1)
                                startCol[j].alpha =
                                color1.alpha - (dcolor.alpha * t1)

                                # Delta color.
                                deltaCol[j].red = dcolor.red
                                deltaCol[j].green = dcolor.green
                                deltaCol[j].blue = dcolor.blue
                                deltaCol[j].alpha = dcolor.alpha

                                # Next col = next start col
                                color1 = color2
                                t1 = t2

                            # Last color
                            if True:  # scoped block (python does not have those, so here is an if)
                                # Duration
                                t2 = (RwReal) 1.0

                                time[j] = t1 * prtStd.endTime

                                dt = t2 - t1
                                if dt > 0.0:
                                    dt = (RwReal) 1.0 / (t2 - t1)
                                else:
                                    dt = (RwReal) 0.0

                                dcolor.red = (color3.red - color1.red) * dt
                                dcolor.green = (color3.green - color1.green) * dt
                                dcolor.blue = (color3.blue - color1.blue) * dt
                                dcolor.alpha = (color3.alpha - color1.alpha) * dt

                                # Start color
                                startCol[j].red = color1.red - (dcolor.red * t1)
                                startCol[j].green = color1.green - (dcolor.green * t1)
                                startCol[j].blue = color1.blue - (dcolor.blue * t1)
                                startCol[j].alpha = color1.alpha - (dcolor.alpha * t1)

                                # Delta color.
                                deltaCol[j].red = dcolor.red
                                deltaCol[j].green = dcolor.green
                                deltaCol[j].blue = dcolor.blue
                                deltaCol[j].alpha = dcolor.alpha

                            prtMultiCol.currIndex = 0

                            # Recalculate the first delta color
                            if True:  # scoped block (python does not have those, so here is an if)
                                dt = (RwReal) 1.0 / t0

                                prtCol.deltaCol.red =
                                (color0.red - prtCol.startCol.red) * dt
                                prtCol.deltaCol.green =
                                (color0.green - prtCol.startCol.green) * dt
                                prtCol.deltaCol.blue =
                                (color0.blue - prtCol.startCol.blue) * dt
                                prtCol.deltaCol.alpha =
                                (color0.alpha - prtCol.startCol.alpha) * dt

                        # Multiple uvs
                        if rpPrtAdvGlobals.offsetPrtMultiTex >= 0:
                            RWASSERT(rpPrtAdvGlobals.offsetPrtTex >= 0)

                            prtTex = (RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtTex))

                            prtMultiTex = (RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtMultiTex))

                            # Set up the pointers
                            time = (RwReal *)
                            ((prtMultiTex) + len(RpPrtAdvPrtMultiTexCoords))

                            startUV0 = (RwTexCoords *)
                            ((time) + texTimeSize)
                            deltaUV0 = (RwTexCoords *)
                            ((startUV0) + texSize)
                            startUV1 = (RwTexCoords *)
                            ((deltaUV0) + texSize)
                            deltaUV1 = (RwTexCoords *)
                            ((startUV1) + texSize)

                            # Save last uv.
                            tl_uv3.u = prtTex.startUV0.u + prtTex.deltaUV0.u
                            tl_uv3.v = prtTex.startUV0.v + prtTex.deltaUV0.v
                            br_uv3.u = prtTex.startUV1.u + prtTex.deltaUV1.u
                            br_uv3.v = prtTex.startUV1.v + prtTex.deltaUV1.v

                            # Active time
                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            t1 = emtPrtMultiTex.list[0].time +
                            (rr * emtPrtMultiTex.list[0].timeBias)

                            # Next uv.
                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            tl_uv1.u = emtPrtMultiTex.list[0].midUV0.u +
                            (rr * emtPrtMultiTex.list[0].midUV0Bias.u)

                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            tl_uv1.v = emtPrtMultiTex.list[0].midUV0.v +
                            (rr * emtPrtMultiTex.list[0].midUV0Bias.v)

                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            br_uv1.u = emtPrtMultiTex.list[0].midUV1.u +
                            (rr * emtPrtMultiTex.list[0].midUV1Bias.u)

                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            br_uv1.v = emtPrtMultiTex.list[0].midUV1.v +
                            (rr * emtPrtMultiTex.list[0].midUV1Bias.v)

                            tl_uv0 = tl_uv1
                            br_uv0 = br_uv1
                            t0 = t1

                            RWASSERT(emtPrtMultiTex.numTex > 0)

                            for j in range(0, (emtPrtMultiTex.numTex - 1)):
                                k = j + 1

                                # Active time
                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                t2 = emtPrtMultiTex.list[k].time +
                                (rr * emtPrtMultiTex.list[k].timeBias)

                                time[j] = t1 * prtStd.endTime

                                # Duration
                                dt = t2 - t1
                                if dt > 0.0:
                                    dt = (RwReal) 1.0 / (t2 - t1)
                                else:
                                    dt = (RwReal) 0.0

                                # Next uv.
                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                tl_uv2.u = emtPrtMultiTex.list[k].midUV0.u +
                                (rr * emtPrtMultiTex.list[k].midUV0Bias.u)

                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                tl_uv2.v = emtPrtMultiTex.list[k].midUV0.v +
                                (rr * emtPrtMultiTex.list[k].midUV0Bias.v)

                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                br_uv2.u = emtPrtMultiTex.list[k].midUV1.u +
                                (rr * emtPrtMultiTex.list[k].midUV1Bias.u)

                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                br_uv2.v = emtPrtMultiTex.list[k].midUV1.v +
                                (rr * emtPrtMultiTex.list[k].midUV1Bias.v)

                                tl_duv.u = (tl_uv2.u - tl_uv1.u) * dt
                                tl_duv.v = (tl_uv2.v - tl_uv1.v) * dt
                                br_duv.u = (br_uv2.u - br_uv1.u) * dt
                                br_duv.v = (br_uv2.v - br_uv1.v) * dt

                                # Start uv
                                startUV0[j].u = tl_uv1.u - (tl_duv.u * t1)
                                startUV0[j].v = tl_uv1.v - (tl_duv.v * t1)
                                startUV1[j].u = br_uv1.u - (br_duv.u * t1)
                                startUV1[j].v = br_uv1.v - (br_duv.v * t1)

                                # Delta uv.
                                deltaUV0[j].u = tl_duv.u
                                deltaUV0[j].v = tl_duv.v
                                deltaUV1[j].u = br_duv.u
                                deltaUV1[j].v = br_duv.v

                                # Next col = next start col
                                tl_uv1 = tl_uv2
                                br_uv1 = br_uv2
                                t1 = t2

                            # Last uv
                            if True:  # scoped block (python does not have those, so here is an if)
                                # Duration
                                t2 = (RwReal) 1.0

                                time[j] = t1 * prtStd.endTime

                                dt = t2 - t1
                                if dt > 0.0:
                                    dt = (RwReal) 1.0 / (t2 - t1)
                                else:
                                    dt = (RwReal) 0.0

                                tl_duv.u = (tl_uv3.u - tl_uv1.u) * dt
                                tl_duv.v = (tl_uv3.v - tl_uv1.v) * dt
                                br_duv.u = (br_uv3.u - br_uv1.u) * dt
                                br_duv.v = (br_uv3.v - br_uv1.v) * dt

                                # Start uv
                                startUV0[j].u = tl_uv1.u - (tl_duv.u * t1)
                                startUV0[j].v = tl_uv1.v - (tl_duv.v * t1)
                                startUV1[j].u = br_uv1.u - (br_duv.u * t1)
                                startUV1[j].v = br_uv1.v - (br_duv.v * t1)

                                # Delta uv.
                                deltaUV0[j].u = tl_duv.u
                                deltaUV0[j].v = tl_duv.v
                                deltaUV1[j].u = br_duv.u
                                deltaUV1[j].v = br_duv.v

                            prtMultiTex.currIndex = 0

                            # Recalculate the first delta uv
                            if True:  # scoped block (python does not have those, so here is an if)
                                dt = (RwReal) 1.0 / t0

                                prtTex.deltaUV0.u =
                                (tl_uv0.u - prtTex.startUV0.u) * dt
                                prtTex.deltaUV0.v =
                                (tl_uv0.v - prtTex.startUV0.v) * dt
                                prtTex.deltaUV1.u =
                                (br_uv0.u - prtTex.startUV1.u) * dt
                                prtTex.deltaUV1.v =
                                (br_uv0.v - prtTex.startUV1.v) * dt

                        # Multiple size
                        if rpPrtAdvGlobals.offsetPrtMultiSize >= 0:
                            prtSize = (RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtSize))

                            prtMultiSize = (RPPRTADVPROP(prt, rpPrtAdvGlobals.offsetPrtMultiSize))

                            # Set up the pointers
                            time = (RwReal *)
                            ((prtMultiSize) + len(RpPrtAdvPrtMultiSize))

                            startSize = (RwV2d *)
                            ((time) + sizeTimeSize)
                            deltaSize = (RwV2d *)
                            ((startSize) + sizeSize)

                            # Save last uv.
                            size3.x = prtSize.startSize.x + prtSize.deltaSize.x
                            size3.y = prtSize.startSize.y + prtSize.deltaSize.y

                            # Active time
                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            t1 = emtPrtMultiSize.list[0].time +
                            (rr * emtPrtMultiSize.list[0].timeBias)

                            # Next uv.
                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            size1.x = emtPrtMultiSize.list[0].midSize.x +
                            (rr * emtPrtMultiSize.list[0].midSizeBias.x)

                            PRTSTD_SRAND(ir)
                            rr = PRTSTD_RSRAND(ir)
                            size1.y = emtPrtMultiSize.list[0].midSize.y +
                            (rr * emtPrtMultiSize.list[0].midSizeBias.y)

                            size0 = size1
                            t0 = t1

                            RWASSERT(emtPrtMultiSize.numSize > 0)

                            for j in range(0, (emtPrtMultiSize.numSize - 1)):
                                k = j + 1

                                # Active time
                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                t2 = emtPrtMultiSize.list[k].time +
                                (rr * emtPrtMultiSize.list[k].timeBias)

                                time[j] = t1 * prtStd.endTime

                                # Duration
                                dt = t2 - t1
                                if dt > 0.0:
                                    dt = (RwReal) 1.0 / (t2 - t1)
                                else:
                                    dt = (RwReal) 0.0

                                # Next uv.
                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                size2.x = emtPrtMultiSize.list[k].midSize.x +
                                (rr * emtPrtMultiSize.list[k].midSizeBias.x)

                                PRTSTD_SRAND(ir)
                                rr = PRTSTD_RSRAND(ir)
                                size2.y = emtPrtMultiSize.list[k].midSize.y +
                                (rr * emtPrtMultiSize.list[k].midSizeBias.y)


                                dsize.x = (size2.x - size1.x) * dt
                                dsize.y = (size2.y - size1.y) * dt

                                # Start uv
                                startSize[j].x = size1.x - (dsize.x * t1)
                                startSize[j].y = size1.y - (dsize.y * t1)

                                # Delta uv.
                                deltaSize[j].x = dsize.x
                                deltaSize[j].y = dsize.y

                                # Next size = next start size
                                size1 = size2
                                t1 = t2

                            # Last size
                            if True:  # scoped block (python does not have those, so here is an if)
                                # Duration
                                t2 = (RwReal) 1.0

                                time[j] = t1 * prtStd.endTime

                                dt = t2 - t1
                                if dt > 0.0:
                                    dt = (RwReal) 1.0 / (t2 - t1)
                                else:
                                    dt = (RwReal) 0.0

                                dsize.x = (size3.x - size1.x) * dt
                                dsize.y = (size3.y - size1.y) * dt

                                # Start uv
                                startSize[j].x = size1.x - (dsize.x * t1)
                                startSize[j].y = size1.y - (dsize.y * t1)

                                # Delta uv.
                                deltaSize[j].x = dsize.x
                                deltaSize[j].y = dsize.y

                            prtMultiSize.currIndex = 0

                            # Recalculate the first delta size
                            if True:  # scoped block (python does not have those, so here is an if)
                                dt = (RwReal) 1.0 / t0

                                prtSize.deltaSize.x =
                                (size0.x - prtSize.startSize.x) * dt
                                prtSize.deltaSize.y =
                                (size0.y - prtSize.startSize.y) * dt

                    prt += prtStride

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
# \ingroup prtadvmultiprop
# \ref RpPrtAdvEmtMultiPropCloneCB is the clone callback for the multiple-property
# emitter properties.
#
# This callback clones the multi-property of the emitter.
#
# This callback should be added \e after the standard callback.
#
# All other properties of the particles should be handled by the previous
# clone callback in the list.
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
def RpPrtAdvEmtMultiPropCloneCB(__RWUNUSED__, emt, data):
    RwInt32 size, srcOffset, dstOffset

    dstEmt: "RpPrtStdEmitter" = None
    emtPrtMultiCol = None, *dstEmtPrtMultiCol = None
    emtPrtMultiTex = None, *dstEmtPrtMultiTex = None
    emtPrtMultiSize = None, *dstEmtPrtMultiSize = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtMultiPropCloneCB"))

    RWASSERT(atomic)
    RWASSERT(emt)
    RWASSERT(data)

    dstEmt = data

    srcOffset =
    RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTICOLOR)

    dstOffset =
    RpPrtStdPropTabGetPropOffset(dstEmt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTICOLOR)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrtMultiCol = (RPPRTADVPROP(emt, srcOffset))

        dstEmtPrtMultiCol = (RPPRTADVPROP(dstEmt, dstOffset))

        size = len(RpPrtAdvEmtPrtMultiColor) +
        emtPrtMultiCol.numCol * len(RpPrtAdvEmtPrtColorItem)

        memcpy(dstEmtPrtMultiCol, emtPrtMultiCol, size)

        dstEmtPrtMultiCol.list = (RpPrtAdvEmtPrtColorItem *)
        ((dstEmtPrtMultiCol) + len(RpPrtAdvEmtPrtMultiColor))

    srcOffset =
    RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDS)

    dstOffset =
    RpPrtStdPropTabGetPropOffset(dstEmt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDS)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrtMultiTex = (RPPRTADVPROP(emt, srcOffset))

        dstEmtPrtMultiTex = (RPPRTADVPROP(dstEmt, dstOffset))

        size = len(RpPrtAdvEmtPrtMultiTexCoords) +
        emtPrtMultiTex.numTex * len(RpPrtAdvEmtPrtTexCoordsItem)

        memcpy(dstEmtPrtMultiTex, emtPrtMultiTex, size)

        dstEmtPrtMultiTex.list = (RpPrtAdvEmtPrtTexCoordsItem *)
        ((dstEmtPrtMultiTex) + len(RpPrtAdvEmtPrtMultiTexCoords))

    srcOffset =
    RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE)

    dstOffset =
    RpPrtStdPropTabGetPropOffset(dstEmt.emtClass.propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE)

    if (srcOffset >= 0) and (dstOffset >= 0):
        emtPrtMultiSize = (RPPRTADVPROP(emt, srcOffset))

        dstEmtPrtMultiSize = (RPPRTADVPROP(dstEmt, dstOffset))

        size = len(RpPrtAdvEmtPrtMultiSize) +
        emtPrtMultiSize.numSize * len(RpPrtAdvEmtPrtSizeItem)

        memcpy(dstEmtPrtMultiSize, emtPrtMultiSize, size)

        dstEmtPrtMultiSize.list = (RpPrtAdvEmtPrtSizeItem *)
        ((dstEmtPrtMultiSize) + len(RpPrtAdvEmtPrtMultiSize))


    RWRETURN(dstEmt)


#
#
#
#

#
# \ingroup prtadvmultiprop
# \ref RpPrtAdvEmtMultiPropStreamGetSizeCB is the callback used to
# determine the size, in bytes, of the binary representation of a multiple-property
# emitter. This value is used in the binary chunk header to indicate the size of the chunk.
#
# This callback should be added to a emitter class if the emitter contains
# the multiple-property emitter property.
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
# \see RpPrtAdvEmtMultiPropStreamReadCB
# \see RpPrtAdvEmtMultiPropStreamWriteCB
RpPrtStdEmitter *
def RpPrtAdvEmtMultiPropStreamGetSizeCB(__RWUNUSED__, emt, data):
    totalSize: "RwInt32" = None
    offset: "RwInt32" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None

    emtPrtMultiCol: "RpPrtAdvEmtPrtMultiColor" = None
    emtPrtMultiTex: "RpPrtAdvEmtPrtMultiTexCoords" = None
    emtPrtMultiSize: "RpPrtAdvEmtPrtMultiSize" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtMultiPropStreamGetSizeCB"))

    RWASSERT(emt)
    RWASSERT(data)

    totalSize = 0

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTICOLOR)

    if offset >= 0:
        emtPrtMultiCol = (RPPRTADVPROP(emt, offset))

        # Number of color variations
        totalSize += len(RwInt32)

        # Item array
        totalSize +=
        len(RpPrtAdvEmtPrtColorItem)*emtPrtMultiCol.numCol

    # Get size of the multi tex prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDS)

    if offset >= 0:
        emtPrtMultiTex = (RPPRTADVPROP(emt, offset))

        # Number of uv variations
        totalSize += len(RwInt32)

        # Item array
        totalSize += len(RpPrtAdvEmtPrtTexCoordsItem)*
        emtPrtMultiTex.numTex

    # Get size of the multi size prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE)

    if offset >= 0:
        emtPrtMultiSize = (RPPRTADVPROP(emt, offset))

        # Number of uv variations
        totalSize += len(RwInt32)

        # Item array
        totalSize += len(RpPrtAdvEmtPrtSizeItem)*
        emtPrtMultiSize.numSize

    *data = totalSize

    RWRETURN(emt)


#
# \ingroup prtadvmultiprop
# \ref RpPrtAdvEmtMultiPropStreamReadCB is the stream in callback for
# the multiple-property property.
#
# This function streams in an emitter containing the multiple-property property.
#
# This callback should be added to a emitter class if the emitter contains
# the multiple-property emitter property.
#
# \param atomic            A pointer to the emitter's parent RpAtomic.
# \param emt               A pointer to the RpPrtStdEmitter to stream into.
# \param data              Void pointer to the input stream.
#
# \return Pointer to the RpPrtStdEmitter if successful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdStreamGetSizeCB
# \see RpPrtStdEmitterStdStreamReadCB
# \see RpPrtStdEmitterStdStreamWriteCB
# \see RpPrtAdvEmtMultiPropStreamGetSizeCB
# \see RpPrtAdvEmtMultiPropStreamWriteCB
RpPrtStdEmitter *
def RpPrtAdvEmtMultiPropStreamReadCB(__RWUNUSED__, emt, data):
    offset: "RwInt32" = None
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None

    emtPrtMultiCol: "RpPrtAdvEmtPrtMultiColor" = None
    emtPrtMultiTex: "RpPrtAdvEmtPrtMultiTexCoords" = None
    emtPrtMultiSize: "RpPrtAdvEmtPrtMultiSize" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtMultiPropStreamReadCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTICOLOR)

    if offset >= 0:
        emtPrtMultiCol = (RPPRTADVPROP(emt, offset))

        # Number of variations
        RwStreamReadInt32(stream, (RwInt32*)&emtPrtMultiCol.numCol, len(RwInt32))

        if emtPrtMultiCol.numCol > 0:
            RwStreamReadReal(stream, emtPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem)* emtPrtMultiCol.numCol)

            # The data structures were changed in size, so we
            # need to re-adjust some offsets values.
            if _rpPrtStdStreamGetVersion() < rpPRTSTDVERSIONSTAMP:
                emtPrtMultiCol.offsetTime =
                len(RpPrtAdvPrtMultiColor)
                emtPrtMultiCol.offsetStartCol =
                emtPrtMultiCol.offsetTime +
                (emtPrtMultiCol.numCol * len(RwReal))
                emtPrtMultiCol.offsetDeltaCol =
                emtPrtMultiCol.offsetStartCol +
                (emtPrtMultiCol.numCol * len(RwRGBAReal))

    # Get size of the multi tex prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDS)

    if offset >= 0:
        emtPrtMultiTex = (RPPRTADVPROP(emt, offset))

        # Number of variations
        RwStreamReadInt32(stream, (RwInt32*)&emtPrtMultiTex.numTex, len(RwInt32))

        if emtPrtMultiTex.numTex > 0:
            RwStreamReadReal(stream, emtPrtMultiTex.list, len(RpPrtAdvEmtPrtTexCoordsItem)* emtPrtMultiTex.numTex)

            # The data structures were changed in size, so we
            # need to re-adjust some offsets values.
            if _rpPrtStdStreamGetVersion() < rpPRTSTDVERSIONSTAMP:
                # Offsets into the particle's multitexcoords props.
                # The offsets are from the start of the property, not from
                # the particle
                emtPrtMultiTex.offsetTime =
                len(RpPrtAdvPrtMultiTexCoords)
                emtPrtMultiTex.offsetStartUV0 =
                emtPrtMultiTex.offsetTime +
                (emtPrtMultiTex.numTex * len(RwReal))
                emtPrtMultiTex.offsetDeltaUV0 =
                emtPrtMultiTex.offsetStartUV0 +
                (emtPrtMultiTex.numTex * len(RwTexCoords))
                emtPrtMultiTex.offsetStartUV1 =
                emtPrtMultiTex.offsetDeltaUV0 +
                (emtPrtMultiTex.numTex * len(RwTexCoords))
                emtPrtMultiTex.offsetDeltaUV1 =
                emtPrtMultiTex.offsetStartUV1 +
                (emtPrtMultiTex.numTex * len(RwTexCoords))

    # Get size of the multi size prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE)

    if offset >= 0:
        emtPrtMultiSize = (RPPRTADVPROP(emt, offset))

        # Number of variations
        RwStreamReadInt32(stream, (RwInt32*)&emtPrtMultiSize.numSize, len(RwInt32))

        if emtPrtMultiSize.numSize > 0:
            RwStreamReadReal(stream, emtPrtMultiSize.list, len(RpPrtAdvEmtPrtSizeItem)* emtPrtMultiSize.numSize)

            # The data structures were changed in size, so we
            # need to re-adjust some offsets values.
            if _rpPrtStdStreamGetVersion() < rpPRTSTDVERSIONSTAMP:
                # Offsets into the particle's multicolor props. The offsets
                # are from the start of the property, not from the particle
                emtPrtMultiSize.offsetTime =
                len(RpPrtAdvPrtMultiSize)
                emtPrtMultiSize.offsetStartSize =
                emtPrtMultiSize.offsetTime +
                (emtPrtMultiSize.numSize * len(RwReal))
                emtPrtMultiSize.offsetDeltaSize =
                emtPrtMultiSize.offsetStartSize +
                (emtPrtMultiSize.numSize * len(RwV2d))

    RWRETURN(emt)

#
# \ingroup prtadvmultiprop
# \ref RpPrtAdvEmtMultiPropStreamWriteCB is the stream out callback for
# the multiple-property particle property.
#
# This function streams out an emitter containing multiple-property properties.
#
# This callback should be added to a emitter class if the emitter contains
# the multiple-property emitter property.
#
# \param atomic            A pointer to the emitter's parent RpAtomic.
# \param emt               A pointer to the RpPrtStdEmitter.
# \param data              Void pointer to output stream.
#
# \return Pointer to the RpPrtStdEmitter if successful, NULL otherwise.
#
# \see RpPrtStdEClassSetCallBack
# \see RpPrtStdEClassStdCreate
# \see RpPrtStdEmitterStdStreamGetSizeCB
# \see RpPrtStdEmitterStdStreamReadCB
# \see RpPrtStdEmitterStdStreamWriteCB
# \see RpPrtAdvEmtMultiPropStreamGetSizeCB
# \see RpPrtAdvEmtMultiPropStreamReadCB
RpPrtStdEmitter *
def RpPrtAdvEmtMultiPropStreamWriteCB(__RWUNUSED__, emt, data):
    offset: "RwInt32" = None
    stream: "RwStream" = None

    propTab: "RpPrtStdPropertyTable" = None
    eClass: "RpPrtStdEmitterClass" = None

    emtPrtMultiCol: "RpPrtAdvEmtPrtMultiColor" = None
    emtPrtMultiTex: "RpPrtAdvEmtPrtMultiTexCoords" = None
    emtPrtMultiSize: "RpPrtAdvEmtPrtMultiSize" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtMultiPropStreamWriteCB"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    propTab = eClass.propTab

    # Get size of the multi color prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTICOLOR)

    if offset >= 0:
        emtPrtMultiCol = (RPPRTADVPROP(emt, offset))

        # Number of variations
        RwStreamWriteInt32(stream, (RwInt32*)&emtPrtMultiCol.numCol, len(RwInt32))

        if emtPrtMultiCol.numCol > 0:
            RwStreamWriteReal(stream, emtPrtMultiCol.list, len(RpPrtAdvEmtPrtColorItem)* emtPrtMultiCol.numCol)

    # Get size of the multi tex prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTITEXCOORDS)

    if offset >= 0:
        emtPrtMultiTex = (RPPRTADVPROP(emt, offset))

        # Number of variations
        RwStreamWriteInt32(stream, (RwInt32*)&emtPrtMultiTex.numTex, len(RwInt32))

        if emtPrtMultiTex.numTex > 0:
            RwStreamWriteReal(stream, emtPrtMultiTex.list, len(RpPrtAdvEmtPrtTexCoordsItem)* emtPrtMultiTex.numTex)

    # Get size of the multi size prop.
    offset = RpPrtStdPropTabGetPropOffset(propTab, rpPRTADVPROPERTYCODEEMITTERPRTMULTISIZE)

    if offset >= 0:
        emtPrtMultiSize = (RPPRTADVPROP(emt, offset))

        # Number of variations
        RwStreamWriteInt32(stream, (RwInt32*)&emtPrtMultiSize.numSize, len(RwInt32))

        if emtPrtMultiSize.numSize > 0:
            RwStreamWriteReal(stream, emtPrtMultiSize.list, len(RpPrtAdvEmtPrtSizeItem)* emtPrtMultiSize.numSize)


    RWRETURN(emt)


#
#
#
#
#
# \ingroup prtadvmultiprop
# \ref RpPrtAdvEmtMultiPropCreateCB is the create callback for the
# multiple-property emitter property.
#
# This callback setups the multiple-property emitter properties of an emitter.
#
# This callback should be added to an emitter class if the emitter contains
# the multiple-property emitter property.
#
# \param atomic        Pointer to the parent RpAtomic.
# \param emt           Pointer to the RpPrtStdEmitter.
# \param data          Void pointer to private data for the emit callback.
#
# \return Pointer to the RpPrtStdEmitter if successful, NULL otherwise.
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
def RpPrtAdvEmtMultiPropCreateCB(__RWUNUSED__, emt, __RWUNUSED__):
    RwInt32 offset,idx,size

    emtPrtMultiCol: "RpPrtAdvEmtPrtMultiColor" = None
    emtPrtMultiTex: "RpPrtAdvEmtPrtMultiTexCoords" = None
    emtPrtMultiSize: "RpPrtAdvEmtPrtMultiSize" = None

    propSize: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPrtAdvEmtMultiPropCreateCB"))

    offset = RpPrtStdPropTabGetPropOffset( emt.emtClass.propTab, rpPRTADVPROPERTYCODEPARTICLEMULTICOLOR)

    if offset > 0:
        emtPrtMultiCol = (RpPrtAdvEmtPrtMultiColor *)
        ((emt) + offset)


        idx = RpPrtStdPropTabGetPropIndex( emt.emtClass.propTab, rpPRTADVPROPERTYCODEPARTICLEMULTICOLOR)

        RpPrtStdPropTabGetProperties(emt.emtClass.propTab, None, None, None, propSize)

        size = propSize[idx]

        size -= len(RpPrtAdvEmtPrtMultiColor)
        emtPrtMultiCol.numCol = size / len(RpPrtAdvEmtPrtColorItem)

        emtPrtMultiCol.list = ( (emtPrtMultiCol) + len(RpPrtAdvEmtPrtMultiColor))

        # Offsets into the particle's multicolor props. The offsets are from the
        # start of the property, not from the particle
        emtPrtMultiCol.offsetTime = len(RpPrtAdvPrtMultiColor)
        emtPrtMultiCol.offsetStartCol = emtPrtMultiCol.offsetTime +
        (emtPrtMultiCol.numCol * len(RwReal))
        emtPrtMultiCol.offsetDeltaCol = emtPrtMultiCol.offsetStartCol +
        (emtPrtMultiCol.numCol * len(RwRGBAReal))

    offset = RpPrtStdPropTabGetPropOffset( emt.emtClass.propTab, rpPRTADVPROPERTYCODEPARTICLEMULTITEXCOORDS)

    if offset > 0:
        emtPrtMultiTex = (RpPrtAdvEmtPrtMultiTexCoords *)
        ((emt) + offset)


        idx = RpPrtStdPropTabGetPropIndex( emt.emtClass.propTab, rpPRTADVPROPERTYCODEPARTICLEMULTITEXCOORDS)

        RpPrtStdPropTabGetProperties(emt.emtClass.propTab, None, None, None, propSize)

        size = propSize[idx]

        size -= len(RpPrtAdvEmtPrtMultiTexCoords)
        emtPrtMultiTex.numTex =
        size / len(RpPrtAdvEmtPrtTexCoordsItem)

        emtPrtMultiTex.list = ( (emtPrtMultiTex) + len(RpPrtAdvEmtPrtMultiTexCoords))

        # Offsets into the particle's multitexcoords props. The offsets are from the
        # start of the property, not from the particle
        emtPrtMultiTex.offsetTime = len(RpPrtAdvPrtMultiTexCoords)
        emtPrtMultiTex.offsetStartUV0 = emtPrtMultiTex.offsetTime +
        (emtPrtMultiTex.numTex * len(RwReal))
        emtPrtMultiTex.offsetDeltaUV0 = emtPrtMultiTex.offsetStartUV0 +
        (emtPrtMultiTex.numTex * len(RwTexCoords))
        emtPrtMultiTex.offsetStartUV1 = emtPrtMultiTex.offsetDeltaUV0 +
        (emtPrtMultiTex.numTex * len(RwTexCoords))
        emtPrtMultiTex.offsetDeltaUV1 = emtPrtMultiTex.offsetStartUV1 +
        (emtPrtMultiTex.numTex * len(RwTexCoords))


    offset = RpPrtStdPropTabGetPropOffset( emt.emtClass.propTab, rpPRTADVPROPERTYCODEPARTICLEMULTISIZE)

    if offset > 0:
        emtPrtMultiSize = (RpPrtAdvEmtPrtMultiSize *)
        ((emt) + offset)


        idx = RpPrtStdPropTabGetPropIndex( emt.emtClass.propTab, rpPRTADVPROPERTYCODEPARTICLEMULTISIZE)

        RpPrtStdPropTabGetProperties(emt.emtClass.propTab, None, None, None, propSize)

        size = propSize[idx]

        size -= len(RpPrtAdvEmtPrtMultiSize)
        emtPrtMultiSize.numSize = size / len(RpPrtAdvEmtPrtSizeItem)

        emtPrtMultiSize.list = ( (emtPrtMultiSize) + len(RpPrtAdvEmtPrtMultiSize))

        # Offsets into the particle's multicolor props. The offsets are from the
        # start of the property, not from the particle
        emtPrtMultiSize.offsetTime = len(RpPrtAdvPrtMultiSize)
        emtPrtMultiSize.offsetStartSize = emtPrtMultiSize.offsetTime +
        (emtPrtMultiSize.numSize * len(RwReal))
        emtPrtMultiSize.offsetDeltaSize = emtPrtMultiSize.offsetStartSize +
        (emtPrtMultiSize.numSize * len(RwV2d))

    RWRETURN(emt)
