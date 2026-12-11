# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/WPSNodeGamePrepare.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/WPSNodeGamePrepare.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_WPS_NODE_GAMEPREPARE__  (preprocessor? i barely know her)
__SERVER_WPS_NODE_GAMEPREPARE__ = True

from ControlScriptNodeState import *  # noqa: F403 (it is fine)


class CWPSNodeGamePrepare(CControlScriptNodeState):

    # public:  (we are all consenting adults here)
    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self) -> "bool":
        return True



# #endif
