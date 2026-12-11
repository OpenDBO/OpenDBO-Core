# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AspectState_PureMajin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AspectState_PureMajin.h` (24 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_ASPECT_STATE_PUREMAJIN__  (preprocessor? i barely know her)
__SERVER_BOT_ASPECT_STATE_PUREMAJIN__ = True

from AspectState import *  # noqa: F403 (it is fine)

class CAspectState_PureMajin(CAspectState):

    # public:  (we are all consenting adults here)
    def __init__(self, pParent): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnEnter(self) -> None: ...
    def OnExit(self) -> None: ...

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...




# #endif
