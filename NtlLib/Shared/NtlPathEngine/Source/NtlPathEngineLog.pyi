# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathEngineLog.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathEngineLog.h` (23 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_PATHENGINE_LOG_H_  (preprocessor? i barely know her)
_NTL_PATHENGINE_LOG_H_ = True

from ...PathEngine.i_pathengine import *  # noqa: F403 (it is fine)

class CNtlPathEngineLog(iErrorHandler):
    # Constructions and Destructions
    # public:  (we are all consenting adults here)
    def __init__(self): ...

    # SingleTon
    def GetInstance(self) -> "CNtlPathEngineLog": ...

    # Error Handler
    def handle(self, pchErrorType, pchErrorString, attributes=0) -> "eAction": ...

    # Log
    def Log(self, pFormat, *args) -> None: ...


# #endif
