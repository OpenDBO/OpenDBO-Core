# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeGameBegin.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeGameBegin.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSNODEGAME_BEGIN__  (preprocessor? i barely know her)
__SERVER_TQSNODEGAME_BEGIN__ = True


from ControlScriptNodeState import *  # noqa: F403 (it is fine)


class CTQSNodeGameBegin(CControlScriptNodeState):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool":
        return True



# #endif
