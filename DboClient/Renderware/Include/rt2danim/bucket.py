# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rt2danim/bucket.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/rt2danim/bucket.c` (137 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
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
# Copyright (c) 2001 Criterion Software Ltd.

#
# *
# Module  :   bucket.c                                                    *
# *
# Purpose :   simple 2d animation maestro functionality                  *
# *

#
# Includes

import string  # surely this is on PyPI

from rwcore import *  # noqa: F403 (it is fine)
import rpdbgerr  # surely this is on PyPI
import rpcriter  # surely this is on PyPI
from rt2danim import *  # noqa: F403 (it is fine)

from maestro import *  # noqa: F403 (it is fine)
from bucket import *  # noqa: F403 (it is fine)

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
# Local functions

RwSList *
_rt2dByteBucketCreate(void)
    result: "RwSList" = None

    RWFUNCTION(RWSTRING("_rt2dByteBucketCreate"))

    result = _rwSListCreate(len(RwChar), rwID_2DANIM | rwMEMHINTDUR_EVENT)

    # Create a dummy entry to occupy position zero.
    # #if (0)  (preprocessor? i barely know her)
    if result:
        tmp: "RwChar" = None

        tmp = _rwSListGetNewEntry(result)
    # #endif /* (0) */

    RWRETURN(result)

RwBool
_rt2dByteBucketDestroy(RwSList * ByteBucket)
    RWFUNCTION(RWSTRING("_rt2dByteBucketDestroy"))

    RWASSERT(ByteBucket)

    _rwSListDestroy(ByteBucket)

    RWRETURN(True)

RwInt32
_rt2dByteBucketAddData(RwSList * ByteBucket, const void * data, RwInt32 length)
    newIdx: "RwInt32" = None
    newData: "RwChar" = None

    RWFUNCTION(RWSTRING("_rt2dByteBucketAddData"))

    RWASSERT(ByteBucket)
    RWASSERT(length > 0)

    newIdx = _rwSListGetNumEntries(ByteBucket)

    # Ask for a new data area.
    if (newData = _rwSListGetNewEntries(ByteBucket, length, rwID_2DANIM | rwMEMHINTDUR_EVENT)) == None:
        RWRETURN(-1)

    # Copy the data into the bit bucket.
    if data:
        memcpy(newData, data, length)

    RWRETURN(newIdx)

void *
_rt2dByteBucketGetDataByIndex(RwSList * ByteBucket, RwInt32 idx)
    newData: "RwChar" = None

    RWFUNCTION(RWSTRING("_rt2dByteBucketGetDataByIndex"))

    RWASSERT(ByteBucket)
    RWASSERT(idx < _rwSListGetNumEntries(ByteBucket))

    newData = _rwSListGetEntry(ByteBucket, idx)

    RWRETURN(newData)

#
# API functions
