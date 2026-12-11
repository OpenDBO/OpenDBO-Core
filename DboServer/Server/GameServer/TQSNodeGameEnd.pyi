# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/TQSNodeGameEnd.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/TQSNodeGameEnd.h` (21 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_TQSNODEGAME_END__  (preprocessor? i barely know her)
__SERVER_TQSNODEGAME_END__ = True


from ControlScriptNodeState import *  # noqa: F403 (it is fine)


class CTQSNodeGameEnd(CControlScriptNodeState):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    def Create(self) -> "bool":
        return True



# #endif
