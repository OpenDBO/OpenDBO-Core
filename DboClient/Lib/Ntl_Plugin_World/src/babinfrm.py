# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/src/babinfrm.py

Python module, lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/src/babinfrm.c` (638 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Handling binary frame representations.
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# Includes

import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)
from baimmedi import *  # noqa: F403 (it is fine)

from babinary import *  # noqa: F403 (it is fine)
from batkreg import *  # noqa: F403 (it is fine)
from batkbin import *  # noqa: F403 (it is fine)

from babinfrm import *  # noqa: F403 (it is fine)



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

# Frame stream format
rwStreamFrame = struct _rwStreamFrame
@dataclass  # was a struct
class _rwStreamFrame:
    RwV3d right, up, at, pos
    self.parentIndex: "RwInt32" = None
    self.data: "RwUInt32" = None

rwStreamFrameList = struct _rwStreamFrameList
@dataclass  # was a struct
class _rwStreamFrameList:
    self.numFrames: "RwInt32" = None

#
# Local (Static) Prototypes

#
# Local Defines

# #ifndef _ORTHONORMAL_TOL
_ORTHONORMAL_TOL = ((RwReal)0.01)
# #endif /* _ORTHONORMAL_TOL */

#
# Globals (across program)

#
# Local (static) Globals
_rwFrameListDirtyListUpdate = True

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Frame Binary Format Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#
# \ingroup rwframe
# \ref RwFrameListSetAutoUpdate flags whether RwFrameListStreamRead should add frames
# to the dirtyList.  During Asyncronous reading this causes problems thus its better to
# disable adding to dirtyList during loading, and force a frame update on completion.
#
# \return Returns nothing
#
# \see RwFrameSetStreamAlwaysCallBack
# \see RwFrameRegisterPlugin
# \see RwFrameGetPluginOffset
# \see RwFrameValidatePlugins

void
def RwFrameListSetAutoUpdate(flag):
    RWAPIFUNCTION(RWSTRING("RwFrameListSetAutoUpdate"))

    _rwFrameListDirtyListUpdate = flag

    RWRETURNVOID()

#
# \ingroup rwframe
# \ref RwFrameRegisterPluginStream associates a set of binary
# stream functionality with a previously registered plugin.
#
# \param pluginID  The 32 bit unique ID for the plugin (used to identify binary chunks)
# \param readCB  The callback used when a chunk is read that is identified as being for
# this plugin.
# \param writeCB  The callback used when a chunk should be written out for this plugin
# \param getSizeCB  The callback used to determine the binary stream size required for this
# plugin (return negative to suppress chunk writing)
#
# \return Returns a value:
# \li positive : the byte offset within the frame of memory reserved for this plugin
# \li negative : on failure
#
# \see RwFrameSetStreamAlwaysCallBack
# \see RwFrameRegisterPlugin
# \see RwFrameGetPluginOffset
# \see RwFrameValidatePlugins

RwInt32
def RwFrameRegisterPluginStream(pluginID, readCB, writeCB, getSizeCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwFrameRegisterPluginStream"))
    RWASSERT(readCB)
    RWASSERT(writeCB)
    RWASSERT(getSizeCB)

    # Everything's cool, so pass it on

    plug = _rwPluginRegistryAddPluginStream(frameTKList, pluginID, readCB, writeCB, getSizeCB)

    RWRETURN(plug)

#
# \ingroup rwframe
# \ref RwFrameSetStreamAlwaysCallBack associates a binary
# stream callback with a previously registered frame plugin. This callback
# is called for all plugins after stream data reading has completed.
#
# \param pluginID  The 32 bit unique ID for the plugin (used to identify binary chunks)
# \param alwaysCB  The callback used when the object base and plugin data reading is complete.
#
# \return Returns an \ref RwInt32 equal to one of the following values:
# \li positive - Byte offset within the frame of memory reserved for this plugin
# \li negative - On failure
#
# \see RwFrameRegisterPluginStream
# \see RwFrameRegisterPlugin
# \see RwFrameGetPluginOffset
# \see RwFrameValidatePlugins

RwInt32
def RwFrameSetStreamAlwaysCallBack(pluginID, alwaysCB):
    plug: "RwInt32" = None

    RWAPIFUNCTION(RWSTRING("RwFrameSetStreamAlwaysCallBack"))
    RWASSERT(alwaysCB)

    # Everything's cool, so pass it on

    plug = _rwPluginRegistryAddPlgnStrmlwysCB( frameTKList, pluginID, alwaysCB)

    RWRETURN(plug)

#
# _rwFrameListMakeBreadthFirst (recursive)
#
# On entry   : Pointer to position in list reached
# : Frame to add from
# On exit    : TRUE on success

RwBool: "static" = None
breadthFirst(RwFrame *** frameListPos, RwFrame * frame)
    RWFUNCTION(RWSTRING("breadthFirst"))
    RWASSERT(frameListPos)
    RWASSERT(*frameListPos)

    if frame:
        RWASSERTISTYPE(frame, rwFRAME)

        # Put in current frame
        *(*frameListPos) = frame
        (*frameListPos)++

        # Process sibling first (breadth first)
        breadthFirst(frameListPos, frame.next)

        # Then process child
        breadthFirst(frameListPos, frame.child)

    RWRETURN(True)

RwBool: "static" = None
rwFrameListMakeBreadthFirst(RwFrame *** frameListPos, RwFrame * frame)
    RWFUNCTION(RWSTRING("rwFrameListMakeBreadthFirst"))
    RWASSERT(frameListPos)
    RWASSERT(*frameListPos)

    if frame:
        RWASSERTISTYPE(frame, rwFRAME)

        # Put in current frame
        *(*frameListPos) = frame
        (*frameListPos)++

        # Only process children for root frame
        breadthFirst(frameListPos, frame.child)

    RWRETURN(True)

#
# _rwFrameListInitialize
#
# On entry   : Frame list
# : Frame
# On exit    : Frame list pointer on success

rwFrameList *
_rwFrameListInitialize(rwFrameList * frameList, RwFrame * frame)
    numFrames: "RwInt32" = None
    fppFrames: "RwFrame" = None
    fppCur: "RwFrame" = None

    RWFUNCTION(RWSTRING("_rwFrameListInitialize"))
    RWASSERT(frameList)
    RWASSERT(frame)
    RWASSERTISTYPE(frame, rwFRAME)

    numFrames = RwFrameCount(frame)

    fppFrames = RwMalloc(len(RwFrame *) * numFrames, rwMEMHINTDUR_GLOBAL | rwID_FRAMELIST)
    if not fppFrames:
        RWERROR((E_RW_NOMEM, (len(RwFrame *) * numFrames)))
        RWRETURN(None)

    # Breadth first scan adding children
    fppCur = fppFrames
    rwFrameListMakeBreadthFirst(fppCur, frame)

    # Save off the pointer to the array
    frameList.numFrames = numFrames
    frameList.frames = fppFrames

    # Done
    RWRETURN(frameList)

#
# _rwFrameListFindFrame
#
# On entry   : Array of frameList
# : Frame to look for
# : Index
# On exit    : TRUE if found

RwBool
_rwFrameListFindFrame(const rwFrameList * frameList, const RwFrame * frame, RwInt32 * npIndex)
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwFrameListFindFrame"))
    RWASSERT(frameList)
    RWASSERT(frame)
    RWASSERTISTYPE(frame, rwFRAME)
    RWASSERT(npIndex)

    for i in range(0, frameList.numFrames):
        if frameList.frames[i] == frame:
            (*npIndex) = i
            RWRETURN(True)

    RWRETURN(False)

#
# _rwFrameListDeinitialize
#
# On entry   : Frame list
# On exit    : Frame list on success

rwFrameList *
_rwFrameListDeinitialize(rwFrameList * frameList)
    RWFUNCTION(RWSTRING("_rwFrameListDeinitialize"))
    RWASSERT(frameList)

    if frameList.numFrames:
        RwFree(frameList.frames)

    RWRETURN(frameList)

#
# __rwFrameListStreamGetSizeActual
#
# On entry   :
# On exit    : Size of Binary FrameList

RwUInt32: "static" = None
def FrameListStreamGetSizeActual(frameList):
    size: "RwUInt32" = None

    RWFUNCTION(RWSTRING("FrameListStreamGetSizeActual"))
    RWASSERT(frameList)

    size = len(rwStreamFrameList)
    size += frameList.numFrames * len(rwStreamFrame)

    RWRETURN(size)

#
# _rwFrameListStreamGetSize
#
# On entry   :
# On exit    : Size of Binary FrameList

RwUInt32
_rwFrameListStreamGetSize(const rwFrameList * frameList)
    size: "RwUInt32" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwFrameListStreamGetSize"))
    RWASSERT(frameList)

    # Size of frame list itself
    size = FrameListStreamGetSizeActual(frameList) + rwCHUNKHEADERSIZE

    # Add the size of the frame extension chunks for each frame in the list
    for i in range(0, frameList.numFrames):
        frame = frameList.frames[i]

        size += (_rwPluginRegistryGetSize(frameTKList, frame) + rwCHUNKHEADERSIZE)

    # Return the size
    RWRETURN(size)

#
# _rwFrameListStreamWrite
#
# On entry   : Stream to write to
# On exit    :
const rwFrameList *
_rwFrameListStreamWrite(const rwFrameList * frameList, RwStream * stream)
    fl: "rwStreamFrameList" = None
    i: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwFrameListStreamWrite"))
    RWASSERT(frameList)
    RWASSERT(stream)

    if not RwStreamWriteChunkHeader (stream, rwID_FRAMELIST, _rwFrameListStreamGetSize(frameList)):
        RWRETURN(None)

    # wrap structured data
    if not RwStreamWriteChunkHeader(stream, rwID_STRUCT, FrameListStreamGetSizeActual(frameList)):
        RWRETURN(None)

    # Fill it
    fl.numFrames = frameList.numFrames

    # Convert it
    RwMemLittleEndian32(fl, len(fl))

    # Write it
    if not RwStreamWrite(stream, fl, len(fl)):
        RWRETURN(None)

    # Now write off all the frames
    for i in range(0, frameList.numFrames):
        f: "rwStreamFrame" = None
        frame = frameList.frames[i]
        parent: "RwFrame" = None
        mat = RwFrameGetMatrix(frame)

        # Fill it
        f.right = *RwMatrixGetRight(mat)
        f.up = *RwMatrixGetUp(mat)
        f.at = *RwMatrixGetAt(mat)
        f.pos = *RwMatrixGetPos(mat)

        # Save off the parent too
        parent = RwFrameGetParent(frame)
        if parent:
            if not _rwFrameListFindFrame(frameList, parent, f.parentIndex):
                # Parent frame is not being streamed out so we can't link
                # it up on stream read.
                f.parentIndex = -1
        else:
            f.parentIndex = -1

        # Convert
        RwMemRealToFloat32(f.right, len(f.right))
        RwMemRealToFloat32(f.up, len(f.up))
        RwMemRealToFloat32(f.at, len(f.at))
        RwMemRealToFloat32(f.pos, len(f.pos))
        f.data = rwMatrixGetFlags(mat)
        RwMemLittleEndian32(f, len(f))

        # Write
        if not RwStreamWrite(stream, f, len(f)):
            RWRETURN(None)

    # Now write all the extension chunks (one for each frame)
    for i in range(0, frameList.numFrames):
        frame = frameList.frames[i]

        # Frame extension data
        if not _rwPluginRegistryWriteDataChunks(frameTKList, stream, frame):
            # Failed to write extension data
            RWRETURN(None)

    RWRETURN(frameList)

#
# _rwFrameListStreamRead
#
# On entry   : Stream to read from
# On exit    : FrameList created
rwFrameList *
_rwFrameListStreamRead(RwStream * stream, rwFrameList * frameList)
    fl: "rwStreamFrameList" = None
    i: "RwInt32" = None
    size: "RwUInt32" = None
    version: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rwFrameListStreamRead"))
    RWASSERT(stream)

    if not RwStreamFindChunk(stream, rwID_STRUCT, size, version):
        RWRETURN(None)

    if (version >= rwLIBRARYBASEVERSION) and (version <= rwLIBRARYCURRENTVERSION):
        # Read it
        if RwStreamRead(stream, fl, len(fl)) != len(fl):
            RWRETURN(None)

        # Convert it
        RwMemNative32(fl, len(fl))

        # a little dangerous  - should use ActualSize
        RWASSERT(size == (len(fl) + fl.numFrames * len(rwStreamFrame)))

        # Set up the frame list
        frameList.numFrames = fl.numFrames

        frameList.frames = RwMalloc(len(RwFrame *) * fl.numFrames, rwMEMHINTDUR_EVENT | rwID_FRAMELIST)

        if not frameList.frames:
            RWERROR((E_RW_NOMEM, (len(RwFrame *) * fl.numFrames)))
            RWRETURN(None)

        for i in range(0, fl.numFrames):
            f: "rwStreamFrame" = None
            frame: "RwFrame" = None
            mat: "RwMatrix" = None

            if RwStreamRead(stream, f, len(f)) != len(f):
                RwFree(frameList.frames)
                RWRETURN(None)
            RwMemNative32(f, len(f))
            RwMemFloat32ToReal(f.right, len(f.right))
            RwMemFloat32ToReal(f.up, len(f.up))
            RwMemFloat32ToReal(f.at, len(f.at))
            RwMemFloat32ToReal(f.pos, len(f.pos))

            # Create the frame
            frame = RwFrameCreate()

            if not frame:
                RwFree(frameList.frames)
                RWRETURN(None)

            mat = RwFrameGetMatrix(frame)
            *RwMatrixGetRight(mat) = f.right
            *RwMatrixGetUp(mat) = f.up
            *RwMatrixGetAt(mat) = f.at
            *RwMatrixGetPos(mat) = f.pos

            if rwMatrixIsOrthonormalPositive(mat, _ORTHONORMAL_TOL):
                rwMatrixSetFlags(mat, rwMatrixGetFlags(mat) & ~rwMATRIXINTERNALIDENTITY)
            else:
                rwMatrixSetFlags(mat, rwMatrixGetFlags(mat) & ~(rwMATRIXINTERNALIDENTITY | rwMATRIXTYPEORTHONORMAL))

            frameList.frames[i] = frame

            # Set the frame pointer
            if f.parentIndex >= 0:
                if _rwFrameListDirtyListUpdate:
                    RwFrameAddChild(frameList.frames[f.parentIndex], frame)
                else:
                    RwFrameAddChildNoUpdate(frameList.frames[f.parentIndex], frame)
    else:
        RWERROR((E_RW_BADVERSION))
        RWRETURN(None)

    for i in range(0, fl.numFrames):
        frame = frameList.frames[i]

        # Frame extension data
        if not _rwPluginRegistryReadDataChunks(frameTKList, stream, frame):
            RwFrameDestroyHierarchy(frameList.frames[0])
            RwFree(frameList.frames)
            RWRETURN(None)

        if (frame == RwFrameGetRoot(frame)) and (True == _rwFrameListDirtyListUpdate):
            RwFrameUpdateObjects(frame)

    RWRETURN(frameList)

# #if defined (__MWERKS__)
# #if (defined(RWVERBOSE))
# #pragma message (__FILE__ "/" _SKY_EXPAND(__LINE__) ": __MWERKS__ == " _SKY_EXPAND(__MWERKS__))
# #endif /* (defined (__MWERKS__)) */
# #if (__option (global_optimizer))
# #pragma always_inline on
# #endif /* (__option (global_optimizer)) */
# #endif /*  defined (__MWERKS__) */
