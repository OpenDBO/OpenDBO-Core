# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/gstate.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/gstate.c` (187 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



#
#
# Functionality for 2D rendering
#
# Copyright (c) 1998 Criterion Software Ltd.

#
# *
# Module  :   gstate.c                                                    *
# *
# Purpose :   graphics state                                              *
# *

#
# Includes

from rwcore import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rpcriter  # surely this is on PyPI

from anim import *  # noqa: F403 (it is fine)
from button import *  # noqa: F403 (it is fine)
from maestro import *  # noqa: F403 (it is fine)
from strlabel import *  # noqa: F403 (it is fine)
from message import *  # noqa: F403 (it is fine)
from keyframe import *  # noqa: F403 (it is fine)
from props import *  # noqa: F403 (it is fine)
from cel import *  # noqa: F403 (it is fine)
from gstate import *  # noqa: F403 (it is fine)

from rt2d import *  # noqa: F403 (it is fine)


#
# Local Types

#
# Local (Static) Prototypes

#
# Local Defines

#
# Globals (across program)
Rt2dAnimGlobals: "Rt2dAnimGlobalVars" = None
_rt2dAnimOpenCalled = False

_rt2dAnimFListBlockSize = 20
_rt2dAnimFListPreallocBlocks = 1

#
# Local (static) Globals

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


# 

#
# \ingroup rt2danimsub
# \ref Rt2dAnimOpen
# is used to perform various initializations that are required
# before the 2D animation toolkit API can be used.
# \see Rt2dAnimClose
# \see Rt2dAnimSetFreeListCreateParams
void
def Rt2dAnimOpen():
    RWAPIFUNCTION(RWSTRING("Rt2dAnimOpen"))

    RwFreeListCreateAndPreallocateSpace(len(Rt2dAnim), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.animFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dButton), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.buttonFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dMaestro), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.maestroFreeList, rwID_2DMAESTRO | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dStringLabel), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.stringLabelFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dMessage), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.messageFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dMessageQueue), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.messageQueueFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dAnimObjectUpdate), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.animObjectUpdateFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dKeyFrameList), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.keyFrameListFreeList, rwID_2DKEYFRAME | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dAnimProps), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.animPropsFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dCelList), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.celListFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    RwFreeListCreateAndPreallocateSpace(len(Rt2dCel), _rt2dAnimFListBlockSize, len(RwUInt32), _rt2dAnimFListPreallocBlocks, Rt2dAnimGlobals.celFreeList, rwID_2DANIM | rwMEMHINTDUR_GLOBAL)

    _rt2dAnimOpenCalled = True

    RWRETURNVOID()

# 

#
# \ingroup rt2danimsub
# \ref Rt2dAnimClose
# is used to perform various clean-up operations that are
# required to close- down the 2D animation tools API. This function
# complements \ref Rt2dAnimOpen and should be used before closing down an
# application.
# \return None
#
# \see Rt2dAnimOpen
void
def Rt2dAnimClose():
    RWAPIFUNCTION(RWSTRING("Rt2dAnimClose"))

    RwFreeListDestroy(Rt2dAnimGlobals.animFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.buttonFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.maestroFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.stringLabelFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.messageFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.messageQueueFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.animObjectUpdateFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.keyFrameListFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.animPropsFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.celListFreeList)
    RwFreeListDestroy(Rt2dAnimGlobals.celFreeList)

    RWRETURNVOID()

#
# \ingroup rt2danimsub
# \ref Rt2dAnimSetFreeListCreateParams allows the developer to specify
# how many 2d animation objects to preallocate space for. This applies to all
# the 2d animations objects.
# Call before \ref RwEngineInit.
#
# \param blockSize  number of entries per freelist block.
# \param numBlocksToPrealloc  number of blocks to allocate on
# \ref RwFreeListCreateAndPreallocateSpace.
#
# \see RwFreeList
void
def Rt2dAnimSetFreeListCreateParams(blockSize, numBlocksToPrealloc):
    #
    # Can not use debugging macros since the debugger is not initialized before
    # RwEngineInit.
    # Do NOT comment out RWAPIFUNCTION as gnumake verify will not function
    # #if 0  (preprocessor? i barely know her)
    RWAPIFUNCTION(RWSTRING("Rt2dAnimSetFreeListCreateParams"))
    # #endif
    _rt2dAnimFListBlockSize = blockSize
    _rt2dAnimFListPreallocBlocks = numBlocksToPrealloc
    # #if 0
    RWRETURNVOID()
    # #endif
