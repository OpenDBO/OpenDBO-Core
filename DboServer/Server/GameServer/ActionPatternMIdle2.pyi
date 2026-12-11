# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/ActionPatternMIdle2.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/ActionPatternMIdle2.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __SERVER_ACTIONPATTERN_MIDLE2__  (preprocessor? i barely know her)
__SERVER_ACTIONPATTERN_MIDLE2__ = True

from ActionPatternUnit import *  # noqa: F403 (it is fine)


class CActionPatternMIdle2(CActionPatternUnit):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pBot) -> "bool": ...



# #endif
