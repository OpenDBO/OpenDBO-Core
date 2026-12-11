# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/keyframe.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/keyframe.c` (2099 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# Functionality for 2D rendering
#
# Copyright (c) 2001 Criterion Software Ltd.

#
# *
# Module  :   keyframe.c                                                  *
# *
# Purpose :   Keyframe representation                                     *
# *

#
# Includes


import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import math  # surely this is on PyPI



from rwcore import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI

from keyframe import *  # noqa: F403 (it is fine)
from props import *  # noqa: F403 (it is fine)
from rt2d import *  # noqa: F403 (it is fine)
from rt2danim import *  # noqa: F403 (it is fine)
from gstate import *  # noqa: F403 (it is fine)

# -----------------20/08/2001 10:20 AJH -------------
# Is that really needed ??
# --------------------------------------------------
# #if defined (__MWERKS__)  (preprocessor? i barely know her)
# #if (defined(RWVERBOSE))
# #pragma message (__FILE__ "/" _SKY_EXPAND(__LINE__) ": __MWERKS__ == " _SKY_EXPAND(__MWERKS__))
# #endif /* (defined (__MWERKS__)) */
# #if (__option (global_optimizer))
# #pragma always_inline off
# #endif /* (__option (global_optimizer)) */
# #endif /*  defined (__MWERKS__) */

#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines
FILE_CURRENT_VERSION = 0x01
FILE_LAST_SUPPORTED_VERSION = 0x01

GJB_DEBUGx = True

#
# Local Macros
LockedKeyFrameIteratorMacro = (keyframe,
keyframeSetAction, \
transformAction, \
colorOffsAction, \
colorMultAction, \
showAction, \
morphAction) \
{ \
actionSet: "RwUInt8" = None
\
eKeyframeSet: "Rt2dKeyFrameSet" = None
\
\
actionSet = keyframe.data.unlocked
\
eKeyframeSet = actionSet; \
\
RWASSERT( actionSet ); \
\
while 0 == (eKeyframeSet.flag & Rt2dFrameIsLast):
    \
{ \
# call site  for each keyframeset
\
keyframeSetAction
\
# get action Set
\
actionSet += len(Rt2dKeyFrameSet); \
\
# Start processing command
\
if eKeyframeSet.flag & Rt2dFrameHasTransform:
    \
{ \
# call site  for each Rt2dKeyFrameTransform
\
transformAction
\
actionSet += len(Rt2dKeyFrameTransform); \
\
\
if eKeyframeSet.flag & Rt2dFrameHasColorOffs:
    \
{ \
# call site  for each Rt2dKeyFrameColoroffs
\
colorOffsAction
\
actionSet += len(Rt2dKeyFrameColor); \
\
\
if eKeyframeSet.flag & Rt2dFrameHasColorMult:
    \
{ \
# call site  for each Rt2dKeyFrameColorMult
\
colorMultAction
\
actionSet += len(Rt2dKeyFrameColor); \
\
\
if eKeyframeSet.flag & Rt2dFrameHasShow:
    \
{ \
# call site  for each Rt2dKeyFrameShow
\
showAction
\
actionSet += len(Rt2dKeyFrameShow); \
\
\
if eKeyframeSet.flag & Rt2dFrameHasMorph:
    \
{ \
# call site  for each Rt2dKeyFrameMorph
\
morphAction
\
actionSet += len(Rt2dKeyFrameMorph); \
\
\
eKeyframeSet = actionSet; \
\
\
\

#
# Globals (across program)

#
# Local (static) Globals

#
# Functions

#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateCreate creates an 'updater' for a 2d object that
# may contain several different kinds of 'update' actions. Rt2dAnimObjectUpdate
# may be stored for later application to a 2d object.
#
# \param object    Pointer to the object to which the update will be applied
#
# \return returns the new 'updater'
#
# \see Rt2dAnimObjectUpdateDestroy
# \see Rt2dAnimObjectUpdateClear
Rt2dAnimObjectUpdate *
def Rt2dAnimObjectUpdateCreate(object):
    Rt2dAnimObjectUpdate *update =
    RwFreeListAlloc(Rt2dAnimGlobals.animObjectUpdateFreeList, rwID_2DANIM | rwMEMHINTDUR_EVENT)
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateCreate"))
    RWASSERT(update)

    Rt2dAnimObjectUpdateClear(update)

    Rt2dAnimObjectUpdateSetObject(update,object)

    RWRETURN(update)

#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateDestroy
#
# \param update   Pointer to the update to be destroyed
#
# \return returns TRUE if the update was successfully destroyed, FALSE otherwise.
#
# \see Rt2dAnimObjectUpdateCreate
# \see Rt2dAnimObjectUpdateClear
RwBool
def Rt2dAnimObjectUpdateDestroy(update):
    result = False
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateDestroy"))
    RWASSERT(update)

    result = (None != update)
    RwFreeListFree(Rt2dAnimGlobals.animObjectUpdateFreeList, update)

    RWRETURN(result)


#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateClear clears any actions stored in the update.
#
# \param update   Pointer to the update to be used
#
# \return returns the update that was cleared
#
# \see Rt2dAnimObjectUpdateCreate
# \see Rt2dAnimObjectUpdateDestroy
Rt2dAnimObjectUpdate *
def Rt2dAnimObjectUpdateClear(update):
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateClear"))
    RWASSERT(update)

    update.hasSomething = False
    update.hasTransform = False
    update.hasColorOffs = False
    update.hasColorMult = False
    update.hasShow = False
    update.hasMorph = False

    RWRETURN(update)



#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateSetTransform sets a transform change in an update.
#
# \param update     Pointer to the update to be used
# \param transform  Pointer to the transform to be set
#
# \return returns the update with the new transform change in place
#
# \see Rt2dAnimObjectUpdateSetColorOffs
# \see Rt2dAnimObjectUpdateSetColorMult
# \see Rt2dAnimObjectUpdateSetShow
# \see Rt2dAnimObjectUpdateSetMorph
# \see Rt2dAnimObjectUpdateSetObject
Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetTransform(update, transform):
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateSetTransform"))
    RWASSERT(update)
    RWASSERT(transform)

    memcpy( update.transform, transform, len(Rt2dKeyFrameTransform))

    update.hasTransform = True
    update.hasSomething = True

    RWRETURN(update)

#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateSetColorOffs sets a color offset change in an update.
#
# \param update   Pointer to the update to be used
# \param color    Pointer to the color offset to be set
#
# \return returns the update with a new color offset change in place
#
# \see Rt2dAnimObjectUpdateSetTransform
# \see Rt2dAnimObjectUpdateSetColorMult
# \see Rt2dAnimObjectUpdateSetShow
# \see Rt2dAnimObjectUpdateSetMorph
# \see Rt2dAnimObjectUpdateSetObject
Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetColorOffs(update, color):
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateSetColorOffs"))
    RWASSERT(update)
    RWASSERT(color)

    memcpy( update.colorOffs, color, len(Rt2dKeyFrameColor))
    update.hasColorOffs = True
    update.hasSomething = True

    RWRETURN(update)

#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateSetColorMult sets a color multiplier change in an update.
#
# \param update   Pointer to the update to be used
# \param color    Pointer to the color multiplier to be set
#
# \return returns the update with the new color multiplier change in place
#
# \see Rt2dAnimObjectUpdateSetTransform
# \see Rt2dAnimObjectUpdateSetColorOffs
# \see Rt2dAnimObjectUpdateSetShow
# \see Rt2dAnimObjectUpdateSetMorph
# \see Rt2dAnimObjectUpdateSetObject
Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetColorMult(update, color):
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateSetColorMult"))
    RWASSERT(update)
    RWASSERT(color)

    memcpy( update.colorMult, color, len(Rt2dKeyFrameColor))
    update.hasColorMult = True
    update.hasSomething = True

    RWRETURN(update)

#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateSetShow sets a show/hide change together with a depth value
# in an update.
#
# \param update   Pointer to the update to be used
# \param show     Pointer to the show/depth change to be set
#
# \return returns the update with the new show/depth change in place
#
# \see Rt2dAnimObjectUpdateSetTransform
# \see Rt2dAnimObjectUpdateSetColorOffs
# \see Rt2dAnimObjectUpdateSetColorMult
# \see Rt2dAnimObjectUpdateSetMorph
# \see Rt2dAnimObjectUpdateSetObject
Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetShow(update, show):
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateSetShow"))
    RWASSERT(update)
    RWASSERT(show)

    memcpy( update.show, show, len(Rt2dKeyFrameShow))

    update.hasShow = True
    update.hasSomething = True

    RWRETURN(update)

#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateSetMorph sets a morph change in an update.
#
# \param update   Pointer to the update to be used
# \param morph    Pointer to the shape morph to be set
#
# \return returns the update with the new morph object change in place
#
# \see Rt2dAnimObjectUpdateSetTransform
# \see Rt2dAnimObjectUpdateSetColorOffs
# \see Rt2dAnimObjectUpdateSetColorMult
# \see Rt2dAnimObjectUpdateSetShow
# \see Rt2dAnimObjectUpdateSetMorph
# \see Rt2dAnimObjectUpdateSetObject
Rt2dAnimObjectUpdate*
def Rt2dAnimObjectUpdateSetMorph(update, morph):
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateSetMorph"))
    RWASSERT(update)
    RWASSERT(morph)

    memcpy( update.morph, morph, len(Rt2dKeyFrameMorph))
    update.hasMorph = True
    update.hasSomething = True

    RWRETURN(update)

#
# \ingroup rt2danimsub
# \ref Rt2dAnimObjectUpdateSetObject sets the object that is the target of the update.
#
# \param update   Pointer to the update to be used
# \param object   Pointer to the target object
#
# \return returns the update with the new target object
#
# \see Rt2dAnimObjectUpdateSetTransform
# \see Rt2dAnimObjectUpdateSetColorOffs
# \see Rt2dAnimObjectUpdateSetColorMult
# \see Rt2dAnimObjectUpdateSetShow
# \see Rt2dAnimObjectUpdateSetMorph
Rt2dAnimObjectUpdate *
def Rt2dAnimObjectUpdateSetObject(update, object):
    RWAPIFUNCTION(RWSTRING("Rt2dAnimObjectUpdateSetObject"))
    RWASSERT(update)

    update.object = object

    RWRETURN(update)


RwSList *
_rt2dKeyFrameListCreateLockedRep(Rt2dAnimProps *props)
    Rt2dAnimObjectUpdate *first, *finish, *current
    Rt2dObject **firstObject, **currentObject
    lockedRep: "RwSList" = None

    RWFUNCTION(RWSTRING("_rt2dKeyFrameListCreateLockedRep"))
    RWASSERT(props)

    # Create locked representation from 2D object maestroy
    lockedRep = rwSListCreate(len(Rt2dAnimObjectUpdate), rwID_2DANIM | rwMEMHINTDUR_EVENT)

    if rwSListGetNumEntries(props.directory):
        rwSListGetNewEntries(lockedRep, rwSListGetNumEntries(props.directory), rwID_2DANIM | rwMEMHINTDUR_EVENT)

        first = rwSListGetArray( lockedRep )
        finish = first + rwSListGetNumEntries( lockedRep )
        firstObject = rwSListGetArray(props.directory)

        current = first
        currentObject = firstObject
        while current!=finish:
            Rt2dAnimObjectUpdateClear(current)
            Rt2dAnimObjectUpdateSetObject(current, *currentObject)

            current += 1
            currentObject += 1

    RWRETURN( lockedRep )

#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListCreate creates a new list of keyframes in locked form
# in order that they may be changed.
#
# \param props   Pointer to the props that the keyframe will be applied to
#
# \return Returns the new list of keyframes.
#
# \see Rt2dKeyFrameListDestroy
Rt2dKeyFrameList *
def Rt2dKeyFrameListCreate(props):
    keyframeList: "Rt2dKeyFrameList" = None

    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListCreate"))
    RWASSERT(props)

    # Allocate basic keyframeList block
    keyframeList = RwFreeListAlloc(Rt2dAnimGlobals.keyFrameListFreeList, rwID_2DKEYFRAME | rwMEMHINTDUR_EVENT)
    RWASSERT(keyframeList)

    # Create empty locked representation from props
    keyframeList.isLocked = True
    keyframeList.data.locked=_rt2dKeyFrameListCreateLockedRep(props)

    RWRETURN( keyframeList )

# 
#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListDestroy destroys a list of keyframes
#
# \param keyframeList  Pointer to the keyframeList to destroy
#
# \return Returns TRUE if the list of keyframes was destroyed successfully, FALSE otherwise.
#
# \see Rt2dKeyFrameListCreate
RwBool
def Rt2dKeyFrameListDestroy(keyframeList):
    result: "RwBool" = None
    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListDestroy"))

    # NULL path is valid
    result = (None != keyframeList)
    if result:
        if keyframeList.isLocked:
            rwSListDestroy(keyframeList.data.locked)
        else:
            RwFree(keyframeList.data.unlocked)

        # Free keyframeList itself
        RwFreeListFree(Rt2dAnimGlobals.keyFrameListFreeList, keyframeList)

    RWRETURN( result )


# 
#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListLock locks a list of keyframes so that they may be
# edited
#
# \param keyframeList  Pointer to the keyframe list to be locked
# \param props         Pointer to the props that the list applies to
#
# \return Returns the locked list of keyframes.
#
# \see Rt2dKeyFrameListUnlock
Rt2dKeyFrameList *
def Rt2dKeyFrameListLock(keyframeList, props):
    locked: "RwSList" = None
    currentUpdate: "Rt2dAnimObjectUpdate" = None
    eTransform: "Rt2dKeyFrameTransform" = None
    eColorMult: "Rt2dKeyFrameColor" = None
    eColorOffs: "Rt2dKeyFrameColor" = None
    eShow: "Rt2dKeyFrameShow" = None
    eMorph: "Rt2dKeyFrameMorph" = None

    updateIndex: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListLock"))
    RWASSERT( keyframeList )

    # Only convert to locked rep if not already locked
    if not keyframeList.isLocked:
        locked = _rt2dKeyFrameListCreateLockedRep(props)

        if None == keyframeList.data.unlocked:
            RWRETURN(None)

        lockKeyFrameAction = True
        {updateIndex = eKeyframeSet.objectIdx
        \
        currentUpdate = (Rt2dAnimObjectUpdate *) \
        _rwSListGetEntry(locked, updateIndex); \
        Rt2dAnimObjectUpdateClear(currentUpdate); \
        Rt2dAnimObjectUpdateSetObject(currentUpdate, \ _rt2dAnimPropsGet2dObjectByIndex(props,updateIndex));}

        lockTransformAction = True
        {eTransform = actionSet; \
        Rt2dAnimObjectUpdateSetTransform(currentUpdate, eTransform);}

        lockColorOffsAction = True
        {eColorOffs = actionSet; \
        Rt2dAnimObjectUpdateSetColorOffs(currentUpdate, eColorOffs); \
        currentUpdate.colorOffs.color.red = \
        currentUpdate.colorOffs.color.red * (1.0/255.0); \
        currentUpdate.colorOffs.color.green = \
        currentUpdate.colorOffs.color.green * (1.0/255.0); \
        currentUpdate.colorOffs.color.blue = \
        currentUpdate.colorOffs.color.blue * (1.0/255.0); \
        currentUpdate.colorOffs.color.alpha = \
        currentUpdate.colorOffs.color.alpha * (1.0/255.0); \


    lockColorMultAction = True
    {eColorMult = actionSet; \
    Rt2dAnimObjectUpdateSetColorMult(currentUpdate, eColorMult);}

    lockShowAction = True
    {eShow = actionSet; \
    Rt2dAnimObjectUpdateSetShow(currentUpdate, eShow);}

    lockMorphAction = True
    {eMorph = actionSet; \
    Rt2dAnimObjectUpdateSetMorph(currentUpdate, eMorph); \
    currentUpdate.morph.source = \
    _rt2dAnimPropsGet2dObjectByIndex( \ props,currentUpdate.morph.source); \
    currentUpdate.morph.destination = \
    _rt2dAnimPropsGet2dObjectByIndex( \ props,currentUpdate.morph.destination);}


    LockedKeyFrameIteratorMacro(keyframeList, lockKeyFrameAction, lockTransformAction, lockColorOffsAction, lockColorMultAction, lockShowAction, lockMorphAction)

    RwFree(keyframeList.data.unlocked)

    # And store
    keyframeList.data.locked = locked
    keyframeList.isLocked = True

    RWRETURN( keyframeList )


def RWRETURN(NULL): ...
# 

#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListUnlock unlocks a list of keyframes in order that they
# may be changed
#
# \param keyframeList    Pointer to the keyframe list to be unlocked
# \param props           Pointer to the props that the keyframe list will
# be applied to
#
# \return Returns the unlocked list of keyframes
#
# \see Rt2dKeyFrameListLock
Rt2dKeyFrameList *
def Rt2dKeyFrameListUnlock(keyframeList, props):
    unlocked: "RwUInt8" = None
    size = 0
    activeFrames = 0
    Rt2dAnimObjectUpdate *current, *first, *end
    actionSet: "RwUInt8" = None
    eTransform: "Rt2dKeyFrameTransform" = None
    eColorOffs: "Rt2dKeyFrameColor" = None
    eColorMult: "Rt2dKeyFrameColor" = None
    eShow: "Rt2dKeyFrameShow" = None
    eMorph: "Rt2dKeyFrameMorph" = None
    eKeyFrameSet: "Rt2dKeyFrameSet" = None

    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListUnlock"))
    RWASSERT( keyframeList )

    # Only convert to unlocked rep if locked
    if keyframeList.isLocked:

        first = (Rt2dAnimObjectUpdate *)
        rwSListGetArray(keyframeList.data.locked)
        end = first + rwSListGetNumEntries(keyframeList.data.locked)

        # Work out size for unlocked rep
        current = first
        while current != end:
            if current.hasSomething:
                activeFrames += 1
                # Header
                size += len(Rt2dKeyFrameSet)

                # Transform
                if current.hasTransform:
                    size += len(Rt2dKeyFrameTransform)

                # Color
                if current.hasColorOffs:
                    size += len(Rt2dKeyFrameColor)

                # Color
                if current.hasColorMult:
                    size += len(Rt2dKeyFrameColor)

                # Show/hide
                if current.hasShow:
                    size += len(Rt2dKeyFrameShow)
                # Morph
                if current.hasMorph:
                    size += len(Rt2dKeyFrameMorph)

            current += 1

        size += len(Rt2dKeyFrameSet); /* End frame */

        # Allocate space for unlocked rep
        unlocked = RwMalloc(size, rwID_2DANIM | rwMEMHINTDUR_EVENT)
        memset(unlocked,0,size)

        # Convert unlocked rep
        current = first
        actionSet = unlocked
        while current != end:
            # Create command
            if current.hasSomething:
                eKeyFrameSet = actionSet
                eKeyFrameSet.flag =
                (current.hasTransform ? Rt2dFrameHasTransform : 0) |
                (current.hasColorOffs ? Rt2dFrameHasColorOffs : 0) |
                (current.hasColorMult ? Rt2dFrameHasColorMult : 0) |
                (current.hasShow ? Rt2dFrameHasShow : 0) |
                (current.hasMorph ? Rt2dFrameHasMorph : 0)

                # Should made into an idx using the props
                eKeyFrameSet.objectIdx =
                _rt2dAnimPropsGetIndexBy2dObject(props,current.object)

                # Advance past command header
                actionSet += len(Rt2dKeyFrameSet)

                # Individual actions
                if current.hasTransform:
                    eTransform = actionSet

                    memcpy(eTransform, current.transform, len(Rt2dKeyFrameTransform))

                    actionSet+=len(Rt2dKeyFrameTransform)

                if current.hasColorOffs:
                    eColorOffs = actionSet

                    memcpy(eColorOffs, current.colorOffs, len(Rt2dKeyFrameColor))

                    eColorOffs.color.red =
                    current.colorOffs.color.red * (255.0)
                    eColorOffs.color.green =
                    current.colorOffs.color.green * (255.0)
                    eColorOffs.color.blue =
                    current.colorOffs.color.blue * (255.0)
                    eColorOffs.color.alpha =
                    current.colorOffs.color.alpha * (255.0)

                    actionSet+=len(Rt2dKeyFrameColor)

                if current.hasColorMult:
                    eColorMult = actionSet

                    memcpy(eColorMult, current.colorMult, len(Rt2dKeyFrameColor))

                    actionSet+=len(Rt2dKeyFrameColor)

                if current.hasShow:
                    eShow = actionSet

                    memcpy(eShow,current.show,len(Rt2dKeyFrameShow))

                    actionSet+=len(Rt2dKeyFrameShow)

                if current.hasMorph:
                    eMorph = actionSet

                    memcpy(eMorph, current.morph, len(Rt2dKeyFrameMorph))
                    eMorph.source = ( ( _rt2dAnimPropsGetIndexBy2dObject( props, eMorph.source) ) )

                    eMorph.destination = ( ( _rt2dAnimPropsGetIndexBy2dObject( props, eMorph.destination) ) )

                    actionSet+=len(Rt2dKeyFrameMorph)


            # Next command
            current += 1

        eKeyFrameSet = actionSet
        eKeyFrameSet.flag = Rt2dFrameIsLast


        # Trash locked rep
        rwSListDestroy(keyframeList.data.locked)

        # And store
        keyframeList.data.unlocked = unlocked
        keyframeList.isLocked = False

        RWRETURN( keyframeList )

    RWRETURN(None )

#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListAddUpdateObject adds a set of updates on a particular
# object to a keyframe list. The keyframe list must be locked first.
#
# \param keyframeList    Pointer to the keyframe list to use
# \param update          Pointer to the update object that contains the changes
# to be applied
#
# \return Returns the keyframe list the set of updates was added to if successful,
# NULL otherwise.
#
# \see Rt2dKeyFrameListLock
Rt2dKeyFrameList*
def Rt2dKeyFrameListAddUpdateObject(keyframeList, update):
    updateList: "Rt2dAnimObjectUpdate" = None
    RwInt32 updateCount,i

    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListAddUpdateObject"))
    RWASSERT( keyframeList )
    RWASSERT( keyframeList.isLocked )
    RWASSERT( update )

    updateList = (Rt2dAnimObjectUpdate *)
    rwSListGetArray( keyframeList.data.locked )
    updateCount = rwSListGetNumEntries( keyframeList.data.locked )

    for i in range(0, updateCount):
        if update.object == updateList.object:
            memcpy(updateList,update,len(Rt2dAnimObjectUpdate))
            RWRETURN( keyframeList )

        updateList += 1


    RWRETURN(None)

# Streaming
# 
RwUInt32: "static" = None
rt2dKeyFrameSetStreamGetSize(Rt2dKeyFrameSet *keyframeSet __RWUNUSED__)
    size: "RwUInt32" = None
    RWFUNCTION(RWSTRING("rt2dKeyFrameSetStreamGetSize"))
    RWASSERT(keyframeSet)

    size = len(RwInt32)*2

    RWRETURN(size)

RwUInt32: "static" = None
rt2dKeyFrameTransformStreamGetSize(Rt2dKeyFrameTransform *transform)
    size: "RwUInt32" = None
    RWFUNCTION(RWSTRING("rt2dKeyFrameTransformStreamGetSize"))
    RWASSERT(transform)

    size = RwMatrixStreamGetSize(transform.matrix)

    RWRETURN(size)

RwUInt32: "static" = None
rt2dKeyFrameColorStreamGetSize(Rt2dKeyFrameColor *color __RWUNUSED__)
    size: "RwUInt32" = None
    RWFUNCTION(RWSTRING("rt2dKeyFrameColorStreamGetSize"))
    RWASSERT(color)

    size = len(RwRGBAReal)

    RWRETURN(size)

RwUInt32: "static" = None
rt2dKeyFrameShowStreamGetSize(Rt2dKeyFrameShow *show __RWUNUSED__)
    size: "RwUInt32" = None
    RWFUNCTION(RWSTRING("rt2dKeyFrameShowStreamGetSize"))
    RWASSERT(show)

    size = len(RwInt32)*2

    RWRETURN(size)

RwUInt32: "static" = None
rt2dKeyFrameMorphStreamGetSize(Rt2dKeyFrameMorph *morph __RWUNUSED__)
    size: "RwUInt32" = None
    RWFUNCTION(RWSTRING("rt2dKeyFrameMorphStreamGetSize"))
    RWASSERT(morph)

    size = len(RwInt32)*2
    size += len(RwReal)

    RWRETURN(size)

# 
static Rt2dKeyFrameSet *
rt2dKeyFrameSetStreamWrite(Rt2dKeyFrameSet *keyframeSet, RwStream *stream)
    keyframeSetInfo = [None] * 2  # was RwInt32[2]

    RWFUNCTION(RWSTRING("rt2dKeyFrameSetStreamWrite"))
    RWASSERT(keyframeSet)
    RWASSERT(stream)

    keyframeSetInfo[0] = keyframeSet.flag
    keyframeSetInfo[1] = keyframeSet.objectIdx

    RwMemLittleEndian32(keyframeSetInfo, len(keyframeSetInfo))

    if not RwStreamWrite(stream, keyframeSetInfo, len(keyframeSetInfo)):
        RWRETURN(None)

    RWRETURN(keyframeSet)

static Rt2dKeyFrameTransform *
rt2dKeyFrameTransformStreamWrite(Rt2dKeyFrameTransform *transform, RwStream *stream)
    RWFUNCTION(RWSTRING("rt2dKeyFrameTransformStreamWrite"))
    RWASSERT(transform)
    RWASSERT(stream)

    if not RwMatrixStreamWrite(transform.matrix, stream):
        RWRETURN(None)

    RWRETURN(transform)

static Rt2dKeyFrameColor *
rt2dKeyFrameColorStreamWrite(Rt2dKeyFrameColor *color, RwStream *stream)
    colors = [None] * 4  # was RwReal[4]

    RWFUNCTION(RWSTRING("rt2dKeyFrameColorStreamWrite"))
    RWASSERT(color)
    RWASSERT(stream)

    colors[0] = color.color.red
    colors[1] = color.color.green
    colors[2] = color.color.blue
    colors[3] = color.color.alpha

    RwMemRealToFloat32(colors, len(colors))
    RwMemLittleEndian32(colors, len(colors))

    if not RwStreamWrite(stream, colors, len(colors)):
        RWRETURN(None)

    RWRETURN(color)

static Rt2dKeyFrameShow *
rt2dKeyFrameShowStreamWrite(Rt2dKeyFrameShow *show, RwStream *stream)
    showinf = [None] * 2  # was RwInt32[2]

    RWFUNCTION(RWSTRING("rt2dKeyFrameShowStreamWrite"))
    RWASSERT(show)
    RWASSERT(stream)

    showinf[0] = show.show ? 1 : 0
    showinf[1] = show.depth

    RwMemLittleEndian32(showinf, len(showinf))

    if not RwStreamWrite(stream, showinf, len(showinf)):
        RWRETURN(None)

    RWRETURN(show)

static Rt2dKeyFrameMorph *
rt2dKeyFrameMorphStreamWrite(Rt2dKeyFrameMorph *morph, RwStream *stream)
    smorph: "Rt2dKeyFrameMorph" = None

    RWFUNCTION(RWSTRING("rt2dKeyFrameMorphStreamWrite"))
    RWASSERT(morph)
    RWASSERT(stream)

    smorph = *morph

    RwMemRealToFloat32(smorph.alpha, len(smorph))

    RwMemLittleEndian32(smorph, len(smorph) )

    if not RwStreamWrite(stream, smorph, len(smorph)):
        RWRETURN(None)

    RWRETURN(morph)

# 
static Rt2dKeyFrameSet *
rt2dKeyFrameSetStreamReadTo(Rt2dKeyFrameSet *keyframeSet, RwStream *stream)
    keyframeSetInfo = [None] * 2  # was RwInt32[2]

    RWFUNCTION(RWSTRING("rt2dKeyFrameSetStreamReadTo"))
    RWASSERT(keyframeSet)
    RWASSERT(stream)

    if RwStreamRead(stream, keyframeSetInfo, len(keyframeSetInfo)) != len(keyframeSetInfo):
        RWRETURN(None)

    RwMemNative32(keyframeSetInfo, len(keyframeSetInfo))

    keyframeSet.flag = keyframeSetInfo[0]
    keyframeSet.objectIdx = keyframeSetInfo[1]

    RWRETURN(keyframeSet)

static Rt2dKeyFrameTransform *
rt2dKeyFrameTransformStreamReadTo(Rt2dKeyFrameTransform *transform, RwStream *stream)
    RWFUNCTION(RWSTRING("rt2dKeyFrameTransformStreamReadTo"))
    RWASSERT(transform)
    RWASSERT(stream)

    if not RwStreamFindChunk(stream, rwID_MATRIX, None, None):
        RWRETURN(None)

    if not RwMatrixStreamRead(stream, transform.matrix):
        RWRETURN(None)

    RWRETURN(transform)

static Rt2dKeyFrameColor *
rt2dKeyFrameColorStreamReadTo(Rt2dKeyFrameColor *color, RwStream *stream)
    colors = [None] * 4  # was RwReal[4]

    RWFUNCTION(RWSTRING("rt2dKeyFrameColorStreamReadTo"))
    RWASSERT(color)
    RWASSERT(stream)

    if RwStreamRead(stream, colors, len(colors)) != len(colors):
        RWRETURN(None)

    RwMemNative32(colors, len(colors))
    RwMemFloat32ToReal(colors, len(colors))

    color.color.red = colors[0]
    color.color.green = colors[1]
    color.color.blue = colors[2]
    color.color.alpha = colors[3]

    RWRETURN(color)

static Rt2dKeyFrameShow *
rt2dKeyFrameShowStreamReadTo(Rt2dKeyFrameShow *show, RwStream *stream)
    showinf = [None] * 2  # was RwInt32[2]

    RWFUNCTION(RWSTRING("rt2dKeyFrameShowStreamReadTo"))
    RWASSERT(show)
    RWASSERT(stream)

    if RwStreamRead(stream, showinf, len(showinf)) != len(showinf):
        RWRETURN(None)

    RwMemNative32(showinf, len(showinf))

    show.show = showinf[0] ? True : False
    show.depth = showinf[1]

    RWRETURN(show)

static Rt2dKeyFrameMorph *
rt2dKeyFrameMorphStreamReadTo(Rt2dKeyFrameMorph *morph, RwStream *stream)
    smorph: "Rt2dKeyFrameMorph" = None

    RWFUNCTION(RWSTRING("rt2dKeyFrameMorphStreamReadTo"))
    RWASSERT(morph)
    RWASSERT(stream)

    if RwStreamRead(stream, smorph, len(smorph)) != len(smorph):
        RWRETURN(None)

    RwMemNative32(smorph, len(smorph) )
    RwMemFloat32ToReal(smorph.alpha, len(smorph))

    *morph = smorph

    RWRETURN(morph)


# 
RwUInt32: "static" = None
rt2dKeyFrameListStreamGetSize(Rt2dKeyFrameList *keyframeList)
    size = 0

    RWFUNCTION(RWSTRING("rt2dKeyFrameListStreamGetSize"))
    RWASSERT( keyframeList )
    RWASSERT( False == keyframeList.isLocked )

    SGSKeyFrameAction = True
    size += rt2dKeyFrameSetStreamGetSize(eKeyframeSet)

    SGSTransformAction = True
    size += rt2dKeyFrameTransformStreamGetSize( \ actionSet)

    SGSColorOffsAction = True
    size += rt2dKeyFrameColorStreamGetSize( \ actionSet)

    SGSColorMultAction = True
    size += rt2dKeyFrameColorStreamGetSize( \ actionSet)

    SGSShowAction = True
    size += rt2dKeyFrameShowStreamGetSize( \ actionSet)

    SGSMorphAction = True
    size += rt2dKeyFrameMorphStreamGetSize( \ actionSet)


    LockedKeyFrameIteratorMacro(keyframeList, SGSKeyFrameAction, SGSTransformAction, SGSColorOffsAction, SGSColorMultAction, SGSShowAction, SGSMorphAction)

    RWRETURN(size)

# 
RwUInt32: "static" = None
rt2dKeyFrameListGetNumKeyFrames(Rt2dKeyFrameList *keyframeList)
    count = 0

    RWFUNCTION(RWSTRING("rt2dKeyFrameListGetNumKeyFrames"))
    RWASSERT( keyframeList )
    RWASSERT( False == keyframeList.isLocked )

    GNFKeyFrameAction = True
    count += 1

    GNFTransformAction = True

    GNFColorOffsAction = True

    GNFColorMultAction = True

    GNFShowAction = True

    GNFMorphAction = True


    LockedKeyFrameIteratorMacro(keyframeList, GNFKeyFrameAction, GNFTransformAction, GNFColorOffsAction, GNFColorMultAction, GNFShowAction, GNFMorphAction)
    RWRETURN(count)
# 

#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListStreamGetSize is used to determine the size in bytes of
# the binary representation of a keyframe list. This value is used in the
# binary chunk header to indicate the size of the chunk. The size includes
# the size of the chunk header.
#
# \param keyframeList   Pointer to a list of keyframes
#
# \return Returns a \ref RwUInt32 value equal to the chunk size (in bytes)
# of the shape.
#
# \see Rt2dKeyFrameListStreamRead
# \see Rt2dKeyFrameListStreamWrite
RwUInt32
def Rt2dKeyFrameListStreamGetSize(keyframeList):
    size: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListStreamGetSize"))
    RWASSERT( keyframeList )
    RWASSERT( False == keyframeList.isLocked )

    size = rwCHUNKHEADERSIZE

    # header
    size += len(_rt2dStreamKeyFrameList)

    # KeyFrames
    size += rt2dKeyFrameListStreamGetSize(keyframeList)

    RWRETURN( size )
# 

#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListStreamWrite is used to write the specified keyframe
# list to the given binary stream. Note that the stream will have been
# opened prior to this function call.
#
# \param keyframeList   Pointer to the keyframe list to stream.
# \param stream         Pointer to the stream to write to.
#
# \return Returns a pointer to the keyframe list if successful, NULL otherwise.
#
# \see Rt2dKeyFrameListStreamRead
# \see Rt2dKeyFrameListStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
Rt2dKeyFrameList *
def Rt2dKeyFrameListStreamWrite(keyframeList, stream):
    size: "RwInt32" = None

    skeyframeList: "_rt2dStreamKeyFrameList" = None
    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListStreamWrite"))
    RWASSERT( keyframeList )
    RWASSERT( stream )
    RWASSERT( False == keyframeList.isLocked )


    # Writing header
    size = Rt2dKeyFrameListStreamGetSize(keyframeList)

    if not RwStreamWriteChunkHeader(stream, rwID_2DKEYFRAME, size):
        RWRETURN(None)

    skeyframeList.version = FILE_CURRENT_VERSION
    skeyframeList.time = keyframeList.time
    skeyframeList.keyframeCount = rt2dKeyFrameListGetNumKeyFrames(keyframeList)

    RwMemRealToFloat32(skeyframeList.time, len(skeyframeList.time))
    RwMemLittleEndian32(skeyframeList, len(skeyframeList))

    if not RwStreamWrite(stream, skeyframeList, len(skeyframeList)):
        RWRETURN(None)

    SWKeyFrameAction = True
    if not rt2dKeyFrameSetStreamWrite(eKeyframeSet, stream):
        \
    { \
    RWRETURN(None); \

SWTransformAction = True
if not rt2dKeyFrameTransformStreamWrite( \ actionSet, stream):
    \
{ \
RWRETURN(None); \

SWColorOffsAction = True
if not rt2dKeyFrameColorStreamWrite( \ actionSet, stream):
    \
{ \
RWRETURN(None); \

SWColorMultAction = True
if not rt2dKeyFrameColorStreamWrite( \ actionSet, stream):
    \
{ \
RWRETURN(None); \

SWShowAction = True
if not rt2dKeyFrameShowStreamWrite( \ actionSet, stream):
    \
{ \
RWRETURN(None); \

SWMorphAction = True
if not rt2dKeyFrameMorphStreamWrite( \ actionSet, stream):
    \
{ \
RWRETURN(None); \


def LockedKeyFrameIteratorMacro(keyframeList, arg1, arg2, arg3, arg4, arg5, arg6): ...

def RWRETURN(keyframeList): ...

Rt2dKeyFrameList *
_rt2dKeyFrameListStreamReadTo(RwStream *stream, Rt2dKeyFrameList *keyframeList)
    skeyframeList: "_rt2dStreamKeyFrameList" = None
    size: "RwInt32" = None
    keyframeTmp = None
    aKeyframeSet: "Rt2dKeyFrameSet" = None
    i: "RwInt32" = None
    actionSet = None
    unlocked = None
    eKeyFrameSet: "Rt2dKeyFrameSet" = None
    eTransform: "Rt2dKeyFrameTransform" = None
    eColorOffs: "Rt2dKeyFrameColor" = None
    eColorMult: "Rt2dKeyFrameColor" = None
    eShow: "Rt2dKeyFrameShow" = None
    eMorph: "Rt2dKeyFrameMorph" = None


    RWFUNCTION(RWSTRING("_rt2dKeyFrameListStreamReadTo"))
    RWASSERT( keyframeList )
    RWASSERT( stream )

    # Read header
    if RwStreamRead(stream, skeyframeList, len(skeyframeList)) != len(skeyframeList):
        RWRETURN(None)

    RwMemNative32(skeyframeList, len(skeyframeList))
    RwMemFloat32ToReal(skeyframeList.time, len(skeyframeList.time))

    RWASSERT(skeyframeList.version >= FILE_LAST_SUPPORTED_VERSION and skeyframeList.version <=FILE_CURRENT_VERSION )

    keyframeList.time = skeyframeList.time

    size = 0

    if skeyframeList.keyframeCount:
        # use Rt2dAnimObjectUpdate as it's easier to handle : the global size is
        # not known yet

        keyframeTmp = (Rt2dAnimObjectUpdate *)
        RwMalloc(len(Rt2dAnimObjectUpdate) *skeyframeList.keyframeCount, rwID_2DANIM | rwMEMHINTDUR_FUNCTION)
        if None == keyframeTmp:
            RWRETURN(None)

        for i in range(0, skeyframeList.keyframeCount):
            if not rt2dKeyFrameSetStreamReadTo(aKeyframeSet, stream):
                RwFree(keyframeTmp)
                RWRETURN(None)

            # Header
            size += len(Rt2dKeyFrameSet)

            keyframeTmp[i].object = aKeyframeSet.objectIdx
            keyframeTmp[i].hasSomething = True
            keyframeTmp[i].hasTransform = False
            keyframeTmp[i].hasColorOffs = False
            keyframeTmp[i].hasColorMult = False
            keyframeTmp[i].hasShow = False
            keyframeTmp[i].hasMorph = False

            if aKeyframeSet.flag & Rt2dFrameHasTransform:
                if not rt2dKeyFrameTransformStreamReadTo( keyframeTmp[i].transform, stream):
                    RwFree(keyframeTmp)
                    RWRETURN(None)

                keyframeTmp[i].hasTransform = True

                # Transform
                size += len(Rt2dKeyFrameTransform)

            if aKeyframeSet.flag & Rt2dFrameHasColorOffs:
                if not rt2dKeyFrameColorStreamReadTo( keyframeTmp[i].colorOffs, stream):
                    RwFree(keyframeTmp)
                    RWRETURN(None)

                keyframeTmp[i].hasColorOffs = True

                # Color
                size += len(Rt2dKeyFrameColor)

            if aKeyframeSet.flag & Rt2dFrameHasColorMult:
                if not rt2dKeyFrameColorStreamReadTo( keyframeTmp[i].colorMult, stream):
                    RwFree(keyframeTmp)
                    RWRETURN(None)

                keyframeTmp[i].hasColorMult = True

                # Color
                size += len(Rt2dKeyFrameColor)


            if aKeyframeSet.flag & Rt2dFrameHasShow:
                if not rt2dKeyFrameShowStreamReadTo( keyframeTmp[i].show, stream):
                    RwFree(keyframeTmp)
                    RWRETURN(None)

                keyframeTmp[i].hasShow = True

                # Show/hide
                size += len(Rt2dKeyFrameShow)

            if aKeyframeSet.flag & Rt2dFrameHasMorph:
                if not rt2dKeyFrameMorphStreamReadTo( keyframeTmp[i].morph, stream):
                    RwFree(keyframeTmp)
                    RWRETURN(None)

                keyframeTmp[i].hasMorph = True
                # Morph
                size += len(Rt2dKeyFrameMorph)


    size += len(Rt2dKeyFrameSet); /* End frame */

    # Allocate the final unlocked frame
    unlocked = RwMalloc(size, rwID_2DANIM | rwMEMHINTDUR_EVENT)
    actionSet = unlocked
    # convert to a real unlocked representation
    for i in range(0, skeyframeList.keyframeCount):
        # Create command
        RWASSERT(True == keyframeTmp[i].hasSomething)

        eKeyFrameSet = actionSet

        eKeyFrameSet.flag =
        (keyframeTmp[i].hasTransform ? Rt2dFrameHasTransform : 0) |
        (keyframeTmp[i].hasColorOffs ? Rt2dFrameHasColorOffs : 0) |
        (keyframeTmp[i].hasColorMult ? Rt2dFrameHasColorMult : 0) |
        (keyframeTmp[i].hasShow ? Rt2dFrameHasShow : 0) |
        (keyframeTmp[i].hasMorph ? Rt2dFrameHasMorph : 0)

        # Should made into an idx using the props
        eKeyFrameSet.objectIdx = keyframeTmp[i].object

        # Advance past command header
        actionSet += len(Rt2dKeyFrameSet)

        # Individual actions
        if keyframeTmp[i].hasTransform:
            eTransform = actionSet

            memcpy(eTransform, keyframeTmp[i].transform, len(Rt2dKeyFrameTransform))

            actionSet+=len(Rt2dKeyFrameTransform)

        if keyframeTmp[i].hasColorOffs:
            eColorOffs = actionSet

            memcpy(eColorOffs, keyframeTmp[i].colorOffs, len(Rt2dKeyFrameColor))

            actionSet+=len(Rt2dKeyFrameColor)

        if keyframeTmp[i].hasColorMult:
            eColorMult = actionSet

            memcpy(eColorMult, keyframeTmp[i].colorMult, len(Rt2dKeyFrameColor))

            actionSet+=len(Rt2dKeyFrameColor)

        if keyframeTmp[i].hasShow:
            eShow = actionSet

            memcpy(eShow,keyframeTmp[i].show,len(Rt2dKeyFrameShow))

            actionSet+=len(Rt2dKeyFrameShow)

        if keyframeTmp[i].hasMorph:
            eMorph = actionSet

            memcpy(eMorph, keyframeTmp[i].morph, len(Rt2dKeyFrameMorph))

            actionSet+=len(Rt2dKeyFrameMorph)


    eKeyFrameSet = actionSet

    eKeyFrameSet.flag = Rt2dFrameIsLast

    keyframeList.isLocked = False
    keyframeList.data.unlocked = unlocked

    if keyframeTmp:
        RwFree(keyframeTmp)

    RWRETURN(keyframeList)

# 

#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListStreamRead reads a keyframe from a binary stream.
# Note that prior to this function call a binary keyframe chunk must be found
# in the stream using the \ref RwStreamFindChunk API function.
#
# The sequence to locate and read a keyframe from a binary stream is
# as follows:
# \code
# RwStream *stream;
# Rt2dKeyFrameList *newKeyFrame;
#
# stream = RwStreamOpen(rwSTREAMFILENAME, rwSTREAMREAD, "mybinary.xxx");
# if( stream )
# {
# if( RwStreamFindChunk(stream, rwID_2DKEYFRAME, NULL, NULL) )
# {
# newKeyFrame = Rt2dKeyFrameListStreamRead(stream);
# }
#
# RwStreamClose(stream, NULL);
# }
# \endcode
#
# \param stream   Pointer to the stream the keyframe list will be read from
#
# \return Returns a pointer to the keyframe list if successful, NULL otherwise.
#
# \see Rt2dKeyFrameListStreamWrite
# \see Rt2dKeyFrameListStreamGetSize
# \see RwStreamOpen
# \see RwStreamClose
# \see RwStreamFindChunk
#
Rt2dKeyFrameList *
def Rt2dKeyFrameListStreamRead(stream):
    keyframeList: "Rt2dKeyFrameList" = None

    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListStreamRead"))
    RWASSERT( stream )

    # Allocate basic keyframe block
    keyframeList = RwFreeListAlloc(Rt2dAnimGlobals.keyFrameListFreeList, rwID_2DKEYFRAME | rwMEMHINTDUR_EVENT)
    RWASSERT(keyframeList)
    keyframeList = _rt2dKeyFrameListStreamReadTo(stream, keyframeList)

    RWRETURN( keyframeList )


# 
# keyframe update/apply

#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListAdvance caches a keyframe list against the
# provided props ready for later application to the 2d object managed by the
# props. The intent of this function is to allow fast paging through keyframe
# lists, keeping note of which changes need to be applied without actually
# applying them. To apply the changes, the \ref Rt2dKeyFrameListApply
# function must be called.
#
# \param keyframeList    Pointer to the keyframe list to use
# \param props           Pointer to the props that the keyframe list will be applied to
#
# \return Returns the keyframe list that was advanced past.
#
# \see Rt2dKeyFrameListApply
Rt2dKeyFrameList *
def Rt2dKeyFrameListAdvance(keyframeList, props):
    currentUpdate: "Rt2dAnimObjectUpdate" = None
    updateIndex: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListAdvance"))
    RWASSERT( keyframeList )
    RWASSERT( props )
    RWASSERT( not keyframeList.isLocked )
    RWASSERT( keyframeList.data.unlocked )

    # Write the updates that occurred in keyframe into props
    AdvKeyFrameAction = True
    updateIndex = eKeyframeSet.objectIdx
    \
    currentUpdate = (Rt2dAnimObjectUpdate*) \
    (rwSListGetEntry(props.sceneCurrentState, updateIndex))

    AdvTransformAction = True
    Rt2dAnimObjectUpdateSetTransform(currentUpdate, \ (actionSet))

    AdvColorOffsAction = True
    Rt2dAnimObjectUpdateSetColorOffs(currentUpdate, \ (actionSet))

    AdvColorMultAction = True
    Rt2dAnimObjectUpdateSetColorMult(currentUpdate, \ (actionSet))

    AdvShowAction = True
    Rt2dAnimObjectUpdateSetShow(currentUpdate, \ (actionSet))

    AdvMorphAction = True
    Rt2dAnimObjectUpdateSetMorph(currentUpdate, \ (actionSet)); \
    currentUpdate.morph.source = \
    _rt2dAnimPropsGet2dObjectByIndex( \ props,currentUpdate.morph.source); \
    currentUpdate.morph.destination = \
    _rt2dAnimPropsGet2dObjectByIndex( \ props,currentUpdate.morph.destination)


    LockedKeyFrameIteratorMacro(keyframeList, AdvKeyFrameAction, AdvTransformAction, AdvColorOffsAction, AdvColorMultAction, AdvShowAction, AdvMorphAction)


    RWRETURN( keyframeList )

# 
static Rt2dAnimObjectUpdate *
rt2dAnimApplyTransform(Rt2dAnimObjectUpdate *update, Rt2dKeyFrameTransform *action, RwReal alpha __RWUNUSED__)
    RwV3d *oPos, *dPos, *sPos
    RwV3d *oRight, *dRight, *sRight
    RwV3d *oUp, *dUp, *sUp

    RWFUNCTION(RWSTRING("rt2dAnimApplyTransform"))
    RWASSERT(update)

    # interpolation directly modify the object

    oPos = RwMatrixGetPos(update.object.MTM)
    dPos = RwMatrixGetPos(action.matrix)
    sPos = RwMatrixGetPos(update.transform.matrix )

    RwV3dSub( oPos, dPos, sPos )
    RwV3dScale(oPos, oPos, alpha)
    RwV3dAdd(oPos, oPos, sPos)

    oRight = RwMatrixGetRight(update.object.MTM)
    dRight = RwMatrixGetRight(action.matrix)
    sRight = RwMatrixGetRight(update.transform.matrix )

    RwV3dSub( oRight, dRight, sRight )
    RwV3dScale(oRight, oRight, alpha)
    RwV3dAdd(oRight, oRight, sRight)

    oUp = RwMatrixGetUp(update.object.MTM)
    dUp = RwMatrixGetUp(action.matrix)
    sUp = RwMatrixGetUp(update.transform.matrix )

    RwV3dSub( oUp, dUp, sUp )
    RwV3dScale(oUp, oUp, alpha)
    RwV3dAdd(oUp, oUp, sUp)

    # AJH:
    # This is a mighty hack : we'de rather use an interpolator
    # see good toolkit RtSlerp
    # Do not know...

    RwMatrixUpdate(update.object.MTM)
    Rt2dObjectMTMChanged(update.object)

    update.hasTransform = False

    RWRETURN(update)

static Rt2dAnimObjectUpdate *
rt2dAnimApplyColorOffs(Rt2dAnimObjectUpdate *update, Rt2dKeyFrameColor *action, RwReal alpha )
    RWFUNCTION(RWSTRING("rt2dAnimApplyColorOffs"))
    RWASSERT(update)


    # interpolation directly modify the object

    update.object.colorOffs.red
    = (update.colorOffs.color.red + (action.color.red - update.colorOffs.color.red)*alpha )*255.0

    update.object.colorOffs.green
    = (update.colorOffs.color.green + (action.color.green - update.colorOffs.color.green)*alpha )*255.0

    update.object.colorOffs.blue
    = (update.colorOffs.color.blue + (action.color.blue - update.colorOffs.color.blue)*alpha )*255.0

    update.object.colorOffs.alpha
    = (update.colorOffs.color.alpha + (action.color.alpha - update.colorOffs.color.alpha)*alpha )*255.0

    update.object.flag |= Rt2dObjectDirtyColor

    update.hasColorOffs = False

    RWRETURN(update)

static Rt2dAnimObjectUpdate *
rt2dAnimApplyColorMult(Rt2dAnimObjectUpdate *update, Rt2dKeyFrameColor *action, RwReal alpha)
    RWFUNCTION(RWSTRING("rt2dAnimApplyColorMult"))
    RWASSERT(update)


    # interpolation directly modify the object

    update.object.colorMult.red
    = update.colorMult.color.red + ( action.color.red - update.colorMult.color.red)*alpha

    update.object.colorMult.green
    = update.colorMult.color.green + ( action.color.green - update.colorMult.color.green)*alpha

    update.object.colorMult.blue
    = update.colorMult.color.blue + ( action.color.blue - update.colorMult.color.blue)*alpha

    update.object.colorMult.alpha
    = update.colorMult.color.alpha + ( action.color.alpha - update.colorMult.color.alpha)*alpha

    update.object.flag |= Rt2dObjectDirtyColor

    update.hasColorMult = False

    RWRETURN(update)

static Rt2dAnimObjectUpdate *
rt2dAnimApplyMorph(Rt2dAnimObjectUpdate *update, Rt2dKeyFrameMorph *action __RWUNUSED__, /* temporarily unused */ RwReal alpha __RWUNUSED__, /* temporarily unused */ Rt2dAnimProps *props __RWUNUSED__)
    # #if 0
    dAlpha = update.morph.alpha + ( action.alpha - update.morph.alpha)*alpha
    # #endif
    RWFUNCTION(RWSTRING("rt2dAnimApplyMorph"))
    RWASSERT(update)

    # #if 0
    Rt2dShapeMorph(update.object, update.morph.source, update.morph.destination, dAlpha)
    # #endif
    update.hasMorph = False

    RWRETURN(update)


void: "static" = None
rt2dObjectModify(Rt2dAnimProps *props)
    RwInt32 objectCount,i
    updates: "Rt2dAnimObjectUpdate" = None

    RWFUNCTION(RWSTRING("rt2dObjectModify"))
    RWASSERT( props )

    objectCount = rwSListGetNumEntries(props.sceneCurrentState)
    updates = rwSListGetArray(props.sceneCurrentState)

    while True:  # was: for(i=0;i<objectCount;i++,updates++)  TODO(snake): figure out what this loop does
        if True == updates.hasSomething:
            # Transform
            if updates.hasTransform:
                Rt2dObjectSetMTM(updates.object, updates.transform.matrix)
                updates.hasTransform = False


            # Color
            if updates.hasColorOffs:
                Rt2dObjectSetColorOffset(updates.object, updates.colorOffs.color)

                updates.hasColorOffs = False

            # Color
            if updates.hasColorMult:
                Rt2dObjectSetColorMultiplier(updates.object, updates.colorMult.color)

                updates.hasColorMult = False

            # Show/hide
            if updates.hasShow:
                if updates.object.depth != updates.show.depth:
                    Rt2dObjectSetDepth(updates.object, updates.show.depth)
                    Rt2dSceneSetDepthDirty(props.scene)

                Rt2dObjectSetVisible(updates.object, updates.show.show)

                # #ifdef GJB_DEBUG
                RWMESSAGE((RWSTRING("    ShowObject %d"), updates.object - Rt2dSceneGetChildByIndex(props.scene, 0)))
                # #endif

                # #ifdef GJB_DEBUG
                RWMESSAGE((RWSTRING("    ShowObject %d"), updates.object - Rt2dSceneGetChildByIndex(props.scene, 0)))
                # #endif

                updates.hasShow = False

            # Morph
            if updates.hasMorph:
                if None != updates.morph.source:
                    /* First call verification */
                    # AJH:
                    # #if 0
                    Rt2dShapeMorph(updates.object, updates.morph.source, updates.morph.destination, updates.morph.alpha)
                    # #endif
                    updates.hasMorph = False

            updates.hasSomething = False


    RWRETURNVOID()

#
# \ingroup rt2danimsub
# \ref Rt2dKeyFrameListApply applies a set of changes to the provided props.
# The set of changes is interpolated between the last set of cached changes
# and the supplied keyframe list. The alpha value ranges between 0.0 and 1.0,
# and controls the blending between the cached changes and the supplied
# keyframe.
#
# \param keyframeList    Pointer to the keyframe list use
# \param props           Pointer to the props that the keyframe list will be applied to
# \param alpha           Interpolation value between 0.0 and 1.0
#
# \return Returns the keyframe list that was updated.
#
# \see Rt2dKeyFrameListAdvance
Rt2dKeyFrameList *
def Rt2dKeyFrameListApply(keyframeList, props, alpha):
    currentUpdate: "Rt2dAnimObjectUpdate" = None
    eKeyframeSet: "Rt2dKeyFrameSet" = None
    actionSet: "RwUInt8" = None
    updateIndex: "RwUInt32" = None

    RWAPIFUNCTION(RWSTRING("Rt2dKeyFrameListApply"))
    RWASSERT( keyframeList )
    RWASSERT( props )

    if alpha > 0.0 and alpha < 1.0:

        actionSet = keyframeList.data.unlocked
        eKeyframeSet = actionSet

        RWASSERT( actionSet )

        KAKeyFrameAction = True
        updateIndex = eKeyframeSet.objectIdx
        \
        currentUpdate = (Rt2dAnimObjectUpdate*) \
        (rwSListGetEntry(props.sceneCurrentState, updateIndex))

        KATransformAction = True
        rt2dAnimApplyTransform(currentUpdate, \ (actionSet), \ alpha)

        KAColorOffsAction = True
        rt2dAnimApplyColorOffs(currentUpdate, \ (actionSet), \ alpha)

        KAColorMultAction = True
        rt2dAnimApplyColorMult(currentUpdate, \ (actionSet), \ alpha)

        # No interpolation for Show keyframes
        KAShowAction = True

        KAMorphAction = True
        rt2dAnimApplyMorph(currentUpdate, \ (actionSet), \ alpha, \ props)

        LockedKeyFrameIteratorMacro(keyframeList, KAKeyFrameAction, KATransformAction, KAColorOffsAction, KAColorMultAction, KAShowAction, KAMorphAction)

    rt2dObjectModify(props)

    RWRETURN( keyframeList )


# #if defined (__MWERKS__)
# #if (defined(RWVERBOSE))
# #pragma message (__FILE__ "/" _SKY_EXPAND(__LINE__) ": __MWERKS__ == " _SKY_EXPAND(__MWERKS__))
# #endif /* (defined (__MWERKS__)) */
# #if (__option (global_optimizer))
# #pragma always_inline on
# #endif /* (__option (global_optimizer)) */
# #endif /*  defined (__MWERKS__) */
