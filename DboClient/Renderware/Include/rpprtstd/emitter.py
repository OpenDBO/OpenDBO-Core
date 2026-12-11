# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/emitter.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/emitter.c` (1708 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     emitter.c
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

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
import rpptank  # surely this is on PyPI

from rpplugin import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI

from rpprtstd import *  # noqa: F403 (it is fine)
from prop import *  # noqa: F403 (it is fine)
from pclass import *  # noqa: F403 (it is fine)
from eclass import *  # noqa: F403 (it is fine)

from emitter import *  # noqa: F403 (it is fine)
from pptank import *  # noqa: F403 (it is fine)

from prtstdvars import *  # noqa: F403 (it is fine)

# #define SKY2_EMITUPDATECOUNTx



# #ifdef SKY2_EMITUPDATECOUNT  (preprocessor? i barely know her)

from libpc import *  # noqa: F403 (it is fine)
from libdma import *  # noqa: F403 (it is fine)

sky_counter = [None] * 0  # was extern[]
sky_c: "extern" = None

# #endif /* SKY2_EMITUPDATECOUNT */

#
#
#

RpPrtStdParticleBatch *
_rpPrtStdParticleBatchCtor(RpPrtStdParticleBatch * prtBatch)

    ptr: "RwChar" = None
    i: "RwInt32" = None
    pClass: "RpPrtStdParticleClass" = None
    callback: "RpPrtStdParticleCallBack" = None

    RWFUNCTION(RWSTRING("_rpPrtStdParticleBatchCtor"))

    RWASSERT(prtBatch)
    RWASSERT(prtBatch.prtClass)

    prtBatch.numPrt = 0
    prtBatch.newPrt = 0
    prtBatch.next = prtBatch

    ptr = (prtBatch) + len(RpPrtStdParticleBatch)

    # Call the callbacks.
    pClass = prtBatch.prtClass
    for i in range(0, pClass.numCallback):
        if (callback = (pClass.callback[i][rpPRTSTDPARTICLECALLBACKCREATE])) != None:
            if (None, prtBatch, None) != prtBatch:
                RWRETURN(None)


    RWRETURN(prtBatch)

RpPrtStdParticleBatch *
_rpPrtStdParticleBatchDtor(RpPrtStdParticleBatch * prtBatch)
    ptr: "RwChar" = None
    i: "RwInt32" = None
    pClass: "RpPrtStdParticleClass" = None
    callback: "RpPrtStdParticleCallBack" = None

    RWFUNCTION(RWSTRING("_rpPrtStdParticleBatchDtor"))

    RWASSERT(prtBatch)
    RWASSERT(prtBatch.prtClass)

    # Call the callbacks.
    pClass = prtBatch.prtClass
    for i in range(0, pClass.numCallback):
        if (callback = (pClass.callback[i][rpPRTSTDPARTICLECALLBACKDESTROY])) != None:
            if (None, prtBatch, None) != prtBatch:
                RWRETURN(None)

    ptr = (prtBatch) + len(RpPrtStdParticleBatch)

    prtBatch.numPrt = 0
    prtBatch.newPrt = 0
    prtBatch.next = None

    RWRETURN(prtBatch)

#
# \ingroup rpprtstd
# \ref RpPrtStdParticleBatchCreate is the function to create a new particle
# batch.
#
# \param pClass        A pointer to the particle class.
# \param maxPrt        Max number of particles in the batch.
#
# \return a pointer to a particle batch on success, NULL otherwise
#
# \see RpPrtStdParticleBatchAddBatch
# \see RpPrtStdParticleBatchDestroy
RpPrtStdParticleBatch *
def RpPrtStdParticleBatchCreate(pClass, maxPrt):
    prtBatch: "RpPrtStdParticleBatch" = None
    size: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdParticleBatchCreate"))

    RWASSERT(pClass)

    size = ((len(RpPrtStdParticleBatch) + 0x0F) & ~0x0F) + (pClass.objSize * maxPrt)

    prtBatch = RwMalloc(size, rwID_PRTSTDPLUGIN | rwMEMHINTDUR_EVENT)

    if prtBatch:
        prtBatch.maxPrt = maxPrt
        prtBatch.prtClass = pClass
        prtBatch.offset = ((len(RpPrtStdParticleBatch) + 0x0F) & ~0x0F)

        _rpPrtStdParticleBatchCtor(prtBatch)

    RWRETURN(prtBatch)

#
# \ingroup rpprtstd
# \ref RpPrtStdParticleBatchDestroy is the function to destroy a particle
# batch.
#
# \param prtBatch      Pointer to the particle batch.
#
# \return TRUE on success, FALSE otherwise
#
# \see RpPrtStdParticleBatchAddBatch
# \see RpPrtStdParticleBatchCreate
RwBool
def RpPrtStdParticleBatchDestroy(prtBatch):
    result: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdParticleBatchDestroy"))

    RWASSERT(prtBatch)

    result = False

    if prtBatch:
        _rpPrtStdParticleBatchDtor(prtBatch)

        RwFree(prtBatch)

        result = True

    RWRETURN(result)

#
# \ingroup rpprtstd
# \ref RpPrtStdParticleBatchAddBatch is the function to add a particle
# batch to circular linked particle batch list.
#
# If the list is empty, then the particle batch forms a new list. If
# the list is not empty, then the particle batch is added to the end of
# the list. The particle class of the list and the batch must match.
#
# \param prtBatchHead      Pointer to the particle batch list.
# \param prtBatch          Pointer to the particle batch.
#
# \return a pointer to a particle batch on success, NULL otherwise
#
# \see RpPrtStdParticleBatchCreate
# \see RpPrtStdParticleBatchDestroy
RpPrtStdParticleBatch *
def RpPrtStdParticleBatchAddBatch(prtBatchHead, prtBatch):
    RWAPIFUNCTION(RWSTRING("RpPrtStdParticleBatchAddBatch"))

    RWASSERT(prtBatch)

    if prtBatchHead == None:
        prtBatch.next = prtBatch
    else:
        # The particle class must match.
        RWASSERT(prtBatch.prtClass == prtBatchHead.prtClass)

        prtBatch.next = prtBatchHead.next

        prtBatchHead.next = prtBatch

    RWRETURN(prtBatch)

#
#
#

RpPrtStdEmitter *
_rpPrtStdEmitterCtor(RpPrtStdEmitter * emt, void * data)
    RwInt32 i, offset
    emtPTank: "RpPrtStdEmitterPTank" = None
    ptr: "RwChar" = None

    eClass: "RpPrtStdEmitterClass" = None
    callback: "RpPrtStdEmitterCallBack" = None

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterCtor"))

    RWASSERT(emt)

    emt.next = emt
    emt.flag = 0
    emt.atomic = None
    emt.prtActive = 0
    emt.prtBatchMaxPrt = 0
    emt.prtClass = None

    emt.inactiveBatch = None
    emt.activeBatch = None

    ptr = (emt) + len(RpPrtStdEmitter)

    memset(ptr, 0, (emt.emtClass.objSize - len(RpPrtStdEmitter)))

    # Set up the pTank if required.
    offset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)

    if offset >= 0:
        emtPTank = RPPRTSTDPROP(emt, offset)

        _rpPrtStdPTankCtor(emtPTank)

    # Call the callbacks.
    eClass = emt.emtClass
    for i in range(0, eClass.numCallback):
        if (callback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKCREATE])) != None:
            if (None, emt, data) != emt:
                RWRETURN(None)

    RWRETURN(emt)

RpPrtStdEmitter *
_rpPrtStdEmitterDtor(RpPrtStdEmitter * emt)
    RwInt32 i, offset
    emtPTank: "RpPrtStdEmitterPTank" = None
    ptr: "RwChar" = None

    eClass: "RpPrtStdEmitterClass" = None
    callback: "RpPrtStdEmitterCallBack" = None

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterDtor"))

    RWASSERT(emt)
    RWASSERT(emt.emtClass)

    # Destroy any emitter batch.
    RpPrtStdEmitterDestroyParticleBatch(emt)

    # Call the callbacks.
    eClass = emt.emtClass
    for i in range(0, eClass.numCallback):
        if (callback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKDESTROY])) != None:
            if (None, emt, None) != emt:
                RWRETURN(None)

    ptr = (emt) + len(RpPrtStdEmitter)

    emt.next = None

    emt.flag = 0

    emt.prtActive = 0
    emt.prtBatchMaxPrt = 0

    emt.inactiveBatch = None
    emt.activeBatch = None

    emt.boundingSphere = (RwReal) 0.0

    # Set up the pTank if required.
    offset = RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)

    if offset >= 0:
        emtPTank = RPPRTSTDPROP(emt, offset)

        _rpPrtStdPTankDtor(emtPTank)

    RpPrtStdEClassDestroy(emt.emtClass)
    RpPrtStdPClassDestroy(emt.prtClass)

    RWRETURN(emt)

RpPrtStdEmitter *
_rpPrtStdEmitterCopy(RpPrtStdEmitter *dstEmt, RpPrtStdEmitter *emt)
    i: "RwInt32" = None
    eClass: "RpPrtStdEmitterClass" = None
    callback: "RpPrtStdEmitterCallBack" = None

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterCopy"))

    RWASSERT(dstEmt)
    RWASSERT(emt)

    # Call the callbacks.
    eClass = emt.emtClass

    for i in range(0, eClass.numCallback):
        if (callback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKCLONE])) != None:
            if (emt.atomic, emt, dstEmt) != dstEmt:
                RWRETURN(None)

    RWRETURN(dstEmt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterCreate is the function to create a new emitter.
#
# \param eClass        Pointer to the emitter class.
# \param data          Private data passed to the create callbacks.
#
# \return a pointer to an emitter on success, NULL otherwise
#
# \see RpPrtStdEmitterAddEmitter
# \see RpPrtStdEmitterClone
# \see RpPrtStdEmitterDestroy
RpPrtStdEmitter *
def RpPrtStdEmitterCreate(eClass, data):
    emt: "RpPrtStdEmitter" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterCreate"))

    RWASSERT(eClass)

    emt = RwMalloc(len(RpPrtStdEmitter) + eClass.objSize, rwID_PRTSTDPLUGIN | rwMEMHINTDUR_EVENT)

    if emt:
        eClass.refCount += 1

        emt.emtClass = eClass

        emt = _rpPrtStdEmitterCtor(emt, data)

    # Call the creates callbacks.

    RWRETURN(emt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterDestroy is the function to destroy an emitter.
#
# \param emt       Pointer to the emitter.
#
# \return TRUE on success, FALSE otherwise
#
# \see RpPrtStdEmitterAddEmitter
# \see RpPrtStdEmitterClone
# \see RpPrtStdEmitterCreate
RwBool
def RpPrtStdEmitterDestroy(emt):
    result: "RwBool" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterDestroy"))

    RWASSERT(emt)

    # Call the destroy callbacks.

    result = False
    if _rpPrtStdEmitterDtor(emt) == emt:
        RwFree(emt)

        result = True

    RWRETURN(result)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterClone is the function to clone an emitter.
#
# \param emt       Pointer to the emitter.
#
# \return A pointer to the new emitter on success, null otherwise.
#
# \see RpPrtStdEmitterCreate
# \see RpPrtStdEmitterDestroy
RpPrtStdEmitter *
def RpPrtStdEmitterClone(emt):
    newEmt: "RpPrtStdEmitter" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterClone"))

    RWASSERT(emt)

    newEmt = RpPrtStdEmitterCreate(emt.emtClass, None)

    if newEmt:
        newEmt.flag = emt.flag

        RpPrtStdEmitterSetPClass(newEmt, emt.prtClass, emt.prtBatchMaxPrt)

        if _rpPrtStdEmitterCopy(newEmt, emt) != newEmt:
            RpPrtStdEmitterDestroy(newEmt)

            newEmt = None

    RWRETURN(newEmt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterAddEmitter is the function to add an emitter
# to a circular linked emitter list.
#
# If the list is empty, then the emitter forms a new list. If
# the list is not empty, then the emitter is added to the end of
# the list. The emitter class of the list and the emitter must match.
#
# \param emtHead        Pointer to the emitter list.
# \param emt           Pointer to the emitter.
#
# \return a pointer to an emitter on success, NULL otherwise
#
# \see RpPrtStdEmitterCreate
# \see RpPrtStdEmitterDestroy
RpPrtStdEmitter *
def RpPrtStdEmitterAddEmitter(emtHead, emt):
    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterAddEmitter"))

    RWASSERT(emt)

    if emtHead == None:
        emt.next = emt
    else:
        emt.next = emtHead.next

        emtHead.next = emt

    RWRETURN(emt)

# 

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterForAllParticleBatch is a utility function to apply
# a callback function to all particle batches attached to the emitter.
#
# If the emiter does not contain any particle batches, then the function
# does nothing.
#
# The library rpprtstd and the header file rpprtstd.h are required.
#
# \param emt           Pointer to an emitter.
# \param callback      Callback function to be called for the particle batches.
# \param data          Pointer to private data to be passed to the callback.
#
# \return a pointer to an emitter on success, NULL otherwise
#
# \see RpPrtStdEmitterNewParticleBatch
# \see RpPrtStdEmitterDestroyParticleBatch
RpPrtStdEmitter *
def RpPrtStdEmitterForAllParticleBatch(emt, callback, data):
    RpPrtStdParticleBatch *prtBatch, *prtBatchHead, *prtBatchNext

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterForAllParticleBatch"))

    RWASSERT(emt)
    RWASSERT(callback)

    if emt.activeBatch != None:
        prtBatchHead = emt.activeBatch.next
        prtBatch = emt.activeBatch.next

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            RWASSERT(prtBatch)

            prtBatchNext = prtBatch.next

            if (emt, prtBatch, data) != prtBatch:
                RWRETURN(None)

            prtBatch = prtBatchNext
        while prtBatch != prtBatchHead:
            pass  # TODO(snake): port the rest of this

        RWRETURN(emt)

# 

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterDestroyParticleBatch is a function to destroy all
# particle batches attached to the emitter.
#
# If the emiter does not contain any particle batches, then the function
# does nothing.
#
# The library rpprtstd and the header file rpprtstd.h are required.
#
# \param emt           Pointer to an emitter.
#
# \return a pointer to an emitter on success, NULL otherwise
#
# \see RpPrtStdParticleBatchCreate
# \see RpPrtStdParticleBatchDestroy
# \see RpPrtStdEmitterNewParticleBatch
RpPrtStdEmitter *
def RpPrtStdEmitterDestroyParticleBatch(emt):
    i: "RwInt32" = None
    pClass: "RpPrtStdParticleClass" = None
    RpPrtStdParticleBatch *prtBatchArray[2], *prtBatch,
    *prtBatchHead, *prtBatchNext

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterDestroyParticleBatch"))

    RWASSERT(emt)

    prtBatchArray[0] = emt.activeBatch
    prtBatchArray[1] = emt.inactiveBatch

    for i in range(0, 2):
        if prtBatchArray[i] != None:

            prtBatchHead = prtBatchArray[i].next
            prtBatch = prtBatchArray[i].next

            pClass = prtBatch.prtClass

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                RWASSERT(prtBatch)

                prtBatchNext = prtBatch.next

                #
                # If we are destroying an active batch, we need to use
                # RpPrtStdParticleBatchDestroy so any internal data
                # are cleaned up correctly.
                #
                # If we are destroying an inactive batch, then it should
                # have already been cleaned up so we just free it to
                # avoid calling the clean up code twice. If the user needs
                # to dealloc some memory, then it may get done twice which
                # will cause problems.

                if i == 0:
                    if RpPrtStdParticleBatchDestroy(prtBatch) == False:
                        RWRETURN(None)
                else:
                    RwFree(prtBatch)

                prtBatch = prtBatchNext
            while prtBatch != prtBatchHead:
                pass  # TODO(snake): port the rest of this

        # Reset the ptrs.
        emt.activeBatch = None
    emt.inactiveBatch = None
    emt.prtActive = 0

    RWRETURN(emt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterNewParticleBatch is the function to return an
# empty particle batch for use with the emitter.
#
# The new particle batch will be added to the list of particle batches
# attached to the emitter.
#
# \param emt           Pointer to the emitter.
#
# \return a pointer to a particle batch on success, NULL otherwise
#
# \see RpPrtStdParticleBatchCreate
# \see RpPrtStdParticleBatchDestroy
# \see RpPrtStdEmitterDestroyParticleBatch
RpPrtStdParticleBatch *
def RpPrtStdEmitterNewParticleBatch(emt):
    prtBatch: "RpPrtStdParticleBatch" = None
    pClass: "RpPrtStdParticleClass" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterNewParticleBatch"))

    RWASSERT(emt)

    pClass = emt.prtClass

    RWASSERT(pClass)

    if emt.inactiveBatch == None:
        # Create a new batch.
        prtBatch = RpPrtStdParticleBatchCreate(pClass, emt.prtBatchMaxPrt)
    else:
        # Remove the batch from the inactive list.
        prtBatch = emt.inactiveBatch.next

        if prtBatch == emt.inactiveBatch:
            emt.inactiveBatch = None
        else:
            emt.inactiveBatch.next = prtBatch.next

        prtBatch.next = prtBatch

        _rpPrtStdParticleBatchCtor(prtBatch)


    # Add the batch to the active list.
    if prtBatch:
        emt.activeBatch = RpPrtStdParticleBatchAddBatch(emt.activeBatch, prtBatch)

    RWRETURN(prtBatch)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterAddParticleBatch is the function to add a particle
# batch to an emitter.
#
# If the list is empty, then the particle batch forms a new list. If
# the list is not empty, then the particle batch is added to the end of
# the list. The particle class of the emitter and the particle batch
# must match.
#
# \param emt               Pointer to the emitter.
# \param prtBatch          Pointer to the particle batch.
#
# \return a pointer to an emitter on success, NULL otherwise
#
# \see
RpPrtStdEmitter *
def RpPrtStdEmitterAddParticleBatch(emt, prtBatch):
    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterAddParticleBatch"))

    RWASSERT(emt)
    RWASSERT(prtBatch)

    # Add the batch to the active list.
    emt.activeBatch = RpPrtStdParticleBatchAddBatch(emt.activeBatch, prtBatch)

    RWRETURN(emt)

#
#
#

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterSetPClass is the function to set the particle
# class to an emitter.
#
# Particles emitted from the emitter will be created using this particle class.
# Any existing particle batches attached to the emitter will be destroyed as
# they will be unusable with the new particle class.
#
# \param emt               A pointer to the emitter.
# \param pClass            A pointer to the particle class.
# \param maxPrt            A \ref RwInt32 for the particle batch size.
#
# \return a pointer to an emitter on success, NULL otherwise
#
# \see RpPrtStdPClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdEmitterGetPClass
RpPrtStdEmitter *
def RpPrtStdEmitterSetPClass(emt, pClass, maxPrt):
    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterSetPClass"))

    RWASSERT(emt)
    RWASSERT(pClass)

    # Remove the existing class's particle batches
    if emt.prtClass != None:
        RpPrtStdEmitterDestroyParticleBatch(emt)

        RpPrtStdPClassDestroy(emt.prtClass)

    emt.prtClass = pClass
    emt.prtBatchMaxPrt = maxPrt

    pClass.refCount += 1

    RWRETURN(emt)

#
# \ingroup rpprtstd
# \ref RpPrtStdEmitterGetPClass is the function to return the particle
# class attached to an emitter.
#
# Particles from the emitter will be created using this particle class.
#
# \param emt         A pointer to the emitter.
# \param pClass      A pointer to the particle class.
# \param maxPrt      A pointer to a \ref RwInt32 for the particle batch size.
#
# \return a pointer to an emitter on success, NULL otherwise
#
# \see RpPrtStdPClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdEmitterSetPClass
RpPrtStdEmitter *
def RpPrtStdEmitterGetPClass(emt, pClass, maxPrt):
    RWAPIFUNCTION(RWSTRING("RpPrtStdEmitterGetPClass"))

    RWASSERT(emt)

    *pClass = emt.prtClass
    *maxPrt = emt.prtBatchMaxPrt

    RWRETURN(emt)

#
#
#

RpPrtStdEmitter *
_rpPrtStdEmitterUpdate(RpAtomic * atomic, RpPrtStdEmitter * emt, void *data)
    eClass: "RpPrtStdEmitterClass" = None
    pClass: "RpPrtStdParticleClass" = None

    result: "RpPrtStdEmitter" = None
    prtBatch: "RpPrtStdParticleBatch" = None
    prtBatchHead: "RpPrtStdParticleBatch" = None
    prtBatchNext: "RpPrtStdParticleBatch" = None
    prtBatchHeadNew: "RpPrtStdParticleBatch" = None
    RwInt32 i, prtActive
    sphere: "RwSphere" = None

    pTankLock: "RwUInt32" = None
    emtPTank: "RpPrtStdEmitterPTank" = None
    emtCallback: "RpPrtStdEmitterCallBack" = None
    prtCallback: "RpPrtStdParticleCallBack" = None

    # #if (defined(SKY2_EMITUPDATECOUNT))
    control: "RwInt32" = None
    # #endif /* (defined(SKY2_EMITUPDATECOUNT)) */

    # #if (0)
    offset: "RwInt32" = None
    prtBatchPrev: "RpPrtStdParticleBatch" = None
    # #endif /* (0) */

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterUpdate"))

    # Useful counters

    # #ifdef SKY2_EMITUPDATECOUNT

    sky_c = 0

    # set which counters you want
    control =
    SCE_PC0_CPU_CYCLE | (SCE_PC_U0 | SCE_PC_S0 | SCE_PC_K0 | SCE_PC_EXL0)
    # control  = SCE_PC0_ICACHE_MISS | (SCE_PC_U0);
    control |= SCE_PC1_DCACHE_MISS | (SCE_PC_U1)
    control |= SCE_PC_CTE

    # Disable interrupts to get an accurate profile
    DI()

    # start
    scePcStop()
    scePcStart(control, 0, 0)

    # #endif /* (SKY2_EMITUPDATECOUNT) */

    result = emt

    RWASSERT(atomic)
    RWASSERT(emt)

    eClass = emt.emtClass
    pClass = emt.prtClass

    RWASSERT(eClass)
    RWASSERT(pClass)

    # Is the emitter active ?
    if emt.flag & rpPRTSTDEMITTERFLAGACTIVE:
        _rpPrtStdEmitterGetPropOffset(emt)

        # If the emitter does not have a PTank, create one now.
        pTankLock = 0
        if emt.flag & rpPRTSTDEMITTERFLAGPTANK:
            RWASSERT(rpPrtStdGlobals.offsetEmtPTank >= 0)

            emtPTank = RPPRTSTDPROP(emt, rpPrtStdGlobals.offsetEmtPTank)

            if emtPTank.pTank == None:
                RpPrtStdEmitterCreatePTank(emt)

            if emtPTank.pTank == None:
                RWRETURN(None)
        else:
            emtPTank = None

        # Begin update for the emitter.
        if emt.flag & rpPRTSTDEMITTERFLAGUPDATE:
            pTankLock |= 0x02

            # #if (defined(SKY2_DRVMODEL_H) &&  defined(SKY_USE_MULTIBUFERING))
            if not (emt.flag & rpPRTSTDEMITTERFLAGNOBUFFERSWAP):
                result = RpPTankAtomicSkySwapFrames(emtPTank.pTank)

                if False == result:
                    RWMESSAGE((RWSTRING("The current PTank buffer is still in " "use, particle update can't be" " applied.\n" "Please Ensure that the call to " "RpPrtStdAtomicUpdate is correctly " "synchronised.\n" "Place a call to _rwDMAWaitQueue before," " or, if the application allow it, " "between RwCameraBeginUpdate " "and RwCameraEndUpdate")))
            # #endif /* (defined(SKY2_DRVMODE_H) &&  defined(SKY_USE_MULTIBUFERING)) */

            for i in range(0, eClass.numCallback):
                if (emtCallback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKBEGINUPDATE])) != None:
                    if (atomic, emt, data) != emt:
                        RWRETURN(None)

        sphere = RpAtomicGetBoundingSphere(atomic)

        emt.boundingSphere = (RwReal) 0.0

        # Update the particles from this emitter.
        prtActive = 0

        if (emt.activeBatch != None) and (emt.flag & rpPRTSTDEMITTERFLAGUPDATEPARTICLE):
            # Lock the pTank if required.
            if emtPTank:
                _rpPrtStdPTankGetDataPtr(emtPTank)

                emtPTank.numPrt = 0

                pTankLock |= 0x01

            # Main update loop.
            prtBatchHeadNew = None
            prtBatchHead = emt.activeBatch.next
            prtBatch = prtBatchHead

            # Reset the active batch list to be empty
            emt.activeBatch = None

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                RWASSERT(prtBatch)

                # Update the new prt position
                prtBatch.newPrt = -1

                prtBatchNext = prtBatch.next

                # Check if we are to update or remove this batch.
                if prtBatch.numPrt <= 0:
                    # Call the destroy callback for the batch.
                    for i in range(0, pClass.numCallback):
                        if (prtCallback = (pClass.callback[i][rpPRTSTDPARTICLECALLBACKDESTROY])) != None:
                            if (emt, prtBatch, data) != prtBatch:
                                RWRETURN(None)

                    # Add the batch to the inactive batch list.
                    emt.inactiveBatch =
                    RpPrtStdParticleBatchAddBatch(emt.inactiveBatch, prtBatch)
                else:
                    # Call the update callback for the batch.

                    for i in range(0, pClass.numCallback):
                        if (prtCallback = (pClass.callback[i][rpPRTSTDPARTICLECALLBACKUPDATE])) != None:
                            if (emt, prtBatch, data) != prtBatch:
                                RWRETURN(None)

                    # Add the batch to the active batch list.
                    emt.activeBatch = RpPrtStdParticleBatchAddBatch(emt.activeBatch, prtBatch)

                    prtActive += prtBatch.numPrt

                prtBatch = prtBatchNext
            while prtBatch != prtBatchHead:
                pass  # TODO(snake): port the rest of this
            else:
                prtActive = emt.prtActive

        # Update the active count.
        emt.prtActive = prtActive

        # Lock the pTank if required.
        if emtPTank and not (pTankLock & 0x01):
            pTankFormat: "RpPTankFormatDescriptor" = None
            i: "RwInt32" = None

            _rpPrtStdPTankGetDataPtr(emtPTank)

            # If we're here that means that the
            # rpPRTSTDEMITTERFLAGUPDATEPARTICLE is off :
            # so let's guard band the active particles
            pTankFormat = RpPTankAtomicGetDataFormat(emtPTank.pTank)


            for i in range(0, pTankFormat.numClusters):
                emtPTank.dataInPtrs[i] += emtPTank.numPrt*emtPTank.dataStride[i]
                emtPTank.dataOutPtrs[i] += emtPTank.numPrt*emtPTank.dataStride[i]

            # emtPTank->numPrt = 0;

            pTankLock |= 0x01

        # Emit new particles.
        if emt.flag & rpPRTSTDEMITTERFLAGEMIT:
            # #if (defined(SKY2_DRVMODEL_H) &&  defined(SKY_USE_MULTIBUFERING))
            if not (emt.flag & rpPRTSTDEMITTERFLAGNOBUFFERSWAP) and not (pTankLock & 0x02):
                result = RpPTankAtomicSkySwapFrames(emtPTank.pTank)

                if False == result:
                    RWMESSAGE((RWSTRING("The current PTank buffer is still in " "use, particle update can't be" " applied.\n" "Please Ensure that the call to " "RpPrtStdAtomicUpdate is correctly " "synchronised.\n" "Place a call to _rwDMAWaitQueue before," " or, if the application allows it, " "between RwCameraBeginUpdate " "and RwCameraEndUpdate")))
            # #endif /* (defined(SKY2_DRVMODE_H) &&  defined(SKY_USE_MULTIBUFERING)) */

            pTankLock |= 0x02

            for i in range(0, emt.emtClass.numCallback):
                if (emtCallback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKEMIT])) != None:
                    if (atomic, emt, data) != emt:
                        RWRETURN(None)

        if emtPTank and (pTankLock & 0x01):
            RpPTankAtomicSetActiveParticlesCount(emtPTank.pTank, emtPTank.numPrt)

            RpPTankAtomicUnlock(emtPTank.pTank)

            pTankLock &= ~0x01

        # End update for the emitter.
        if emt.flag & rpPRTSTDEMITTERFLAGUPDATE:
            for i in range(0, eClass.numCallback):
                if (emtCallback = (emt.emtClass.callback[i][rpPRTSTDEMITTERCALLBACKENDUPDATE])) != None:
                    if (atomic, emt, data) != emt:
                        RWRETURN(None)

        # Update the bounding sphere
        if emt.boundingSphere > 0:
            rwSqrt(emt.boundingSphere, emt.boundingSphere)

        if emt.boundingSphere > sphere.radius:
            sphere.radius = emt.boundingSphere

    # #ifdef SKY2_EMITUPDATECOUNT

    # Grab the counters
    sky_counter[0] = scePcGetCounter0()
    sky_counter[1] = scePcGetCounter1()
    sky_c = 2

    scePcStop()

    # Re-enable interrupts
    EI()

    # #endif /* (SKY2_EMITUPDATECOUNT) */

    RWRETURN(result)

# 

RpPrtStdEmitter *
_rpPrtStdEmitterRender(RpAtomic * atomic, RpPrtStdEmitter * emt, void *data)
    eClass: "RpPrtStdEmitterClass" = None
    pClass: "RpPrtStdParticleClass" = None

    i: "RwInt32" = None
    RpPrtStdParticleBatch *prtBatch, *prtBatchHead

    emtCallback: "RpPrtStdEmitterCallBack" = None
    prtCallback: "RpPrtStdParticleCallBack" = None

    # #if (0)
    result: "RpPrtStdEmitter" = None
    # #endif /* (0) */

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterRender"))

    RWASSERT(atomic)
    RWASSERT(emt)

    eClass = emt.emtClass
    pClass = emt.prtClass

    RWASSERT(eClass)
    RWASSERT(pClass)

    if emt.flag & rpPRTSTDEMITTERFLAGACTIVE:

        # Get the props offsets
        _rpPrtStdEmitterGetPropOffset(emt)

        # Begin for the emitter.
        if emt.flag & rpPRTSTDEMITTERFLAGRENDER:
            for i in range(0, eClass.numCallback):
                if (emtCallback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKBEGINRENDER])) != None:
                    if (atomic, emt, data) != emt:
                        RWRETURN(None)

        # Render the particles from this emitter.
        if (emt.activeBatch != None) and (emt.flag & rpPRTSTDEMITTERFLAGRENDERPARTICLE):
            prtBatchHead = emt.activeBatch.next
            prtBatch = prtBatchHead

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                RWASSERT(prtBatch)

                for i in range(0, eClass.numCallback):
                    if (prtCallback =(pClass.callback[i][rpPRTSTDPARTICLECALLBACKRENDER])) != None:
                        if (emt, prtBatch, data) != prtBatch:
                            RWRETURN(None)

                prtBatch = prtBatch.next
            while prtBatch != prtBatchHead:
                pass  # TODO(snake): port the rest of this

            # End render for the emitter.
            if emt.flag & rpPRTSTDEMITTERFLAGRENDER:
                for i in range(0, eClass.numCallback):
                    if (emtCallback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKENDRENDER])) != None:
                        if (atomic, emt, data) != emt:
                            RWRETURN(None)

    RWRETURN(emt)

#
#
#

RpPrtStdEmitter *
_rpPrtStdEmitterStreamRead(RpAtomic * atomic, RwStream * stream)
    RwInt32 i, eClassID, pClassID, prtBatchSize, flag, embedded

    RpPrtStdPropertyTable *ePropTab, *pPropTab
    RpPrtStdEmitterClass *eClass, *eClassTmp
    RpPrtStdParticleClass *pClass, *pClassTmp
    emtCallback: "RpPrtStdEmitterCallBack" = None

    emt: "RpPrtStdEmitter" = None

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterStreamRead"))

    RWASSERT(stream)

    # Stream in the emitter class id and flag
    RwStreamReadInt32(stream, eClassID, len(RwInt32))
    RwStreamReadInt32(stream, flag, len(RwInt32))

    # Stream in the particle class id and prt batch size
    RwStreamReadInt32(stream, pClassID, len(RwInt32))
    RwStreamReadInt32(stream, prtBatchSize, len(RwInt32))

    # Emitter got class and props ?
    RwStreamReadInt32(stream, embedded, len(RwInt32))

    if embedded != 0:
        # pClass proptab
        if not RwStreamFindChunk(stream, rwID_PRTSTDGLOBALDATA, None, None):
            RWRETURN(None)

        pPropTab = RpPrtStdPropTabStreamRead(stream)

        # eClass proptab
        if not RwStreamFindChunk(stream, rwID_PRTSTDGLOBALDATA, None, None):
            RWRETURN(None)

        ePropTab = RpPrtStdPropTabStreamRead(stream)

        # pClass
        if not RwStreamFindChunk(stream, rwID_PRTSTDGLOBALDATA, None, None):
            RWRETURN(None)

        pClass = RpPrtStdPClassStreamRead(stream)

        # eClass
        if not RwStreamFindChunk(stream, rwID_PRTSTDGLOBALDATA, None, None):
            RWRETURN(None)

        eClass = RpPrtStdEClassStreamRead(stream)
    else:
        ePropTab = None
        pPropTab = None

        # Search for the eClass and pClass)
        eClass = RpPrtStdEClassGet(eClassID)
        pClass = RpPrtStdPClassGet(pClassID)

    RWASSERT(eClass)
    RWASSERT(pClass)

    # Need to reset the property table. It is possible for the wrong table
    # to be attached. This happens if there are more than one property table
    # with the same set of properties but the properties are different size.
    #
    # The correct one is the one returned from streaming, where as the one
    # queried from the ID may be wrong. So reset the property table here.
    #
    # This is get around the problem of using the property IDs to generate
    # IDs.
    if ePropTab:
        RWASSERT(pPropTab)

        #
        # Check if there are classes that uses this prop tab
        eClassTmp = RpPrtStdEClassGetByPropTab(ePropTab)

        #
        # The class does not match, meaning the class returned from the
        # stream read is wrong. So create a new one with the prop tab.
        if eClassTmp != eClass:
            if eClassTmp == None:
                eClassTmp = RpPrtStdEClassCreate()

                RpPrtStdEClassSetPropTab(eClassTmp, ePropTab)

                eClassTmp.id = eClass.id
                eClassTmp.numCallback = 0
                eClassTmp.callback = None

                # Call the setup callback. This needs to restores the render callbacks.
                (rpPrtStdGlobals.emtClassSetupCallback)(eClassTmp)
            else:
                eClassTmp.refCount += 1

            RpPrtStdEClassDestroy(eClass)
            eClass = eClassTmp

        #
        # Check if there are classes that uses this prop tab
        pClassTmp = RpPrtStdPClassGetByPropTab(pPropTab)

        #
        # The class does not match, meaning the class returned from the
        # stream read is wrong. So create a new one with the prop tab.
        if pClassTmp != pClass:
            if pClassTmp == None:
                pClassTmp = RpPrtStdPClassCreate()

                RpPrtStdPClassSetPropTab(pClassTmp, pPropTab)

                pClassTmp.id = pClass.id
                pClassTmp.numCallback = 0
                pClassTmp.callback = None

                # Call the setup callback. This needs to restores the render callbacks.
                (rpPrtStdGlobals.prtClassSetupCallback)(pClassTmp)
            else:
                pClassTmp.refCount += 1

            RpPrtStdPClassDestroy(pClass)
            pClass = pClassTmp

    # Create the emitter.
    if (emt = RpPrtStdEmitterCreate(eClass, None)) == None:
        RWRETURN(None)

    emt.flag = flag|rpPRTSTDEMITTERFLAGSTREAMREAD

    # Set up the particle class and particle batch size
    RpPrtStdEmitterSetPClass(emt, pClass, prtBatchSize)

    # Stream in extension data.
    for i in range(0, eClass.numCallback):
        if (emtCallback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKSTREAMREAD])) != None:
            if (atomic, emt, stream) != emt:
                RWRETURN(None)

    # Add the emitter to the atomic.
    RpPrtStdAtomicAddEmitter(atomic, emt)

    # If embedded, we need to decrement the property tables and classes ref counts
    if embedded:
        RpPrtStdPropTabDestroy(eClass.propTab)
        RpPrtStdPropTabDestroy(pClass.propTab)

        RpPrtStdEClassDestroy(eClass)
        RpPrtStdPClassDestroy(pClass)


    RWRETURN(emt)

RpPrtStdEmitter *
_rpPrtStdEmitterStreamWrite(RpAtomic * atomic, RpPrtStdEmitter * emt, void *data)
    i: "RwInt32" = None
    stream: "RwStream" = None

    eClass: "RpPrtStdEmitterClass" = None
    pClass: "RpPrtStdParticleClass" = None
    emtCallback: "RpPrtStdEmitterCallBack" = None

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterStreamWrite"))

    RWASSERT(emt)
    RWASSERT(data)

    stream = data

    eClass = emt.emtClass
    pClass = emt.prtClass

    RWASSERT(eClass)
    RWASSERT(pClass)

    # Stream out the emitter class id and flag
    RwStreamWriteInt32(stream, (RwInt32 *) & eClass.id, len(RwInt32))
    RwStreamWriteInt32(stream, (RwInt32 *) & emt.flag, len(RwInt32))

    # Stream out the particle class id and prt batch size
    RwStreamWriteInt32(stream, (RwInt32 *) & pClass.id, len(RwInt32))
    RwStreamWriteInt32(stream, (RwInt32 *) & emt.prtBatchMaxPrt, len(RwInt32))

    if True == rpPrtStdGlobals.rpPrtStdStreamEmbedded:
        value = 1

        # Emitter got class and props ?
        RwStreamWriteInt32(stream, value, len(RwInt32))

        # pClass proptab
        RpPrtStdPropTabStreamWrite(pClass.propTab,stream)

        # eClass proptab
        RpPrtStdPropTabStreamWrite(eClass.propTab,stream)

        # pClass
        RpPrtStdPClassStreamWrite(pClass,stream)

        # eClass
        RpPrtStdEClassStreamWrite(eClass,stream)
    else:
        value = 0
        # Emitter got class and props ?
        RwStreamWriteInt32(stream, value, len(RwInt32))

    # Stream out extension data.
    for i in range(0, eClass.numCallback):
        if (emtCallback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKSTREAMWRITE])) != None:
            if (atomic, emt, data) != emt:
                RWRETURN(None)

    RWRETURN(emt)

RpPrtStdEmitter *
_rpPrtStdEmitterStreamGetSize(RpAtomic * atomic, RpPrtStdEmitter * emt, void *data)
    RwInt32 i, size, totalSize
    eClass: "RpPrtStdEmitterClass" = None
    pClass: "RpPrtStdParticleClass" = None
    emtCallback: "RpPrtStdEmitterCallBack" = None

    RWFUNCTION(RWSTRING("_rpPrtStdEmitterStreamGetSize"))

    RWASSERT(emt)

    eClass = emt.emtClass
    pClass = emt.prtClass

    RWASSERT(eClass)
    RWASSERT(pClass)

    # Get the chunk size of emitter.
    totalSize = 0

    # Size of  the emitter class id and flag
    totalSize += 2 * len(RwInt32)

    # Size of  the particle class id and prt batch size
    totalSize += 2 * len(RwInt32)

    # Emitter got class and props ?
    totalSize += len(RwInt32)

    if True == rpPrtStdGlobals.rpPrtStdStreamEmbedded:
        # pClass proptab
        totalSize += RpPrtStdPropTabStreamGetSize(pClass.propTab)
        totalSize += rwCHUNKHEADERSIZE

        # eClass proptab
        totalSize += RpPrtStdPropTabStreamGetSize(eClass.propTab)
        totalSize += rwCHUNKHEADERSIZE

        # pClass
        totalSize += RpPrtStdPClassStreamGetSize(pClass)
        totalSize += rwCHUNKHEADERSIZE

        # eClass
        totalSize += RpPrtStdEClassStreamGetSize(eClass)
        totalSize += rwCHUNKHEADERSIZE


    for i in range(0, eClass.numCallback):
        if (emtCallback = (eClass.callback[i][rpPRTSTDEMITTERCALLBACKSTREAMGETSIZE])) != None:
            if (atomic, emt, (void *) size) != emt:
                RWRETURN(None)

            totalSize += size

    *data += totalSize

    RWRETURN(emt)

#
#
#

RpPrtStdEmitter *
_rpPrtStdEmitterGetPropOffset(RpPrtStdEmitter * emt)
    RWFUNCTION(RWSTRING("_rpPrtStdEmitterGetPropOffset"))

    # Get the known emitter props's offsets
    if emt.emtClass.propTab != rpPrtStdGlobals.emtPropTabCurr:
        rpPrtStdGlobals.emtPropTabCurr = emt.emtClass.propTab

        rpPrtStdGlobals.offsetEmtStd =
        RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERSTANDARD)

        rpPrtStdGlobals.offsetEmtPrtCol =
        RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTCOLOR)

        rpPrtStdGlobals.offsetEmtPrtTex =
        RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTTEXCOORDS)

        rpPrtStdGlobals.offsetEmtPrtSize =
        RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTSIZE)

        rpPrtStdGlobals.offsetEmtPTank =
        RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPTANK)

        rpPrtStdGlobals.offsetEmtPrtMtx =
        RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRTMATRIX)

        rpPrtStdGlobals.offsetEmtPrt2DRot =
        RpPrtStdPropTabGetPropOffset(emt.emtClass.propTab, rpPRTSTDPROPERTYCODEEMITTERPRT2DROTATE)

    # Get the known particle props's offsets
    if emt.prtClass.propTab != rpPrtStdGlobals.prtPropTabCurr:
        rpPrtStdGlobals.prtPropTabCurr = emt.prtClass.propTab

        rpPrtStdGlobals.offsetPrtStd =
        RpPrtStdPropTabGetPropOffset(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLESTANDARD)

        rpPrtStdGlobals.offsetPrtCol =
        RpPrtStdPropTabGetPropOffset(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLECOLOR)

        rpPrtStdGlobals.offsetPrtTex =
        RpPrtStdPropTabGetPropOffset(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLETEXCOORDS)

        rpPrtStdGlobals.offsetPrtSize =
        RpPrtStdPropTabGetPropOffset(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLESIZE)

        rpPrtStdGlobals.offsetPrtPos =
        RpPrtStdPropTabGetPropOffset(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLEPOSITION)

        rpPrtStdGlobals.offsetPrtVel =
        RpPrtStdPropTabGetPropOffset(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLEVELOCITY)

        rpPrtStdGlobals.offsetPrtMtx =
        RpPrtStdPropTabGetPropOffset(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLEMATRIX)

        rpPrtStdGlobals.offsetPrt2DRot =
        RpPrtStdPropTabGetPropOffset(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLE2DROTATE)

        # Get the known particle props's index

        rpPrtStdGlobals.idxPrtStd =
        RpPrtStdPropTabGetPropIndex(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLESTANDARD)

        rpPrtStdGlobals.idxPrtCol =
        RpPrtStdPropTabGetPropIndex(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLECOLOR)

        rpPrtStdGlobals.idxPrtTex =
        RpPrtStdPropTabGetPropIndex(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLETEXCOORDS)

        rpPrtStdGlobals.idxPrtSize =
        RpPrtStdPropTabGetPropIndex(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLESIZE)

        rpPrtStdGlobals.idxPrtPos =
        RpPrtStdPropTabGetPropIndex(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLEPOSITION)

        rpPrtStdGlobals.idxPrtVel =
        RpPrtStdPropTabGetPropIndex(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLEVELOCITY)

        rpPrtStdGlobals.idxPrtMtx =
        RpPrtStdPropTabGetPropIndex(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLEMATRIX)

        rpPrtStdGlobals.idxPrt2DRot =
        RpPrtStdPropTabGetPropIndex(emt.prtClass.propTab, rpPRTSTDPROPERTYCODEPARTICLE2DROTATE)


    RWRETURN(emt)
