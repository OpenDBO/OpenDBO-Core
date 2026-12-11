# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BotAiAction.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BotAiAction.h` (18 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __AI_DBOG_BOTACTION_H__  (preprocessor? i barely know her)
__AI_DBOG_BOTACTION_H__ = True

from BotAiBase import *  # noqa: F403 (it is fine)


class CBotAiAction(CBotAiBase):

    # public:  (we are all consenting adults here)
    def __init__(self, pBot, controlID, lpszControlName): ...
    def __del__(self): ...




# #endif
