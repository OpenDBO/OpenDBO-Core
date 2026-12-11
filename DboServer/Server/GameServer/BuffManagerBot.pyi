# -*- coding: utf-8 -*-
"""
DboServer/Server/GameServer/BuffManagerBot.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboServer/Server/GameServer/BuffManagerBot.h` (30 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef __DBOG_BUFFMANAGER_BOT_H__  (preprocessor? i barely know her)
__DBOG_BUFFMANAGER_BOT_H__ = True


from BuffManager import *  # noqa: F403 (it is fine)

CNpc = object  # forward declaration (python: "what is a forward declaration")

class CBuffManagerBot(CBuffManager):
    # public:  (we are all consenting adults here)

    def __init__(self): ...
    def __del__(self): ...

    # public:  (we are all consenting adults here)

    def Create(self, pOwnerRef) -> "bool": ...

    # public:  (we are all consenting adults here)

    def RegisterBuff(self, rdwKeepTime, effectCode, paBuffParameter, hCaster, buffType, pSkillTbldat, prBuffIndex=None) -> "bool": ...

    # private:  (we are all consenting adults here)

    self.m_pBotRef: "CNpc" = None


# #endif
