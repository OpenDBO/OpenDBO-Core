# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AspectState_Vehicle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AspectState_Vehicle.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_ASPECT_STATE_VEHICLE__  (preprocessor? i barely know her)
__SERVER_BOT_ASPECT_STATE_VEHICLE__ = True

from AspectState import *  # noqa: F403 (it is fine)

class CAspectState_Vehicle(CAspectState):

    # public:  (we are all consenting adults here)
    def __init__(self, pParent): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def CopyAspectTo(self, pStateDetail) -> "int": ...
    def CopyAspectFrom(self, pStateDetail) -> None: ...



# #endif
