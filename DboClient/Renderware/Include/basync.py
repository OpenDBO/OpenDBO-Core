# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/basync.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/basync.c` (444 lines of C++)
by the OpenDBO Snake Migration Task Force.

Goku would have wanted this.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
# *
# Module  : basync.c                                                      *
# *
# Purpose : Syncing up the world                                          *
# *

#
# Includes

import stdlib  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from batypehf import *  # noqa: F403 (it is fine)

from bamatrix import *  # noqa: F403 (it is fine)
from baframe import *  # noqa: F403 (it is fine)
from bavector import *  # noqa: F403 (it is fine)

# 

from basync import *  # noqa: F403 (it is fine)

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

#
# Globals (across program)

#
# Local (static) Globals


#
# _rwFrameSyncHierarchyRecurse
#
# Syncs a frames hierarchy and objects attached (recursively)
#
# On entry   : Root frame of the hierarchy to sync, dirty
# On exit    :

void: "static" = None
def FrameSyncHierarchyRecurse(frame, flags):
    RWFUNCTION(RWSTRING("FrameSyncHierarchyRecurse"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe 코드 추가하지 않음. Local Function이며, 호출하는 곳에서 처리
    # 호출하는 함수 : FrameSyncHierarchy
    #@} DDonSS

    # NULL is a valid; termination condition
    while frame:
        accumflags = flags | rwObjectGetPrivateFlags(frame)

        RWASSERTISTYPE(frame, rwFRAME)

        if accumflags & rwFRAMEPRIVATESUBTREESYNCLTM:
            # Work out the new local transformation matrix
            RwMatrixMultiply(frame.ltm, frame.modelling, &((RwFrameGetParent(frame)).ltm))

        # If we got here, we always need to sync the objects
        if not rwLinkListEmpty(frame.objectList):
            RwLLLink *current, *end

            current = rwLinkListGetFirstLLLink(frame.objectList)
            end = rwLinkListGetTerminator(frame.objectList)
            while current != end:
                object: "RwObjectHasFrame" = None

                object = (RwObjectHasFrame *)
                rwLLLinkGetData(current, RwObjectHasFrame, lFrame)
                rwObjectHasFrameSync(object)
                current = rwLLLinkGetNext(current)

        # clear flag
        rwObjectSetPrivateFlags(frame, rwObjectGetPrivateFlags(frame) & ~(rwFRAMEPRIVATESUBTREESYNCLTM | rwFRAMEPRIVATESUBTREESYNCOBJ))

        # Depth first...
        # Child has dirty status including this frame,
        # sibling has dirty status of parent (parameter in)
        FrameSyncHierarchyRecurse(frame.child, accumflags)

        # tail recursion
        frame = frame.next

    RWRETURNVOID()

#
# _rwFrameSyncHierarchyRecurse
#
# Syncs a frames hierarchy and objects attached (recursively)
#
# On entry   : Root frame of the hierarchy to sync, dirty
# On exit    :

void: "static" = None
def FrameSyncHierarchyRecurseNoLTM(frame):
    RWFUNCTION(RWSTRING("FrameSyncHierarchyRecurseNoLTM"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe 코드 추가하지 않음. Local Function이며, 호출하는 곳에서 처리
    # 호출하는 함수 : FrameSyncHierarchy
    #@} DDonSS

    # NULL is a valid; termination condition
    while frame:
        RWASSERTISTYPE(frame, rwFRAME)
        RWASSERT(not (rwObjectGetPrivateFlags(frame) & rwFRAMEPRIVATESUBTREESYNCLTM))

        # If we got here, we always need to sync the objects
        if not rwLinkListEmpty(frame.objectList):
            RwLLLink *current, *end

            current = rwLinkListGetFirstLLLink(frame.objectList)
            end = rwLinkListGetTerminator(frame.objectList)
            while current != end:
                object: "RwObjectHasFrame" = None

                object = (RwObjectHasFrame *)
                rwLLLinkGetData(current, RwObjectHasFrame, lFrame)
                rwObjectHasFrameSync(object)
                current = rwLLLinkGetNext(current)

        # clear flag
        rwObjectSetPrivateFlags(frame, rwObjectGetPrivateFlags(frame) & ~(rwFRAMEPRIVATESUBTREESYNCOBJ))

        # Depth first...
        # Child has dirty status including this frame,
        # sibling has dirty status of parent (parameter in)
        FrameSyncHierarchyRecurseNoLTM(frame.child)

        # tail recursion
        frame = frame.next

    RWRETURNVOID()

#
# _rwFrameSyncHierachy
#
# Syncs a frames hierarchy and objects attached
#
# On entry   : Root frame of the hierarchy to sync
# On exit    :

void: "static" = None
def FrameSyncHierarchy(frame):
    oldFlags: "RwInt32" = None

    RWFUNCTION(RWSTRING("FrameSyncHierarchy"))
    RWASSERT(frame)
    RWASSERTISTYPE(frame, rwFRAME)
    RWASSERT(frame.root == frame)

    oldFlags = rwObjectGetPrivateFlags(frame)

    if oldFlags & rwFRAMEPRIVATEHIERARCHYSYNCLTM:
        if oldFlags & rwFRAMEPRIVATESUBTREESYNCLTM:
            # Root of hierarchy has no parent matrix - different from rest of hierarchy
            RwMatrixCopy(frame.ltm, frame.modelling)

        # Always handle objects in the world
        if not rwLinkListEmpty(frame.objectList):
            RwLLLink *current, *end

            current = rwLinkListGetFirstLLLink(frame.objectList)
            end = rwLinkListGetTerminator(frame.objectList)
            while current != end:
                object: "RwObjectHasFrame" = None

                object = (RwObjectHasFrame *)
                rwLLLinkGetData(current, RwObjectHasFrame, lFrame)
                rwObjectHasFrameSync(object)
                current = rwLLLinkGetNext(current)

        # Do the children
        FrameSyncHierarchyRecurse(frame.child, oldFlags & rwFRAMEPRIVATESUBTREESYNCLTM)
    else:
        # Always handle objects in the world
        if not rwLinkListEmpty(frame.objectList):
            RwLLLink *current, *end

            current = rwLinkListGetFirstLLLink(frame.objectList)
            end = rwLinkListGetTerminator(frame.objectList)
            while current != end:
                object: "RwObjectHasFrame" = None

                object = (RwObjectHasFrame *)
                rwLLLinkGetData(current, RwObjectHasFrame, lFrame)
                rwObjectHasFrameSync(object)
                current = rwLLLinkGetNext(current)

        # Do the children
        FrameSyncHierarchyRecurseNoLTM(frame.child)

    # clear flag
    rwObjectSetPrivateFlags(frame, oldFlags & ~(rwFRAMEPRIVATEHIERARCHYSYNCLTM | rwFRAMEPRIVATEHIERARCHYSYNCOBJ | rwFRAMEPRIVATESUBTREESYNCLTM | rwFRAMEPRIVATESUBTREESYNCOBJ))

    # All done
    RWRETURNVOID()

#
# _rwFrameSyncDirty
#
# Syncs all dirty frame hierarchies in the system.
#
# On entry   : None
# On exit    : TRUE on success

RwBool
_rwFrameSyncDirty(void)
    RwLLLink *cur, *end, *begin, *prev

    RWFUNCTION(RWSTRING("_rwFrameSyncDirty"))

    #@{ 20050513 DDonSS : Threadsafe
    # Frame Lock
    CS_FRAME_LOCK()
    #@} DDonSS

    cur = rwLinkListGetFirstLLLink(RWSRCGLOBAL(dirtyFrameList))
    end = rwLinkListGetTerminator(RWSRCGLOBAL(dirtyFrameList))

    #. 2006. 1. 17. Nonstopdj
    #. block infinite loop
    begin = cur

    while cur != end:
        RwFrame *rootFrame =
        rwLLLinkGetData(cur, RwFrame, inDirtyListLink)

        # Sync up the hierarchy
        FrameSyncHierarchy(rootFrame)

        # prev frame pointer save
        prev = cur

        # Onto the next
        cur = rwLLLinkGetNext(cur)

        # force loop break when pointer same first pointer or next pointer
        if cur == begin or cur == prev:
            break

    # We have dealt with them all -> everybody's happy !
    rwLinkListInitialize(RWSRCGLOBAL(dirtyFrameList))

    #@{ 20050513 DDonSS : Threadsafe
    # Frame Unlock
    CS_FRAME_UNLOCK()
    #@} DDonSS

    # All done
    RWRETURN(True)

#
# FrameSyncHierarchyLTMRecurse
#
# Syncs a frames local transformation matrix hierarchy but not objects
# positions (recursively)
#
# On entry   : Root frame of the hierarchy to sync, dirty
# On exit    :

void: "static" = None
def FrameSyncHierarchyLTMRecurse(frame, flags):
    RWFUNCTION(RWSTRING("FrameSyncHierarchyLTMRecurse"))

    #@{ 20050513 DDonSS : Threadsafe
    # Threadsafe 코드 추가하지 않음. Local Function이며, 호출하는 곳에서 처리
    # 호출하는 함수 : _rwFrameSyncHierarchyLTM
    #@} DDonSS

    # NULL is a valid; termination condition
    while frame:
        accumflags = flags | rwObjectGetPrivateFlags(frame)

        RWASSERTISTYPE(frame, rwFRAME)

        if accumflags & rwFRAMEPRIVATESUBTREESYNCLTM:
            # Work out the new local transformation matrix
            # 2006. 3. 10. Nonstopdj
            # validation check
            if &frame.ltm == None or frame.modelling == None or RwFrameGetParent(frame) == None or &((RwFrameGetParent(frame)).ltm) == None:
                RWRETURNVOID()

            RwMatrixMultiply(frame.ltm, frame.modelling, &((RwFrameGetParent(frame)).ltm))
            # clear flag
            rwObjectSetPrivateFlags(frame, rwObjectGetPrivateFlags(frame) & ~(rwFRAMEPRIVATESUBTREESYNCLTM))

        # Depth first
        # Child has dirty status including this frame,
        # sibling has dirty status of parent (parameter in)
        FrameSyncHierarchyLTMRecurse(frame.child, accumflags)

        # tail recursion
        frame = frame.next

    RWRETURNVOID()

#
# _rwFrameSyncHierachyLTM
#
# Syncs a frames hierarchy - but does not sync the objects attached to
# the frame (this will be performed later with the FrameSyncHierarchy function, presumably when the begin camera update is performed).
#
# On entry   : Root frame
# On exit    :

void
_rwFrameSyncHierarchyLTM(RwFrame * frame)
    oldFlags: "RwInt32" = None

    RWFUNCTION(RWSTRING("_rwFrameSyncHierarchyLTM"))
    RWASSERT(frame)
    RWASSERTISTYPE(frame, rwFRAME)
    RWASSERT(frame.root == frame)

    # 2006. 3. 6. Nonstopdj
    # change lock positon.

    oldFlags = rwObjectGetPrivateFlags(frame)

    if oldFlags & rwFRAMEPRIVATESUBTREESYNCLTM:
        # Root of hierarchy has no parent matrix - different from rest of hierarchy
        RwMatrixCopy(frame.ltm, frame.modelling)

    # Do the children
    FrameSyncHierarchyLTMRecurse(frame.child, oldFlags)

    # clear flag
    rwObjectSetPrivateFlags(frame, oldFlags & ~(rwFRAMEPRIVATEHIERARCHYSYNCLTM | rwFRAMEPRIVATESUBTREESYNCLTM))

    # All done
    RWRETURNVOID()

# #if defined (__MWERKS__)
# #if (defined(RWVERBOSE))
# #pragma message (__FILE__ "/" _SKY_EXPAND(__LINE__) ": __MWERKS__ == " _SKY_EXPAND(__MWERKS__))
# #endif /* (defined (__MWERKS__)) */
# #if (__option (global_optimizer))
# #pragma always_inline on
# #endif /* (__option (global_optimizer)) */
# #endif /*  defined (__MWERKS__) */
