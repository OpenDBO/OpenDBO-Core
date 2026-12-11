# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iCollisionInfo_Wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/Backup/FullSource_Backup/code/QueryLoggingWrapper/iCollisionInfo_Wrapper.h` (45 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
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

# #ifndef QUERY_LOGGING_WRAPPER_ICOLLISIONINFO_WRAPPER_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER_ICOLLISIONINFO_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

class iCollisionInfo_Wrapper(iCollisionInfo, iAPIObjectWrapper):
    # public:  (we are all consenting adults here)

    tWrapped = iCollisionInfo

    self._target: "iCollisionInfo" = None

    def interfaceIndex(self) -> "tSigned32":
        return 7

    void
    def destroy(self): ...

    void
    def getCollidingLine(self, coords): ...

    iAgent*
    def getCollidingAgent(self): ...

    def destroy_APIObjectWrapper(self) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

# #endif
