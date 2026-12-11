# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AspectState_Kaioken.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AspectState_Kaioken.h` (20 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_BOT_ASPECT_STATE_KAIOKEN__  (preprocessor? i barely know her)
__SERVER_BOT_ASPECT_STATE_KAIOKEN__ = True

from AspectState import *  # noqa: F403 (it is fine)

class CAspectState_Kaioken(CAspectState):

    # public:  (we are all consenting adults here)
    def __init__(self, pParent): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...



# #endif
