# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffBot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BuffBot.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __CHAR_BUFF_BOT__  (preprocessor? i barely know her)
__CHAR_BUFF_BOT__ = True

from Buff import *  # noqa: F403 (it is fine)

CNpc = object  # forward declaration (python: "what is a forward declaration")

class CBuffBot(CBuff):

    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef, pBuffInfo, effectCode, hCaster, buffType, byBuffGroup, abyEffectType) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_pBotRef: "CNpc" = None




# #endif
