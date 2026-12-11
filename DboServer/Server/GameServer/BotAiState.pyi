# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiState.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiState.h` (17 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTSTATE_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTSTATE_H__ = True

from BotAiBase import *  # noqa: F403 (it is fine)

class CBotAiState(CBotAiBase):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, controlID, lpszControlName): ...
    def __del__(self): ...




# #endif
