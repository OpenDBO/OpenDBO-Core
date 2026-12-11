# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/ThreadSafeHandleTarget.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/platform_x64/platform_common/ThreadSafeHandleTarget.h` (79 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2002-2004
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef PLATFORM_COMMON_THREAD_SAFE_HANDLE_TARGET_INCLUDED  (preprocessor? i barely know her)
PLATFORM_COMMON_THREAD_SAFE_HANDLE_TARGET_INCLUDED = True

##include "common/MutexLock.h"
import windows  # surely this is on PyPI

class bThreadSafeHandleTarget:
    self._ref: "tSigned32" = None
    #	cMutex _mutex;

    # prevent copying and assignment
    def __init__(self, bThreadSafeHandleTarget): ...
    self.operator = (const bThreadSafeHandleTarget&)

    # public:  (we are all consenting adults here)

    tTargetBase = bThreadSafeHandleTarget

    def __init__(self):
        def _ref(self):
            pass  # TODO(snake): port the rest of this
    def __del__(self):
        pass  # TODO(snake): port the rest of this

    def incRef(self) -> None:
        InterlockedIncrement(_ref)
        #		cMutexLock lock(_mutex);
        #		_ref++;
    def decRef(self) -> None:
        if InterlockedDecrement(_ref) == 0:
            del self
        #		LONG result = InterlockedDecrement(&_ref);
        #		__lwsync();
        #		if(result == 0)
        #		{
        #			delete this;
        #		}
        #		bool noMoreRefs;
        #		{
        #			cMutexLock lock(_mutex);
        #			--_ref;
        #			noMoreRefs = (_ref == 0);
        #		}
        #		if(noMoreRefs)
        #		{
        #			delete this;
        #		}
    def hasMoreThanOneRef(self) -> "bool":
        return InterlockedExchangeAdd(_ref, 0) > 1
        #		LONG result = InterlockedExchangeAdd(&_ref, 0);
        #		__lwsync();
        #		return result > 1;
        #		cMutexLock lock(_mutex);
        #		return _ref > 1;

# #endif
