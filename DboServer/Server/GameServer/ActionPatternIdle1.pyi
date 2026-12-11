# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPatternIdle1.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ActionPatternIdle1.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Segfaults have been replaced with AttributeError, which is friendlier.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_ACTIONPATTERN_IDLE1__  (preprocessor? i barely know her)
__SERVER_ACTIONPATTERN_IDLE1__ = True

from ActionPatternUnit import *  # noqa: F403 (it is fine)


class CActionPatternIdle1(CActionPatternUnit):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pBot) -> "bool": ...



# #endif
