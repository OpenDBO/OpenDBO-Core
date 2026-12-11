# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rpprtstd/pclass.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rpprtstd/pclass.c` (753 lines of C++)
by the OpenDBO Snake Migration Task Force.

Segfaults have been replaced with AttributeError, which is friendlier.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File :     pclass.c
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

from emitter import *  # noqa: F403 (it is fine)
from pclass import *  # noqa: F403 (it is fine)
from prop import *  # noqa: F403 (it is fine)
from pptank import *  # noqa: F403 (it is fine)

from prtstdvars import *  # noqa: F403 (it is fine)

#
#
#

#
# \ingroup rpprtstd
# \ref RpPrtStdParticleDefaultCB is the default empty callback for
# the particle class.
#
# \param prtEmt    Pointer to the emitter.
# \param prtBatch  Pointer to the particle batch.
# \param data      Pointer to private data.
#
# \return a pointer to a particle on success, NULL otherwise.
#
# \see RpPrtStdPClassCreate
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassGetPropTab
# \see RpPrtStdPClassSetPropTab
# \see RpPrtStdPropTabCreate
RpPrtStdParticleBatch *
def RpPrtStdParticleDefaultCB(__RWUNUSED__, prtBatch, __RWUNUSED__):
    RWAPIFUNCTION(RWSTRING("RpPrtStdParticleDefaultCB"))

    RWRETURN(prtBatch)

#
#
#

RpPrtStdParticleClass *
_rpPrtStdPClassCtor(RpPrtStdParticleClass *pClass)
    RWFUNCTION(RWSTRING("_rpPrtStdPClassCtor"))

    RWASSERT(pClass)

    memset(pClass, 0, len(RpPrtStdParticleClass))

    pClass.next = pClass
    pClass.id = pClass
    pClass.refCount = 1

    RWRETURN(pClass)

RpPrtStdParticleClass *
_rpPrtStdPClassDtor(RpPrtStdParticleClass *pClass)
    RWFUNCTION(RWSTRING("_rpPrtStdPClassDtor"))

    RWASSERT(pClass)

    if pClass.callback:
        RwFree(pClass.callback)

    if pClass.propTab != None:
        RpPrtStdPropTabDestroy(pClass.propTab)

    memset(pClass, 0, len(RpPrtStdParticleClass))

    RWRETURN(pClass)

# 

RpPrtStdParticleClass *
_rpPrtStdPClassAdd(RpPrtStdParticleClass *pClassHead, RpPrtStdParticleClass *pClass)
    RWFUNCTION(RWSTRING("_rpPrtStdPClassAdd"))

    if pClassHead == None:
        pClass.next = pClass
    else:
        pClass.next = pClassHead.next

        pClassHead.next = pClass

    RWRETURN(pClass)

# 

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassCreate is the function to create a new empty
# particle class.
#
# \return a pointer to a particle class on success, NULL otherwise.
#
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassGetPropTab
# \see RpPrtStdPClassSetPropTab
# \see RpPrtStdPropTabCreate
RpPrtStdParticleClass *
def RpPrtStdPClassCreate():
    pClass: "RpPrtStdParticleClass" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassCreate"))

    pClass = RwMalloc(len(RpPrtStdParticleClass), rwID_PRTSTDPLUGIN | rwMEMHINTDUR_EVENT)

    if pClass:
        pClass = _rpPrtStdPClassCtor(pClass)

        # Add the class to the global list.
        rpPrtStdGlobals.prtClass = _rpPrtStdPClassAdd(rpPrtStdGlobals.prtClass, pClass)

    RWRETURN(pClass)

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassDestroy is the function to destroys a
# particle class.
#
# \param pClass A pointer to the particle class.
#
# \return TRUE on success, FALSE otherwise.
#
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassGetPropTab
# \see RpPrtStdPClassSetPropTab
# \see RpPrtStdPropTabCreate
RwBool
def RpPrtStdPClassDestroy(pClass):
    result: "RwBool" = None
    pClassHead: "RpPrtStdParticleClass" = None
    pClassCurr: "RpPrtStdParticleClass" = None
    pClassPrev: "RpPrtStdParticleClass" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassDestroy"))

    RWASSERT(pClass)

    # Check the refCount before destroying
    RWASSERT(pClass.refCount > 0)

    pClass.refCount -= 1
    if pClass.refCount > 0:
        RWRETURN(True)

    # First remove pClass from the list
    if rpPrtStdGlobals.prtClass != None:
        if (rpPrtStdGlobals.prtClass == pClass) and (pClass.next == pClass):
            rpPrtStdGlobals.prtClass = None
        else:
            pClassHead = rpPrtStdGlobals.prtClass.next

            pClassCurr = pClassHead
            pClassPrev = rpPrtStdGlobals.prtClass

            while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
                if pClassCurr == pClass:
                    pClassPrev.next = pClass.next

                    pClass.next = pClass

                    break

                pClassPrev = pClassCurr
                pClassCurr = pClassCurr.next
            while pClassCurr != pClassHead:

                if rpPrtStdGlobals.prtClass == pClass:
                    rpPrtStdGlobals.prtClass = pClassPrev

    result = False
    if _rpPrtStdPClassDtor(pClass) == pClass:
        RwFree(pClass)

        result = True

    RWRETURN(result)

# 

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassSetCallBack is the function to assign a set of
# callbacks to the particle class.
#
# These callbacks will be called for any particles created with this particle
# class. This will replace the previous set of callbacks attached.
#
# A copy of the callback array will be made and attached to the particle class.
# So the input callback array can be destroyed after use.
#
# \param pClass        A pointer to the particle class.
# \param numCallback   A \ref RwInt32 for returning the number callback arrays.
# \param prtCB         A pointer to a callback array to be attached.
#
# \return a pointer to a particle class on success, NULL otherwise.
#
# \see RpPrtStdPClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassGetPropTab
# \see RpPrtStdPClassSetPropTab
# \see RpPrtStdPropTabCreate
RpPrtStdParticleClass *
def RpPrtStdPClassSetCallBack(pClass, numCallback, prtCB):
    RwInt32 i, j
    result: "RpPrtStdParticleClass" = None
    newPrtCB: "RpPrtStdParticleCallBackArray" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassSetCallBack"))

    RWASSERT(pClass)

    result = None

    RWASSERT(pClass)

    newPrtCB = (RpPrtStdParticleCallBackArray *)
    RwMalloc(numCallback * len(RpPrtStdParticleCallBackArray), rwID_PRTSTDPLUGIN | rwMEMHINTDUR_EVENT)

    if newPrtCB != None:
        for i in range(0, numCallback):
            for j in range(0, rpPRTSTDPARTICLECALLBACKMAX):
                newPrtCB[i][j] = prtCB[i][j]

        if pClass.callback != None:
            RwFree(pClass.callback)

        pClass.numCallback = numCallback
        pClass.callback = newPrtCB

        result = pClass

    RWRETURN(result)

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassGetCallBack is the function to return the set of
# callbacks attached to the particle class.
#
# These callbacks will be called for any particles created with this particle
# class. This will replace the previous set of callbacks attached.
#
# \param pClass        A pointer to the particle class.
# \param numCallback   A pointer to a \ref RwInt32 for returning the number
# of callbacks.
# \param prtCB         A pointer to a \ref RpPrtStdParticleCallBackArray for
# returning the callback arrays.
#
# \return a pointer to a particle class on success, NULL otherwise.
#
# \see RpPrtStdEClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassGetPropTab
# \see RpPrtStdPClassSetPropTab
# \see RpPrtStdPropTabCreate
RpPrtStdParticleClass *
def RpPrtStdPClassGetCallBack(pClass, numCallback, prtCB):
    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassGetCallBack"))

    RWASSERT(pClass)

    *numCallback = pClass.numCallback
    *prtCB = pClass.callback

    RWRETURN(pClass)

# 

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassSetPropTab is the function to assign a set of
# properties to the particle class.
#
# The property table describes what information are stored in the particle and
# their location. The particle class keeps a reference to the input property
# table.
#
# \param pClass        A pointer to the particle class.
# \param propTab       A pointer to the property table to be attached.
#
# \return a pointer to a particle class on success, NULL otherwise.
#
# \see RpPrtStdEClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassGetPropTab
# \see RpPrtStdPropTabCreate
RpPrtStdParticleClass *
def RpPrtStdPClassSetPropTab(pClass, propTab):
    RwInt32 i,size

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassSetPropTab"))

    RWASSERT(pClass)

    # Increment and decrement the refCounts
    if pClass.propTab != None:
        RpPrtStdPropTabDestroy(pClass.propTab)
    propTab.refCount += 1

    pClass.propTab = propTab

    size = 0

    if propTab:
        for i in range(0, propTab.numProp):
            size += propTab.propSize[i]

    pClass.objSize = size

    RWRETURN(pClass)

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassGetPropTab is the function to return
# the property table of a particle class.
#
# The property table describes what information are stored in the particle and
# their location. The particle class keeps a reference to the input property
# table.
#
# \param pClass        A pointer to the particle class.
# \param propTab       A pointer to a pointer of a property table for returning
# a reference to the particle class property table.
#
# \return a pointer to a particle class on success, NULL otherwise.
#
# \see RpPrtStdEClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassSetCallBack
# \see RpPrtStdPClassSetPropTab
# \see RpPrtStdPropTabCreate

RpPrtStdParticleClass *
def RpPrtStdPClassGetPropTab(pClass, propTab):
    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassGetPropTab"))

    RWASSERT(pClass)

    *propTab = pClass.propTab

    RWRETURN(pClass)

# 

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassGet is the function to return the particle class by
# its id number.
#
# Each particle class is given an identification number that must be unique.
# This number is primary used to identify the particle class used by an emitter.
#
# \param id        A particle class id number to search for.
#
# \return a pointer to a particle class on successful, NULL otherwise.
#
# \see RpPrtStdPClassGetByPropTab
RpPrtStdParticleClass *
def RpPrtStdPClassGet(id):
    RpPrtStdParticleClass *pClass, *pClassHead, *pClassFound

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassGet"))

    pClassHead = rpPrtStdGlobals.prtClass

    pClass = pClassHead
    pClassFound = None

    if pClass != None:
        # Search the particle class list for an emitter with the same id.
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if pClass.id == id:
                pClassFound = pClass
                break

            pClass = pClass.next
        while pClass != pClassHead:
            pass  # TODO(snake): port the rest of this

        RWRETURN(pClassFound)

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassGetByPropTab is the function to return the particle
# class by a property table.
#
# Each particle class has a reference to a property table. This property
# table is used to defined the data present in the particle.
#
# \param propTab        A pointer to a property table..
#
# \return a pointer to a particle class on successful, NULL otherwise.
#
# \see RpPrtStdPClassGet
RpPrtStdParticleClass *
def RpPrtStdPClassGetByPropTab(propTab):
    RpPrtStdParticleClass *pClass, *pClassHead, *pClassFound

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassGetByPropTab"))

    RWASSERT(propTab)

    pClassHead = rpPrtStdGlobals.prtClass

    pClass = pClassHead
    pClassFound = None

    if pClass != None:
        # Search the particle class list for an emitter with the same property
        # table.
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            if pClass.propTab == propTab:
                pClassFound = pClass
                break

            pClass = pClass.next
        while pClass != pClassHead:
            pass  # TODO(snake): port the rest of this

        RWRETURN(pClassFound)

# 

#
# \ingroup rpprtstd
# \ref RpPrtStdPClassStreamWrite is the function to stream out a particle class.
#
# The particles classes must be streamed out before any emitters. By default
# the emitter class is streamed out with each emitter.
# Using the function \ref RpPrtStdGlobalDataSetStreamEmbedded this behavior can be
# changed, allowing to stream all the class and other needed data to one stream
# and the emitter in another one.
#
# When the emitters are streamed in, if there is no emitter class streamed with
# it, it will search for any emitter class with the same identification number.
# If it fails, then the emitter will have a NULL emitter class.
#
# \param pClass        A pointer to the particle class.
# \param stream        A pointer to the output stream.
#
# \return a pointer to a particle class on success, NULL otherwise.
#
# \see RpPrtStdEClassStreamRead
# \see RpPrtStdEClassStreamWrite
# \see RpPrtStdEClassStreamGetSize
# \see RpPrtStdPClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassGet
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassStreamRead
# \see RpPrtStdPClassStreamGetSize
# \see RpPrtStdGlobalDataSetStreamEmbedded
# \see RpPrtStdGlobalDataGetStreamEmbedded
RpPrtStdParticleClass *
def RpPrtStdPClassStreamWrite(pClass, stream):
    size: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassStreamWrite"))

    RWASSERT(pClass)
    RWASSERT(stream)

    # Write header
    size = RpPrtStdPClassStreamGetSize(pClass)
    if not RwStreamWriteChunkHeader(stream, rwID_PRTSTDGLOBALDATA, size):
        RWRETURN(None)

    # Stream out the class ID
    RwStreamWriteInt32(stream, pClass.id, len(RwInt32))

    # Stream out the class's prop table ID
    RwStreamWriteInt32(stream, pClass.propTab.id, len(RwInt32))

    RWRETURN(pClass)


#
# \ingroup rpprtstd
# \ref RpPrtStdPClassStreamRead is the function to stream in a particle class.
#
# The particles classes must be streamed out before any emitters. By default
# the emitter class is streamed out with each emitter.
# Using the function \ref RpPrtStdGlobalDataSetStreamEmbedded this behavior can be
# changed, allowing to stream all the class and other needed data to one stream
# and the emitter in another one.
#
# When the emitters are streamed in, if there is no emitter class streamed with
# it, it will search for any emitter class with the same identification number.
# If it fails, then the emitter will have a NULL emitter class.
#
# The sequence to locate and read a particle class from a binary stream is
# as follows:
# \code
# RwStream *stream;
# RpPrtStdParticleClass *newParticleClass;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_PRTSTDGLOBALDATA, NULL, NULL) )
# {
# newParticleClass = RpPrtStdPClassStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream        A pointer to the input stream.
#
# \return a pointer to a particle class on success, NULL otherwise.
#
# \see RpPrtStdEClassStreamRead
# \see RpPrtStdEClassStreamWrite
# \see RpPrtStdEClassStreamGetSize
# \see RpPrtStdPClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassGet
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassStreamWrite
# \see RpPrtStdPClassStreamGetSize
# \see RpPrtStdGlobalDataSetStreamEmbedded
# \see RpPrtStdGlobalDataGetStreamEmbedded
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
# \see RpPrtStdPluginAttach
RpPrtStdParticleClass *
def RpPrtStdPClassStreamRead(stream):
    RwInt32 propTabID,pClassID
    pClass: "RpPrtStdParticleClass" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassStreamRead"))

    RWASSERT(stream)

    # Stream in the class ID
    RwStreamReadInt32(stream, pClassID, len(RwInt32))

    # Stream in the class's prop table ID
    RwStreamReadInt32(stream, propTabID, len(RwInt32))


    pClass = RpPrtStdPClassGet(pClassID)
    if None == pClass:
        # Create the new particle class.
        pClass = RpPrtStdPClassCreate()

        if pClass:
            RpPrtStdPClassSetPropTab(pClass, RpPrtStdPropTabGet(propTabID))

            RWASSERT(pClass.propTab)

            pClass.id = pClassID
            pClass.numCallback = 0
            pClass.callback = None

            # Call the setup callback.
            (rpPrtStdGlobals.prtClassSetupCallback)(pClass)
    else:
        pClass.refCount += 1

    RWRETURN(pClass)


#
# \ingroup rpprtstd
# \ref RpPrtStdPClassStreamGetSize is used to determine the size in bytes of
# the binary representation of a particle class. This value is used in the
# binary chunk header to indicate the size of the chunk. The size includes
# the size of the chunk header.
#
# \param pClass        A pointer to the particle class.
#
# \return Returns a \ref RwUInt32 value equal to the chunk size (in bytes)
# of the particle class.
#
# \see RpPrtStdEClassStreamRead
# \see RpPrtStdEClassStreamWrite
# \see RpPrtStdEClassStreamGetSize
# \see RpPrtStdPClassCreate
# \see RpPrtStdPClassDestroy
# \see RpPrtStdPClassGet
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassGetCallBack
# \see RpPrtStdPClassStreamWrite
# \see RpPrtStdPClassStreamGetSize
RwInt32
def RpPrtStdPClassStreamGetSize(__RWUNUSED__):
    size: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RpPrtStdPClassStreamGetSize"))

    RWASSERT(pClass)

    # Particle class ID, propTab ID
    size = 2 * len(RwInt32)

    RWRETURN(size)
