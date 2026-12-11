# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/AISNodeState_Comeback.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/AISNodeState_Comeback.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_AISONODE_STATE_COMEBACK__  (preprocessor? i barely know her)
__SERVER_AISONODE_STATE_COMEBACK__ = True


from AISNodeState import *  # noqa: F403 (it is fine)


class CAISNodeState_Comeback(CAISNodeState):

    # public:  (we are all consenting adults here)
    def __init__(self, lpszNodeName): ...
    def __del__(self): ...





# #endif
