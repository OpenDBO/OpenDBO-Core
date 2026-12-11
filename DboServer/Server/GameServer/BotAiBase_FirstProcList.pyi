# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiBase_FirstProcList.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiBase_FirstProcList.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTBASEFIRSTPROCLIST_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTBASEFIRSTPROCLIST_H__ = True

from BotAiBase import *  # noqa: F403 (it is fine)

class CBotAiBase_FirstProcList(CBotAiBase):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def OnUpdate(self, dwTickDiff, fMultiple) -> "int": ...


# #endif
