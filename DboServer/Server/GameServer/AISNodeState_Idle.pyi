# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeState_Idle.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeState_Idle.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_STATE_IDLE__  (preprocessor? i barely know her)
__SERVER_AISONODE_STATE_IDLE__ = True


from AISNodeState import *  # noqa: F403 (it is fine)


class CAISNodeState_Idle(CAISNodeState):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszNodeName): ...
    def __del__(self): ...





# #endif
