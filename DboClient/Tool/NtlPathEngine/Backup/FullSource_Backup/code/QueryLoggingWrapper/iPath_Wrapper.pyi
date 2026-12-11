# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iPath_Wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iPath_Wrapper.h` (63 lines of C++)
by the OpenDBO Snake Migration Task Force.

Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
Tested on Python 3.13. Untested on Python 3.13.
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

# #ifndef QUERY_LOGGING_WRAPPER_IPATH_WRAPPER_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER_IPATH_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

class iPath_Wrapper(iPath, iAPIObjectWrapper):
    # public:  (we are all consenting adults here)

    tWrapped = iPath

    self._target: "iPath" = None

    def interfaceIndex(self) -> "tSigned32":
        return 6

    void
    def destroy(self): ...

    tSigned32
    def size(self): ...

    cPosition
    def position(self, pointIndex): ...

    tSigned32
    def connectionIndex(self, segmentIndex): ...

    const cPosition*
    def getPositionArray(self): ...

    const tSigned32*
    def getConnectionIndexArray(self): ...

    tUnsigned32
    def getLength(self): ...

    iCollisionInfo*
    def advanceAlong(self, shape, distance, context, precisionX, precisionY): ...

    void
    def renderOnGround(self, originX, originY, callBack): ...

    def destroy_APIObjectWrapper(self) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

# #endif
