# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/code/QueryLoggingWrapper/iQueryCallBack_Wrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/code/QueryLoggingWrapper/iQueryCallBack_Wrapper.h` (42 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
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

# #ifndef QUERY_LOGGING_WRAPPER_IQUERYCALLBACK_WRAPPER_INCLUDED  (preprocessor? i barely know her)
QUERY_LOGGING_WRAPPER_IQUERYCALLBACK_WRAPPER_INCLUDED = True

from i_pathengine import *  # noqa: F403 (it is fine)
from iAPIObjectWrapper import *  # noqa: F403 (it is fine)

class iQueryCallBack_Wrapper(iQueryCallBack, iAPIObjectWrapper):
    # public:  (we are all consenting adults here)

    tWrapped = iQueryCallBack

    self._target: "iQueryCallBack" = None

    def interfaceIndex(self) -> "tSigned32":
        return 9

    tSigned32
    def desiredCallBackFrequency(self): ...

    bool
    def abort(self): ...

    def destroy_APIObjectWrapper(self) -> None: ...

    def __operator__64_65_6c_65_74_65__(self, p) -> None:
        .operator delete(p)

# #endif
