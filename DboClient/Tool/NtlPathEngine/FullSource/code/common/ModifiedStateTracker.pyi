# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/common/ModifiedStateTracker.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/common/ModifiedStateTracker.h` (74 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2006
# PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef COMMON_MODIFIED_STATE_TRACKER_INCLUDED  (preprocessor? i barely know her)
COMMON_MODIFIED_STATE_TRACKER_INCLUDED = True

from common.interface.Assert import *  # noqa: F403 (it is fine)
from common.CLib.limits import *  # noqa: F403 (it is fine)

class cModifiedStateTracker:
    self._lastPublishedState: "tUnsigned32" = None
    self._modifiedSinceLastPublishedState: "bool" = None

    # prevent copying and assignment
    def __init__(self, cModifiedStateTracker): ...
    self.operator = (const cModifiedStateTracker&)

    def increment(self) -> None:
        # platform independant tUnsigned32 max is used in case this needs to be saved
        assertC(ULONG_MAX >= 0xffffffff)
        if _lastPublishedState == 0xffffffff:
            _lastPublishedState = 0
        else:
            _lastPublishedState += 1

    # public:  (we are all consenting adults here)

    def __init__(self):
        _lastPublishedState = 0
        _modifiedSinceLastPublishedState = False

    def notifyStateModified(self) -> None:
        _modifiedSinceLastPublishedState = True

    def getStateHandle(self) -> "tUnsigned32":
        if _modifiedSinceLastPublishedState:
            increment()
            _modifiedSinceLastPublishedState = False
        return _lastPublishedState

    def hasBeenModifiedSince(self, stateHandle) -> "bool":
        if _modifiedSinceLastPublishedState:
            return True
        return stateHandle == _lastPublishedState

# #endif
